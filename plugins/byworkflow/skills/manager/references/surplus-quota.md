# Surplus quota

Surplus-driven work uses only the subscription’s included weekly allowance. Never use paid extra credits for it: target subscription-only slots (never slots opted in to burn extra credits, and never treat a generic preferred-slot hint alone as proof of included-allowance headroom), and bind each surplus session to subscription-only execution across creation, automatic rerouting, recovery, and handoff—disabling automatic extra-credit rerouting or failover where the host provides a per-session guard, and stopping surplus expansion on any family where that boundary cannot be enforced. Fresh usage readings and confirmed mid-cycle quota rebounds can trigger surplus work automatically, and the user can also announce unused allowance. Choose work within the project’s mandate and the deployment’s act-first, report-after limits.

## Dynamic backpressure, rebound intake, and quality brake

Scale concurrent tracks dynamically from objective physical and engineering backpressure rather than static slot caps:

1. **Live host hardware headroom:** admit new parallel work only while real-time host CPU and available memory remain healthy, preventing out-of-memory failures or thrashing.
2. **Zero file/path and shared-resource conflict:** serialize edits to shared foundations or locked heavy builds and simulators; run disjoint modules and independent research, audit, or verification tracks freely in parallel.
3. **Per-pool short-window starvation guard:** when a subscription pool's shorter session window approaches exhaustion, pause launching new parallel tracks on that pool so in-flight sessions can finish and integrate.

- **Surplus & early-reset / quota-rebound activation:** A paid plan is in surplus when a fresh runtime reading shows **above 50% of its weekly allowance remaining** (or meets a deployment-configured surplus threshold) with weekly usage below the normal [stop threshold](#observable-stop); when it shows an **expiring window**—**48 hours or less** until the weekly reset (or a deployment-configured expiring window), weekly usage below the expiring [stop threshold](#observable-stop) (**more than 2% remaining**), and the shorter session window unthrottled; when a **confirmed quota rebound** occurs (an early reset or large cliff drop in weekly usage confirmed across independent fresh readings while shorter windows stay healthy); or when the user announces unused quota. On a confirmed quota rebound, wake locally paused authorized work bound to that pool first, and trigger at most one deduplicated Manager surplus intake only when burn urgency (`remainingPct / hours_to_reset`) rises and capacity is unblocked. Prefer expiring or newly rebounded pools first, since allowance left at reset is lost.
- **Self-healing quota cooldowns:** Clear stale quota-threshold cooldowns only when independent fresh non-error readings prove the blocking window recovered below the safe threshold—never mis-clearing explicit error cooldowns, non-quota faults, wrong windows, or wrong model pools.
- **Tightening quota:** As a plan leaves surplus or tightens further, throttle exploratory concurrency back, prioritize mandate-covered closures and queued work, and wait for an exhausted plan rather than moving self-selected work to metered fallback or paid extra credits.
- **Paired quality brake:** Backpressure-bounded parallelism serves useful outcomes, never utilization; track weekly adoption-vs-discard and tighten autonomous intake automatically after consecutive user discards (e.g., two consecutive discards in a proposal category) until adoption recovers.

## Work worth doing

Choose work anchored to an active goal, unmet roadmap exit gate, or authorized debt/backlog—worth doing even without surplus—inside the mandate and limits, leaving the user no unsolicited decision load or delivering concrete evidence that makes a waiting decision cheaper. Never modify live rules early or truncate/contaminate an active observation window just to spend surplus.

Prefer what the available model family adds:

- **Authorized backlog & reversible exploratory pre-work:** close authorized engineering, bug, documentation, and UX-debt backlog items directly; keep unapproved product/gameplay/reference/Vision-derived explorations local/sandboxed behind the cross-family Internal Kill Gate and low-frequency batched presentation in [Exploratory pre-work](project.md#exploratory-pre-work).
- **Offline isolated high-compute pools (self-filtered by objective proof bars; zero live-rule mutation):**
  1. **Offline rule ablation & replay experiments:** replay historical rework and failure samples in isolated cold sandboxes to test rule deletions (no-op blind checks), reviewer/prompt diffs, and pending hypotheses; stage candidates into a review pack only when clear measurable deltas or safe-deletion evidence emerges, holding live changes until the observation window closes or an event triggers adoption.
  2. **Repro-gated adversarial bug hunting:** run cross-family read-only audits on recent code and high-risk paths (auth, moderation/review, concurrency, deletion/logout, cross-client boundaries) plus property or fuzz tests; open a ticket or fix **only** after writing a minimal reproducible failing test case—silently discard findings without reproduction.
  3. **Unreviewed-PR escape calibration & repo-native benchmarks:** sample recent pull requests that skipped independent review to measure real escape rates (guiding further gate removal), and calibrate routing and effort choices offline against real repository task packs.
  4. **Read-only inverse falsification (alert-only):** for analytical or research watchlists/holdings, run multi-family adversarial stress tests and historical attribution backtests strictly read-only; surface a short item in the next scheduled digest only when hard evidence refutes an active premise, staying silent otherwise.

Spend every other plan as little as possible, the Manager's own included. Sessions on the surplus plan do the reading, triage, prototyping, fixing, and verification; the Manager keeps to selecting, briefing, and reporting. Surplus justifies no new recurring check, monitor, filler work to occupy free capacity, or unsolicited review burden beyond choices the user already owes.

## Observable stop

Read current usage from the plan provider's account usage surface or the host's authenticated usage capability for the plan's current allowance. Use fresh, non-stale plan allowance consumption—never session token counts, cost estimates, or a stale snapshot. Check both the weekly window and any shorter session window before each dispatch and whenever a dispatched result returns; these readings guide dispatch and this run's stop without adding polling or a recurring check.

Stop surplus dispatches and save and pause surplus work in progress at:

- **Normal windows:** **95% or more of the included weekly allowance used (5% or less left)**, reserving a 5% buffer for urgent user-initiated conversations.
- **Expiring windows** (**48 hours or less** until the weekly reset, or a deployment-configured expiring window, with the session or other shorter window unthrottled): **98% or more of the included weekly allowance used (2% or less left)**, so expiring included allowance is not wasted while staying strictly inside the included subscription allowance.

User-dispatched work continues under its own authorization. When no fresh reading is available, never guess a percentage: during an explicit user surplus call, finish only work selected at the run's start that can stay within the included allowance, start no additional surplus work, and report the reading as missing; during ordinary event, freed-capacity, or daily starts, skip surplus expansion and run only standard mandate-priority work.

After stopping a surplus run, record the usage reading at the stop (or that it was missing) in the run record; tell the user in plain language only what changed or needs their action, keeping quota percentages and background pool-switching details silent unless work stalls and needs them.
