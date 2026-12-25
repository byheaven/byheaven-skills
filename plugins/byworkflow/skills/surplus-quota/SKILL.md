---
name: surplus-quota
description: "Convert expiring or abundant subscription allowance, authorized expiring free bonus credits, quota rebounds, or reset rolling-weekly pools into objectively verified compounding work across codebases, agent evals, documentation, and read-only research without PR spam or paid-credit spillover. Use whenever unused quota approaches reset, a surplus, rebound, or rolling-ignition wakeup fires, or the user asks to put leftover allowance to work."
---

# Surplus quota

Turn unused, expiring, rebounded, or newly reset subscription allowance—and explicitly authorized expiring free bonus credits—into durable, objectively verified work in any host, session role, or workspace. This skill is the single authority for surplus execution across both standing Managers and standalone task owners; delegate deep domain execution to sibling skills rather than duplicating their methods.

## Funding, pool affinity, and rolling ignition

- **Authorized funding only:** Surplus-driven work uses the subscription's included weekly allowance and any **explicitly authorized expiring free bonus credits** (promotional/gifted credits the user opted in to burn before expiration via host router attestation, bound to the slot's account identity and optional expiry). Never use unconfigured or self-paid extra credits for surplus work: target pure subscription slots or freshly verified authorized expiring-free credit slots (never paid extra-credit slots, expired/unverified credit balances, or a generic preferred-slot hint alone), and bind each surplus session with the host's no-paid-credits guard across creation, session open, automatic rerouting, recovery, and handoff—stopping surplus expansion on any family where that boundary cannot be enforced.
- **Pool-affinity verification:** Before starting heavy reading, profiling, auditing, or parallel fan-out, verify that this session—and every dispatched child—is actually running on the target expiring, rebounded, or rolling-weekly pool. Never burn a scarce healthy pool to "save" an expiring pool. Spend every other plan as little as possible, a Manager's own included: sessions on the surplus pool do the reading, triage, auditing, fixing, and verification, while a Manager keeps to selecting, briefing, and reporting.
- **Rolling-weekly natural ignition:** Never send dummy ping or `"hello"` sessions merely to start a rolling-weekly timer. Ignite a reset rolling-weekly pool naturally with real goal-anchored work, preferring secondary hosted-family pools for cross-family independent reviews, pre-code red-teams, and repro-gated bug hunting when healthy so dedicated primary carriers stay reserved for foreground main-line work.

## Activation, dynamic backpressure, and observable stop

Scale concurrent tracks dynamically from objective physical and engineering backpressure rather than static slot caps:

1. **Live host hardware headroom:** admit new parallel work only while real-time host CPU and available memory remain healthy, preventing out-of-memory failures or thrashing.
2. **Zero file/path and shared-resource conflict:** serialize edits to shared foundations or locked heavy builds and simulators; run disjoint modules and independent research, audit, or verification tracks freely in parallel.
3. **Per-pool short-window starvation guard:** when a subscription pool's shorter session window approaches exhaustion, pause launching new parallel tracks on that pool so in-flight sessions can finish and integrate.

