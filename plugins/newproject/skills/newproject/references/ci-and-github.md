# CI Pipeline and GitHub Repository Setup

Run only the sections selected in Step 2.

## Step 5.1: CI Pipeline

Use only the vendored assets in this package:

- `assets/ci/workflows/ci-node.yml`
- `assets/ci/workflows/ci-python.yml`
- `assets/ci/workflows/ci-go.yml`
- `assets/ci/workflows/ci-rust.yml`
- `assets/ci/workflows/ci-generic.yml`

Create `.github/workflows/` if needed.

### Node or Web

If `package.json` exists with no lockfile, run `npm install` before writing CI. Copy `assets/ci/workflows/ci-node.yml` to `.github/workflows/ci.yml`, then customize:

- Node matrix: `[18, 20, 22]` for libraries and CLIs; a single current LTS version is fine for web apps
- package manager install command: `npm ci`, `yarn install --frozen-lockfile`, `pnpm install --frozen-lockfile`, or `bun install --frozen-lockfile`
- remove or comment out `lint`, `test`, or `build` steps if no corresponding script exists
- if the test command cannot be inferred from `package.json`, use the question route explicitly

### Python

Copy `assets/ci/workflows/ci-python.yml` to `.github/workflows/ci.yml` and customize:

- Python matrix: default `["3.11", "3.12", "3.13"]`
- install: usually `pip install -e ".[dev]"` or `pip install -r requirements-dev.txt`
- test: usually `pytest`; lint: `ruff check .` when Ruff is configured

### Go

Copy `assets/ci/workflows/ci-go.yml` to `.github/workflows/ci.yml`, set the Go version from `go.mod`, keep `go test ./...` and `go build ./...`, and add the official golangci-lint action if `.golangci.yml` exists.

### Rust

Copy `assets/ci/workflows/ci-rust.yml` to `.github/workflows/ci.yml`, keep the stable toolchain unless nightly is clearly required, keep `cargo fmt --check`, `cargo clippy`, `cargo test`, and `cargo build`, and add `cargo audit` only when security scanning is selected and the user wants Rust dependency auditing in CI.

### Other

Copy `assets/ci/workflows/ci-generic.yml` to `.github/workflows/ci.yml` and replace placeholder install, test, lint, and build commands with real ones (use the question route if the repo does not reveal them).

Add this line to `AGENTS.md` if missing:

> `CI: keep .github/workflows/ci.yml aligned with the repository's real install, lint, test, and build commands.`

---

## Step 5.2: GitHub Repository Setup

Use only the vendored assets in this package:

- `assets/github/templates/pull-request-template.md`
- `assets/github/templates/bug-report.yml`
- `assets/github/templates/feature-request.yml`
- `assets/github/templates/CODEOWNERS.template`
- `assets/github/scripts/bootstrap-labels.sh`
- `assets/github/scripts/configure-branch-protection.sh`

Before making GitHub API changes, confirm:

```bash
gh auth status
git remote -v
gh repo view --json nameWithOwner --jq .nameWithOwner
```

If `gh` is not installed or authenticated, guide the user to install and log in.

Then:

- **Labels**: run `assets/github/scripts/bootstrap-labels.sh` idempotently before templates or Dependabot rely on them so `bug`, `enhancement`, `needs-triage`, `dependencies`, `ci`, `major-update`, `documentation`, `security`, and `release` exist with vendored colors and descriptions.
- **Templates**: copy the PR template to `.github/pull_request_template.md` if missing and issue templates to `.github/ISSUE_TEMPLATE/`, keeping issue-template labels aligned with the standard catalog unless the user asks otherwise.
- **CODEOWNERS**: create `.github/CODEOWNERS.example` from the template by default (do not auto-request reviewers); copy to `.github/CODEOWNERS` only when the user explicitly wants automatic review requests (`* @username` for solo repos, directory/file-type ownership when layout clearly supports it, or use the question route if ambiguous).
- **Branch protection**: apply to the primary branch with 0 required approvals by default, force pushes and deletions disabled, and empty required status check contexts until CI has run once (enable required reviews and stale review dismissal only when the user explicitly wants mandatory human approval).

Run the customized vendored script or call `gh api` directly:

```bash
REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)

gh api \
  --method PUT \
  "repos/${REPO}/branches/main/protection" \
  --field 'required_status_checks[strict]=true' \
  --field 'required_status_checks[contexts][]' \
  --field enforce_admins=false \
  --field required_pull_request_reviews=null \
  --field restrictions=null \
  --field allow_force_pushes=false \
  --field allow_deletions=false
```

Add this line to `AGENTS.md` if missing:

> `PRs: all pull requests must use the PR template (.github/pull_request_template.md). Branch protection keeps force pushes and deletions disabled by default; add required reviews only when the team wants mandatory human approval.`
