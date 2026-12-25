# Changelog

## [Unreleased](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.7...HEAD)

## [0.5.7](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.6...newproject-0.5.7) (2026-12-25)

### Bug Fixes

- **Branch protection** Both setup commands now send GitHub the required status checks as an object with strict mode enabled and an empty list of checks

## [0.5.6](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.5...newproject-0.5.6) (2026-12-02)

**Progressive disclosure for `newproject`** — Split the 910-line `SKILL.md` into a concise detection-and-scope router plus three on-demand reference files (`references/foundation-and-quality.md`, `references/ci-and-github.md`, and `references/dependencies-and-security.md`), keeping every template path, command, and verification check intact while avoiding front-loading unused tier details and fixing the template markdown link to `CONTRIBUTING.md`.

## [0.5.5](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.4...newproject-0.5.5) (2026-10-24)

**Setup questions on any host** — Setup questions take the route your host's
own instructions name, otherwise its question tool, otherwise plain text.
newproject no longer names hosts or depends on the manager plugin's files.

### Improvements

- A new project's `AGENTS.md` addresses any AI coding agent instead of naming
  particular tools

### Bug Fixes

- **Changelog correction** The 0.5.4 "claude.ai sync" entry calls
  `.claude-plugin/plugin.json` name-only; as shipped in 0.5.4 it also carries
  the plugin's description (see "Plugin page"), and only the version stays in
  the root `marketplace.json`

## [0.5.4](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.3...newproject-0.5.4) (2026-10-21)

**Setup questions follow the host** — On Grok Bot, a setup question follows
the Manager runtime's Asking rule. Claude Code and Codex still use their own
question tools. Plain text remains only when a host has no question routing
and neither tool.

- **Plugin page** Shows the plugin's description on Claude Code's plugin page
  when it is installed from the marketplace
- **claude.ai sync** Adds a name-only `.claude-plugin/plugin.json` so the
  marketplace syncs on claude.ai; version and description stay in the root
  `marketplace.json`
- **Skill metadata** Tightens the `newproject` skill description and UI summary
  so trigger text focuses on user intent and repository setup scope instead of
  tool-name boilerplate
- **Dependency defaults** Adds a 7-day Dependabot cooldown for version updates,
  including GitHub Actions, before PRs are opened
- **Dependency guidance** Updates the generated AGENTS messaging and bundled
  design notes to reflect the new delayed-adoption supply-chain posture

## [0.5.3](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.2...newproject-0.5.3) (2026-03-19)

- **Release workflow** Documents non-blocking signed tag commands so global
  tag-signing defaults do not hang release steps in non-interactive shells
- **Release conventions** Defaults release tag examples to plain semver without
  a leading `v`, while still tolerating legacy `v`-prefixed tags during note extraction

## [0.5.2](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.1...newproject-0.5.2) (2026-03-19)

**GitHub governance defaults are less blocking** — `newproject` now treats
mandatory human review as opt-in, so the default branch protection no longer
prevents Dependabot patch and minor PR auto-merge in solo-maintained repos.

### Improvements

- **GitHub setup** Bootstraps the standard label catalog before issue templates
  and Dependabot config reference those labels
- **Repository governance** Ships `CODEOWNERS.example` as an opt-in scaffold
  instead of enabling automatic reviewer requests by default
- **Dependabot** Updates the auto-merge workflow messaging and behavior to match
  the new no-human-review default while keeping major updates manual

## [0.5.1](https://github.com/byheaven/byheaven-skills/compare/newproject-0.5.0...newproject-0.5.1) (2026-03-19)

**Marketplace-managed metadata** — plugin version and description management now
live in the root `marketplace.json` registry, and the per-plugin manifest is gone.

## [0.5.0](https://github.com/byheaven/byheaven-skills/compare/newproject-0.4.0...newproject-0.5.0) (2026-03-19)

**Single-skill newproject** — The plugin now ships only the self-contained
`newproject` entrypoint. Installation and discovery are simpler because the
setup flow, templates, workflows, and references now live under one skill.

### Improvements

- **Docs** Removes references to the deleted helper skills from the plugin docs,
  metadata, and packaged references
- **Assets** Renames the internal asset groups to neutral module names so the
  package no longer reads like a multi-skill bundle

## [0.4.0](https://github.com/byheaven/byheaven-skills/compare/newproject-0.3.0...newproject-0.4.0) (2026-03-18)

**Manual curated releases** — the `release-workflow` skill now teaches a human-first
release process instead of a `release-please` PR flow. You keep normal development on
`main`, prepare a polished changelog section when ready, tag that exact commit, and let
the GitHub workflow publish the release from the changelog.

**Release assets now match the workflow** — the bundled workflow, extract script, and
reference guides now all follow the same tag-based model. This makes the skill easier to
apply to a normal project repository without translating between competing release systems.

### Improvements

- **Changelog format** Standardizes linked `Unreleased` headers and linked version
  headers so compare views stay visible directly in the changelog
- **Skill package** Removes legacy `version.txt` guidance and obsolete `release-please`
  assets to keep the release setup simpler and more consistent

## [0.3.0](https://github.com/byheaven/byheaven-skills/compare/922be9937d3bc5cbf535624346331832b63f14a1...newproject-0.3.0) (2026-03-18)

**newproject is now a skill** — the orchestrator moves from a slash command into a
first-class skill, so it works consistently across Claude Code and other AI tools.
All 8 skills (including the orchestrator) can be invoked independently or together.

**AGENTS.md and CLAUDE.md unified** — all 7 setup skills now consolidate both files
into a single source of truth using a symlink, covering all three states: file missing,
section missing, or already present.

**Fewer questions, more reliable CI** — the init flow asks fewer questions by applying
smarter defaults. The CI skill now detects missing lockfiles and available scripts before
generating workflows, preventing the most common class of CI failures at setup time.

### Bug Fixes

- **release-workflow** Release PRs are now created as drafts by default, giving you
  time to edit the changelog before the PR is visible for review
- Fixed two prompts that were skipping the `AskUserQuestion` tool and asking inline

## [0.2.0](https://github.com/byheaven/byheaven-skills/compare/5c8fef40a5740b516b85f9d732da438372710600...922be9937d3bc5cbf535624346331832b63f14a1) (2026-03-18)

**Smarter project initialization** — the setup flow now asks fewer questions,
applies stronger defaults, and adapts more reliably to both empty folders and
existing repositories.

**AGENTS.md and CLAUDE.md unified** — all seven setup skills now converge on a
single AGENTS-first configuration model, including migration logic when either
file already exists.

**Codex-ready skills** — every bundled skill now ships with Codex metadata and
icons, making the plugin easier to discover and use across supported AI coding
tools.

### Improvements

- **CI pipeline** Detects missing lockfiles and available scripts before
  generating workflows, avoiding the most common first-run CI failures
- **Release workflow** Adds an `Unreleased` section and a safer draft-first
  changelog editing flow
- **Prompts** Uses `AskUserQuestion` consistently for skill selection and
  follow-up configuration

## [0.1.0](https://github.com/byheaven/byheaven-skills/commit/5c8fef40a5740b516b85f9d732da438372710600) (2026-03-17)

**One plugin for project setup** — `newproject` replaces the earlier GitHub
workflow plugin with a single orchestrator that can scaffold a project and set
up the surrounding automation in one run.

**Seven setup skills** — the initial release bundles project scaffold, release
workflow, CI pipeline, code quality, GitHub repository setup, dependency
management, and security scanning so you can run the full baseline or invoke
individual pieces independently.
