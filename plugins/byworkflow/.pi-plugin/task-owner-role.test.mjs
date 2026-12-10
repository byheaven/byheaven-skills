import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import sessionRole from './task-owner-role.ts';

async function run(cwd, extraOptions = {}, afterRole = undefined) {
  const handlers = new Map();
  sessionRole({ on: (name, handler) => handlers.set(name, handler) });
  assert.deepEqual([...handlers.keys()], ['before_agent_start', 'context', 'agent_end']);
  const event = { systemPromptOptions: { cwd, sections: { existing: 'keep' }, ...extraOptions } };
  const result = await handlers.get('before_agent_start')(event);
  if (afterRole) {
    afterRole(event.systemPromptOptions);
    await handlers.get('context')({ type: 'context', messages: [] });
  }
  return { sections: event.systemPromptOptions.sections, options: event.systemPromptOptions, result, handlers };
}

function project(settings) {
  const dir = mkdtempSync(join(tmpdir(), 'pi-role-'));
  if (settings !== undefined) {
    mkdirSync(join(dir, '.claude'));
    writeFileSync(join(dir, '.claude', 'settings.json'), settings);
  }
  return dir;
}

const skill = (name) => readFileSync(new URL(`../skills/${name}/SKILL.md`, import.meta.url), 'utf8');
const skillBody = (name) => skill(name).replace(/^---\n[\s\S]*?\n---\n/, '').trim();

test('a run receives only the task-owner role body by default', async () => {
  const { sections: { existing, task_owner_role: role, manager_role }, options, result } = await run(undefined);
  assert.equal(existing, 'keep');
  assert.ok(role.startsWith('# Task owner'));
  assert.ok(!role.includes('name: task-owner'));
  assert.ok(skill('task-owner').includes(role));
  assert.equal(manager_role, undefined);
  assert.equal(options.forceSystemPrompt, undefined);
  assert.equal(result, undefined);
});

test('a project whose Claude settings name the manager role gets that role instead', async () => {
  const dir = project(JSON.stringify({ agent: 'manager', permissions: {} }));
  try {
    const { sections: { existing, task_owner_role, manager_role: role }, options, result } = await run(dir);
    assert.equal(existing, 'keep');
    assert.equal(task_owner_role, undefined);
    assert.ok(role.startsWith('# Manager'));
    assert.ok(skill('manager').includes(role));
    assert.equal(options.forceSystemPrompt, undefined);
    assert.equal(result, undefined);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('an unknown role, an unreadable setting or no setting keeps the default', async () => {
  for (const settings of [JSON.stringify({ agent: 'flow' }), JSON.stringify({ agent: 'constructor' }), JSON.stringify({ agent: '' }), '{not json', undefined]) {
    const dir = project(settings);
    try {
      const { sections } = await run(dir);
      assert.ok(sections.task_owner_role.startsWith('# Task owner'), String(settings));
      assert.equal(sections.manager_role, undefined);
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  }
});

test('a forced system prompt still receives the default task-owner role without duplicating on repeat', async () => {
  const base = 'Base prompt\n\nHost custom prompt mentioning <task_owner_role> inline.';
  const first = await run(undefined, { forceSystemPrompt: base });
  const body = skillBody('task-owner');
  assert.ok(first.result?.systemPrompt);
  assert.equal(first.options.forceSystemPrompt, first.result.systemPrompt);
  assert.ok(first.result.systemPrompt.startsWith(base));
  assert.ok(first.result.systemPrompt.includes(`<task_owner_role>\n${body}\n</task_owner_role>`));
  assert.equal(first.result.systemPrompt.split('<task_owner_role>\n').length - 1, 1);

  const second = await run(undefined, { forceSystemPrompt: first.result.systemPrompt });
  assert.equal(second.result, undefined);
  assert.equal(second.options.forceSystemPrompt, first.result.systemPrompt);
  assert.equal(second.options.forceSystemPrompt.split('<task_owner_role>\n').length - 1, 1);
});

test('a forced system prompt in a manager project receives manager_role and replaces stale task_owner_role', async () => {
  const dir = project(JSON.stringify({ agent: 'manager' }));
  try {
    const forced = '<task_owner_role>\n# Task owner\nstale\n</task_owner_role>\n\nBase prompt\n\nBot instructions';
    const { sections, options, result } = await run(dir, { forceSystemPrompt: forced });
    const body = skillBody('manager');
    assert.equal(sections.task_owner_role, undefined);
    assert.equal(sections.manager_role, body);
    assert.ok(result?.systemPrompt);
    assert.equal(options.forceSystemPrompt, result.systemPrompt);
    assert.ok(!result.systemPrompt.includes('<task_owner_role>'));
    assert.ok(result.systemPrompt.startsWith('Base prompt\n\nBot instructions'));
    assert.ok(result.systemPrompt.includes(`<manager_role>\n${body}\n</manager_role>`));
    assert.equal(result.systemPrompt.split('<manager_role>\n').length - 1, 1);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('a forced system prompt that already includes the raw role body is not duplicated', async () => {
  const body = skillBody('task-owner');
  const forced = `Base prompt\n\n${body}`;
  const { options, result } = await run(undefined, { forceSystemPrompt: forced });
  assert.equal(result, undefined);
  assert.equal(options.forceSystemPrompt, forced);
  assert.equal(options.forceSystemPrompt.split('# Task owner').length - 1, 1);
});

test('late sections added after before_agent_start (such as codemode and mcp_servers) survive forceSystemPrompt', async () => {
  const codemodeSection = 'Tools and namespaces:\n- mcp__paseo';
  const { options, handlers } = await run(
    undefined,
    { forceSystemPrompt: 'Base prompt\n\nPlugin delegation guidance' },
    (opts) => {
      opts.sections.codemode = codemodeSection;
    },
  );
  assert.ok(options.forceSystemPrompt.includes('<task_owner_role>\n# Task owner'));
  assert.ok(options.forceSystemPrompt.includes(`<codemode>\n${codemodeSection}\n</codemode>`));
  assert.ok(!options.forceSystemPrompt.includes('<existing>'));

  // Repeating context projection in the same run stays idempotent.
  await handlers.get('context')({ type: 'context', messages: [] });
  assert.equal(options.forceSystemPrompt.split('<codemode>\n').length - 1, 1);

  // Normal runs (no forceSystemPrompt) stay untouched by the context hook.
  const normal = await run(undefined, {}, (opts) => {
    opts.sections.codemode = codemodeSection;
  });
  assert.equal(normal.options.forceSystemPrompt, undefined);
  assert.equal(normal.sections.codemode, codemodeSection);
});
