---
name: newproject
description: "Project bootstrap and repository baseline setup for new or existing codebases. Use when the user wants to scaffold a new project or upgrade a repository with foundation files, code quality tooling, release automation, CI, GitHub configuration, dependency management, and security scanning using the bundled templates, workflows, and scripts."
---

# newproject

Sets up a new or existing project end-to-end using the bundled templates, workflows, and scripts under `assets/`.

When setup needs structured user input, use the first matching question route and keep it for the rest of the run:

- the route the host's own instructions name for questions to the user, when they route them elsewhere
- otherwise, the host's user-question tool
- otherwise, ask the user directly in plain text

## What This Skill Sets Up

```text
Tier 1 — Foundation
  project scaffold      README, LICENSE, .gitignore, .editorconfig, CONTRIBUTING.md
  AGENTS.md baseline    shared AI instructions + CLAUDE.md symlink
  release workflow      conventional commits, changelog-driven releases, release.yml
  ci pipeline           GitHub Actions CI for the detected project type

Tier 2 — Quality and Governance
  code quality          ESLint/Prettier or Ruff/golangci-lint/rustfmt + markdownlint
  GitHub repo setup     PR template, issue forms, labels, optional CODEOWNERS, branch protection
  dependencies          Dependabot + auto-merge workflow

Tier 3 — Security
  security scanning     CodeQL when supported, dependency review, secret scanning guidance
```

## Asset Layout

All vendored files live inside this package:

- `assets/foundation/` — README, LICENSE, CONTRIBUTING, .gitignore, .editorconfig
- `assets/quality/` — ESLint, Prettier, Ruff, markdownlint, pre-commit hook
- `assets/ci/` — GitHub Actions CI templates
- `assets/release/` — commitlint config, release workflow, extract script, references
- `assets/github/` — PR template, issue forms, labels, CODEOWNERS template, branch protection scripts
- `assets/dependencies/` — Dependabot templates and auto-merge workflow
- `assets/security/` — CodeQL and dependency review workflows

---

## Step 1: Detect the Project and Current State

Inspect the repo before asking anything:

```bash
# Project type and web framework indicators
ls package.json pyproject.toml setup.py requirements.txt go.mod Cargo.toml 2>/dev/null
ls next.config.* nuxt.config.* vite.config.* angular.json svelte.config.* astro.config.* remix.config.* 2>/dev/null

# Existing foundation, GitHub, tooling, and workflow files
ls README.md LICENSE .gitignore .editorconfig CONTRIBUTING.md CHANGELOG.md AGENTS.md CLAUDE.md 2>/dev/null
file AGENTS.md CLAUDE.md 2>/dev/null
ls .github/ .github/workflows/ .github/pull_request_template.md .github/ISSUE_TEMPLATE/ .github/CODEOWNERS .github/dependabot.yml 2>/dev/null
ls eslint.config.* .eslintrc* prettier.config.* .prettierrc* ruff.toml .pre-commit-config.yaml .golangci.yml rustfmt.toml .markdownlint.json .husky/ 2>/dev/null
ls .github/workflows/ci* .github/workflows/release* .github/workflows/commitlint* .github/workflows/codeql* .github/workflows/dependency-review* 2>/dev/null

# Node package manager and scripts
ls package-lock.json yarn.lock pnpm-lock.yaml bun.lockb 2>/dev/null
node -e "const p=require('./package.json'); console.log(JSON.stringify(p.scripts||{}, null, 2))" 2>/dev/null || true

# Git state
git status --short 2>/dev/null || echo "git not initialized"
git remote -v 2>/dev/null || echo "no remote"
git branch --show-current 2>/dev/null || true
```

Determine:

- **Project type**: `web` (`package.json` + web framework config), `node` (`package.json` without web framework config), `python` (`pyproject.toml`, `setup.py`, or `requirements.txt`), `go` (`go.mod`), `rust` (`Cargo.toml`), or `other`.
- **Project state**: brand new if no package manifest, README, `.github/`, or git remote exist; existing otherwise.
- **Node package manager & scripts**: `npm` (`package-lock.json` or default), `yarn` (`yarn.lock`), `pnpm` (`pnpm-lock.yaml`), `bun` (`bun.lockb`); note whether `lint`, `test`, and `build` scripts exist.
- **Version source of truth**: `package.json` (Node/web), `pyproject.toml` or `setup.py` (Python), `Cargo.toml` (Rust), or tag-only (Go/other unless a version file already exists).

