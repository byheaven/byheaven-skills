# Byheaven Skills

> A collection of agent skills for code and productive work, built to help you set up faster, automate repetitive tasks, and get real work done with less friction.

English | [中文 README](README.zh-CN.md)

This repository packages practical agent workflows you can actually use: project
setup, publishing flows, and repeatable automation that removes busywork and
helps you ship faster.

The plugins do not depend on a particular harness or model. Claude Code, Codex,
Pi, and Grok Bot all run them; `cache-timer` is the one Claude Code-only extension.

## Skills

- **byworkflow** — The task owner settles open project questions directly with you, delivers the work and uses sub-agents for independent verification. Also bundles:
  - **grilling** — Question rounds that stress-test a plan or idea until it converges
  - **writing-for-agents** — How to write skills, rules, and directives that agents follow
  - **experience-design** — Design what a person experiences, from the job and journey down to screens and their words
  - **content-creator** — Writing brief and drafting method for copy, articles, and documents. Writing you reserve for yourself (your own posts, articles, books) is yours to write: it assists, and drafts none of it
  - **code-production** — Code editing and checking method for one bounded change
  - **codebase-audit** — Evidence-driven codebase health audit, targeted technical-debt removal, and shrink-only repository ratchets
  - **docs-audit** — Evidence-driven documentation and knowledge-base audit, read-only entropy signal probe, and safe reversible cleanup
  - **diagnosing-bugs** — Build a feedback loop for a hard bug, and classify bugs that reached users or production
  - **qa** — Test a change on the real build, before or after deploy, and report a verdict per item with evidence
  - **ai-evals** — Build, audit, and iteratively improve AI/LLM evaluation suites without overfitting or grader drift
  - **reframe** — Teach expert domain terms with verified citations, test neighboring-field analogies and break points, surface unmentioned dimensions, and rewrite your description
  - **roundtable** — Ask several model families the same question and compare their answers (interactive or unattended when invoked by you, a routine, or a Manager)
  - **surplus-quota** — Convert expiring or abundant subscription quota, authorized expiring free bonus credits, quota rebounds, or reset rolling-weekly pools into objectively verified compounding work without PR spam or paid-credit spillover
- **cache-timer** (Claude Code only) — Claude Code mod: prompt-cache countdown in a status line under the prompt, with Claude Code's own idle compaction, its threshold, and the expiry notification set from `/cache-timer`
- **newproject** — Self-contained full project setup: scaffolding, CI, linting, release automation, GitHub repo config, dependency management, and security scanning

## Installation

### Claude Code

Installing as a plugin gives you auto-updates. Add the marketplace, then install
the plugins you want:

```text
/plugin marketplace add byheaven/byheaven-skills
/plugin install byworkflow@byheaven-skills
```

### Codex

Codex reads the same marketplace:

```bash
codex plugin marketplace add https://github.com/byheaven/byheaven-skills.git
codex plugin add byworkflow@byheaven-skills
```

Install the other skills with `npx skills add` below.

### Pi

Install the repository as a Pi package. It loads the `byworkflow` skills and an
extension that applies `~/.agents/AGENTS.md`, if present, to every run, read
fresh each time:

```bash
pi install git:github.com/byheaven/byheaven-skills
```

Point `~/.agents/AGENTS.md` at the same global rules file your other agents
read to give Pi the same rules.

### Grok Bot

Grok Bot has no plugin installer or hook. Have the bot load the skill it needs
at the start of its conversation, from a checkout of this repository. For the
Manager role, see the [byworkflow README](plugins/byworkflow/README.md#host-mechanisms).

### Other tools that load skills

```bash
npx skills add byheaven/byheaven-skills
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding skills, commit conventions, and PR process.

## License

MIT License
