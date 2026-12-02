# Foundation, Code Quality, and Release Workflow

Run only the sections selected in Step 2. When both code quality and release workflow are selected on a Node project, run code quality before release workflow so husky can be shared cleanly.

## Step 3: Foundation and Repository Baseline

### 3.1 Initialize Git if Needed

If the directory is not a git repo:

```bash
git init
git checkout -b main
```

If git already exists, skip this step.

### 3.2 Create or Update the Foundation Files

Use only the vendored assets in this package:

- `assets/foundation/templates/README.md.template`
- `assets/foundation/templates/LICENSE-MIT.template`
- `assets/foundation/templates/CONTRIBUTING.md.template`
- `assets/foundation/gitignore/`
- `assets/foundation/editorconfig/.editorconfig`

Apply these rules:

- `README.md`
  - if missing, create it from the template and replace `{{PROJECT_NAME}}`, `{{DESCRIPTION}}`, and `{{PROJECT_TYPE}}`
  - if it already exists, add only missing standard sections such as installation, usage, and contributing
- `LICENSE`
  - default to MIT when missing; replace `{{YEAR}}` with the current year and `{{AUTHOR}}` with the user's name (use the question route if unknown)
- `.gitignore`
  - if missing, copy the language-appropriate template; if present, append only clearly missing language-specific sections
- `.editorconfig`
  - if missing, copy the vendored template
- `CONTRIBUTING.md`
  - if missing, create it from the template; if present, preserve existing content and add any missing sections later in the release workflow step

### 3.3 Create Standard Directories

Create only the directories that are missing:

- Node or web: `src/`, `tests/`, `docs/`, `scripts/`
- Python: `src/<package_name>/`, `tests/`, `docs/`, `scripts/` (also create `src/<package_name>/__init__.py` when new)
- Go: `cmd/<project_name>/`, `internal/`, `pkg/`, `docs/`, `scripts/`
- Rust: `docs/`, `scripts/`
- Other: `src/`, `tests/`, `docs/`, `scripts/`

### 3.4 Make `AGENTS.md` the Source of Truth

Unify `AGENTS.md` and `CLAUDE.md` so all AI tools read the same guidance:

```bash
[ -L CLAUDE.md ] && echo "CLAUDE.md is a symlink" || echo "CLAUDE.md is not a symlink"
[ -f AGENTS.md ] && echo "AGENTS.md exists" || echo "AGENTS.md missing"
[ -f CLAUDE.md ] && echo "CLAUDE.md exists" || echo "CLAUDE.md missing"
```

Handle each state:

- **Already unified** (`CLAUDE.md` is a symlink to `AGENTS.md`): keep as-is.
- **Neither exists**: create a minimal `AGENTS.md`, then run `ln -s AGENTS.md CLAUDE.md`:

  ```markdown
  # AGENTS.md

  This file provides guidance to AI coding agents working in this repository.

  ## Contributor Conventions

  Follow `CONTRIBUTING.md` for all contribution conventions.
  ```

- **Only `CLAUDE.md` exists as a regular file**: move it to `AGENTS.md`, rename `# CLAUDE.md` to `# AGENTS.md` if present, then run `ln -s AGENTS.md CLAUDE.md`.
- **Only `AGENTS.md` exists**: run `ln -s AGENTS.md CLAUDE.md`.
- **Both exist as regular files**: use the question route explicitly before merging; keep `AGENTS.md` as the base, append only sections from `CLAUDE.md` not already present, normalize the title to `# AGENTS.md`, and replace `CLAUDE.md` with the symlink.

Ensure `AGENTS.md` includes a `## Contributor Conventions` section pointing to `CONTRIBUTING.md`.

---

## Step 4: Code Quality and Release Workflow

### 4.1 Code Quality

Use only the vendored assets in this package:

- `assets/quality/config/eslint.config.js`
- `assets/quality/config/prettier.config.js`
- `assets/quality/config/ruff.toml`
- `assets/quality/config/.markdownlint.json`
- `assets/quality/hooks/pre-commit`

#### Node or Web

```bash
npm install --save-dev \
  eslint \
  @eslint/js \
  prettier \
  eslint-config-prettier \
  lint-staged \
  husky
```

For TypeScript projects, also install:

```bash
npm install --save-dev \
  typescript-eslint \
  @typescript-eslint/eslint-plugin \
  @typescript-eslint/parser
```

Then:

- copy `assets/quality/config/eslint.config.js` to `eslint.config.js` if no flat config exists
- copy `assets/quality/config/prettier.config.js` to `prettier.config.js` if missing
- add a `lint-staged` block to `package.json`:

  ```json
  {
    "lint-staged": {
      "*.{js,jsx,ts,tsx}": ["eslint --fix", "prettier --write"],
      "*.{json,css,md,yml,yaml}": ["prettier --write"],
      "*.md": ["markdownlint-cli2 --fix"]
    }
  }
  ```