---

## Step 2: Choose the Run Scope

### Path A — Brand New Project

Collect basic context via the question route:

- if not obvious from the directory name: "What is the project name?"
- always: "Please provide a short description (1-2 sentences)."

Suggest a concrete default stack from that description (e.g., Node.js + TypeScript with Vitest, ESLint, and Prettier), confirm or override via the question route, then display the Tier 1–3 checklist (all `[x]`) and ask via the question route:

> "Press Enter to run everything, or tell me what to skip: for example `skip security`, `tier1 only`, or `code quality only`."

### Path B — Existing Project

Do not ask for project name or description. Read `README.md`, `AGENTS.md`, non-symlink `CLAUDE.md`, package metadata, `CHANGELOG.md`, and existing `.github/workflows/` first, then present a concise summary (inferred project name, purpose, detected stack, existing setup, highest-value gaps) and a Tier 1–3 checklist marking configured items `[done]` and defaulting to unchecked Tier 1 items. Ask via the question route:

> "Which parts should I run? Press Enter to run unchecked Tier 1 items, or say `all`, `tier2`, or specific parts."

Treat the selected scope as the source of truth for the rest of the run.

---

## Step 3–6: Execute Selected Sections

Read only the references needed for the user's selected scope:

- **Foundation, `AGENTS.md`/`CLAUDE.md` unification, code quality, or release workflow** → read [references/foundation-and-quality.md](references/foundation-and-quality.md). (When both code quality and release workflow are selected on a Node project, set up code quality before release workflow so husky is shared cleanly.)
- **CI pipeline or GitHub repository setup** (labels, PR/issue templates, CODEOWNERS, branch protection) → read [references/ci-and-github.md](references/ci-and-github.md).
- **Dependency management, security scanning, or post-push GitHub repo permissions** → read [references/dependencies-and-security.md](references/dependencies-and-security.md).

---

## Step 7: Commit, Verify, and Summarize

### 7.1 Commit Strategy

Default to focused conventional commits after each selected section unless the user asks for one squashed setup commit:

- scaffold and repo baseline → `chore: initialize project scaffold`
- code quality → `chore: add code quality tooling`
- release workflow → `ci: add release workflow automation`
- CI pipeline → `ci: add project CI pipeline`
- GitHub repository setup → `chore: add GitHub repository configuration`
- dependency management → `chore: add Dependabot dependency management`
- security scanning → `ci: add security scanning workflows`

After pushing, run the matching GitHub repository permission commands in [references/dependencies-and-security.md](references/dependencies-and-security.md#github-repository-permissions).

### 7.2 Verify Before Declaring Success

Check only the sections that ran:

- **Foundation**: `README.md`, `LICENSE`, `.gitignore`, `.editorconfig`, `CONTRIBUTING.md`, `AGENTS.md`, and `CLAUDE.md` symlink exist.
- **Code quality**: config files exist; husky or pre-commit is installed when expected.
- **Release workflow**: `.github/workflows/release.yml` exists, `scripts/extract-release-notes.sh` is executable, `CHANGELOG.md` uses linked headers (and `extract-release-notes.sh` passes when a version section exists).
- **CI**: `.github/workflows/ci.yml` matches the repository's real install, lint, test, and build commands.
- **GitHub repo setup**: standard label catalog exists, PR template and issue forms exist, `.github/CODEOWNERS.example` (or `.github/CODEOWNERS` if explicitly requested) exists, and branch protection succeeded or its failure reason is clearly reported.
- **Dependency management**: `.github/dependabot.yml` and `.github/workflows/dependabot-auto-merge.yml` exist.
- **Security**: `codeql.yml` (when language is supported) and `dependency-review.yml` exist, with explicit secret-scanning follow-up if plan limits blocked automation.

### 7.3 Final Summary

End with a concrete summary listing only the sections that ran, any failures, and manual follow-up items (such as adding required status checks after the first CI run or enabling secret scanning manually).
