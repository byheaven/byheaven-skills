# Codebase surplus playbooks

Load when spending surplus or expiring quota on a Git code repository. Always work in an isolated worktree per [Repository integration](../../task-owner/references/repo-integration.md), honor the repository's own governance rules (`AGENTS.md`, CI, review gates), and stop immediately if a candidate fails its proof gate.

## 1. CI, build, and agent-tooling acceleration

- **Signal:** Slow CI wall-clock time, repeated local test/build bottlenecks, CPU or memory spikes during parallel agent runs, or slow repository tool calls found in recent agent/CI history.
- **Method:** Establish a repeatable baseline first (wall time, peak memory/CPU, cache hit rate). Break serial pipelines apart, add or fix build/dependency caching, trim redundant test invocations, or fix slow dev scripts. Measure before and after on identical inputs and estimate 30-day time savings.
- **Zone & gates:** Zone 1 when zero test coverage or safety checks are weakened and before/after improvement is measured; governance, workflow, and CI config edits require full CI and one independent cross-family review. Evaluating paid external runners or weakening checks drops to Zone 2 (benchmark ledger only).
- **Discard when:** Wall time or resource footprint does not measurably improve, or the change introduces flakiness.

## 2. Two-stage adversarial slop and dead-code subtraction

- **Signal:** Accumulated dead files, orphan exports, unused dependencies, retired feature flags, no-op wrappers, redundant comments repeating code, impossible defensive branches, or triplicated helpers.
- **Method:** Run deterministic dead-code and hotspot signals via [`codebase-audit`](../../codebase-audit/SKILL.md) against an explicit slop catalog. Before editing a single line, dispatch a **second independent caller-prover agent** whose sole job is to prove each candidate *is* needed—checking configs, dynamic imports, reflection, build scripts, manifests, CLI entry points, and downstream consumers. Deduplicate overlapping findings so each line is counted once.
- **Zone & gates:** Zone 1 for surviving zero-behavior-change subtractions and type-escape cleanups that pass full build, typecheck, and tests; speculative structural rewrites or cross-module architecture reshapes stay in Zone 2.
- **Discard when:** The caller-prover finds a plausible live or dynamic caller, or removing the code changes observable behavior.

## 3. Test suite health: flaky/useless purge and mutation hardening

- **Signal:** Slow, flaky, or low-signal test suites alongside unguarded high-risk seams.
- **Method:**
  1. **Purge pass:** Measure total test runtime, CI wall time, and flake rate across repeated runs (e.g., 10 runs on suspect files). Mine recent CI and local agent failure history (e.g., last 30 days) to tag **good tests** that actually caught real regressions and protect them. Inspect remaining tests for cases that cannot fail, merely repeat what the type system proves, test third-party frameworks instead of repository logic, or assert removed features. Fix root causes of flakes before deleting anything.
  2. **Hardening pass:** On high-risk seams (state transitions, parsers, auth/permission checks, serialization, concurrency), apply an assured filter pipeline—**build → pass → kill an injected mutant or fail on unfixed code**—using property-based or mutation-guided tests.
- **Zone & gates:** Zone 1 once the full suite passes cleanly with zero protected bug-catching tests lost and either measurable runtime/stability gain (purge) or verified mutant/repro kill (hardening). Deleting slow end-to-end or integration safety nets drops to Zone 2.
- **Discard when:** Wall time and flake rate do not improve, or a newly generated test cannot fail when the guarded invariant is broken.

## 4. Repro-gated adversarial bug and security hunting

- **Signal:** Recent commits, unreviewed paths, or high-risk seams (authentication, authorization, moderation/review, concurrency, deletion/logout, cross-client or cross-host boundaries).
- **Method:** Run cross-family read-only audits alongside targeted fuzzing or property-based tests (using [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md) for hard or intermittent races). Write a **minimal reproducible failing test case** proving the bug on the current branch before proposing any fix or opening an issue.
- **Zone & gates:** Zone 1 for reproducible fixes inside repository authority; fixes touching protected security, auth, billing/quota, deletion, or cross-host control paths require one independent cross-family review before merge.
- **Discard when:** A suspicion cannot be reproduced deterministically or is disproved by an existing guard (silently drop without creating noise tickets).

## 5. Disprover-gated runtime performance and resource wins

- **Signal:** Repeated database or network round-trips, over-fetching queries, missing caches, oversized payloads, noisy production logs, redundant background jobs, or sluggish startup/rendering.
- **Method:** Measure current behavior first—**no number, no theory**. Before writing code, dispatch a **separate disprover agent** to attack each proposed win (checking stale-cache bugs, concurrency races, memory blowup, or altered edge semantics). Implement only surviving ideas in small, isolated worktree slices and measure before and after across normal and adverse conditions (large accounts/datasets, slow networks, dropped connections). Stop after two consecutive rounds yield no shippable win.
- **Zone & gates:** Zone 1 for small, reversible, zero-behavior-change wins with verified before/after benchmarks. Anything touching billing, auth, destructive migrations, data retention, or user-visible behavior tradeoffs drops to Zone 2 or Zone 3.
- **Discard when:** The disprover refutes the optimization, benchmarks show noise-level gain, or adverse-condition tests regress.

## 6. Shipped-surface pure motion and visual craft polish

- **Signal:** Noticeable animation jank, rough tactile feedback, or demonstrable visual defects (layout shift, clipping, overlap, broken contrast) on **already-shipped** screens.
- **Method:** Polish pure micro-motion, physics, tactile feel, and demonstrable visual defects without altering feature scope, user flows, information architecture, or subjective aesthetic restyling. Verify on the real running app or browser via [`qa`](../../qa/SKILL.md) (5-second blind scan on full renders across themes/viewports, reduced-motion respect, smooth frame pacing, zero blocking of primary actions, zero regret/anxiety triggers).
- **Zone & gates:** Zone 1 when strictly confined to shipped-surface motion, tactile feel, and demonstrable visual defect fixes verified at the real runtime. Subjective restyling, flow, copy-system, or new-feature changes belong in Zone 2.
- **Discard when:** Real-runtime blind verification does not show a clear improvement or introduces layout/interaction regression.

## 7. User-owned obsolete Issue and PR hygiene

- **Signal:** Forgotten open Issues already fixed on `main`, or old user-owned PRs already merged, superseded, or hopelessly conflicted.
- **Method:** Verify every candidate against current `main`, recent commits, and linked PRs, checking both safety (zero false closes) and retained items in kind (paired-outcome verification). Skip any item touched by a maintainer recently (e.g., last 7 days) and **never touch another teammate's Issues, PRs, or active branches**.
- **Zone & gates:**
  - **Zone 1:** Auto-close only the **user's own** Issues backed by a verified merged commit/PR (leaving a concise link to the fixing PR) and the **user's own** merged, superseded, or conflicted obsolete PRs with zero recent activity.
  - **Zone 2:** For stale, duplicate, or out-of-scope Issues lacking a verified merged fix, emit a grouped read-only summary (totals, uncertain edge examples, and sample closing reasons) for one-pass user sign-off before closing anything.
- **Discard when:** Current code status is ambiguous or recent human activity exists.