- initialize husky only if `.husky/` does not already exist (`ls .husky/ 2>/dev/null || npx husky init`)
- ensure `.husky/pre-commit` runs `npx lint-staged`

#### Python

```bash
pip install ruff pre-commit
```

Copy `assets/quality/config/ruff.toml` to `ruff.toml` and `assets/quality/hooks/pre-commit` to `.pre-commit-config.yaml` if missing, then run `pre-commit install`.

#### Go

Install `golangci-lint` (`brew install golangci-lint`) and create `.golangci.yml` if missing:

```yaml
run:
  timeout: 5m

linters:
  enable:
    - gofmt
    - goimports
    - govet
    - errcheck
    - staticcheck
    - unused
    - gosimple

issues:
  exclude-rules:
    - path: _test\.go
      linters: [errcheck]
```

#### Rust

Ensure `rustup component add rustfmt clippy` is installed and create `rustfmt.toml` if missing:

```toml
edition = "2021"
max_width = 100
tab_spaces = 4
```

#### All Project Types

Configure markdown linting:

```bash
npm install --save-dev markdownlint-cli2
```

Copy `assets/quality/config/.markdownlint.json` to `.markdownlint.json` if missing, and add this line to `AGENTS.md` if absent:

> `Code quality: run the configured formatter and linter before committing.`

### 4.2 Release Workflow

Use only the vendored assets in this package:

- `assets/release/config/commitlint.config.js`
- `assets/release/workflows/commitlint-check.yml`
- `assets/release/workflows/release.yml`
- `assets/release/scripts/extract-release-notes.sh`
- `assets/release/references/changelog-style-guide.md`

#### Conventional Commits

For Node or web projects:

```bash
npm install --save-dev \
  @commitlint/cli \
  @commitlint/config-conventional \
  husky
```

Copy `assets/release/config/commitlint.config.js` to `commitlint.config.js` and ensure `.husky/commit-msg` runs `npx --no -- commitlint --edit $1`.

For non-Node projects, copy `assets/release/workflows/commitlint-check.yml` to `.github/workflows/commitlint-check.yml`.

#### Release Workflow Files

Copy:

- `assets/release/workflows/release.yml` → `.github/workflows/release.yml`
- `assets/release/scripts/extract-release-notes.sh` → `scripts/extract-release-notes.sh` (make executable)
- `assets/release/references/changelog-style-guide.md` → `docs/changelog-style-guide.md`

Configure `release.yml`:

- tag glob: `'*.*.*'` for no prefix, or `'myapp-*.*.*'` if the repo already uses a tag prefix
- version validation: `package.json` (Node/web), `pyproject.toml` or existing version file (Python), `Cargo.toml` (Rust), or skip for tag-only Go/generic repos

#### CHANGELOG.md

If missing, create it with linked headers:

```markdown
# Changelog

All notable changes to this project will be documented in this file.
Versions follow [Semantic Versioning](https://semver.org).

## [Unreleased](https://github.com/OWNER/REPO/compare/0.0.0...HEAD)
```

For real releases:

```markdown
## [1.2.0](https://github.com/OWNER/REPO/compare/1.1.0...1.2.0) (2026-03-18)
```

Rules:

- `Unreleased` must always be a linked header
- every commit or merge to `main` manually adds a short user-facing entry under `Unreleased`
- each release header compares the previous tag to the new tag
- default release tags omit a leading `v` unless the repository already has an established `v`-prefixed tag history
- the first bold line in a release section becomes the GitHub Release title

#### CONTRIBUTING.md and AGENTS.md

Ensure `CONTRIBUTING.md` documents the release flow:

1. every change merged to `main` updates `CHANGELOG.md` under `Unreleased`
2. keep `Unreleased` current throughout normal development
3. on release day, convert `Unreleased` into the new version section, bump the version file if used, and commit
4. tag that exact commit with an explicit message so non-interactive shells do not block on an editor:
   - tag signing enabled: `GIT_EDITOR=true git tag -s -m "release 1.2.0" 1.2.0`
   - tag signing disabled: `git tag -a -m "release 1.2.0" 1.2.0`
5. push the commit and tag

Add this line to `AGENTS.md` if missing:

> `Release: every change merged to main must update CHANGELOG.md under the Unreleased section. When the user says "release" or "ship", follow the Release Workflow section in CONTRIBUTING.md and use docs/changelog-style-guide.md for changelog editing.`

#### Verification

If the repo already has a version section in `CHANGELOG.md`, dry-run:

```bash
CHANGELOG_FILE=CHANGELOG.md ./scripts/extract-release-notes.sh 1.2.0
```

Fix any changelog format errors before calling release setup done, and confirm `Unreleased` holds ongoing development notes.
