# Evals and workflow surplus playbooks

Load when spending surplus or expiring quota on agent harnesses, evaluation suites, rules, skills, or delivery telemetry. Apply the [barbell allocation](../SKILL.md#barbell-allocation-and-exploratory-gating) and shared [Exploration](../../task-owner/references/exploration.md) rules: prioritize high-convexity offline evaluation flywheels, real hard-task economics benchmarks, and cross-document deep constraint and blind-spot audits over routine lint sweeps. All experiments here run **strictly offline in isolated sandboxes**: never mutate live rules early, never fabricate natural observations, and never truncate or contaminate an active observation window.

## 1. History-to-eval flywheel (Offensive)

- **Signal:** Recurring agent failures, tool-call errors, rework patterns, or user corrections observed across recent session histories, CI failures, or decision logs.
- **Method:** Follow [`ai-evals`](../../ai-evals/SKILL.md):
  1. Mine concrete recurring failure cases from recent history across active repositories or tools.
  2. Strip each case into an isolated, reproducible evaluation fixture bundling the relevant skill, prompt, tool schema, and workspace state (sanitizing private identifiers when destined for public repositories).
  3. **Confirm reproduction first:** verify the fixture actually fails in the same way under current instructions before attempting any fix.
  4. Split cases into train and held-out test sets; iterate one hypothesis at a time offline on candidate prompt, skill, or tool fixes using the surplus subscription pool, judging promotion strictly on held-out deltas and total process cost (turns, retries, wasted tool calls, latency), and pass candidate findings through the [two-track quality gate](../../task-owner/references/exploration.md#two-track-quality-and-falsification-gate) before staging a review pack.
- **Zone & gates:** Zone 1 for adding verified, isolated evaluation fixtures and deterministic test harnesses. Promoting candidate edits into live rules, skills, or prompts stays in Zone 2 until held-out gains clear noise and active observation windows permit adoption.
- **Discard when:** The real-world failure does not reproduce in the isolated harness, or candidate edits improve train scores while held-out scores stay flat or drop.

## 2. Cross-document deep constraint and blind-spot audit (Offensive · Zone 2)

- **Signal:** Large multi-layer rule, skill, prompt, and adapter corpora where incremental updates can accumulate cross-layer truth drift, capability-shackling workarounds, duplicated authorities, or silent consumer-contract blind spots.
- **Method:** Run a full-corpus read-only audit using [`writing-for-agents`](../../writing-for-agents/SKILL.md) (`references/prompt-audit.md`) against live executable code, contract tests, and runtime behavior. Submit Stage 1 candidates to the [two-track quality gate](../../task-owner/references/exploration.md#two-track-quality-and-falsification-gate) inspecting actual callers, tests, and historical incidents to disprove false positives, verify load-bearing guardrails, and catch blind spots missed in Stage 1.
- **Zone & gates:** Strictly Zone 2—output a tiered offline action and review pack separating verified factual drift, compatibility-sensitive cleanups, and capability-unshackling hypotheses (`0` survivors is a valid outcome; keep killed items in a silent kill ledger per [Exploration](../../task-owner/references/exploration.md#two-track-quality-and-falsification-gate)). Never mutate live rules or introduce unapproved static mechanical caps (byte, word, line, or round limits).
- **Discard when:** A candidate relies on raw prose length or model-strength assumptions rather than concrete verified friction, conflict, or consumer failure.

## 3. Real hard-task economics sandbox benchmarks and unreviewed-PR escape calibration (Offensive)

- **Signal:** Need to benchmark how candidate models, prompts, or effort tiers perform on actual hard repository tasks, or to calibrate which change classes safely skip independent review.
- **Method:**
  1. **Real hard-task economics benchmarks:** Run genuinely hard historical repository tasks across candidate models, harnesses, or effort tiers in isolated sandboxes, capturing **total task economics**—pass rate on objective checks, wall time, wasted turns, invalid tool calls, refusal to stop, and estimated human rework/review overhead—rather than raw token price alone.
  2. **Escape calibration:** Sample recent merged PRs that skipped independent review; test each against actual merged diffs, callers, and executable probes (never static skimming alone) to measure real escape rates and edge-case divergences.
  3. Pass benchmark conclusions and policy recommendations through the [two-track quality gate](../../task-owner/references/exploration.md#two-track-quality-and-falsification-gate) to verify sample power, confounders, and falsification bounds before surfacing.
- **Zone & gates:** Zone 1 for offline benchmark reports and reproducible bug tickets/fixes uncovered during escape audits (subject to repro-gated proof); routing or review-policy changes stay in Zone 2 for scheduled review or user sign-off.
- **Discard when:** Sample attribution is confounded (e.g., unclear whether a PR was actually reviewed) or benchmark tasks leak labels or lack objective grading.

## 4. Offline single-variable rule ablation and replay

- **Signal:** Suspected redundant, ignored, or counterproductive rules, skills, or prompt clauses.
- **Method:** Replay historical rework and hard-negative samples in fresh, cold isolated sandboxes comparing **keep vs. delete** on one specific clause at a time (never bundling dozens of variables into one unattributable sweep). Blind-randomize A/B answer order, include deterministic sanity controls (empty/bad answer and identical-answer tie checks), and verify both safety (preventing real mistakes) and non-degradation (no new over-conservatism or skipped boundaries). Pass surviving deletion candidates through the [two-track quality gate](../../task-owner/references/exploration.md#two-track-quality-and-falsification-gate) to check downstream sync/test consumers and sample limits.
- **Zone & gates:** Strictly Zone 2 for live rule changes—stage clear measurable deltas or safe-deletion evidence into an offline review pack for decision when the relevant observation window closes.
- **Discard when:** Judges disagree on safety boundaries, deleting the clause causes any regression on boundary cases, or sample power is too thin to support a safe deletion claim.

## 5. Signal-backed harness and history hygiene (Defensive)

- **Signal:** Concrete missing session history retention needed for future failure mining, or slow/broken deterministic repository checks.
- **Method:** Audit local agent history retention settings (reporting gaps cleanly without mutating unapproved host configs) and repair broken or slow deterministic repository contract checks without introducing unapproved static mechanical caps (byte, word, line, or round limits).
- **Zone & gates:** Zone 1 for deterministic contract/lint fixes inside repository mandate; host config edits and live rule rewrites stay in Zone 2 unless explicitly authorized.
- **Discard when:** No concrete friction or drift is observed (never run filler patrols).
