# Evals and workflow surplus playbooks

Load when spending surplus or expiring quota on agent harnesses, evaluation suites, rules, skills, or delivery telemetry. All experiments here run **strictly offline in isolated sandboxes**: never mutate live rules early, never fabricate natural observations, and never truncate or contaminate an active observation window.

## 1. History-to-eval flywheel

- **Signal:** Recurring agent failures, tool-call errors, rework patterns, or user corrections observed across recent session histories, CI failures, or decision logs.
- **Method:** Follow [`ai-evals`](../../ai-evals/SKILL.md):
  1. Mine concrete recurring failure cases from recent history across active repositories or tools.
  2. Strip each case into an isolated, reproducible evaluation fixture bundling the relevant skill, prompt, tool schema, and workspace state (sanitizing private identifiers when destined for public repositories).
  3. **Confirm reproduction first:** verify the fixture actually fails in the same way under current instructions before attempting any fix.
  4. Split cases into train and held-out test sets; iterate one hypothesis at a time offline on candidate prompt, skill, or tool fixes using the surplus subscription pool, judging promotion strictly on held-out deltas and total process cost (turns, retries, wasted tool calls, latency).
- **Zone & gates:** Zone 1 for adding verified, isolated evaluation fixtures and deterministic test harnesses. Promoting candidate edits into live rules, skills, or prompts stays in Zone 2 until held-out gains clear noise and active observation windows permit adoption.
- **Discard when:** The real-world failure does not reproduce in the isolated harness, or candidate edits improve train scores while held-out scores stay flat or drop.

## 2. Offline single-variable rule ablation and replay

- **Signal:** Suspected redundant, ignored, or counterproductive rules, skills, or prompt clauses.
- **Method:** Replay historical rework and hard-negative samples in fresh, cold isolated sandboxes comparing **keep vs. delete** on one specific clause at a time (never bundling dozens of variables into one unattributable sweep). Blind-randomize A/B answer order, include deterministic sanity controls (empty/bad answer and identical-answer tie checks), and verify both safety (preventing real mistakes) and non-degradation (no new over-conservatism or skipped boundaries).
- **Zone & gates:** Strictly Zone 2 for live rule changes—stage clear measurable deltas or safe-deletion evidence into an offline review pack for decision when the relevant observation window closes.
- **Discard when:** Judges disagree on safety boundaries, deleting the clause causes any regression on boundary cases, or sample power is too thin to support a safe deletion claim.

## 3. Unreviewed-PR escape calibration and repo-native benchmarks

- **Signal:** Need to calibrate which change classes safely skip independent review, or how candidate routing/effort tiers perform on actual repository tasks.
- **Method:**
  1. **Escape calibration:** Sample recent merged PRs that skipped independent review; test each against actual merged diffs, callers, and executable probes (never static skimming alone) to measure real escape rates and edge-case divergences.
  2. **Repo-native benchmarks:** Run real historical repository tasks across candidate models or effort tiers offline, capturing **total task economics**—pass rate on objective checks, wall time, wasted turns, invalid tool calls, refusal to stop, and estimated human rework/review overhead—rather than raw token price alone.
- **Zone & gates:** Zone 1 for offline benchmark reports and reproducible bug tickets/fixes uncovered during escape audits (subject to repro-gated proof); routing or review-policy changes stay in Zone 2 for scheduled review or user sign-off.
- **Discard when:** Sample attribution is confounded (e.g., unclear whether a PR was actually reviewed) or benchmark tasks leak labels or lack objective grading.

## 4. Harness and history hygiene

- **Signal:** Missing session history retention needed for future failure mining, outdated model-workaround rules, or slow/broken deterministic checks.
- **Method:** Audit local agent history retention settings (reporting gaps cleanly without mutating unapproved host configs), run [`writing-for-agents`](../../writing-for-agents/SKILL.md) prompt-audit checks (`references/prompt-audit.md`) to flag dated workarounds, and strengthen deterministic repository contract checks without introducing unapproved static mechanical caps (byte, word, line, or round limits).
- **Zone & gates:** Zone 1 for deterministic contract/lint fixes inside repository mandate; host config edits and live rule rewrites stay in Zone 2 unless explicitly authorized.
- **Discard when:** No concrete friction or drift is observed.
