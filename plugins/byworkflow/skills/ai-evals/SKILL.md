---
name: ai-evals
description: "Build, audit, calibrate, or hillclimb AI/LLM evals and judges, or run trace error discovery without overfitting or grader drift."
---

# AI Evals

An evaluation suite earns deployment decisions only when its cases reflect real work, its harness isolates model behavior from plumbing, its grader checks the real outcome, and its headline score comes from held-out cases never inspected during tuning. This skill covers AI/LLM capability and regression evals; real-build product verification belongs to [`qa`](../qa/SKILL.md), single-defect isolation to [`diagnosing-bugs`](../diagnosing-bugs/SKILL.md), and multi-family independent comparison to [`roundtable`](../roundtable/SKILL.md).

## 1. Audit the eval before trusting or climbing

Before a full paid pass or Round 1 of hillclimbing, verify the eval against its actual code, config, and data across five axes (never trust the README alone):

- **Task and case set:** run programmatic checks over all cases (exact/near duplicates, schema validity, missing fields, length outliers, class balance) plus a stratified close read of representative cases. Confirm unambiguous criteria, verified ground truth (never score model A vs. B against model A's outputs), zero label leakage into prompts or sandboxes, and both-directions coverage (when to act and when not to).
- **Harness hygiene:** invoke the real production entry point (stubbing only unsafe external side effects); isolate clean state per `(case, rep)`; separate infra/serving errors, hard per-case wall-clock timeouts, and output-limit truncation into error/status fields rather than averaging plumbing failures in as `0`; distinguish "no answer" from a valid negative answer; assert the served model in each response matches the requested model. Prove wiring end to end with an **oracle** (~100%) and a **null** baseline (~0%).
- **Metric hygiene:** capture full transcript, served model, token usage (including cache and judge tokens), model latency (final successful request, excluding retry sleeps), and grade from the **same single run**—never grade one call and inspect another. Back off transient rate limits with jitter; score strict per first attempt by default (a pass only on retry counts as fail) while counting every retry and failed attempt in true cost. Recompute headline aggregates directly from raw per-case rows.
- **Grader design and prompt discipline:** grade final outcomes and end states rather than trajectories or narration—prefer deterministic code checking the resulting workspace, schema, or outputs. Where judgment requires an LLM judge:
  - Use atomic binary rubrics (one checkable property per criterion) in an isolated context treating candidate text as untrusted data, with randomized A/B order for pairwise comparisons and a model distinct from the one under test where available.
  - **Critique before verdict:** require structured output that writes `critique` (grounded evidence) strictly **before** the binary `Pass`/`Fail` field so the judge reasons before deciding rather than rationalizing a premature label.
  - **`train`-only few-shot isolation:** source judge few-shot and boundary examples strictly from `train` data—never from `dev` or `held-out test` cases.
  - **Opaque blind sentinels:** inject negative and positive sanity controls (empty string, refusal, off-topic, oracle pass, identical-answer tie) under cryptographically random opaque IDs—never readable markers like `"sanity_*"` or `"oracle_*"` that leak sentinel identity and expected verdicts to the judge.
- **Calibration, bias correction, and statistical power:**
  - **TPR/TNR calibration against independent human gold labels:** measure the binary judge's true positive rate (TPR) and true negative rate (TNR) on human-labeled ground truth drawn from the target population and kept independent of tuning—raw accuracy hides class skew, and scalar agreement metrics (inter-LLM agreement or Cohen's κ) cannot separate false positives from false negatives or correct prevalence bias (reserve κ for inter-rater alignment between human labelers). Verify calibration transfers before sharing TPR/TNR across variants or slices; re-calibrate per affected variant or slice after prompt, model, architecture, rubric, or distribution shifts (or mark bias correction unsupported rather than reusing stale rates, which can invert a true regression into a false gain). Scale labeling effort to decision stakes and uncertainty rather than imposing arbitrary static sample-size floors.
  - **Rogan-Gladen bias correction with joint Bootstrap 95% CI:** convert an imperfect binary judge's observed positive rate `p_obs` into a prevalence-corrected estimate `θ̂ = (p_obs + TNR - 1) / (TPR + TNR - 1)` (valid only when `TPR + TNR > 1` on the scored population; repair an uninformative or inverted judge before correcting) paired with a Bootstrap 95% CI jointly resampling both calibration and evaluation sets (clustering dependent reps by case, clamping reported rates to `[0, 1]`, and treating wide or degenerate intervals as insufficient evidence). Under low true failure prevalence, even small judge false-positive rates can make observed alerts or failures mostly false positives (low PPV), and judge flip error shrinks detectable deltas while multiplying required samples.
  - **Paired power, single-run variance, and ceilings:** never treat a single-run all-pass gate (`n/n`) across many stochastic cases as a deterministic regression detector (healthy runs trigger high false-red rates) or a single pass on an underpowered slice as proof of no regression (modest drops trigger high false-green miss rates). Compare the **paired delta CI half-width** (matching identical cases across variants and clustering dependent repetitions by case—roughly `1/sqrt(n·reps)` for pass rates) against remaining headroom and the smallest change worth acting on; use single-arm Wilson or Bootstrap CIs for standalone rates, and label underpowered slices **directional** rather than padding synthetic counts. Once baseline sits at `>= 95%` and remaining headroom narrows into the noise floor, stop chasing quality—top-end deltas mostly reflect noise or format quirks—and either harden the suite or optimize cost or latency while holding quality.

## 2. Error discovery and lightweight trace review

Before authoring new cases, building graders, or triaging a plateau or alert stream, read real traces directly rather than relying on aggregate scores or letting a model invent failure categories:

