# Dependency Management, Security Scanning, and Repository Permissions

Run only the sections selected in Step 2.

## Step 6.1: Dependency Management

Use only the vendored assets in this package:

- `assets/dependencies/config/dependabot-node.yml`
- `assets/dependencies/config/dependabot-python.yml`
- `assets/dependencies/config/dependabot-go.yml`
- `assets/dependencies/config/dependabot-rust.yml`
- `assets/dependencies/config/dependabot-generic.yml`
- `assets/dependencies/workflows/dependabot-auto-merge.yml`

Determine every ecosystem present: `npm` (`package.json`), `pip` (`pyproject.toml`, `setup.py`, `requirements.txt`), `gomod` (`go.mod`), `cargo` (`Cargo.toml`), and `github-actions` (always).

Before writing `.github/dependabot.yml`, run `assets/github/scripts/bootstrap-labels.sh` so Dependabot's `labels:` entries are valid even if GitHub repository setup was skipped.

Create `.github/dependabot.yml` from the matching base template, ensuring `github-actions` is included (merge sections for polyglot repos). Keep the default schedule:

- weekly grouped updates
- 7-day cooldown before opening version-update PRs across every configured package ecosystem and `github-actions`
- auto-merge only for patch and minor updates after required status checks pass
- no mandatory human review by default (if a repo later requires reviews, bot approval is best-effort only)

Copy `assets/dependencies/workflows/dependabot-auto-merge.yml` to `.github/workflows/dependabot-auto-merge.yml`, and after pushing enable auto-merge if supported:

```bash
REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
gh api --method PATCH "repos/${REPO}" --field allow_auto_merge=true
```

Add this line to `AGENTS.md` if missing:

> `Dependencies: Dependabot waits 7 days before opening version-update PRs. Patch and minor updates are auto-merged after required status checks pass once those PRs exist; major updates require manual review.`

---

## Step 6.2: Security Scanning

Use only the vendored assets in this package:

- `assets/security/workflows/codeql.yml`
- `assets/security/workflows/dependency-review.yml`

Determine the CodeQL language:

- Node or web → `javascript-typescript`
- Python → `python`
- Go → `go`
- Rust or unsupported → skip CodeQL

When CodeQL is supported, copy `assets/security/workflows/codeql.yml` to `.github/workflows/codeql.yml` and set the matrix language. Always copy `assets/security/workflows/dependency-review.yml` to `.github/workflows/dependency-review.yml`.

For Rust projects, explain that CodeQL is not supported and recommend:

```bash
cargo install cargo-audit
cargo audit
```

Secret scanning is a repository setting, not a workflow file. Guide the user (GitHub repo → Settings → Security & analysis → enable Secret scanning and Push protection), or for public repos attempt via `gh api`:

```bash
REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
gh api --method PATCH "repos/${REPO}" \
  --field "security_and_analysis[secret_scanning][status]=enabled" \
  --field "security_and_analysis[secret_scanning_push_protection][status]=enabled"
```

Add this line to `AGENTS.md` if missing:

> `Security: CodeQL runs on supported languages, dependency review blocks high and critical CVEs in PRs, and the Security tab must stay clean.`

---

## GitHub Repository Permissions

After the selected files are committed and pushed, automate the matching GitHub settings:

- If release workflow was configured, allow Actions to write releases:

  ```bash
  REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)

  gh api --method PUT "repos/${REPO}/actions/permissions/workflow" \
    --field default_workflow_permissions=write \
    --field can_approve_pull_request_reviews=true
  ```

- If dependency management was configured, ensure auto-merge is enabled (`allow_auto_merge=true` as above).
- If security scanning was configured, attempt secret scanning as above and report clearly when GitHub plan limits block it.
