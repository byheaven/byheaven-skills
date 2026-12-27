# Codebase surplus playbooks

For surplus work in a code repository, follow the [barbell allocation and adversarial kill gate](../SKILL.md#barbell-allocation-and-adversarial-kill-gate) and [three zones](../SKILL.md#three-zone-autonomy-and-quality-brakes). Lead with high-upside exploration. Engineering maintenance needs an objective signal or measurable gain. Use an [isolated worktree](../../task-owner/references/repo-integration.md) under repository governance and stop when a proof or review gate fails.

## 1. Multi-persona cold-stranger retention adversarial stress-testing (Offensive · Zone 2)

- **Signal:** Shipped or pre-release user-facing products where internal familiarity can mask first-impression confusion, weak day-1/return-visit retention hooks, or blind spots relative to current domestic and international comparables.
- **Method:** Run fresh-context read-only/sandboxed walkthroughs as distinct realistic cold-stranger personas (zero insider explanation, first-run and return-visit journeys) against the real built app or rendered surfaces, pairing observed drop-off friction with current verified domestic/international product comparables where relevant. Pass every finding and borrowing angle through the mandatory [adversarial cross-family kill gate](../SKILL.md#barbell-allocation-and-adversarial-kill-gate): an independent cross-family devil's-advocate judge tests each claim against real runtime behavior, project Vision red lines, and already-shipped/deferred items to strip synthetic nitpicks and novelty-for-novelty's-sake suggestions.
- **Zone & gates:** Strictly Zone 2—deliver concise, evidence-backed retention findings or source-backed product-borrowing briefs without building unsolicited product prototypes or opening shared feature PRs. Producing `0` survivors is a valid outcome; record killed items silently with decisive kill reasons and explicit re-open criteria.
- **Discard when:** Friction is synthetic, contradicts real runtime state, duplicates an already-tracked decision, or fails the cross-family kill gate.

## 2. Invariant-first verification

Start with a real failure or a high-risk change in behavior. Establish the baseline on the same revision using the repository's existing tests, strict types and contract checks. If they already catch the fault, use that evidence and skip duplicate coverage.

**Specify.** The model derives executable business invariants from requirements independently of the implementation. Use a truth table for permission or billing decisions, or a state machine for transitions and error recovery. Pair safety with a positive outcome. For example, a successful export creates a file and retrying the same job returns that file without creating another. Dropping every job must fail.

**Run locally.** Local deterministic engines check real code in isolation. Reuse the repository's tools and pin the inputs, versions and relevant scheduling choices for replay without a model.

- Enumerate small finite domains. For larger spaces the model writes a property-based generator with the repository's existing library, such as `fast-check`. Let the runner shrink failures to a minimal counterexample. Record the seed and actual bounds. Sampling and partial runs cannot establish exhaustive coverage.
- If sequential cases miss an ordering risk, try a controlled interleaving. Map each modeled transition to real reads, waits and writes. An `await` between a read and a write can let another operation run. Pause at that point with an existing test barrier, run the competing operation, then resume and check the observable result. Discard traces the implementation cannot execute.
- Reuse existing static analysis and redacted secret scanning where applicable. Live secrets stay in Zone 3. Check a new assertion against an unfixed revision or use targeted mutation testing. If only the mutant violates the property, strengthen the test alone. Discard equivalent mutants.

**Replay and repair.** The model checks the failing assertion or deterministic diagnostic against the requirement. Propose a product fix or file an issue only when a minimal check fails on the unmodified revision. For intermittent behavior use [diagnosing-bugs](../../diagnosing-bugs/SKILL.md). Within [Zone 1](../SKILL.md#three-zone-autonomy-and-quality-brakes), use [code-production](../../code-production/SKILL.md) to fix the cause and rerun the check from red to green. Add coverage only when the existing suite passes on the faulty implementation, the new check reliably fails there and the normal case passes. Keep the shortest stable case in CI with a safe fixture and replay command. Exploration stays in Zone 2 even after the cross-family kill gate.

**When to reconsider tooling.** Revisit broader analysis or simulation only if the same failure escapes across pull requests despite focused checks. Consider a separate formal model only if direct tests leave a new irreversible protocol ambiguous. Map its steps back to actual waits and reproduce any counterexample in real code before acting.

## 3. Signal-gated CI, build, and agent-tooling acceleration

- **Signal:** Concrete slow CI wall-clock time, repeated local test/build bottlenecks, CPU or memory spikes during parallel agent runs, or slow repository tool calls found in recent agent/CI history.
- **Method:** Establish a repeatable baseline first (wall time, peak memory/CPU, cache hit rate). Break serial pipelines apart, add or fix build/dependency caching, trim redundant test invocations, or fix slow dev scripts. Measure before and after on identical inputs and estimate 30-day time savings.
- **Zone & gates:** Zone 1 when zero test coverage or safety checks are weakened and before/after improvement is measured; governance, workflow, and CI config edits require full CI and one independent cross-family review. Evaluating paid external runners or weakening checks drops to Zone 2 (benchmark ledger only).
- **Discard when:** Wall time or resource footprint does not measurably improve, or the change introduces flakiness.

## 4. Signal-backed dead-code removal

- **Signal:** Concrete hotspot or bloat evidence—accumulated dead files, orphan exports, unused dependencies, retired feature flags, no-op wrappers, or triplicated helpers blocking active maintenance (never run as speculative filler patrols).
- **Method:** Run deterministic dead-code and hotspot signals via [`codebase-audit`](../../codebase-audit/SKILL.md) against an explicit slop catalog. Before editing a single line, dispatch a **second independent caller-prover agent** whose sole job is to prove each candidate *is* needed—checking configs, dynamic imports, reflection, build scripts, manifests, CLI entry points, and downstream consumers. Deduplicate overlapping findings so each line is counted once.
- **Zone & gates:** Zone 1 for surviving zero-behavior-change subtractions and type-escape cleanups that pass full build, typecheck, and tests; speculative structural rewrites or cross-module architecture reshapes stay in Zone 2.
- **Discard when:** The caller-prover finds a plausible live or dynamic caller, or removing the code changes observable behavior.

## 5. Test reliability and coverage

- **Signal:** Measured slowness, flaky or ineffective tests, or a real failure or high-risk behavior change that existing checks miss.
- **Method:** Measure suite time, CI wall time and flake rate across comparable runs. Protect tests that caught real regressions in CI or local history. Fix the cause of flakes before removing anything. Check whether redundant tests merely repeat type checks, exercise third-party behavior or target retired features. For coverage gaps, use [invariant-first verification](#2-invariant-first-verification).
- **Zone & gates:** Zone 1 requires a successful build and clean full suite with regression coverage intact. Removal must measurably improve runtime or stability. Removing slow integration or end-to-end safety nets stays in Zone 2.
- **Discard when:** The improvement is indistinguishable from noise or a broken invariant passes.

## 6. Disprover-gated runtime performance and resource wins

- **Signal:** Concrete repeated database or network round-trips, over-fetching queries, missing caches, oversized payloads, noisy production logs, redundant background jobs, or sluggish startup/rendering.
- **Method:** Measure current behavior first—**no number, no theory**. Before writing code, dispatch a **separate disprover agent** to test each proposed win (checking stale-cache bugs, concurrency races, memory blowup, or altered edge semantics). Implement only surviving ideas in small, isolated worktree slices and measure before and after across normal and adverse conditions (large accounts/datasets, slow networks, dropped connections). Stop when measurements support no further improvement.
- **Zone & gates:** Zone 1 for small, reversible, zero-behavior-change wins with verified before/after benchmarks. Anything touching billing, auth, destructive migrations, data retention, or user-visible behavior tradeoffs drops to Zone 2 or Zone 3.
- **Discard when:** The disprover refutes the optimization, benchmarks show noise-level gain, or adverse-condition tests regress.

## 7. Shipped-surface pure motion and visual craft polish

- **Signal:** Noticeable animation jank, rough tactile feedback, or demonstrable visual defects (layout shift, clipping, overlap, broken contrast) on **already-shipped** screens.
- **Method:** Polish pure micro-motion, physics, tactile feel, and demonstrable visual defects without altering feature scope, user flows, information architecture, or subjective aesthetic restyling. Verify on the real running app or browser via [`qa`](../../qa/SKILL.md) (5-second blind scan on full renders across themes/viewports, reduced-motion respect, smooth frame pacing, zero blocking of primary actions, zero regret/anxiety triggers).
- **Zone & gates:** Zone 1 when strictly confined to shipped-surface motion, tactile feel, and demonstrable visual defect fixes verified at the real runtime. Subjective restyling, flow, copy-system, or new-feature changes belong in Zone 2.
- **Discard when:** Real-runtime blind verification does not show a clear improvement or introduces layout/interaction regression.

## 8. User-owned obsolete Issue and PR hygiene (signal-backed only)

- **Signal:** Confirmed open user-owned Issues already fixed on `main`, or old user-owned PRs already merged, superseded, or hopelessly conflicted.
- **Method:** Verify every candidate against current `main`, recent commits, and linked PRs, checking both safety (zero false closes) and retained items in kind (paired-outcome verification). Skip any item touched by a maintainer recently and **never touch another teammate's Issues, PRs, or active branches**.
- **Zone & gates:**
  - **Zone 1:** Auto-close only the **user's own** Issues backed by a verified merged commit/PR (leaving a concise link to the fixing PR) and the **user's own** merged, superseded, or conflicted obsolete PRs with zero recent activity.
  - **Zone 2:** For stale, duplicate, or out-of-scope Issues lacking a verified merged fix, emit a grouped read-only summary (totals, uncertain edge examples, and sample closing reasons) for one-pass user sign-off before closing anything.
- **Discard when:** Current code status is ambiguous or recent human activity exists.