- **Surplus, quota-rebound, idle expiring-surplus, and rolling-timer activation:** A paid plan is in surplus when a fresh runtime reading shows **above 50% of its weekly allowance remaining** (or meets a deployment-configured surplus threshold) with weekly usage below the normal [stop threshold](#observable-stop); when it shows an **expiring window**—**48 hours or less** until the weekly reset (or a deployment-configured expiring window), weekly usage below the expiring [stop threshold](#observable-stop) (**more than 2% remaining**), and the shorter session window unthrottled; when an **explicitly authorized expiring free bonus credit** slot holds a fresh abundant positive balance inside its expiring window (actively spending bonus credits before expiry rather than letting them lapse, while keeping unconfigured and self-paid extra credits strictly blocked); when a **confirmed quota rebound** occurs (an early reset or large cliff drop in weekly usage confirmed across independent fresh readings while shorter windows stay healthy); when a **rolling-weekly pool** resets to 100% remaining but requires the first real session to start its 7-day rolling timer; or when the user announces unused quota.
  - On a confirmed quota rebound, wake locally paused authorized work bound to that pool first, and trigger at most one deduplicated Manager surplus intake only when burn urgency (`remainingPct / hours_to_reset`) rises and capacity is unblocked.
  - When an expiring subscription pool or authorized expiring free bonus credit slot has abundant unused headroom while the host is genuinely idle with objective hardware headroom and an open quality brake—or when a rolling-weekly pool awaits its first real session with objective hardware headroom, an open quality brake, and no active session already using that pool across hosts—a host router reusing existing periodic usage refreshes (zero new timers) may issue one crash-safe deduplicated wakeup with persistent adaptive backoff (lengthening cooldown, e.g., to 6 hours, whenever a wakeup produces no attributable qualified work or timer ignition, and staying silent while active or once surplus drops below threshold). Prefer expiring or newly rebounded pools first, since allowance or bonus credits left at reset or expiry are lost.
- **Self-healing quota cooldowns:** Clear stale quota-threshold cooldowns only when independent fresh non-error readings prove the blocking window recovered below the safe threshold—never mis-clearing explicit error cooldowns, non-quota faults, wrong windows, or wrong model pools.
- **Tightening quota:** As a plan leaves surplus or tightens further, throttle exploratory concurrency back, prioritize mandate-covered closures and queued work, and wait for an exhausted plan rather than moving self-selected work to metered fallback or paid extra credits.

### Observable stop

Read current usage from the plan provider's account usage surface or the host's authenticated usage capability for the plan's current allowance. Use fresh, non-stale plan allowance consumption—never session token counts, cost estimates, or a stale snapshot. Check both the weekly window and any shorter session window before each dispatch and whenever a dispatched result returns; these readings guide dispatch and this run's stop without adding polling or a recurring check.

Stop surplus dispatches and save and pause surplus work in progress at:

- **Normal windows:** **95% or more of the included weekly allowance used (5% or less left)**, reserving a 5% buffer for urgent user-initiated conversations.
- **Expiring windows** (**48 hours or less** until the weekly reset, or a deployment-configured expiring window, with the session or other shorter window unthrottled): **98% or more of the included weekly allowance used (2% or less left)**, so expiring included allowance is not wasted while staying strictly inside the included subscription allowance.
- **Authorized expiring free bonus credits** (explicitly attested as expiring free credits, unrevoked, unexpired, account-matched, with a fresh positive balance reading and healthy shorter session window): actively utilize until the bonus balance is exhausted, the expiry passes, or the authorization is revoked—never spilling into unconfigured or self-paid extra credits.

User-dispatched work continues under its own authorization. When no fresh reading is available, never guess a percentage: during an explicit user surplus call, finish only work selected at the run's start that can stay within the included allowance, start no additional surplus work, and report the reading as missing; during ordinary event, freed-capacity, or daily starts, skip surplus expansion and run only standard mandate-priority work.

After stopping a surplus run, record the usage reading at the stop (or that it was missing) in the run record; tell the user in plain language only what changed or needs their action, keeping quota percentages and background pool-switching details silent unless work stalls and needs them.

## Backfill sizing, checkpointing, and strength fit

Treat surplus work as preemptible backfill that yields immediately to user-initiated foreground tasks:

1. **Match task horizon to the shortest blocking window** (shorter session window or time remaining until weekly/credit reset):
   - **Short sprint (`<= 4 h` remaining):** pick atomic, self-contained tasks that finish cleanly inside one window—single-variable evals, isolated dead-code or flaky-test cuts, focused repro probes, targeted doc-drift repairs, or narrow primary-source checks.
   - **Medium or long window (`4–48 h` or multi-day bonus credits):** run multi-stage adversarial hunts (performance, slop, bug fuzzing), CI/tooling bottleneck sweeps, mutation or property-based test hardening, multi-case offline ablations, or cross-document research syntheses.
2. **Checkpoint every verified sub-unit:** persist each minimal repro, verified benchmark, clean isolated commit, or research finding as soon as it passes its gate so preemption or an impending reset loses zero completed value.
3. **Fit the pool's model-family strengths:** route full-repository slop/drift scans, cross-document syntheses, and eval-case mining to pools strong at wide context; route repro-gated bug hunting, fuzzing, mutation testing, CI/performance profiling, and quantitative backtests to pools strong at deep execution loops; route shipped-UI visual/motion polish, complex architecture/security critiques, and cross-family Kill-Gate judging to pools strong at craft and adversarial judgment.

## Three-zone autonomy and quality brakes

Choose work anchored to an active goal, unmet roadmap exit gate, authorized debt/backlog, or a matching domain playbook—worth doing even without surplus. Never modify live rules early or truncate/contaminate an active observation window just to spend surplus. Always respect the target repository's own governance and decision-rights authority (for example, repository `AGENTS.md` and standing merge gates); surplus justifies no new recurring monitor, filler work, or unsolicited review burden.

- **Zone 1 — Full autonomous PR and merge (within target repository and standing merge gates):** Permitted only when the change carries an objective proof gate, is one-step reversible, and crosses no Zone 3 red line:
  1. **Repro-gated bug fixes and high-risk edge hardening:** write a minimal failing reproduction test before fixing; require one independent cross-family review when touching security, authentication, billing/quota guardrails, deletion, or cross-host control paths.
  2. **Zero-behavior-change code and slop deletion:** every deletion must first survive a second independent caller-prover disprover checking configs, entry points, build scripts, dynamic loading, and external consumers.
  3. **Test health and mutation/property hardening:** protect tests that caught real CI or regression failures in recent history; purge flaky or unfailing junk tests only with full-suite pass and measured stability or wall-time improvement; add mutation-killing or property-based tests on high-risk seams.
  4. **Measured CI, build, and agent-tooling acceleration:** require measured before-and-after numbers; governance, CI, or workflow PRs require full CI and one independent cross-family review.
  5. **Measured pure runtime performance and resource wins:** must survive an independent disprover checking stale caches or semantic drift, prove measured before-and-after gains under realistic and adverse conditions, and make zero product-flow or copy changes.
  6. **Shipped-surface pure motion and visual craft polish:** pure micro-motion, tactile feel, and obvious visual defect fixes on already-shipped surfaces with zero feature, flow, or information-architecture changes, verified at the real runtime via [`qa`](../qa/SKILL.md) 5-second blind scan, reduced-motion compliance, and zero blocking or regret.
  7. **Offline evaluation harnesses and replay fixtures:** strictly isolated test and eval assets with zero mutation of active rules.
  8. **Truth-drift documentation, user-owned obsolete Issue/PR cleanup, read-only falsification, and authorized backlog:** reconcile outdated docs, links, or checklists under paired-outcome verification; auto-close the **user's own** Issues already resolved by a verified merged PR and the **user's own** merged, superseded, or conflicted obsolete PRs; run read-only analytical falsification (alert-only); and close authorized active-goal backlog items.
- **Zone 2 — Offline or sandboxed preparation only (never auto-open shared PRs, auto-merge, or mutate live rules):**
  - **Unapproved new product, feature, or gameplay inspirations** (from saved reading, Vision scans, or market comparables): do **not** write speculative feature specs or build unsolicited product prototypes; deliver concise **source-backed reference briefs** (verified external source + crisp overview of what works + concrete ways the project could borrow it), filtered through the blind cross-family Internal Kill Gate and surfaced in low-frequency thin batches so the user initiates concrete product proposals.
  - **Speculative cross-module refactors or architecture rewrites:** local comparison evidence or isolated spike only, never mutating shared branches.
  - **Live rule, prompt, default-policy, or skill semantic changes:** run offline ablations and replays into a review pack only; hold live edits until active observation windows close or the user approves.
  - **Bulk closing stale or out-of-scope Issues lacking a verified merged PR:** produce a grouped read-only confirmation list with uncertain edge examples for one-pass user sign-off.
  - **Tradeoff engineering bets** (paid CI runners, relaxed consistency, removing slow integration safety nets): benchmark ledger only.
- **Zone 3 — Hard red lines (never autonomous under any surplus):** Production, app-store, or formal external releases; live trading orders or investment strategy, position, and risk-limit changes; external publishing, messages, or ghostwriting the user's authored prose; destructive database migrations or unrestorable data deletion; paid spending or unconfigured/self-paid credits; live secrets or repository permissions; Vision mission, principles, long-term tradeoffs, or global safety rules; and modifying or closing **another teammate's** Issues, PRs, or active branches.

### Quality brakes

- **Anti-slop empty-hand rule:** Silently discard any candidate that fails its reproduction, independent disprover, or measured before/after bar. Producing zero findings or zero PRs is a valid, high-signal outcome.
- **Automatic regression circuit breaker:** If any Zone 1 surplus auto-merge breaks a shared target branch, causes a post-merge regression, or is reverted by the user, immediately downgrade that repository's surplus work in that class to Zone 2 (local branch or Draft PR only) until root-caused and explicitly re-enabled by the user.
- **Paired discard brake:** Backpressure-bounded parallelism serves useful outcomes, never utilization; track weekly adoption-vs-discard and tighten autonomous proposal intake automatically after consecutive user discards (e.g., two consecutive discards in a proposal category) until adoption recovers.

## Domain playbooks

Load only the reference matching the target workspace, and invoke the owning sibling skill for execution details:

- **Code repositories** (CI/tooling acceleration, two-stage adversarial slop audit, flaky/useless test purge and mutation hardening, repro-gated bug hunting, disprover-gated runtime performance wins, shipped-surface craft polish, user-owned Issue/PR hygiene) → [references/codebase-playbooks.md](references/codebase-playbooks.md) (delegating to [`codebase-audit`](../codebase-audit/SKILL.md), [`diagnosing-bugs`](../diagnosing-bugs/SKILL.md), [`code-production`](../code-production/SKILL.md), and [`qa`](../qa/SKILL.md)).
- **Agent workflow, evals, and offline experiments** (history-to-eval loops, offline rule ablation and replay, unreviewed-PR escape calibration, repo-native model benchmarks, harness hygiene) → [references/evals-and-workflow.md](references/evals-and-workflow.md) (delegating to [`ai-evals`](../ai-evals/SKILL.md) and [`writing-for-agents`](../writing-for-agents/SKILL.md)).
- **Knowledge bases, documentation, and read-only research/analytical projects** (primary-source semantic redline and inverse falsification, truth-drift reconciliation, Kill-Gate-filtered source-backed inspiration briefs) → [references/research-and-knowledge.md](references/research-and-knowledge.md) (delegating to [`docs-audit`](../docs-audit/SKILL.md)).
