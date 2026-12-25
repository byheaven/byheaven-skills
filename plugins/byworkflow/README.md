# byworkflow

`byworkflow` packages one project-collaboration method for any agent host that
loads skills. The `task-owner` role and checklist are the delivery method of any session that
owns a task: it locks the task's Intent, or takes one the direction owner (the
conversation where you settle project direction) hands over with your explicit
authorization, and delivers evidence through its [completion boundary](skills/task-owner/SKILL.md#records-and-closure).
The `manager` skill adds the duties of a project's
Manager, which exists only where your deployment's own instructions name one.

## What It Includes

```text
skills/task-owner         The task owner role and its checklist: Intake,
                          Records, Delivery, Completion, Report; uses
                          always-loaded P1-P3
  references/             direction (Grill, handoff), experience gates,
                          production topology, evidence, repository
                          integration, and the capabilities a host
                          provides
skills/manager            A project's Manager: holds the project's outcome,
                          judges what moves it most, dispatches settled
                          work to task owners, does only quick work itself,
                          takes over stuck work and recommends; handoff
                          receipt, mandate, sizing, peers
skills/code-production    Code editing and checking method
skills/codebase-audit     Evidence-driven codebase health audit, targeted
                          technical-debt removal, and shrink-only ratchets
skills/docs-audit         Evidence-driven documentation and knowledge-base
                          audit, read-only entropy probe, and reversible cleanup
skills/diagnosing-bugs    Feedback loop for a hard bug; classifies escaped
                          bugs
skills/qa                 QA of a change on the real build: verdicts,
                          regression of touched features, first-time-user
                          walkthroughs; a project overlay supplies
                          environments and test identities
skills/ai-evals           Build, audit, and hillclimb AI/LLM evaluation
                          suites without overfitting or grader drift
skills/experience-design  From the job and the journey down to screens
                          that need fewer words, and the words that remain
skills/grilling           Question rounds that converge a direction (Grill)
skills/reframe            4-step domain reframing: ranked verified expert
                          terms, neighboring-field analogies and break points,
                          unmentioned dimensions, and rewritten brief
skills/roundtable         One question to several model families, compared
                          in one saved file (interactive or unattended)
skills/surplus-quota      Single-authority auto-triggered backfill skill for
                          expiring/surplus quota, authorized expiring free
                          credits, rebounds, and rolling-weekly ignition across
                          codebases, evals, docs, and read-only research
skills/writing-for-agents How to write skills, rules, and directives agents
                          follow
agents/worker             Bounded sub-agent slice: code, design, or knowledge
agents/verifier           Independent verifier with its checklist
```

The method is store-neutral: task records, standing delivery mandates, and
merge grants are used only when the project or the user has defined them.
Pull requests are merged without asking only under a standing grant the user
has recorded in their own instructions.

No agent pins a model or effort: each runs on what your deployment's model
routing names, or else the host's default; add `model` or `effort` to an agent's
frontmatter to choose another.

## Installation

### Claude Code plugin

```text
/plugin marketplace add byheaven/byheaven-skills
/plugin install byworkflow
```

### Codex

Codex reads this repository's Claude-format marketplace:

```bash
codex plugin marketplace add https://github.com/byheaven/byheaven-skills.git
codex plugin add byworkflow@byheaven-skills
```

P1–P3 come from the deployment's always-loaded rules; the plugin carries no copy.
The plugin creates no task record and adds no task-store or machine-specific
binding.

In cloud-orchestrated ChatGPT Work, a cloud host loads the `task-owner` skill, with its sibling skills, through its own
skill-loading entry; with the skills alone the task-owner checklist reads its role from the repository, and the worker and
verifier agents are absent.
See [plugin support](https://learn.chatgpt.com/docs/plugins).

### Other skill-based tools

```bash
npx skills add byheaven/byheaven-skills
```

This installs the skills only, without the plugin's `agents/` directory.
Invoke the `task-owner` skill at the start of a delivery conversation,
and the `manager` skill only in a session your deployment names a project's
Manager. The worker and verifier agents come only with the full plugin;
without them the task owner uses focused writer directives and finds
another carrier for independent verification.

`skills/grilling`, `skills/writing-for-agents`, and `skills/diagnosing-bugs`
are adapted from
[mattpocock/skills](https://github.com/mattpocock/skills) under the MIT
license; each skill's notice is in its own `LICENSE` file.
`writing-for-agents` starts from the upstream text at commit `6fd9479`: it
widens its description to cover rules and directives, makes outcomes rather
than ordered steps a document's primary content (steps stay where their order
is the user's decision or guards a risk), adds one sentence on blinding the
no-op test run, and states that each host's packaging declares a skill's
invocation. `diagnosing-bugs` keeps the upstream loop-first method, states the
loop as the outcome a fix is proven on rather than a stop rule, leaves the
number of hypotheses and the probing tools to the agent, and adds the
classification of escaped bugs.

The performance method in `skills/code-production/references/performance.md`,
the verifier's safety-fact check, `skills/reframe/SKILL.md`, and the
contract-pinned remediation and evidence-filtered audit method in
`skills/codebase-audit/` adapt ideas from the `benchmark-checklist`,
`blast-radius`, `reframe`, `interrogate`, and `refactoring` skills/playbooks of
Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) under
the MIT license; the notices are in `skills/code-production/LICENSE-pstack`,
`skills/reframe/LICENSE`, and `skills/codebase-audit/LICENSE`.

The prompt-auditing checklist in `skills/writing-for-agents/references/prompt-audit.md`
and the evaluation discipline in `skills/ai-evals/SKILL.md` adapt model-agnostic
practices from Anthropic's
[anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/claude-api)
under the Apache-2.0 license, stripped of host and SDK coupling for cross-runtime use.

## Usage

Each role has one definition. `skills/task-owner` owns one task, `skills/manager`
drives a project and dispatches settled work to task owners under that skill's dispatch rules,
`agents/worker` produces one bounded slice,
and `agents/verifier` judges it. Roles a session holds for its whole life are
skills so every host can load them; worker and verifier are agents because they
only run as sub-agents.

Claude Code loads a skill role as its session agent: link
`~/.claude/agents/<role>.md` to that skill's `SKILL.md` in the marketplace clone and
set `"agent": "<role>"` in `settings.json`, or pass `claude --agent <role>`; the
plugin registers no hook there. The checklist routes each action to its method:
production for dispatch and the deployment's model routing, repository integration
for publication and merge, governed changes for rule edits, closure for completion.
Pi loads the role through the registered `.pi-plugin/task-owner-role.ts` extension,
which adds a role skill's body to every run's system prompt: `task-owner`, unless the
working directory's `.claude/settings.json` sets `"agent"` to another session role this
plugin ships (`manager`), the same setting Claude Code reads. It adds no reminder or
completion check.

Codex reads the role through the `task-owner` skill and registers `worker` and
`verifier` as deployment profiles; its manifest registers no hooks or agents. The dispatcher reads the deployment's
Model routing and records its choice. Owners invoke verifiers through their
harness, or the verification launcher their deployment binds, under
Verification carrier: pinned state, read-only artifacts, unchanged-artifact
checks and non-zero/no-verdict handling.
Deployment bindings invoke `skills/task-owner/scripts/pr_wait.py` to wait on one
pull request; it prints one verdict with a fixed exit code.

### Host mechanisms

`skills/task-owner/references/runtimes.md` states what a task owner needs from a host
(loading, asking, sub-agent dispatch, isolation, verification, waiting, a
review carrier, merging, completion) and from the deployment's always-loaded
rules (its Deployment rules section) as requirements only. The task owner meets each
with the host's own native mechanism, or with a binding your instructions
name, and reports a requirement the host cannot meet as blocked. Which bots,
agent ids, machines, and model CLIs your setup uses belong in that binding;
the plugin carries none of them.
