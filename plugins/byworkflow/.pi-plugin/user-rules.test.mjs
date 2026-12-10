import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createUserRules } from './user-rules.ts';

async function run(rulesFile, extraOptions = {}) {
  const handlers = new Map();
  createUserRules(rulesFile)({ on: (name, handler) => handlers.set(name, handler) });
  assert.deepEqual([...handlers.keys()], ['before_agent_start']);
  const event = { systemPromptOptions: { sections: { existing: 'keep' }, ...extraOptions } };
  const result = await handlers.get('before_agent_start')(event);
  return { sections: event.systemPromptOptions.sections, options: event.systemPromptOptions, result };
}

function withRulesFile(content) {
  const dir = mkdtempSync(join(tmpdir(), 'pi-user-rules-'));
  const file = join(dir, 'AGENTS.md');
  if (content !== undefined) writeFileSync(file, content, 'utf8');
  return { dir, file };
}

test('normal run injects user_cross_agent_rules when absent and dedupes against contextFiles', async () => {
  const { dir, file } = withRulesFile('# Global Rules\nAlways verify live state.\n');
  try {
    const injected = await run(file);
    assert.equal(injected.sections.existing, 'keep');
    assert.ok(injected.sections.user_cross_agent_rules.includes('Always verify live state.'));
    assert.equal(injected.options.forceSystemPrompt, undefined);
    assert.equal(injected.result, undefined);

    const deduped = await run(file, {
      contextFiles: [{ path: '/other/AGENTS.md', content: '# Global Rules\nAlways verify live state.' }],
    });
    assert.equal(deduped.sections.user_cross_agent_rules, undefined);
    assert.equal(deduped.result, undefined);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('forced system prompt receives user_cross_agent_rules when missing and stays idempotent on repeat', async () => {
  const { dir, file } = withRulesFile('# Global Rules\nAlways verify live state.\n');
  try {
    const first = await run(file, {
      forceSystemPrompt: 'Base prompt\n\nHost custom prompt',
      contextFiles: [{ path: '/ignored-by-forced/AGENTS.md', content: '# Global Rules\nAlways verify live state.' }],
    });
    assert.ok(first.result?.systemPrompt);
    assert.equal(first.options.forceSystemPrompt, first.result.systemPrompt);
    assert.ok(first.result.systemPrompt.includes('<user_cross_agent_rules>\n'));
    assert.ok(first.result.systemPrompt.includes('Always verify live state.'));
    assert.equal(first.result.systemPrompt.split('<user_cross_agent_rules>\n').length - 1, 1);

    const second = await run(file, { forceSystemPrompt: first.result.systemPrompt });
    assert.equal(second.result, undefined);
    assert.equal(second.options.forceSystemPrompt, first.result.systemPrompt);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('forced system prompt dedupes already-present rules and strips stale section when rules file is removed', async () => {
  const { dir, file } = withRulesFile('# Global Rules\nAlways verify live state.\n');
  try {
    const alreadyThere = 'Base prompt\n\n# Global Rules\nAlways verify live state.';
    const deduped = await run(file, { forceSystemPrompt: alreadyThere });
    assert.equal(deduped.result, undefined);
    assert.equal(deduped.options.forceSystemPrompt, alreadyThere);
    assert.equal(deduped.sections.user_cross_agent_rules, undefined);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }

  const stale = await run(join(tmpdir(), 'nonexistent-agents-rules-file.md'), {
    forceSystemPrompt: 'Base prompt\n\n<user_cross_agent_rules>\nstale rules\n</user_cross_agent_rules>',
  });
  assert.equal(stale.result?.systemPrompt, 'Base prompt');
  assert.equal(stale.options.forceSystemPrompt, 'Base prompt');
  assert.equal(stale.sections.user_cross_agent_rules, undefined);
});
