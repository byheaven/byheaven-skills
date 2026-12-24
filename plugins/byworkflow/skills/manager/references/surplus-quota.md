# Surplus quota

Surplus-driven work uses only the subscription’s included weekly allowance. Never use paid extra credits for it: target subscription-only slots (never slots opted in to burn extra credits, and never treat a generic preferred-slot hint alone as proof of included-allowance headroom), and bind each surplus session to subscription-only execution across creation, automatic rerouting, recovery, and handoff—disabling automatic extra-credit rerouting or failover where the host provides a per-session guard, and stopping surplus expansion on any family where that boundary cannot be enforced. Fresh usage readings can trigger surplus work automatically, and the user can also announce unused allowance. Choose work within the project’s mandate and the deployment’s act-first, report-after limits.

## Concurrency targets and quality brake

Scale concurrent tracks from fresh plan-allowance readings within the project's active-task cap:

- **Steady target:** target **2–3 concurrent tracks** during normal active operation when paid quota is healthy and qualified work is ready.
- **Surplus expansion:** a paid plan is in surplus when a fresh runtime reading shows **above 50% of its weekly allowance remaining** (or meets a deployment-configured surplus threshold) with weekly usage below the normal [stop threshold](#observable-stop); when it shows an **expiring window**—**48 hours or less** until the weekly reset (or a deployment-configured expiring window), weekly usage below the expiring [stop threshold](#observable-stop) (**more than 2% remaining**), and the session or other shorter window not throttled; or when the user announces unused quota. While a plan is in surplus, allow scaling up to **4–5 concurrent tracks** on its subscription-only models until the applicable stop threshold below—bounded by the project's active-task cap, qualified goal-anchored work, and the quality brake. In an expiring window, route self-selected work to that plan's models first, since allowance left at the reset is lost.
- **Tightening quota:** as a plan leaves surplus or tightens further, throttle exploratory concurrency back, prioritize mandate-covered closures and queued work, and wait for an exhausted plan rather than moving self-selected work to metered fallback.
- **Paired quality brake:** concurrency targets serve useful outcomes, never slot utilization; follow the weekly adoption-vs-discard metric and consecutive-discard throttle in [Taking work](../SKILL.md#taking-work).

## Work worth doing

Choose work anchored to an active goal or unmet roadmap exit gate—worth doing even without surplus—inside the mandate and limits, leaving the user no new decision or delivering concrete evidence that makes a waiting decision cheaper. Prefer what the available model family adds: reversible exploratory pre-work under [Exploratory pre-work](project.md#exploratory-pre-work) (Stage 1 open-direction candidates, architecture spikes, or deep research kept on local branches), cross-family reads of recently landed work, test and documentation debt, and queued tasks that family suits.

Spend every other plan as little as possible, the Manager's own included. Sessions on the surplus plan do the reading, triage, prototyping, fixing, and verification; the Manager keeps to selecting, briefing, and reporting. Surplus justifies no new recurring check, monitor, filler work to occupy free slots, or unsolicited review burden beyond choices the user already owes.

## Observable stop

Read current usage from the plan provider's account usage surface or the host's authenticated usage capability for the plan's current allowance. Use fresh, non-stale plan allowance consumption—never session token counts, cost estimates, or a stale snapshot. Check both the weekly window and any shorter session window before each dispatch and whenever a dispatched result returns; these readings guide dispatch and this run's stop without adding polling or a recurring check.

Stop surplus dispatches and save and pause surplus work in progress at:

- **Normal windows:** **95% or more of the included weekly allowance used (5% or less left)**, reserving a 5% buffer for urgent user-initiated conversations.
- **Expiring windows** (**48 hours or less** until the weekly reset, or a deployment-configured expiring window, with the session or other shorter window unthrottled): **98% or more of the included weekly allowance used (2% or less left)**, so expiring included allowance is not wasted while staying strictly inside the included subscription allowance.

User-dispatched work continues under its own authorization. When no fresh reading is available, never guess a percentage: during an explicit user surplus call, finish only work selected at the run's start that can stay within the included allowance, start no additional surplus work, and report the reading as missing; during ordinary event, freed-slot, or daily starts, skip surplus expansion and run only standard mandate-priority work.

After stopping a surplus run, record the usage reading at the stop (or that it was missing) in the run record; tell the user in plain language only what changed or needs their action, keeping quota percentages and background pool-switching details silent unless work stalls and needs them.