- **Dimension-stratified + random sampling:** inspect a small initial slice of real traces to identify primary variation dimensions (task type, outcome, latency, tool pattern, failure mode), then draw representatives across those dimensions alongside a random baseline sample—deduplicated across strata and without hardcoded mechanical cluster/random ratios.
- **Human-first open coding and on-demand AI back-scan:** inspect traces directly (hiding upstream benchmark scores and external reference answers to prevent anchoring) and write open-ended failure notes so the human defines the taxonomy first. When human failure notes do not yet exist, show the sampled traces (or temporary HTML viewer path), ask the user as [Asking](../task-owner/references/runtimes.md#asking) says, and end the turn: `"Here are the sampled traces (<N> distinct records). Which failure modes do you see, and what categories should we track before scanning the rest?"` Use AI only **on demand** to back-scan remaining traces against those human-defined categories or draft candidate notes for human review—never let AI invent the taxonomy autonomously or run persistent background annotation daemons.
- **Distinct-record counts vs. population prevalence:** count failures across **distinct records** (traces or cases), never raw annotation counts, so repeated notes on one long trace cannot distort priorities. Treat stratified or targeted discovery counts as review-set prioritization only—estimate overall stream or population prevalence strictly from the unbiased random baseline slice or design-weighted sampling.
- **Disposable single-file HTML viewer:** when visual inspection or human labeling beats raw JSON/logs, generate a zero-dependency, self-contained single-file HTML review page on demand in the task's retention-managed scratch directory (e.g., `~/tmp/<task>/`) tailored to the current trace schema (collapsible shared system prompt, safely escaped markdown/code/tables, paired tool calls and outputs, keyboard navigation, and local JSON export), and delete it once the review closes—never build or maintain a persistent web annotation platform.

## 3. Human sign-off before full paid runs

Confirm both **cases** and **grading** with the user before spending on a full run. Show the actual cases (or a stratified sample alongside programmatic stats for large sets), then run a small pilot and show raw outputs beside grades and judge reasoning:

1. Ask the user as [Asking](../task-owner/references/runtimes.md#asking) says and end the turn: `"Here are the proposed eval cases (<N> cases). Are they representative, and should any be added, changed, or removed?"`
2. After the pilot, ask the user as [Asking](../task-owner/references/runtimes.md#asking) says and end the turn: `"Here are the pilot outputs and grades. Would you score any differently, and do you approve running the full eval (<N> cases × <R> reps)?"`

Resolve every disagreement on pilot grades before the full pass.

## 4. Train and held-out test split

Before iterating, split cases randomly (stratified by primary category—never by baseline score, which induces regression to the mean) into **train** and **held-out test**, verifying baseline means agree within noise. Keep `held-out test` cases and answer keys physically separate from `train` files whenever possible so routine train inspection cannot pull held-out labels into context.

- **Strict inspection wall:** during iteration, read and diagnose **only train transcripts**. Keep held-out test transcripts and answer keys out of the proposer's context.
- **Held-out promotion gate:** judge every round and the final headline strictly on the **paired held-out test delta** (with paired case-clustered confidence intervals). Revert any round where train rises while held-out test stays flat or drops.
- When a set is too small to split, label deltas **directional** and tighten variance with multiple reps.

## 5. Capability vs. regression suites

Separate two suites by purpose:

- **Capability suite:** low-pass, genuinely hard tasks where you hillclimb to discover new gains.
- **Regression suite:** near-100% locked tasks that guard against backsliding (saturated sentinels catch major breakage rather than proving zero subtle degradation).

Once capability cases pass reliably across variants, graduate them into the regression suite and add harder capability cases rather than climbing a saturated suite.

## 6. Single-variable iteration and plateau triage

Run each round as **analyze train traces → one hypothesis / one change → run full set → record & decide**:

- Ground every proposal in cited train traces (using [error discovery](#2-error-discovery-and-lightweight-trace-review) for recurring patterns), generalize the underlying failure behavior rather than memorizing case-specific nouns, and strip prompt fluff before applying.
- Spend a round only on a change large enough to clear the eval's noise floor, keeping off-limits constraints intact. When optimizing cost or latency, verify caching health and audit dated prompts (see [`prompt-audit.md`](../writing-for-agents/references/prompt-audit.md)) first, then search model × effort before tuning prompts on the frozen model.
- **Plateau root-cause triage:** when held-out test scores stay inside the noise band across consecutive rounds, stop grinding edits and classify every remaining train failure into **artifact gap**, **grader disagreement**, **harness/infra**, **structural** (unreached or conflicting context), or **variance/noise** before picking the next action.

## 7. Harness integrity (protect the ruler)

Pin and hash (and write-protect where supported) the eval runner, cases, answer keys, and grader files before unattended or multi-round runs. Never silently alter the harness or grader to rescue a failing round. Whenever an iteration requires editing the harness or grader itself, pause, ask the user as [Asking](../task-owner/references/runtimes.md#asking) says, and end the turn: `"This change modifies the eval harness or grader (<files>). Review the diff and confirm whether to update the eval and re-baseline?"` After any approved grader change, re-verify judge TPR/TNR calibration on the affected population and re-grade prior variants on stored outputs so cross-round comparisons stay apples-to-apples.

Done for standalone error discovery when the report delivers human-reviewed failure notes, distinct-record category counts (using the random baseline or design weights for any population-prevalence estimate), and cleanup of any temporary review HTML in scratch. Done for comparative or hillclimbing evals when the final report also states the paired held-out test delta with case-clustered confidence intervals (and judge TPR/TNR plus Rogan-Gladen bias-corrected CIs where LLM judges are used), per-round guardrail/cost/latency metrics, before/after trace pairs, and only changes that beat baseline outside noise remain applied.
