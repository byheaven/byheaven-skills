# Changelog

## [Unreleased](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.148.2...HEAD)

## [0.148.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.148.1...byworkflow-0.148.2) (2027-01-02)

**Calibrated judges and error discovery** — Separate genuine regressions and gains from judge bias and single-run noise in `ai-evals`, inspect real traces through human-first error discovery and disposable single-file HTML viewers, and tighten judge prompt and blind-sentinel isolation without static sample caps or persistent annotation platforms.

### Improvements

- **Judge calibration and paired power** Binary LLM judges now measure true positive and true negative rates against independent human gold labels, verify transfer or re-calibrate per affected variant or slice, apply Rogan-Gladen prevalence bias correction with joint case-clustered Bootstrap 95% CIs, preserve paired delta CI half-widths for variant promotion, and flag single-run false-red/false-green and low-prevalence false-positive traps without arbitrary static sample-size floors
- **Error discovery and disposable trace review** Trace discovery now pairs deduplicated dimension-stratified and random baseline sampling with human-first open coding (asking the user before scanning when notes do not yet exist), on-demand AI back-scans, distinct-record counting separated from unbiased or design-weighted prevalence estimates, and disposable single-file HTML review pages in scratch
- **Judge prompt and sentinel isolation** LLM judges now write critique strictly before binary `Pass`/`Fail` verdicts, source few-shot examples strictly from `train` data, separate held-out answer keys from train files where feasible while preserving held-out context isolation during tuning, and identify blind sanity sentinels with cryptographically random opaque IDs rather than readable `"sanity_*"` markers

## [0.148.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.148.0...byworkflow-0.148.1) (2027-01-02)

**Tighter 3-tier review boundaries** — High-risk changes now keep post-code cross-family review regardless of diff size, hotfix urgency, or upfront red-teaming, complex browser-hook and cross-session client changes stay in Tier-2, and every pull request records its risk tier and review rationale.

### Improvements

- **Owner acceptance** Risk classification now follows the highest-consequence path or state touched regardless of diff size or hotfix urgency, adds provider auth-health or quota-alert filtering and durable write-ahead/archive-deletion guards alongside irreversible-deletion paths as high-risk, and states that pre-code red-teaming never replaces required post-code cross-family review
- **Pre-code red-team** Upfront red-teaming explicitly complements rather than replaces post-code cross-family review on high-risk changes, and the skip exemption now excludes edits modifying global runtime/browser API hooks or cross-session/async lifecycle state
- **Pull request integration** Pull request descriptions now record the 3-tier risk classification, naming the highest-consequence path touched and why review or red-teaming ran or skipped

## [0.148.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.147.1...byworkflow-0.148.0) (2027-01-02)

**Cleaner handoffs and quieter refills** — Independent reviews now pass immutable pinned artifact references instead of raw child transcripts, every event-driven runtime yields its turn cleanly while waiting on subscribed work, and unattended routine tasks close into a one-way ledger with work-conserving coalesced refill so your Manager wakes only when action or refill is needed.

### Improvements

- **Verifier handoffs** Independent reviews now use Claim-Check artifact handoffs (pinned commit SHA or file SHA-256 and zero-spoiler envelope path to a structured verdict path) with post-verdict hash verification instead of scraping raw child activity transcripts
- **Reactive waiting** All agent engines on event-driven hosts now finish independent local work and end the turn with zero further tool calls after dispatching subscribed workers or verifiers rather than polling status in a loop
- **Routine closure and refill** Detached unattended routine tasks now close through single task-owner acceptance and claim release into a one-way no-reply closure ledger with work-conserving short-window coalesced refill (zero polling and zero wait-for-zero barrier), while foreground tasks, human decisions, failures, blocks, staged handoffs, and high-signal friction still wake the Manager immediately

## [0.147.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.147.0...byworkflow-0.147.1) (2027-01-02)

**Use expiring quota while work runs** — Expiring subscription allowance and authorized expiring free bonus credits now launch additional verified work whenever hardware, short-window, weekly stop, quality-brake, and cooldown limits allow—even while workers are already active on that pool or a Manager is busy. Reset rolling-weekly pools still wait for zero active sessions across hosts before starting their first real session.

### Improvements

- **Surplus quota** Expiring-surplus wakeups now fire from objective backpressure instead of waiting for zero active workers or a pool-idle interval, while keeping the cross-host active-session check strictly on rolling-weekly first-session ignition
- **Manager** Surplus wakeup triggers now reflect continuous backpressure-gated expiring-surplus pumping alongside rolling-weekly ignition

## [0.147.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.146.0...byworkflow-0.147.0) (2027-01-02)

**Fresh contexts and parallel dispatch** — Keep user dialogue continuous in one task owner while starting every newly appended pull request, distinct subsystem, or post-compaction phase in a fresh execution context, and launch conflict-free independent tracks in parallel instead of serial 1-in-1-out refills.

### Improvements

- **Fresh execution context** Delivery now leads with the fresh-context rule and aligns continuation defaults so hot or compacted sessions never code a second pull request or continue edits after compaction inline
- **Parallel implementation and verification waves** Native subagents now apply to Stage 2 disjoint package, plugin, and module implementation and check waves with callback-only waiting, and independent code review and functional QA can launch in parallel on high-confidence finalized commits while keeping serial review-then-QA when edits are likely
- **Batch parallel dispatch and pillar boundaries** Managers now launch all ready non-conflicting tracks as a parallel batch up to live hardware, path/lock, and short-window backpressure instead of 1-in-1-out slot refills, and aligning an umbrella Goal in Grill never authorizes cramming independent pillars into one pull request

## [0.146.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.145.0...byworkflow-0.146.0) (2027-01-01)

**Event-driven three-speed feedback & sample-based sequential stopping** — Replaced default calendar-day post-merge observation phrasing across `direction.md`, `evidence.md`, and `manager` with event-driven verification: changes modifying live runtimes, plugins, or hooks run an immediate isolated deployment canary on the first updated host before broader rollout; zero-polling high-risk runtime anomaly alerts route directly into the deployment's autonomous improvement protocol alongside post-delivery friction receipts; and later-real-use observations (including structured-vs-fallback protocol diagnostics) settle or trigger repair via real settled samples and mathematical futility early-stopping, reserving fixed calendar windows strictly for effects objectively constrained by natural calendar cycles.

## [0.145.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.144.0...byworkflow-0.145.0) (2027-01-01)

**Fail-visible verification, QA, and fallback reporting** — Tightened silent-degradation seams across `task-owner`, `qa`, `verifier`, and `surplus-quota`: degraded cross-family independence or effort on high-risk changes now revokes standing merge authorization instead of auto-merging; post-review head changes and dismissed `critical`/`high` findings require concise closeout disclosure while keeping the one-round review cap; `qa` separates real-layer passes from qualified stand-ins (never closing Always-QA classes `MEETS BAR` on stand-ins alone) and flags `executor_fallback` when delegated execution fails; `verifier` pauses (`Verdict: none (blocked)`) on spoiler-contaminated high-risk review packets; `task-owner` records material primary-tool workarounds in delivery summaries; and `surplus-quota` logs discarded claim counts for paired adoption-vs-discard observability instead of silent discard.

## [0.144.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.143.0...byworkflow-0.144.0) (2027-01-01)

**Real-model proof for agent-invoked protocols** — New or changed model-invoked tools, optional structured fields, and model-supplied labels now follow a lightweight two-layer acceptance bar in `evidence.md`, `qa`, and `verifier`: prefer server-side safe defaults before asking models to remember labels, ship the decision-time discovery surface alongside competing-rule cleanup, verify real-harness discovery and wire serialization with one paired cold positive/negative model probe before delivery, and track post-deploy structured vs. fallback adoption diagnostically (without hard pass-rate targets) so dead protocols get fixed or deleted and redundant fallbacks can be retired.

## [0.143.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.142.0...byworkflow-0.143.0) (2026-12-30)

**Direct execution once Grill empties** — When the user has already made an effective action request and their answers empty the design-tree frontier with no materially new decision or irreversible authorization remaining, `task-owner` and `grilling` now proceed directly into authorized execution without pausing for a redundant Goal-recap confirmation round, attaching a concise defaults note to the next artifact or delivery instead. Evaluations without an action request, material Goal shifts, and irreversible authorizations still confirm before acting.

## [0.142.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.141.0...byworkflow-0.142.0) (2026-12-30)

**Mission-type dispatch boundaries** — Handoffs from managers and dispatchers now pass only the minimal non-discoverable inputs: goal-lock tag, verbatim user words with source and date, a concise visible outcome, real authorization or concurrency bounds with pointers, and the return route. Task owners now clearly own detailed acceptance checks, code-localized editable paths, implementation steps, and workspace rule reads instead of inheriting speculative write-scope locks or micro-managed checklists.

### Improvements

- **Dispatcher overreach guard** First-step packet receipt checks in `task-owner` and `worker` now validate against the full mission-type dispatch boundary and all six excluded classes by sender role, pausing and returning overreaching packets while preserving legitimate verified parallel worker slices

## [0.141.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.140.0...byworkflow-0.141.0) (2026-12-30)

**Cleaner handoffs and unbiased reviews** — Handoffs now keep your exact words separate from agent routing choices, strip unrequested examples from open design work, and pass investigation clues instead of speculative write-scope locks. Reviewers receive zero-spoiler envelopes without producer fix defenses or blind-test brand hints, and pause immediately if an envelope leaks them.

**End-to-end proof for auth and saves** — Every authentication, authorization, or access-controlled state-writing feature (create, save, favorite, edit, or delete) now verifies unauthorized denial, real authenticated success, and independent readback together, while local or unauthenticated state writes verify positive write and independent readback. Missing any required step marks the check unverified and blocks moving to the next stage.

**Proportional checks without bloat** — Acceptance criteria and closeout steps now scale strictly with real harm and recoverability, keeping heavy release rituals out of reversible routine fixes. Managers step in on observable idle churn or intent drift rather than elapsed clock time.

### Improvements

- **Session hygiene** Independent pull requests always start in fresh execution contexts, handoffs list active concurrent repository writers, subscribed agents wait on callbacks instead of polling, stops use confirmable interrupts, and user-visible replies publish before internal completion receipts

## [0.140.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.139.0...byworkflow-0.140.0) (2026-12-28)

**Catch accidental lockouts** — When a guard changes, your agent tests that it blocks the risk and still lets you finish unrelated work. Reviewers check whether a temporary outage could leave you locked out after the service recovers.

## [0.139.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.138.0...byworkflow-0.139.0) (2026-12-28)

**You judge the creative work** — You see the actual interface, artboard or promo and decide how it looks and feels. A quick model check flags possible defects. The producer verifies layout, playback and interactions, then shares the work directly with you. High-risk code still gets independent review.

## [0.138.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.137.0...byworkflow-0.138.0) (2026-12-27)

**One round of visual review** — A fast visual check catches obvious problems in interfaces, artboards and promotional media before the independent blind review. The producer checks fixes on the revised work without sending it through another blind review. If the medium cannot deliver the intended result, you see the tradeoff immediately.

**Faster research checks** — Exploration now uses local checks for broken links, access walls and invalid line references. The researcher verifies claims and separates supported findings from promising ideas without waiting for another model to judge the brief.

## [0.137.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.136.0...byworkflow-0.137.0) (2026-12-27)

**Parallel checks in one worktree** — Your task owner can start independent investigations and package checks together in the same isolated worktree. Small or tightly coupled tasks stay with one worker. Blind scans and independent reviews still start fresh.

## [0.136.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.135.0...byworkflow-0.136.0) (2026-12-27)

**Cross-Scenario Exploration & Semantic Rule Coherence** — Exploration now lives under one shared authority across open tasks, managers, periodic reviews, and surplus work: upstream discovery starts from first principles rather than existing queues, and quality filtering separates ready-to-execute work from promising sparks that only need a cheap proof experiment—without penalizing creative ideas the user chooses not to adopt. Rule governance also adds cross-file semantic coherence review to catch silent contradictions between principles before they ship.

### Improvements

- **Unified exploration authority** Added `task-owner/references/exploration.md` as the single cross-scenario authority for clean-room upstream discovery, a 4-class hard-garbage two-track quality gate (`Verified / Ready` vs. `Spark / Buy-Evidence`), domain-scoped boldness, and a noise-only throttle with zero penalty on unadopted sparks—removing duplicated kill-gate and discard-breaker prose from `surplus-quota` and `manager`
- **Cross-file semantic coherence review** Extended `writing-for-agents` and `task-owner/references/governed-changes.md` to require cross-file semantic coherence review (duplicate definitions, unscoped polarity tensions across L0/L1/L2, and equivalent revivals) plus behavioral replay cases on real polarity dilemmas rather than brittle regex phrase blacklists

## [0.135.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.134.0...byworkflow-0.135.0) (2026-12-27)

**Reproducible checks for surplus work** — Your agent turns a reported failure or high-risk change into an executable property. Local tools check the real code and capture a minimal case your CI can replay without a model.

### Improvements

- **Timing and coverage** The codebase playbook shows how to pause at a real wait point to reproduce an ordering problem and when a new test catches something the existing suite misses

## [0.134.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.133.0...byworkflow-0.134.0) (2026-12-27)

**Manager Dispatched-Worker Precedence** — The `manager` role now yields explicitly when a bounded worker or read-only verifier is spawned inside a Manager workspace, preventing role-instruction conflict when hosts natively load the `manager` agent alongside worker directives.

### Bug Fixes

- **Manager role** Added the matching dispatched-worker precedence clause to `manager/SKILL.md` so bounded workers and read-only verifiers spawned inside Manager workspaces operate strictly under `worker.md` or `verifier.md`

## [0.133.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.132.0...byworkflow-0.133.0) (2026-12-27)

**Chinese Surplus Alias & Motion Gate** — You can now trigger `surplus-quota` naturally in Chinese with `余量冲刺`, and `experience-design` now draws a clear line on shipped products between structure changes that must solve real user friction and pure motion or tactile polish judged directly on live surfaces.

### Improvements

- **Surplus quota** Added `(alias: 余量冲刺)` to the `surplus-quota` skill description for native cross-platform auto-triggering
- **Experience design** Clarified that policy rules stay in dedicated privacy/settings screens and `/privacy` alongside privacy invariants, and added the shipped-product gate separating friction-backed structural changes from live-gated pure motion, physics, and tactile micro-interaction craft (`reduced-motion`, zero jank/blocking, zero regret/anxiety)

## [0.132.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.131.0...byworkflow-0.132.0) (2026-12-27)

**Self-Contained Inbox Delivery** — Task reports and manager digests now deliver every decision-shaping conclusion, key figure or counterexample, plain-word risk or unknown, and open user choice directly inside the inbox reply and interactive decision cards. You no longer need to open linked report files to get the full picture; file links now serve strictly as backing evidence archives and traceability appendices.

### Improvements

- **Task owner closure** Requires closure reports to be self-contained primary deliveries in the user's inbox or main conversation rather than hiding key conclusions or open decisions behind linked report files
- **Manager reporting** Aligns manager reports and digests with self-contained primary delivery so key findings, counterexamples, risks, unknowns, and open user choices appear directly in replies and interactive decision cards

## [0.131.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.130.2...byworkflow-0.131.0) (2026-12-27)

**Offensive-First Surplus & Kill Gate** — Surplus quota now follows an asymmetric barbell: prioritize high-convexity offensive research, stress-testing, and sandbox benchmarks while reserving routine defensive maintenance for concrete signals. Every exploratory research, screening, stress-test, and constraint-audit candidate now passes an independent cross-family devil's-advocate kill gate, keeping rejected noise silently logged and out of your attention.

### Improvements

- **Barbell surplus allocation** Prioritizes high-convexity offensive work (primary-source blind screening, multi-persona cold-stranger retention stress-testing, global product-borrowing briefs, offline eval flywheels, hard-task economics benchmarks, and cross-document constraint audits) while narrowing defensive maintenance to concrete signals, P0/P1 defects, deterministic hard gains, and verified truth-drift root fixes without loosening Zone 2 or Zone 3 boundaries
- **Mandatory adversarial cross-family kill gate** Extends independent cross-family devil's-advocate falsification across all exploratory research, blind screening, stress-testing, constraint audits, and high-leverage offline outputs, treating `0` survivors as a valid high-signal outcome and recording decisive kill reasons with re-open criteria silently

### Bug Fixes

- **Per-pool idle surplus pumping** Fixes idle expiring-surplus wakeups to check whether the target account and model pool is idle across shared peers rather than requiring the entire host to be idle, while retaining hardware headroom, quality-brake, short-window, unknown-mapping, and rolling-weekly ignition guards
- **Independent short-window stop cutoff** Documents the independent 95% shorter session-window hard cutoff alongside the 95% normal weekly and 98% expiring weekly surplus stop thresholds

## [0.130.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.130.1...byworkflow-0.130.2) (2026-12-27)

### Bug Fixes

- **QA report** Aligned the QA report template with the concise single-line, three-state `Highest-standard verdict` (`MEETS BAR`, `BELOW BAR`, or `UNVERIFIED`) instead of scoring every dimension in a four-state block

## [0.130.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.130.0...byworkflow-0.130.1) (2026-12-25)

### Bug Fixes

- **Manager guidance** Restored the link to the task owner's verification and completion instructions for work the Manager handles directly.

## [0.130.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.129.1...byworkflow-0.130.0) (2026-12-25)

### Improvements

- **Direct project conversations** The person doing the work clarifies open choices with you. Managers pass along your words and constraints without adding a preferred direction.
- **Independent choices** A request for shorter copy leaves visual style open. Receivers return handoffs that introduce unsupported instructions and wait for a clean replacement.
- **Rule changes** Authors add sanitized cases to the deployment's regression suite and compare behavior before and after substantive changes or pruning.

## [0.129.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.129.0...byworkflow-0.129.1) (2026-12-25)

### Bug Fixes

- **Pull request checks** A passing job can no longer hide a failed or pending job of the same name from another workflow, event, or app. The wait command uses the latest workflow run and attempt even when an older job starts late.
- **Incomplete check data** The wait command returns `QUERY_FAILED` for missing commit, pagination, or check source data. A pull request with no registered checks can still be ready.

## [0.129.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.128.1...byworkflow-0.129.0) (2026-12-25)

**Tighter Skill Context Pointers & Cache-Aware Read-Only Baseline Reuse** — Pruned always-loaded `SKILL.md` frontmatter descriptions across all 15 `byworkflow` skills per `writing-for-agents#context-pointers` while preserving every auto-trigger branch, and added strict-isolation guidance for layered read-only subagent fan-out and same-object sequential reuse.

### Improvements

- **Always-loaded skill descriptions (`plugins/byworkflow/skills/*/SKILL.md`)** Front-loaded trigger keywords and removed redundant prose across all 15 skill frontmatter descriptions (-57% always-loaded prompt-prefix characters) without dropping any trigger branch
- **Layered read-only reuse with non-waivable isolation bounds (`skills/task-owner/references/{production.md,evidence.md}`, `scripts/test_byworkflow_contracts.py`)** Allowed native child/forked read-only fan-out from a clean read-only baseline parent and sequential read-only reuse on the same object and evidence boundary within cache retention, while explicitly barring cache-TTL exemptions for blind scans, cross-family independent judges across distinct commitments, and cross-task boundaries

## [0.128.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.128.0...byworkflow-0.128.1) (2026-12-25)

### Bug Fixes

- **Pull requests** The wait command reports `QUERY_FAILED` when a check has no usable name or a completed check has a missing or unrecognized result
- **Documentation audits** Broken wiki paths now surface even when another folder contains a note or attachment with the same name

## [0.128.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.127.3...byworkflow-0.128.0) (2026-12-25)

**Single-Authority `surplus-quota` Skill, Three-Zone Autonomy & Domain Playbooks** — Promoted `manager/references/surplus-quota.md` into a standalone, model-invoked `surplus-quota` skill usable across standing Managers and standalone sessions in any runtime, adding pool-affinity verification, time-window backfill sizing and checkpointing, three-zone autonomy with objective proof/disprover gates and an automatic regression circuit breaker, progressive domain playbooks across codebases/evals/research, and Kill-Gate-filtered source-backed reference briefs for unapproved product inspirations.

### New

- **Standalone `surplus-quota` skill (`skills/surplus-quota/SKILL.md`, `agents/openai.yaml`)** Replaces `manager/references/surplus-quota.md` as the single source of truth for expiring/surplus subscription allowance, authorized expiring free bonus credits, quota rebounds, and rolling-weekly natural ignition (preserving `95%`/`98%` stops, objective backpressure, and the no-dummy-ping rule), while adding pool-affinity checks, backfill window sizing and checkpointing, three-zone autonomy (Zone 1 objectively gated auto PR/merge including shipped-surface pure motion/craft polish and user-owned merged-PR Issue/obsolete-PR cleanup; Zone 2 offline/sandbox prep; Zone 3 hard red lines), anti-slop empty-hand filtering, and an automatic regression circuit breaker
- **Progressive domain playbooks (`skills/surplus-quota/references/`)** Added `codebase-playbooks.md` (CI/tooling acceleration, two-stage caller-prover slop subtraction, flaky/useless test purge and mutation hardening, repro-gated bug hunting, disprover-gated runtime perf wins, shipped-surface craft polish, user-owned Issue/PR hygiene), `evals-and-workflow.md` (history-to-eval flywheel, single-variable offline rule ablation, unreviewed-PR escape calibration and repo-native benchmarks, harness hygiene), and `research-and-knowledge.md` (primary-source semantic redline and inverse falsification, truth-drift reconciliation, Kill-Gate-filtered source-backed inspiration briefs)

### Improvements

- **Single-authority manager pointers & source-backed inspiration briefs (`skills/manager/SKILL.md`, `skills/manager/references/project.md`, `README.md`)** Retired the duplicate `manager/references/surplus-quota.md` file in favor of relative pointers to `skills/surplus-quota/SKILL.md`, and updated `Exploratory pre-work` so unapproved product/gameplay/reference inspirations produce concise source-backed reference briefs (leaving concrete product proposals to the user) while keeping local-only pre-work for waiting approved or goal-anchored decisions
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Verified retirement of `manager/references/surplus-quota.md`, single-authority links from `manager` to `surplus-quota`, implicit invocation metadata, domain playbook links, three-zone autonomy, adversarial disprover, circuit breaker, and source-backed inspiration briefs

## [0.127.3](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.127.2...byworkflow-0.127.3) (2026-12-25)

**Rolling-Weekly Pool Natural Ignition & No-Dummy-Ping Guardrail** — Documented zero-new-timer deduplicated Manager wakeups for rolling-weekly subscription pools awaiting their first real session after reset, explicitly forbidding dummy ping sessions and prioritizing secondary hosted-family pools for cross-family reviews and bug hunting while preserving primary main-line carriers.

### Improvements

- **Rolling-weekly natural ignition (`manager/references/surplus-quota.md`)** Added rolling-weekly pool ignition guidance (hardware headroom, open quality brake, zero active same-pool work across hosts, persistent adaptive backoff, and strict ban on dummy ping / "hello" sessions) alongside preferring secondary hosted-family pools for cross-family reviews, pre-code red-teams, and repro-gated bug hunting
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded rolling-weekly natural ignition and the no-dummy-ping rule

## [0.127.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.127.1...byworkflow-0.127.2) (2026-12-25)

**Allow Authorized Expiring Free Bonus Credits & Idle Expiring-Surplus Wakeups** — Clarified that explicitly authorized expiring free promotional/bonus credits may be actively utilized by surplus expansion and idle expiring-surplus wakeups before they lapse, while keeping unconfigured and self-paid extra credits strictly blocked, and documented zero-new-timer idle expiring-surplus wakeups with persistent adaptive no-work backoff.

### Improvements

- **Expiring free bonus credits vs. paid extra credits (`manager/SKILL.md`, `manager/references/surplus-quota.md`)** Distinguished user-authorized expiring free bonus credits (attested, account-bound, unexpired, fresh positive balance) from unconfigured or self-paid extra credits so expiring gifted balances are consumed before expiration while paid overage remains hard-blocked
- **Idle expiring-surplus wakeup guidance (`manager/SKILL.md`, `manager/references/surplus-quota.md`)** Added zero-new-timer idle expiring-surplus wakeup semantics (reusing existing periodic refreshes under objective hardware/idle/brake guards with persistent adaptive backoff when no qualified work starts)
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded the distinction between authorized expiring free bonus credits and blocked paid extra credits plus idle expiring-surplus wakeup wording

## [0.127.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.127.0...byworkflow-0.127.1) (2026-12-24)

**Paired-Outcome Verification for Filtering, Cleanup, Archiving, and Blocking** — Added paired-outcome acceptance guidance to `task-owner/references/evidence.md` so filtering, cleanup, archiving, and blocking mechanisms verify both safety (zero false drops) and in-kind inspection of retained items rather than relying on aggregate skip counts alone.

### Improvements

- **Paired-outcome verification (`task-owner/references/evidence.md`)** Required checking both zero false drops and actual remaining/retained items against real or read-only host data before closing filtering, cleanup, archiving, or blocking changes so silent false blocks do not hide behind aggregate skip totals

## [0.127.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.126.1...byworkflow-0.127.0) (2026-12-24)

**Dynamic Backpressure, Quota-Rebound Surplus Pools, and Internal Kill Gate** — Replaced static Manager concurrency slot caps with three objective physical and engineering backpressures (live host headroom, zero path/resource conflict, and per-pool short-window starvation guards), added mid-cycle quota-rebound intake and four offline-isolated high-compute surplus pools (rule ablation/replay, repro-gated adversarial bug hunting, unreviewed-PR escape calibration, and read-only inverse falsification), and decoupled background idea exploration from foreground user attention via a cross-family Internal Kill Gate and low-frequency batched review.

### Improvements

- **Objective backpressure instead of static slot caps (`manager/SKILL.md`, `manager/references/surplus-quota.md`, `manager/references/project.md`)** Removed hardcoded five-task and `2–3` / `4–5` concurrency caps in favor of live host CPU/memory headroom, file/path and shared-resource conflict serialization, and per-pool short-window starvation guards while preserving subscription-only execution and `95%` / `98%` stop thresholds
- **Quota-rebound intake & offline high-compute surplus pools (`manager/references/surplus-quota.md`)** Added confirmed early-reset/rebound surplus activation (waking paused authorized work first, then deduplicated urgency-gated Manager intake), self-healing quota cooldown guardrails, and four offline-isolated self-filtering surplus pools that never mutate live rules or truncate active observation windows
- **Cross-family Internal Kill Gate & thin batching (`manager/references/project.md`, `manager/SKILL.md`)** Allowed direct closure of authorized debt/backlog while routing unapproved product, reference-conversion, and Vision-derived local prototypes through a blind cross-family kill gate and low-frequency batched user review with a consecutive-discard brake
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded removal of static Manager concurrency caps, objective backpressure rules, offline surplus pools, and the cross-family Internal Kill Gate

## [0.126.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.126.0...byworkflow-0.126.1) (2026-12-24)

**Expiring Surplus Quota Up to 98%** — Background surplus expansion stops at 95% weekly usage during normal windows to preserve a 5% buffer for urgent user conversations, and continues up to 98% (more than 2% remaining) inside expiring windows (48 hours or less before weekly reset with shorter session windows unthrottled) while staying strictly on subscription-only slots with zero extra-credit burn.

### Improvements

- **Two-tier surplus stop (`manager/references/surplus-quota.md`)** Keeps the 95% stop during normal windows, raises the expiring-window stop to 98% (<= 48 h to reset and > 2% remaining), requires checking both weekly and shorter session windows on subscription-only slots, and binds surplus sessions against automatic extra-credit rerouting or failover

## [0.126.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.125.0...byworkflow-0.126.0) (2026-12-23)

**Slim Review and QA Ceremony** — Replaced mandatory per-dimension review scorecard boilerplate with a single concise `Highest-standard verdict` line naming only blocking gaps or unverified dimensions, tightened `agents/verifier.md` to outcome-first verification with explicit duplicate-finding consolidation, and trimmed repetitive `Done when` scaffolding in `qa/SKILL.md`.

### Improvements

- **Lean outcome-first verifier (`agents/verifier.md`, `task-owner/references/evidence.md`)** Dropped mandatory multi-row per-dimension scorecard tables in favor of a concise verdict line naming only blocking gaps or unverified dimensions, added explicit consolidation of related root causes into single findings, and compressed sprawling checklist prose while preserving raw-authority checks, independent falsification, safety probes, git history checks, and 1-round settlement
- **Trimmed QA step scaffolding (`qa/SKILL.md`)** Removed repetitive `Done when` ritual tails and merged closeout reporting without weakening request guards, test-identity isolation, controls, or real-layer evidence requirements
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded the no-boilerplate-scorecard rule in both `evidence.md` and `verifier.md`

## [0.125.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.124.0...byworkflow-0.125.0) (2026-12-23)

**Remove Stage 1 Image-Gen & Fixed-Parallelism Locks, Clean Language Formulas, and Deduplicate Rule Copies** — Removed the blanket `no image-gen` and mandatory all-family Stage 1 locks in `review-presentation.md`, cleared prescriptive microcopy/typography formulas conflicting with visual-first UI craft in `language.md`, allowed tightly coupled live-state/game UI slices to stay cohesive when uncompacted, and deduplicated repeated static-cap and verifier-packet text to single sources of truth.

### Improvements

- **Stage 1 unshackling (`task-owner/references/review-presentation.md`)** Removed the outdated `no image-gen` restriction so candidates honor project visual-craft/asset rules, and relaxed Stage 1 visual alignment from mandatory all-family parallelism to 1–3 adaptive candidates scaled to genuine open uncertainty and live quota
- **Visual-first language alignment (`experience-design/references/language.md`)** Removed fixed `two to four characters` button and `1.6 to 1.8` line-height formulas and aligned icon-only control guidance with visual-first clarity and accessible semantics
- **Cohesive slices & single-source deduplication (`task-owner/references/production.md`, `task-owner/references/governed-changes.md`, `agents/verifier.md`)** Permitted one uncompacted cohesive vertical slice when interaction feel is tightly coupled to live state, streaming, or game mechanics, and collapsed repeated static-cap and verifier-packet enumerations into direct links to their canonical owners
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded against re-introducing `no image-gen`, mandatory all-family Stage 1 parallelism, or fixed button/line-height formulas

## [0.124.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.123.0...byworkflow-0.124.0) (2026-12-23)

**Visual-First UI Standard, Layered Privacy Disclosure, Pre-Code Artboards, and Subtractive Critique** — Established a visual-, state-, and motion-first interface bar (with text as the last channel and layered disclosure keeping routine privacy disclaimers strictly in policy/settings screens), required rendered visual artboards carrying exact in-place copy plus independent subtractive critique before coding major flow or broad copy changes, prevented `Goal: locked` handoffs and pre-code red-teams from anchoring UI controls or injecting main-flow disclaimers, and wired deployment-configured multimodal UI pre-screens into QA.

### Improvements

- **Visual-first & layered disclosure bar (`experience-design/SKILL.md`, `experience-design/references/red-lines.md`)** Made visual, state, direct-manipulation, and motion communication primary (accepting higher icon learning curve over defensive prose labels while preserving brand voice, `Reduce Motion`, and accessibility semantics), held required UI text to Clear · Concise · Actionable · Human, and split disclosure cleanly across silent defaults/policy-settings screens, on-demand non-auto-dismissing detail, and persistent vs. harmless ephemeral feedback
- **Independent subtractive critique & pre-screen wiring (`qa/references/walkthrough.md`, `qa/SKILL.md`)** Added a blocking `#subtractive-critique` gate catching main-flow privacy footnotes, avoidable steps/modals/editors, tell-instead-of-show prose, generic AI copy, and misused auto-dismissing feedback, and wired optional deployment-configured multimodal UI pre-screens ahead of full blind scans
- **Pre-code visual artboards & anti-anchoring handoffs (`task-owner/references/review-presentation.md`, `task-owner/references/direction.md`, `task-owner/references/production.md`)** Required rendered visual design artboards carrying exact in-place copy (never bare text-only copy lists) after independent subtractive critique before coding new core journeys, major flow redesigns, or broad copy changes (skipping routine/localized edits), forbade locking upstream UI control inventories/modals/sample copy inside `Goal: locked` handoffs, and barred pre-code red-teams from injecting main-flow disclaimer copy
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded `#subtractive-critique` anchor wiring, layered privacy disclosure, pre-code visual artboard presentation, and red-team non-disclaimer boundaries

## [0.123.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.122.0...byworkflow-0.123.0) (2026-12-23)

**Defer Completed Session Cleanup to Host Archive Policies** — Managers now defer routine archiving of finished dispatched sessions and workspaces to the host's automated archive policy when one is configured, instead of manually ending or sweeping every session on receipt.

### Improvements

- **Release lifecycle delegation (`manager/SKILL.md`)** Deferred routine session and workspace cleanup to the host's configured automated archive policy while preserving claim removal, task-created worktree cleanup, user-started session protection, and manual cleanup on hosts without automated archiving

## [0.122.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.121.0...byworkflow-0.122.0) (2026-12-23)

**Second-Order Costs During Direction and Grill** — Direction discussions and Grill frontier stress tests now surface consequential second-order costs and side effects alongside recommendations and untested user drafts so tradeoffs are weighed before locking a goal.

### Improvements

- **Second-order cost surfacing (`task-owner/references/direction.md`)** Updated Discussion to name consequential second-order costs (such as cache, latency, maintenance, privacy, or lock-in) alongside material tradeoffs on proposed routes, and updated Grill frontier admission to include material costs and side effects when stress-testing untested user solutions, rules, or design drafts

## [0.121.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.120.0...byworkflow-0.121.0) (2026-12-23)

**3-Tier Shift-Left Reviews, Parallel Verification, and Restrained Test Scope** — Adopted a 3-tier asymmetric shift-left split (simple reversible edits skip both red-team and post-code review; complex reversible stateful/cross-module features use a brief pre-code red-team + executable stateful tests instead of post-code cross-family review; true high-risk paths keep 1-round cross-family review), narrowed dedicated UI slices and heavy isolated QA harnesses, shifted optional `medium`/`low` review items to marginal cost-benefit judgment, removed per-finding post-review regression test sprawl, and focused Red-First and client tests on bugs, trust boundaries, and state machines.

### Improvements

- **3-tier shift-left reviews & marginal-value settlement (`task-owner/references/evidence.md`, `task-owner/references/production.md`)** Shifted complex reversible cross-module/stateful features to a brief pre-code red-team + stateful/runtime verification without post-code cross-family review, kept full tool/plugin/script coverage on protected control paths (credential, login/auth, billing/quota guardrail, irreversible-deletion, cross-host execution) while exempting ordinary UI, display, cache, or local UX edits outside those paths, kept simple reversible edits free of both red-team and review, shifted optional `medium`/`low` findings to marginal cost-benefit judgment, paired disjoint independent verification tracks in parallel, and stopped QA once blocking defects reach `MEETS BAR`
- **Inline minor UI edits and non-redundant checks (`task-owner/references/production.md`, `experience-design/SKILL.md`, `code-production/SKILL.md`, `task-owner/references/repo-integration.md`)** Kept localized minor UI edits inline instead of forcing serial Design/UI child slices and avoided duplicating remote PR CI locally once targeted changed-predicate checks pass
- **Restrained test boundaries (`code-production/SKILL.md`)** Narrowed Red-First to reproduced bug fixes, trust boundaries, and core cross-layer state journeys; verified UI visuals/layout/copy once at real runtime rather than writing redundant render/mock unit tests; omitted default boilerplate unit tests for straightforward features; and forbade 1-to-1 per-finding post-review regression test suites in favor of folding unguarded high-severity invariant gaps minimally into existing suites
- **Risk-scaled QA carrier weight & convergence (`qa/SKILL.md`, `qa/references/walkthrough.md`)** Reserved heavy isolated daemon or multi-host test harnesses for lifecycle, boot/IPC, cross-host runtime, or safety-isolation needs where no lighter real layer suffices and stopped blind scans once blocking gaps reach `MEETS BAR`

## [0.120.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.119.0...byworkflow-0.120.0) (2026-12-22)

**Before-vs-After Architecture Visuals** — Architecture cleanup and cross-module refactor proposals now include a low-text, large-visual before-vs-after comparison so you can evaluate structural changes at a glance without wading through prose walls or raw markup.

### Improvements

- **Architecture review presentation (`task-owner/references/review-presentation.md`)** Required a low-text, large-visual before-vs-after comparison (rendered SVG/PNG image preview or clean Markdown Mermaid matched to client rendering, never raw `<svg>` markup) strictly for architecture cleanup and cross-module refactor proposals while excluding small fixes and routine edits
- **Audit report visuals (`codebase-audit/SKILL.md`)** Wired decision-ready audit reports to the before-vs-after visual comparison contract for architecture cleanup and cross-module refactor proposals
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded the scoped before-vs-after visual comparison rule and relative link from `codebase-audit/SKILL.md` to `review-presentation.md#presentation-contract`

## [0.119.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.118.0...byworkflow-0.119.0) (2026-12-21)

**Tightened Post-Delivery Friction Triggers, Convergence-Driven QA, and Anti-Blanket-Cap Guard** — Autonomous improvement triggers now fire only on real post-delivery failures (escapes, human reverts, or confirmed cross-day rework) rather than pre-merge review storms, QA shifts from fixed round caps to convergence-based stop-loss (paired with immediate stop-loss when a single review round blows up), arbitrary prose length/line caps are relaxed across handoffs and research briefs, and unapproved static mechanical caps on rules or workflows are now blocked during governed-change reviews.

### Improvements

- **Post-delivery friction triggers (`task-owner/references/closure.md`, `manager/SKILL.md`)** Kept cleanly settled pre-merge review storms diagnostic-only and narrowed autonomous improvement triggers to post-delivery escapes, human reverts, and confirmed cross-day rework cascades
- **Convergence-driven QA & Round-1 review blow-up stop-loss (`task-owner/references/evidence.md`, `qa/references/walkthrough.md`)** Replaced fixed QA round caps with convergence-based stop-loss and added immediate stop-loss (draft or user escalation) when a single cross-family review round exposes systemic architectural failure or scope blow-up
- **Anti-blanket-cap guard (`writing-for-agents/SKILL.md`, `task-owner/references/governed-changes.md`, `agents/verifier.md`)** Required explicit user approval naming concrete risk and exit condition before adding new static mechanical caps (byte/word/line/paragraph/round limits, prose shrink-only gates, or blanket freezes), marking unapproved additions as blocking review findings while preserving real external platform, billing, and security limits
- **Outcome-based handoff and research wording (`manager/SKILL.md`, `task-owner/references/production.md`, `task-owner/references/direction.md`, `experience-design/references/ui-research.md`, `roundtable/references/seat-routes.md`)** Relaxed fixed page, line, sentence, and row counts in Grill summaries, defaults ledgers, state matrices, roundtable links, and UI research outputs to outcome-based concision
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded tightened post-delivery friction triggers, anti-blanket-cap clauses across author and verifier rules, and convergence-driven QA wording

## [0.118.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.117.0...byworkflow-0.118.0) (2026-12-20)

**Record-Only Undo and Inline Independent-Derivation Choice** — Reversible undo steps now stay in durable records rather than cluttering user-facing chat reports, and the option to run an independent derivation from another model family now sits inside the main direction question instead of splitting into a separate question.

### Improvements

- **Record-only reversible undo (`task-owner/SKILL.md`, `manager/SKILL.md`, `docs-audit/references/remediation.md`)** Kept reversible undo paths in durable records instead of user-facing chat summaries and routine reports while preserving the reversibility invariant
- **Inline independent-derivation choice (`task-owner/references/direction.md`)** Placed the independent-derivation option as one choice inside the main direction question rather than a separate standalone question
- **Contract checks (`scripts/test_byworkflow_contracts.py`)** Guarded record-only reversible undo reporting and inline independent-derivation choice placement

## [0.117.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.116.1...byworkflow-0.117.0) (2026-12-18)

**Empirical UI Research and Quality Guards** — You can now run optional pre-build empirical UI research for mature interaction patterns, catch inner-quality decay and scope blow-ups earlier, pair property-based invariants with codified E2E journeys, and trim prose without dropping factual propositions.

### Improvements

- **Pre-build empirical UI research (`experience-design/SKILL.md`, `experience-design/references/ui-research.md`)** Added an on-demand research guide covering 4 reference buckets, 6 inspection dimensions (including what's missing), strict provenance labels, untrusted third-party content rules, and a single concrete recommendation
- **Inner-quality checks and escalation flares (`codebase-audit/SKILL.md`, `agents/verifier.md`, `task-owner/SKILL.md`)** Surfaced duplicated complex logic, missing narrow waists, and regrettable tradeoffs beyond passing tests, and reinforced pausing to escalate requirement ambiguity, scope blow-ups, or forced architectural compromises
- **Paired property invariants and E2E codification (`code-production/SKILL.md`, `qa/SKILL.md`)** Paired boundary/safety property checks with positive value, round-trip, idempotency, or reference-consistency checks to prevent degenerate passes, and added guidance to codify implicit manual pre-release checks into deterministic one-command E2E journeys
- **Proposition-preserving prose, test comments, and diagnostics (`writing-for-agents/SKILL.md`, `docs-audit/SKILL.md`, `docs-audit/references/remediation.md`, `code-production/SKILL.md`)** Required preserving all factual propositions when trimming prose, checking abstract terms (`contract`, `boundary`, `shape`, `surface`, `seam`, `gate`, `vocabulary`) before use, limiting test comments to non-obvious design rationale, and writing three-part actionable diagnostics (failing subject/path, violated rule, non-obvious correction)
- **Structural link and section checks (`scripts/test_byworkflow_contracts.py`)** Verified on-demand `ui-research.md` wiring, `qa` E2E codification heading, and `docs-audit` links into `writing-for-agents`

## [0.116.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.116.0...byworkflow-0.116.1) (2026-12-16)

**Restore standalone Verdict heading in `agents/verifier.md`** — Placed `**Verdict.**` back on its own line so machine parsers reading the canonical verdict enumeration match cleanly, and added a contract check in `scripts/test_byworkflow_contracts.py`.

### Bug Fixes

- **Standalone verdict block (`agents/verifier.md`, `scripts/test_byworkflow_contracts.py`)** Restored standalone `**Verdict.**` line before the formal verdict bullets (`approve`, `needs-attention`, `recommend-cancel`) and enforced it in `test_byworkflow_contracts.py`

## [0.116.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.115.0...byworkflow-0.116.0) (2026-12-16)

**Cross-file rule deduplication, verifier compression, codebase-first pruning, and independent falsification filter** — Consolidated repeated formulations across 12 `byworkflow` skill and agent files into single-authority sections plus short pointers (-28.5 KB / -10.4% across non-changelog markdown bodies) with zero new human approval gates, compressed `verifier.md` (-38%) into a concise judgment contract preserving its no-verdict/calibration/safety-fact invariants, pruned generic textbook edge-case lists from `qa/SKILL.md`, hosted the shared `Finding filter and falsification` contract inside `evidence.md` (resolvable across skills-only installs), and added the codebase-first pruning check to `writing-for-agents/SKILL.md`.

### Improvements

- **Cross-file single-authority deduplication (`task-owner`, `worker`, `experience-design`, `code-production`, `manager`, `direction.md`, `production.md`, `review-presentation.md`, `evidence.md`)** Consolidated repeated formulations of methods-as-defaults, rewriting substandard foundations, Stage 1 craft-preserving mediums and 4-slot packets, 5-second visual blind scans, code/comment standards, and chat-telemetry hygiene into single authorities with short relative pointers
- **Verifier compression & shared independent falsification filter (`agents/verifier.md`, `skills/qa/SKILL.md`, `evidence.md`)** Compressed `verifier.md` (-38%) while preserving no-verdict blocking semantics, supersession two-sided citations, test-calibration/mutant/reading-route criteria, and safety-fact local-patch checks; pruned generic textbook edge-case enumerations from `qa/SKILL.md` Step 3 while keeping coupled state-matrix, request-guard proof, redaction, and control invariants; defined single-authority `evidence.md#finding-filter-and-falsification` inside `skills/` so broad scans and multi-finding passes run independent falsification without silently dropping un-disproved security/correctness issues or blocked probes
- **Codebase-first pruning (`skills/writing-for-agents/SKILL.md`)** Added a first-check principle under `Pruning` requiring codebase inspection before adding prose rules—preferring source cleanup or a deterministic CI/lint guard when living bad precedent or a reliably checkable gap exists—while tightening body exposition (-42%)
- **Structural contract checks (`scripts/test_byworkflow_contracts.py`)** Enforced single-authority `#topology` pointers (removing duplicate-prose assertions from `worker.md`), `#pruning` and `#finding-filter-and-falsification` wiring, skills-only install link hygiene, and preserved `verifier.md` anchors

## [0.115.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.114.0...byworkflow-0.115.0) (2026-12-15)

**Event-driven high-signal friction routing and do-not-auto-merge draft guard** — Wired immediate high-signal delivery friction flagging into closure and Manager receipt handling with net-negative prompt length across both edited files and zero new human approval gates: closing tasks flag review storms (`critical >= 1` or `high >= 5`), post-delivery escapes, or multi-PR rework cascades on their terminal receipt so the owning Manager routes one deduplicated trigger into the deployment's autonomous improvement protocol (never recursing on self-improvement tasks), and Managers never auto-merge draft PRs marked `DO NOT AUTO-MERGE`.

### Improvements

- **Immediate high-signal friction flag (`task-owner/references/closure.md`)** Extended `Terminal micro-retro` to flag cross-family review storms (`critical >= 1` or `high >= 5`), post-delivery escapes, or multi-PR rework cascades on the terminal receipt for the owning Manager's autonomous improvement route (skipping self-improvement tasks) while tightening redundant wording for net-negative byte length
- **Autonomous improvement routing & draft guard (`manager/SKILL.md`)** Routed flagged non-self-improvement receipts into the deployment's autonomous improvement protocol on receipt verification instead of passively closing, added an explicit ban on auto-merging draft PRs carrying `DO NOT AUTO-MERGE`, and removed duplicate freed-slot wording for net-negative byte length
- **Contract guard (`scripts/test_byworkflow_contracts.py`)** Verified closure heading invariants, high-signal friction handoff seam across `closure.md` and `manager/SKILL.md`, and the `DO NOT AUTO-MERGE` draft guard

## [0.114.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.113.0...byworkflow-0.114.0) (2026-12-15)

**Fresh execution context, pre-code red-team, targeted Red-First, and decoupled UI slices** — Hardened delivery quality with net-negative prompt length (-7.3 KB across the four edited files) and zero new human approval gates: added fresh execution context boundaries across PR/subsystem/compaction milestones, an upfront cross-model pre-code red-team for new subsystems or costly-to-reverse schemas, dedicated UI/experience slices decoupled from backend rounds, targeted Red-First tests for trust boundaries and cross-layer state journeys, and cross-family journey review for personal plugins or scripts touching credentials, login, billing guardrails, irreversible deletion, or cross-host execution.

### Improvements

- **Fresh context, pre-code red-team, and decoupled UI slices (`task-owner/SKILL.md`, `production.md`, `experience-design/SKILL.md`)** Kept user dialogue continuous in one `task-owner` while dispatching newly appended PRs, distinct subsystems, or post-compaction phases to a fresh execution context (preserving resume for same-scope uncompacted rework); placed a brief read-only cross-model pre-code red-team directly under `Topology` for any new subsystem, cross-host/multi-tool architecture, or costly-to-reverse schema/storage/naming contract; and separated human-facing UI, settings, and dashboard work into dedicated UI/experience slices closing with a real-render 5-second independent blind scan
- **Close personal-plugin risk exemption and require journey tracing (`evidence.md`)** Classified tools, plugins, and scripts touching credentials, login/auth flows, billing/quota guardrails, irreversible deletion, or cross-host execution as high-risk even in personal or single-user repositories, restricted reversible prose/rule exemptions to edits with no material permission/sandbox/approval/write-scope impact or deployment-required review, and required cross-family reviews to trace full end-to-end user journeys and cross-layer seams rather than static diff scans alone
- **Targeted Red-First for trust boundaries and state journeys (`code-production/SKILL.md`)** Required failing behavioral tests or real probes before implementing trust boundaries and cross-layer state journeys while keeping UI visuals, motion, and ordinary localized edits free from mechanical TDD and banning self-confirming mocks
- **Structural anchor contracts (`scripts/test_byworkflow_contracts.py`)** Verified `#fresh-execution-context` and `#pre-code-red-team` anchors and cross-file markdown links across `task-owner/SKILL.md`, `production.md`, and `experience-design/SKILL.md` without brittle prose-substring mirrors

## [0.113.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.112.0...byworkflow-0.113.0) (2026-12-15)

**Pillar-based task sizing and coupled state matrix** — Retired the static `3,000+` line-count heuristic in favor of sizing by independent verifiable pillars and state coupling, and added a single-source compact `state matrix` for coupled changes that surfaces missing combinations during planning, carries edge branches through Stage 2 dispatches, and feeds directly into real-runtime QA without adding approval gates or bureaucracy for isolated edits.

### Improvements

- **Pillar & coupling sizing (`production.md`, `manager/references/project.md`)** Retired the `3,000+` line-count heuristic and `small`-only grouping bias so self-contained single-surface changes stay cohesive at any size while multi-pillar or cross-layer work splits vertically by independently verifiable outcomes
- **Single-source coupled state matrix (`production.md#state-matrix`, `direction.md`, `qa/SKILL.md`)** Defined one authoritative `#state-matrix` contract for changes crossing coupled entries, actors, themes/layouts, user/legacy states, or async/failure boundaries (skipping isolated single-surface edits, zero extra approval gates), wired via thin pointers from Acceptance (`direction.md`), Stage 2 production slices (`production.md`), and real-runtime hard-state QA (`qa/SKILL.md`)
- **Structural link contract guard (`scripts/test_byworkflow_contracts.py`)** Extended relative markdown anchor validation to cover same-file `#fragment` links and added structural assertions verifying `3,000+` removal plus live `#state-matrix` links across `direction.md`, `production.md`, and `qa/SKILL.md`

## [0.112.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.111.0...byworkflow-0.112.0) (2026-12-12)

**Unified open-stage Grilling and dispatch Goal-lock boundary** — Merged initial derivation and design-tree Grilling into one convergence loop so user-initiated open tasks with unsettled goal, value, gameplay, or architecture premises Grill before Stage 1 or production code, while keeping pure blind visual comparisons and autonomous Manager pre-work direct to Stage 1 and explicitly separating process/model selection from a locked Goal.

### Improvements

- **Unified derivation + Grill convergence** Updated `grilling/SKILL.md`, `task-owner/SKILL.md`, and `task-owner/references/direction.md` so Round 2 derivation and design-tree Grill run as one loop until the frontier empties, never treating a process-route or model choice as locking an open Goal
- **Open-stage routing & post-Grill Stage 1 handoff** Updated `experience-design/SKILL.md`, `task-owner/references/review-presentation.md`, `task-owner/references/production.md`, and `agents/worker.md` to route open tasks by openness (unsettled goal/value/gameplay/architecture Grills first; pure blind visual compares and autonomous pre-work enter Stage 1 directly via 4 raw slots; post-Grill Stage 1 attaches a concise 1-page Grill direction summary with zero aesthetic recipes or restated rules)
- **Dispatch lock tags & autonomous pre-work boundary** Updated `manager/SKILL.md` and `manager/references/project.md` to require explicit `Goal: open (Grill first)` vs `Goal: locked` dispatch tags while preserving upfront-Grill-free local autonomous pre-work
- **Rule-seam regression guard** Added `scripts/test_byworkflow_contracts.py` to check open-stage Grill pointers, dispatch lock boundaries, Stage 1 packet modes, and internal markdown link/heading integrity across `plugins/byworkflow/`

## [0.111.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.110.0...byworkflow-0.111.0) (2026-12-12)

**Defaults, not ceilings, in execution** — Outside hard boundaries (user authority, write scope, safety/privacy, and project red lines), `task-owner` and `worker` now treat loaded methods and prompt details as defaults rather than ceilings, exercising full model capability and flagging any rule that actively degrades the outcome. Settled non-mechanical execution dispatches carry that brief reminder while keeping 4-slot open exploration packets, read-only/blind verification, and pure mechanical tasks untouched.

### Improvements

- **Settled-dispatch capability reminder** Added the safe full-capability reminder to `task-owner/references/production.md` for settled non-mechanical execution slices and linked it from `task-owner/references/direction.md` and `manager/SKILL.md`, with explicit exclusions for 4-slot open exploration/redesign packets, read-only/blind verification, and pure mechanical tasks
- **Role-level anti-straitjacket posture** Updated `task-owner/SKILL.md` and `agents/worker.md` so both owners and workers hold the defaults-not-ceilings posture natively without adding prose to 4-slot exploration packets
- **QA delegated depth without clock caps** Replaced the dated `fast and shallow` / `one to three minutes per persona` rule in `qa/references/delegating.md` with plan-matched depth and explicit harness-block reporting for driver failures
- **Single-source pruning and flexible slice order** Removed duplicated Stage 1 prose from `production.md` and `manager/references/project.md`, collapsed duplicated `reframe` steps in `direction.md` into a concise pointer, and softened the 5-class vertical-slice table from a fixed standard sequence into a risk-adaptable default guide

## [0.110.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.109.0...byworkflow-0.110.0) (2026-12-12)

**Craft-preserving Stage 1 mediums and Vision-first consumer framing** — Removed the prescription toward throwaway single-file HTML previews so Stage 1 candidates pick whichever lightweight real medium reaches leading finished-work craft, and sharpened `experience-design` to conceive brand and flagship consumer surfaces top-down from Vision rather than bottom-up feature tours.

### Improvements

- **Remove Stage 1 single-file HTML medium shackle** Replaced the `single-file, zero-dependency HTML interactive preview` prescription across `experience-design/SKILL.md`, `review-presentation.md`, `production.md`, `worker.md`, `manager/references/project.md`, and `manager/references/surplus-quota.md` with an outcome-based craft bar: standalone un-boxed fullscreen visuals in whichever lightweight real medium best demonstrates leading finished-work craft without degrading into low-fi sketches or downgraded 2D canvas, while keeping full-repo integration and production hardening in Stage 2
- **Top-down Vision framing for flagship consumer surfaces** Updated `experience-design/SKILL.md` to distinguish brand, onboarding, world-building, and flagship consumer experiences (conceived top-down from the product Vision's core thesis and brand soul with real capabilities woven in, never bottom-up Feature Tours from current code menus) from operational tools and dashboards

## [0.109.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.108.0...byworkflow-0.109.0) (2026-12-12)

**Prose-free 4-slot raw packets and routing-driven Stage 1/2 design parallelism** — Open exploration and redesign dispatches drop freeform prose briefs and restated rules in favor of a fixed 4-slot raw packet, while Stage 1 visual alignment fans out across every family in the deployment's design routing and Stage 2 production builds default to a single track with zero duration caps.

### Improvements

- **4-slot raw packet for open exploration & redesigns** Replaced sender-written prose briefs and anti-anchoring boilerplate across `production.md`, `review-presentation.md`, `direction.md`, `experience-design`, `worker.md`, and `manager/references/project.md` with a fixed 4-slot raw packet (`VerbatimUserWords`, `HardBounds` for write/permission/env boundaries only, bare `Stage 1`/`Stage 2` label with zero restated rules, and `ReturnTo`), letting receivers read repo rules, Vision, brand, and surrounding product directly
- **Routing-driven multi-family Stage 1 & single-track Stage 2** Retired hardcoded two-family defaults across `review-presentation.md`, `production.md`, `experience-design`, and `manager/references/project.md` so Stage 1 dispatches every family declared by the deployment's design routing and Stage 2 production code runs single-track by default unless parallel code builds are explicitly requested
- **Zero duration caps** Removed the residual `in minutes` duration phrase from `review-presentation.md` so Stage 1 never trades quality for an arbitrary clock cap

## [0.108.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.107.1...byworkflow-0.108.0) (2026-12-12)

**Spoiler-free dispatches and sharper UI checks** — Blind reviews, cross-family reviews, and Stage 1 explorations now carry only the exact artifacts and primary authorities their class allows, preventing pre-filled defect tables, waiver framing, or IA checklists from skewing results.

### Improvements

- **Dispatch isolation** Separated packet boundaries in `production.md`, `evidence.md`, `runtimes.md`, `direction.md`, `delegating.md`, `walkthrough.md`, `manager/SKILL.md`, and `verifier.md` so blind scans run in a separate context from code review with only artifact paths, commit SHA, and raw authorities, while Stage 1 dispatches omit sender-authored IA outlines, control inventories, checklists, and templates
- **UI clutter blocking criteria** Folded fabricated decorative micro-copy, pseudo-technical parameter tags, and stacked redundant subtitles into the existing `clutter/noise` `BELOW BAR` definition in `experience-design` and `qa/references/walkthrough.md` without adding extra process gates or style blacklists
- **Interactive Stage 1 previews** Clarified `experience-design`, `review-presentation.md`, `production.md`, and `worker.md` so open directions involving multi-screen state transitions or micro-interaction damping/feel prefer a single-file, zero-dependency HTML interactive preview verified in a headless browser, skipping full-repo rebuilds

## [0.107.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.107.0...byworkflow-0.107.1) (2026-12-11)

**Outcome-based design dispatches** — Stage 1 ends when the visual direction is settled. Stage 2 slices deliver one independently verifiable outcome. Neither stage prescribes a duration.

## [0.107.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.106.1...byworkflow-0.107.0) (2026-12-11)

**Two-stage lightweight open exploration & anti-anchoring authority split** — Separated direction authorities (Vision, brand, and verbatim user request) from replaceable legacy code/UI in dispatches and codified a strict tiered two-stage contract for open exploration so macro visual direction locks in ~10 minutes before committing heavy production engineering.

### Improvements

- **Anti-anchoring authority separation (`production.md`, `direction.md`, `worker.md`)** Dispatches and handoffs now separate direction authorities (Vision, brand, product intent) from replaceable legacy code/UI, labeling legacy implementations strictly as disposable baseline or minimal interface contract rather than co-equal authority.
- **Tiered two-stage open exploration (`production.md`, `review-presentation.md`, `experience-design`, `worker.md`, `manager/references/project.md`)** Stage 1 (~10 min) delivers only the lightest standalone, un-boxed fullscreen visuals that test aesthetics, narrative, and spatial hierarchy (2–4 high-craft keyframe storyboards or an ultra-light interactive preview + core tradeoffs; single-scene stripped micro-prototype only when pure 3D/physics feel is genuinely unjudgeable from stills) while deferring full-repo compilation, multi-entry wiring, accessibility matrices, automated unit tests, and long scripted recordings to Stage 2; once direction locks (or for settled work, skipping Stage 1), Stage 2 runs full-speed in real code via bounded vertical slices to full craft and hardening.

## [0.106.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.106.0...byworkflow-0.106.1) (2026-12-10)

**Prevent orphaned headless browsers and child processes** — Tasks and bounded workers now keep temporary browser profiles inside per-run scratch and shut down every headless browser, dev server, simulator, or other child process they start (including on error) before closing, preventing leaked background processes from exhausting host memory and CPU.

### Bug Fixes

- **Task closure and scratch placement** Extended `task-owner/SKILL.md` so temporary browser profiles live inside task scratch and closure verifies every task-started simulator, headless browser, dev server, or other child process has exited
- **Worker slice teardown** Added teardown ownership to `agents/worker.md` so temporary files, browser profiles, and child processes started inside a bounded slice close on exit or error instead of outliving the slice

## [0.106.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.105.2...byworkflow-0.106.0) (2026-12-10)

**Unshackled design standards, clear-bound dispatches, end-state-first slicing, and prescriptive-bleed doc audits** — Removed aesthetic recipe checklists and duplicated style micro-rules across `byworkflow`, separated explicit round scope bounds from zero-pollution delegation, codified end-state-first alignment followed by bounded vertical slices across five work classes, added dispatched-worker role precedence in `task-owner`, and added prescriptive-bleed detection to `docs-audit`.

### Improvements

- **Dispatched-worker precedence & strict round scope** Added top-of-file role precedence in `task-owner/SKILL.md` so sessions spawned as bounded workers or verifiers (including orchestrator lead preambles) immediately adopt `worker`/`verifier` bounds instead of acting as `task-owner`; tightened `agents/worker.md` to stay strictly inside the round's write boundary and report out-of-scope debt instead of expanding across the repository.
- **Clear bounds without capability shackles** Updated `direction.md` (`Handoff`), `production.md` (`Directive`), and `manager/SKILL.md` to require explicit round outcomes, scope exclusions, completion criteria, verbatim user words, and non-discoverable anchors while forbidding method/aesthetic prescriptions, invented copy/control checklists, or restated project-global rules.
- **End-state-first alignment → bounded vertical slices** Updated `production.md` (`Multi-unit delivery`), `manager/references/project.md` (`Task sizing`), `experience-design/SKILL.md`, and `review-presentation.md` so open-ended features, games, and major redesigns align the full end-state outcome, user value, and necessary visuals before splitting code, then build in bounded sequential vertical slices (one independently verifiable outcome per slice across five work classes) without mechanical line-count shredding.
- **De-recipe'd standards & prescriptive-bleed doc auditing** Stripped aesthetic technique recipes and duplicated code/test checklists from `experience-design`, `qa/references/walkthrough.md`, `evidence.md`, `code-production`, `content-creator`, and `verifier.md`; added **Prescriptive bleed** (Tier-1 direction docs hardcoding UI control lists or Tier-2 snapshots masquerading as constraints) to `docs-audit/SKILL.md`.

## [0.105.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.105.1...byworkflow-0.105.2) (2026-12-10)

**Preserve late Pi sections under host prompt overrides** — Built-in Pi sections written after package extensions (such as `<codemode>` and `<mcp_servers>`) now also reach the model when a host wrapper forces the system prompt string.

### Bug Fixes

- **Pi role extension** Mirror sections added to `options.sections` after `before_agent_start` into `forceSystemPrompt` during the `context` hook before Pi projects the forced prompt, keeping normal structured runs unchanged

## [0.105.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.105.0...byworkflow-0.105.1) (2026-12-10)

**Reliable Pi role and rule delivery** — Pi sessions now preserve your active `task-owner` or `manager` role and cross-agent user rules even when an earlier host extension overrides the full system prompt.

### Bug Fixes

- **Pi role extension** Keep `<task_owner_role>` and `<manager_role>` delivered when a preceding `before_agent_start` handler sets `forceSystemPrompt`, without duplicating sections across turns or leaving stale role blocks behind
- **Pi user-rules extension** Reconcile `~/.agents/AGENTS.md` injection and deduplication against `forceSystemPrompt` as well as structured `options.sections`

## [0.105.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.104.1...byworkflow-0.105.0) (2026-12-09)

**Two-stage open-direction design selection** — Open-direction design exploration now separates fast visual and layout picking from implementation so you compare directions in minutes instead of waiting for competing interactive apps.

### Improvements

- **Open-direction candidates** Parallel model-family exploration now delivers 1–3 standalone static high-craft keyframe screens (pure visual composition and layout, omitting interactive state machines and pre-pick blind-scan ceremony) so macro aesthetic and layout directions settle quickly
- **Direct post-pick build** Ordinary UI moves straight from the chosen visual keyframes into real production code with full independent 5-second blind scan and journey QA before merge, reserving single-track playable grayboxes strictly for gameplay feel, 3D motion, or novel high-risk interaction loops
- **Manager & Worker alignment** Updated `experience-design`, `review-presentation.md`, `worker.md`, and `manager` pre-work guidance to match the two-stage flow without duplicating full interactive prototypes across losing candidates

## [0.104.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.104.0...byworkflow-0.104.1) (2026-12-08)

**Real-contract grounding for QA stand-ins** — Clarified `qa/SKILL.md` so any stand-in replacing a host, dependency, or environment grounds its inputs, defaults, and override precedence in the real target (preventing synthetic harnesses from masking real-layer defects) and observes the real layer directly whenever it is reachable.

## [0.104.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.103.0...byworkflow-0.104.0) (2026-12-08)

**Evidence-driven documentation and knowledge-base audits with a read-only entropy probe (`docs-audit`)** — Added a model-invoked `docs-audit` skill to `byworkflow` for auditing and tidying both versioned repository documentation and personal Markdown/wikilink knowledge bases without triggering speculative reorgs. Audit mode stays read-only by default and pairs with a bundled zero-dependency probe (`scripts/doc_signals.py`) that surfaces broken links, lingering `archived`/completed records, stale drafts, exact duplicates and title collisions, lagging `verified-at` commit pins, and unreferenced artifact directories in seconds while keeping quiet archives and personal notes untouched. Authorized cleanup loads `references/remediation.md` to execute reversible repairs directly under the target's own rules with clear undo paths, pausing only for irreversible deletions or human-owned commitments and approval gates.

## [0.103.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.102.1...byworkflow-0.103.0) (2026-12-08)

**Evidence-driven codebase health audits and targeted debt removal (`codebase-audit`)** — Added a model-invoked `codebase-audit` skill to `byworkflow` for auditing repositories and subsystems without triggering speculative rewrites. Audit mode runs read-only by default: it grounds in the repository's own standards and active branches, ranks candidate debt by deterministic signals (git churn × module load, dead surface, escape hatches, and guardrail blind spots), keeps stable boring code untouched, and delivers a decision-ready wave plan. Authorized cleanup loads `references/remediation.md` to pin behavior contracts first, check indirect blast radius, subtract before adding, prove equivalence and reader-load reduction, and encode recurring mechanical debt into shrink-only repository ratchets.

## [0.102.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.102.0...byworkflow-0.102.1) (2026-12-08)

**Intent-first advisory stress-testing in Direction** — Clarified `task-owner/references/direction.md` Frontier admission so explicit value, taste, and finalized-wording choices settle directly, while untested solution, rule, or design drafts raised by the user enter the frontier with unpacked intent, authoritative domain-practice stress-testing, and stronger alternatives alongside the draft.

## [0.102.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.101.0...byworkflow-0.102.0) (2026-12-08)

**Outcome-oriented Design standard and broad prohibition cleanup** — Replaced the overly ascetic Design prohibitions with a positive, HCI- and visualization-grounded standard, removed repeated slogan duplication across skills/agents, and converted overly rigid blanket bans (zero `why` comments, blanket test bans, hard brief/quota caps, and one-size-fits-all blind scans on minor UI tweaks) to outcome-oriented judgment while preserving every true red line.

### Changes

- **Positive, craft-complete `experience-design` and bidirectional 5-second blind scan** Rewrote `experience-design/SKILL.md` and `qa/references/walkthrough.md` around high signal, effortless clarity, finished craft, complexity absorption (smart defaults, no host-duplicated controls, progressive disclosure), spatial depth and preattentive visual encoding before prose, and product-matched aesthetic tone—classifying both clutter/prose walls/redundant controls and flat, signifier-poor text+number collages as blocking `BELOW BAR`.
- **Single-source cleanup and outcome-oriented code/test/brief standards** Removed duplicated Design slogans from `code-production`, `evidence.md`, `worker.md`, and `verifier.md`; relaxed blanket zero-comment and test bans to allow brief `why` comments on non-obvious invariants/external constraints and behavior/invariant tests on complex logic (keeping the ban on boilerplate comments and self-confirming fake tests); removed rigid `~1 page`/`minimal` wordlists, `reframe` item quotas, and mandatory blind scans on minor localized UI edits (scaled to risk under P2).

## [0.101.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.100.0...byworkflow-0.101.0) (2026-12-08)

**Attention-first design standard, radical rule pruning, and 5-second blind visual QA** — Overhauled the design and visual QA pipeline from first principles around one unified highest standard: save human attention above all else (minimal words and charts, silent defaults instead of avoidable choices, restrained elegance, and view decoupled from backend schema).

### Changes

- **Lean `experience-design` skill** Cut `experience-design/SKILL.md` by ~75% and removed five over-prescriptive or textbook reference files (`web-craft.md`, `sources.md`, `research.md`, `states.md`, `platforms.md`), retaining only on-demand `red-lines.md`, `games.md`, and `language.md`. Removed the old prose-encouraging floor loophole and decoupled short UI labels from `content-creator` writing briefs.
- **Removed heavy choice-forcing design gates** Retired `task-owner/references/experience-gate.md` and `design-rounds.md`, consolidating open-direction parallel candidates and concrete review presentation into a concise `review-presentation.md` so settled surfaces deliver directly to finished craft without bouncing routine choices back to the user.
- **Fresh 5-second blind visual QA (`BELOW BAR` enforcement)** Updated `task-owner/references/evidence.md`, `qa/SKILL.md`, `qa/references/walkthrough.md`, and `agents/verifier.md` so human-facing surfaces require a fresh independent observer's 5-second blind scan on full-page renders, classifying prose walls, chart/card clutter, backend-field dumps, and avoidable user choices as blocking `BELOW BAR` defects rather than minor polish.

## [0.100.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.99.0...byworkflow-0.100.0) (2026-12-08)

**Quiet, plain-language human updates** — `manager` and `task-owner` now stay quiet unless you need to decide or act or a finished outcome is ready to use, writing short plain-language summaries with clickable links instead of repeating unchanged reminders or pasting commit SHAs, CI run IDs, test counts, internal codes, or quota logs into chat. Real risks, unknowns, unverified items, and undo steps stay visible in plain words while technical records remain behind links.

## [0.99.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.98.2...byworkflow-0.99.0) (2026-12-06)

**Ambitious step-change routes across every task** — Direction and parallel design exploration now actively challenge the tame ceiling alongside subtraction alternatives, pairing order-of-magnitude targets or first-principles rethinks (boldest on exploration, product features, and design) with hard invariants and falsifiable proof bars.

**Automatic skill discovery by default** — Removed the manual-only invocation lock from `reframe` (`disable-model-invocation: true` and `allow_implicit_invocation: false`) so agents invoke it automatically before decomposing unfamiliar or multi-dimension work, and updated `writing-for-agents` so skills stay model-invoked by default instead of pushing command recall onto the user.

## [0.98.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.98.1...byworkflow-0.98.2) (2026-12-05)

**One conversation through delivery** — A project task can investigate an open goal, ask you to confirm it in that conversation, and deliver the result there. Its manager receives one line with the outcome, a link and anything it needs to take over.

## [0.98.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.98.0...byworkflow-0.98.1) (2026-12-04)

**Project diagnosis stays with one owner.** The task investigating a request now asks you to confirm its goal directly and carries it through delivery. Managers collect read-only findings for their own synthesis or when a task cannot reach you.

## [0.98.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.97.2...byworkflow-0.98.0) (2026-12-04)

**On-demand domain reframing** — Invoke `/reframe` whenever you start an unfamiliar or multi-dimension design, gameplay, or architecture topic to get 8–12 impact-ranked expert terms backed by verified links, 2–3 neighboring-field analogies with explicit break points, unmentioned critical dimensions, and a rewritten brief. The skill stays explicit-invocation-only (`disable-model-invocation: true` and `allow_implicit_invocation: false`) so it adds zero always-loaded context overhead.

### Improvements

- **Direction** Upgraded `Practitioner's bar` in `task-owner/references/direction.md` to align with the four-step reframing method—disambiguating problem forks by observable sign, verifying real-world domain references directly, testing where neighboring-field analogies break, and rewriting the brief in sharper terms before splitting into delivery units

## [0.97.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.97.1...byworkflow-0.97.2) (2026-12-04)

**Zero-leak session provenance** — When recording producer or review session provenance in a pull request or commit, `task-owner` now uses an opaque ref (such as `Provenance: <runtime> (<model-family>) · ref:<opaque-id>`) and never pastes private hostnames, local filesystem paths, or internal deep links carrying environment UUIDs.

## [0.97.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.97.0...byworkflow-0.97.1) (2026-12-02)

**Keep a 5% weekly reserve** — Managers can use the included weekly allowance for surplus work until usage reaches 95%. Paid extra credits stay untouched.

## [0.97.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.96.1...byworkflow-0.97.0) (2026-12-02)

**Leaner always-loaded `manager` and `task-owner` skills** — Moved detailed exploratory pre-work mechanics and freed-slot refill steps from `manager/SKILL.md` into `manager/references/project.md` and deduplicated repeated closure, code-style, and handoff prose across `manager/SKILL.md` and `task-owner/SKILL.md`, cutting always-loaded prompt footprint significantly so nested Manager workspaces stay well under host byte and token limits without dropping any policy or red line.

## [0.96.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.96.0...byworkflow-0.96.1) (2026-12-02)

**Preserve full visibility floor and open visual-only comparisons** — Restored full audience visibility (`who can see what, and how to change it`) in `experience-design` Step 3 (expressed through live state or controls while keeping storage, backup exclusion, logout cleanup, and silent non-notification in silent behavior) and aligned `task-owner/references/experience-gate.md` so `visual-only` requests with open direction or explicit comparison also run independent parallel standalone candidates.

## [0.96.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.95.0...byworkflow-0.96.0) (2026-12-02)

**Lean four-part handoffs and unshackled direct delivery** — Pruned accumulated handoff ceremony, duplicated rubric prose, and over-prescriptive design constraints across `task-owner`, `manager`, `experience-design`, `code-production`, `qa`, `worker`, and `verifier` so agents reach their full capability directly without pre-scripted implementation steps or boxed comparison packs.

### Improvements

- **Unified four-part handoff contract** Slimmed `task-owner/references/production.md`, `task-owner/references/direction.md`, and `manager/SKILL.md` to a concise one-page shape across all task types (outcome & why, user-settled decisions & hard risks, non-discoverable context & write boundary, behavioral judge & return), forbidding pre-scripted implementation steps, `minimal` narrowing, and restated repository rules or runbooks
- **Direct delivery vs independent parallel design comparison** Replaced mandatory two-stage sandboxing and single-agent 2–3 option comparison packs in `experience-design`, `task-owner/references/design-rounds.md`, `task-owner/references/experience-gate.md`, `manager`, and `worker` with direct full-craft delivery when direction is settled and independent parallel full-artifact candidates (default two model families, each delivering one standalone un-boxed artifact) when visual or interaction direction is open or comparison is requested
- **Silent privacy behavior and single-source rubric** Clarified in `experience-design` Step 3 that routine opt-in presence, silent non-notification on decline, and storage/backup hygiene live in silent behavior rather than printed UI captions, loosened `web-craft.md` `Operate and Read` wording for subject-rooted tactile clarity, and deduplicated repeated `Highest-standard bar` / verdict / round-cap prose across `task-owner`, `code-production`, `qa`, `worker`, and `verifier` into pointers to `task-owner/references/evidence.md#highest-standard-bar`

## [0.95.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.94.1...byworkflow-0.95.0) (2026-12-02)

**AI evals and prompt auditing** — You now have a model- and runtime-agnostic `ai-evals` skill for building, auditing, and iteratively improving AI/LLM evaluation suites without overfitting or grader drift. It enforces a 5-axis pre-climb audit (task hygiene, isolated harness, single-run metric capture, deterministic-first grading, and sensitivity/ceiling checks), explicit human sign-off on cases and pilot grades before paid runs, strict train/held-out-test separation, capability-vs-regression suite graduation, single-variable iteration with plateau root-cause triage, and human diff review whenever a round touches the eval harness or grader.

### Improvements

- **Writing for agents** Added an on-demand `references/prompt-audit.md` guide linked from `Pruning` (zero always-loaded context cost) covering `git blame` provenance checks, separating obsolete model workarounds from load-bearing context with empty-diff validity, strict untrusted-data boundaries, and two-artifact output (audit report plus proposed diff) with hypothesis verification

## [0.94.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.94.0...byworkflow-0.94.1) (2026-11-30)

**Smaller video QA runs** — Task scratch goes to the machine’s managed scratch directory. Video QA keeps the measurements and frames that support its verdict and clears intermediate frame dumps.

## [0.94.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.93.0...byworkflow-0.94.0) (2026-11-29)

**Expiring weekly quota counts as surplus** — Paid weekly allowance no longer resets unused just because it sits below the `>50%` surplus threshold. When a fresh quota reading shows a paid plan is within 24 hours of its weekly reset, still below 90% weekly usage, and its session window is not throttled, your Manager treats that plan as in surplus: it may scale up to 4–5 concurrent tracks and routes self-selected work to that plan's models first. The 90% weekly stop, the active-task cap, goal-anchored work selection, and the adoption-vs-discard quality brake all still apply.

## [0.93.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.92.0...byworkflow-0.93.0) (2026-11-29)

**Always-loaded followup closure** — Task owners now sweep for out-of-scope defects, unmet-bar or blocked items, recurring process friction, and later-real-use observations directly inside their core closure contract rather than relying on an on-demand reference file. Mandate-covered followups and observations route silently to your Manager, project queue, or observation record with zero placeholder filler, so your report surfaces only decisions that need you.

### Improvements

- **Closure reference** Slimmed repetition in `task-owner/references/closure.md` while keeping architecture-impact checks, five-route disposition, the process-delta evidence bar, and conditional micro-retros
- **Manager** Inspects silently handed-off followups and post-merge observations in task-owner closure receipts before settling a task or refilling freed slots, keeping mandate-covered items out of your Decisions

## [0.92.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.91.0...byworkflow-0.92.0) (2026-11-28)

**Vertical craft milestones for complex features** — Once Stage 1 exploration settles direction in `experience-design`, engineering integration no longer collapses into one monolithic pull request: `task-owner` and `manager` now break complex multi-dimension features and games into focused vertical craft milestones (1–2 pillars per milestone). Your Manager (when deployed) or task owner derives a lightweight, transient unit dependency map autonomously—sequencing riskiest unknowns and verification baselines first, running independent branches in parallel, verifying each unit against the real product before advancing, and keeping the feature open until every committed experience milestone closes.

**Pre-decomposition reframing for craft coverage** — `task-owner`'s `Practitioner's bar` now reframes unfamiliar or multi-dimension features before splitting them, naming real problem forks, aligning on domain-expert concepts, and assigning every unmentioned experience pillar (core loop, onboarding, motion/audio/haptics, themes, progression/return hooks, and edge recovery) to a planned delivery unit or explicit exclusion so nothing gets silently dropped.

**Worker gate ceiling** — `worker` now treats the kickoff directive's Acceptance and highest-standard bar as the whole bar, adding no self-invented checks, gates, sign-offs, or extra review rounds above it and blocking only on failing in-scope checks at the current head or real user-facing defects rather than pre-existing base issues.

## [0.91.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.90.0...byworkflow-0.91.0) (2026-11-27)

**Proactive Manager dispatch and refill** — Your Manager now keeps parallel tracks moving automatically instead of stalling between completions or freezing ahead of user decisions. When high-value goal work awaits your sign-off, your Manager can dispatch reversible isolated-worktree prototypes, spikes, option packs, or deep research on local branches and bring concrete previews to your thread while keeping merge, ship, and external effects gated on your approval.

**Parallel epic decomposition and freed-slot refill** — Large approved epics and multi-surface goals now split into non-conflicting parallel tracks in `manager/references/project.md` while keeping tightly coupled changes grouped. Whenever a dispatched task finishes and frees a slot, your Manager immediately checks goals, backlog, and quota to dispatch the next high-value item before going idle, with zero polling.

**Auto-consumed quota surplus with quality brake** — Fresh runtime quota readings now drive concurrency targets automatically—steady 2–3 tracks during healthy operation and up to 4–5 tracks whenever an active paid pool has `>50%` weekly quota remaining (or a deployment-configured surplus threshold) or on manual surplus calls, throttling back as quota tightens. Weekly reports pair autonomous dispatch counts with adoption/merge rate against discard rate, and consecutive discards automatically throttle exploratory concurrency back so free slots never fill with noise.

## [0.90.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.89.0...byworkflow-0.90.0) (2026-11-25)

**Bounded QA rounds, blocking-vs-nitpick filter, and unambiguous single-round review** — Updated `task-owner` (`SKILL.md`, `references/evidence.md`, `references/production.md`), `qa` (`SKILL.md`, `references/report.md`, `references/walkthrough.md`), `verifier`, `worker`, and `experience-design` to eliminate open-ended QA loops and nitpick churn while preserving high delivery quality. `Highest-standard bar` now applies a nitpick filter so only material or blocking defects (`critical`/`high`) mark a dimension `BELOW BAR`, whereas minor polish items pass as `MEETS BAR` with non-blocking notes and never open another round. QA is bounded to 2 rounds by default (Round 1 full journey, batched blocking repairs, then Round 2 targeted re-check of affected paths instead of repeating full walkthroughs; escalate to the user if blockers remain, with a hard-capped Round 3 permitted only for a real functional failure with a newly identified root cause). Independent review stays strictly one round with no re-review, and producer self-critique converges once substantive gaps are closed or further polish yields no material gain.

## [0.89.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.88.0...byworkflow-0.89.0) (2026-11-25)

**Two-stage open-design model and growing brand sensory worlds** — Split open design work in `experience-design`, `experience-design/references/web-craft.md`, `task-owner/references/experience-gate.md`, and `task-owner/references/evidence.md` into two clean stages: Stage 1 runs clean-sandbox creative exploration from a concise Soul Brief (Vision, brand ethos, official mark, red lines, and functional/data needs) before loading repo compliance manuals, token tables, or CI scripts, requiring existing sensory world evolution plus at least one brand-new sensory world derived freshly from Vision and Brand with strict text restraint; Stage 2 wires the chosen direction(s) into real code, extends stale specs/tokens to fit approved designs, and demotes automated pattern scanners to an objective legibility floor while requiring full-page captures across every band and route for visual acceptance.

## [0.88.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.87.0...byworkflow-0.88.0) (2026-11-25)

**All-dimensions highest-standard contract in production, QA, and verification** — Established a single canonical `Highest-standard bar` in `task-owner/references/evidence.md` and referenced it across `task-owner`, `production.md`, `worker`, `verifier`, `qa`, `qa/references/report.md`, `code-production`, and `experience-design`: never trade quality for delivery speed, define and meet every applicable core and domain dimension upfront with no omission (including adherence to locked intent and authorities), and conclude every QA pass and independent review with an explicit per-dimension verdict (`MEETS BAR`, `BELOW BAR`, `UNVERIFIED`, or `N/A`). Clarified that producers and task owners iterate across rounds until every applicable dimension reaches `MEETS BAR`, while read-only reviewers and QA return findings honestly for the task owner to settle and repair.

## [0.87.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.86.0...byworkflow-0.87.0) (2026-11-25)

**Web and UI craft reference in `experience-design`** — Added an on-demand design-engineering reference (`references/web-craft.md`, zero always-loaded context cost) wired from `experience-design`, `code-production`, and `qa`, covering surface modes (Persuade/Experience vs Operate/Read), color strategy before color picking, anti-template visual calibration, frequency-based motion rules (zero animation on high-frequency and keyboard actions, compositor-only properties), runtime/typography hygiene (SSR frame-0 chrome state, client-side soft navigation, static font caching within auth boundaries, `text-balance`/`tabular-nums`/`dvh`, and accessible primitives), optional deterministic render-state visual diagnostics (`bunx impeccable detect <url>`), and a zero-config target-role fallback in `qa/references/walkthrough.md` for projects without a persona library.

## [0.86.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.85.2...byworkflow-0.86.0) (2026-11-25)

**Rebuild substandard foundations, preserve full dispatch goals, and run multi-round end-to-end QA** — Elevated quality from end-of-pass critique to implementation and dispatch defaults across `task-owner`, `code-production`, `manager`, `worker`, and `qa`. Producers now bring substandard foundations up to a leading-finished-work bar—rewriting cleanly when needed and reporting expanded reversible scope after—rather than patching over broken code, while `worker` surfaces out-of-boundary substandard foundations immediately. Directives and handoffs preserve the full Goal without narrowing it or locking legacy compromises into patch constraints. Human-facing interactive surfaces now require full-journey end-to-end QA (continuous interactions, transitions, and real-use feel, not static snapshots alone) with multiple repair-and-QA rounds whenever needed until the full experience passes, and fresh multi-persona walkthroughs now cover major interface or interaction redesigns and run observers concurrently in separate fresh contexts on headless isolated carriers.

## [0.85.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.85.1...byworkflow-0.85.2) (2026-11-24)

**Model-ceiling quality baseline in `task-owner`** — Replaced the vague "leading practitioner" line with a concrete delivery baseline: benchmark Acceptance against a leading finished work rather than merely improving on the current state, treat passing engineering checks as the floor rather than completion, and run one peer-level critique pass on the real rendered or running output to fix obvious roughness, duplication, or awkwardness before handoff.

## [0.85.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.85.0...byworkflow-0.85.1) (2026-11-24)

**Review before final behavioral QA and real sign-in observation** — Resolved a contradiction in `task-owner`'s `repo-integration.md` where review-repair guidance said to rerun only deterministic checks even when repairs altered runtime behavior. Changes requiring independent code review now run review after fast unit/type/build checks and settle review findings before running final-state behavioral QA or E2E once on the settled head, and any post-review repair re-observes every invalidated deterministic check and behavioral predicate without a second review round. `qa` also clarifies that pre-seeded sessions or cookies prove only post-login surfaces, never the sign-in flow itself.

## [0.85.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.84.0...byworkflow-0.85.0) (2026-11-24)

**Behavioral delivery acceptance** — Every task and handoff now defines Acceptance as observable real-world behavior rather than engineering proxies like green CI, unit tests, builds, or wiring, including for infrastructure, CI, and dependency changes. Delivery closes at the earliest real layer that exhibits the behavior—locally before merge when local runtime suffices, or on the live/deployed target or distributed build by default when the behavior depends on deployed environment, bindings, secrets, external vendors, or a distributed build. When a required behavior is objectively unreachable by agents, delivery closes as a clearly labeled staged handoff leading with the unverified behavior and its next owner rather than claiming completion.

**Zero explanatory comments and no self-confirming tests** — `code-production` now applies to every code change in `task-owner` and enforces zero explanatory, section, "why", or "do not remove" comments in source code (keeping only compiler/tooling directives and legal headers). Self-confirming fake external-protocol mocks, constant/copy/roster mirrors, and mock-call-only tests are explicitly banned across all repositories and flagged for deletion by `verifier`.

### Improvements

- **Role loading** Aligned `production.md` and `runtimes.md` with deployment runtime bindings so hosts that require an explicit role-loading opener no longer conflict with directive-opening rules or duplicate charter text

## [0.84.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.83.0...byworkflow-0.84.0) (2026-11-23)

**Keep Manager threads idle** — Your Manager now stays free to accept new commands instead of blocking its turn on multi-step investigations. Single-step local reads, dispatches, summaries, and lightweight judgments remain in the Manager thread, while multi-step fact-finding, diagnostics, and sibling checks—even during discussion or before direction settles—run in async read-only research children that wake the Manager to synthesize and reply.

## [0.83.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.82.2...byworkflow-0.83.0) (2026-11-22)

**Owned post-merge observations** — Unverified post-merge observations no longer die in closed pull requests. Task owners now record the baseline alongside refuting and exit conditions and hand each observation to the project's Manager in the delivery report; the Manager checks reported paired metrics against the baseline immediately and arms one bounded post-merge check or follow-up until real-use evidence confirms the gain or triggers repair or revert.

**Safer structural removals and handoffs** — Handoffs that remove or replace an existing mechanism now enumerate every responsibility it carried—marking each as explicitly dropped by you or carried by the new design—and keep user-locked decisions strictly distinct from dispatcher-proposed steps. Managers state outcome invariants rather than locking unverified deletion lists, and verifiers now check both sides of a supersession: that the old competitor is gone, no hidden responsibility was silently dropped, and dispatcher-derived steps do not regress the locked Goal outcome.

## [0.82.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.82.1...byworkflow-0.82.2) (2026-11-22)

**Inherit active parent-period goals** — When a shorter period's goals are empty or stale, your Manager now inherits the nearest active parent-period goal so self-selected work keeps moving, names that goal on the task, and notes the empty layer in its report. New self-selected derivation pauses for closures and queued work alone only when no active goal exists at any period layer.

## [0.82.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.82.0...byworkflow-0.82.1) (2026-11-21)

**Real-run evidence for rule and SOP edits** — `task-owner`'s governed-changes reference now specifies that rule and SOP updates are proven by one real run—or a differential replay against prior input with every output delta explained—rather than by static text or link checks alone, recording a follow-up observation whenever only a later run can supply that evidence.

## [0.82.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.81.0...byworkflow-0.82.0) (2026-11-21)

**Unattended roundtables for routines** — You can now run `roundtable` inside scheduled
routines and Manager workflows without interactive pauses. Unattended runs use the
caller's fixed packet and sources, automatically exclude public-search Seats when private
material is present, skip straight to Host synthesis, and continue cleanly whenever at
least two real model families answer.

**Host-native Seats and dynamic routing** — `roundtable` now supports host-native
read-only child dispatch as a first-class Seat route alongside native and CLI one-shot
runs, resolves each Seat's model and effort dynamically from your deployment's model
routing table, and lets routines and Managers invoke the skill directly across hosts.

## [0.81.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.80.0...byworkflow-0.81.0) (2026-11-21)

**Tasks close on merge** — Pre-merge verification and QA now close ordinary tasks once
their pull request merges, without waiting on post-merge deployment or per-PR queued QA.
Deployed-build QA stays available for release candidates and tasks whose Acceptance
explicitly requires a deployed observation, and defects found later on a deployed build
open their own defect task instead of holding closed tasks open.

## [0.80.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.79.0...byworkflow-0.80.0) (2026-11-18)

**Questions go straight to whoever decides** — A task owner settles what its handoff covers,
sends its Manager only what the Manager's mandate covers, and asks you itself, in its own
conversation, what only you can decide, wherever your runtime lets you reach it. A Manager
sends a question that is yours back to the task to ask you, instead of relaying it.

**Checkpoints asked once, before the work starts** — Whoever sends a handoff first dry-runs
the landing and asks you every checkpoint it can foresee in one round, skipping categories
your deployment makes default-on; the task then runs to closure on that authority with no
gates added on the way.

**One report, from the task that did the work** — A task owner carries its task through
closure, deployment, QA and the task record included, also when a Manager dispatched it. Its
final message is the one report to you; the Manager gets a copy that asks nothing of it, and
speaks up only for a problem or an action you owe. The Manager keeps released, abandoned or
stuck work and coordination across tasks, and its own reports link a result a task already
reported instead of restating it.

## [0.79.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.78.0...byworkflow-0.79.0) (2026-11-17)

**Projects move without waiting on you** — A Manager can start self-selected work at a daily
start your deployment schedules, beside events and freed slots; the start picks work and adds
no monitoring. Before it starts such work it records which of your current goals the work moves
and why it beats the next candidate, and its weekly report lists that work with each reason and
outcome, so a choice you overturn corrects the next ranking. With no current goals, or stale
ones, it only finishes and runs queued work and asks you to set goals.

**Unanswered questions expire** — Once your project's wait passes, a question whose recommended
action is reversible goes ahead on the recommendation, and any other is withdrawn after the
longer wait with its reason, for you to reopen. A category of decision your deployment makes
default-on is carried out without asking and listed with its undo in the next report.

## [0.78.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.77.0...byworkflow-0.78.0) (2026-11-16)

**Pi takes the project's role** — The Pi extension that loads a session role now reads the
working directory's `.claude/settings.json`: when its `agent` names `manager`, a Pi run
there gets the Manager role instead of the task-owner role, so a project that sets its
role once gets the same role on Claude Code and on Pi. Any other value, or no setting,
keeps the task-owner default.

**The task owner commissions its own judge** — A high-risk change's independent judge from
another model family is commissioned by the task owner that holds the change, also when a
Manager dispatched it; the change no longer stops and returns to the Manager for its review.
The Manager still holds the delivered result afterwards.

## [0.77.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.76.1...byworkflow-0.77.0) (2026-11-14)

**The Manager hands settled work to a task owner** — Once a task's direction is settled and
execution can start, the Manager dispatches it to a new task owner, code or not, on the model
the deployment's routing gives that kind of work. It does the work itself only when a handoff
would cost more than the work and doing it keeps the thread free for the user, such as a quick
edit or check finished within the turn; its own records, judgments and reports stay its own.

## [0.76.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.76.0...byworkflow-0.76.1) (2026-11-13)

**A rule change carries its dependants with it** — When a change supersedes or
contradicts other current text (plugin files, deployment rules and bindings, scripts,
sibling project entries), updating that text in the same change is now part of the
outcome every rule-class change checks itself against, not a step further down the
reference.

**Refused means refused** — A blocker someone decided (an off-limits file, withheld
access, a refused permission, a guardrail) stays in place even when it shows up as a tool
error. The task owner finishes the work that does not need it and reports the rest
blocked, instead of looking for another route to the same effect.

**Producer and judge read the same rules again** — The verifier now rebuilds the
simplest change set that serves the Intent within its scope allowance, as code
production does, instead of the smallest one, so authorized adjacent fixes are no longer
flagged. It judges tests by the rules the producer worked to, and judges user-visible
departures by the Product decision gate's invariants, which workers and code production
now point to instead of restating. Workers reach the shared-checkout guard directly, and
polishing rounds are observed by someone without the producer's reasoning.

**Manager fixes** — A Manager's start conditions now include when the deployment lets
the session start work, a freed slot under the standing mandate, and code work it does
not do itself. Surplus quota starts from your message alone and takes a usage reading
before each dispatch and when each result returns, so its 90% stop can fire. Finished
sessions' worktrees are confirmed gone, leaving host-provided ones to their host.

**Smaller corrections** — QA labels walkthrough findings; the global-rules excerpt names
the sections that exist; the merge-only boundary for Manager-dispatched tasks is stated
once; placement follows who acts on a rule; `pr_wait.py` reports a malformed pull-request
reference at once instead of retrying it for a minute.

## [0.76.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.75.0...byworkflow-0.76.0) (2026-11-11)

**A Manager holds the project's outcome** — A Manager now reads as the owner of its
project's outcome, not of its queue. It knows where the project stands against that
outcome, its Vision and your current goals, and judges what would move it most. When a
slot frees it starts that work: closures and failed automation first, then queued work
and work it derives itself, in the order it judges, saying in its report where it left
the priority you last accepted. Work inside the mandate starts without asking; work
outside it comes to you as a recommendation in the next report, which now ends with what
the Manager recommends next and why. The mandate, the ask-up list and every limit are
unchanged.

**A task owner owns the result** — A task owner now opens on the outcome you need, which
can differ from the request: it reads the live facts, challenges a premise they
contradict, recommends the better route and sets Acceptance where a leading practitioner
would. What it finds on the way it acts on inside the confirmed Scope and your allowance,
and brings the rest back as a recommendation ready to decide. Before the Goal is
confirmed it investigates, probes and prepares; only changes wait.

## [0.75.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.74.2...byworkflow-0.75.0) (2026-11-10)

**Work runs through ordinary obstacles** — A task owner and a Manager now tell an ordinary
obstacle (an error, a timeout, a failing tool, a red check, a session that ended early)
from a blocker someone decided. They diagnose and work through the first, leave the second
in place and report it, and do the next part where they would have offered to continue.

**The task owner shapes what it delivers** — In work that is your own, the owner merges
what its change would otherwise duplicate and repairs the defects it meets in what it
touches, naming each in the report. In a team's repository it holds to that repository's
rules and routes what it finds as followups.

**Reports read on their own** — Final reports and Manager reports are written for a reader
who saw none of the session: the conclusion and any decision you owe come first, and each
sentence stands without the session's context.

### Bug Fixes

- **Roundtable** A Seat is recorded as failed only after the retries worth making

## [0.74.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.74.1...byworkflow-0.74.2) (2026-11-10)

### Bug Fixes

- **Surplus quota** Your request to use a mostly unused paid plan starts the run without a reset-time requirement; it stops at 90% used, or finishes only its initial work selection if usage is unavailable

## [0.74.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.74.0...byworkflow-0.74.1) (2026-11-10)

### Bug Fixes

- **Completion** Refused required actions leave the Goal incomplete; Manager-dispatched non-repository work returns its completed artifact and evidence
- **Managers** Small work can be delivered directly on the permitted writer route; dispatched high-risk reviews are commissioned by the Manager and settled by the task owner
- **QA** Walkthrough evidence is reusable only after a fresh walkthrough of the same flow and build
- **Verification** Exact clean candidates respect host-owned worktree branches and cleanup
- **PR waits** Deadlines take precedence over late query results, and queries run within the remaining wait budget

## [0.74.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.73.0...byworkflow-0.74.0) (2026-11-10)

**Put surplus quota to work** — Tell your Manager a paid plan resets soon with much of
its quota unused to start useful project work on that plan's models. The run stops at
90% used or the reset, preserves other plans' allowance, and reports the results once.

## [0.73.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.72.0...byworkflow-0.73.0) (2026-11-09)

**Rule changes hold to full capability** — Governed changes now name the outcome every
rule, default or definition change must reach: each constraint it adds or keeps carries
the user's decision or guards a concrete risk, and nothing in it holds the model below
its full capability.

**The user's remaining caps are settled** — Shared standards stay shared while loading a
named skill becomes optional; the direction invariant applies only where the user
reserved the pick of a reviewed object; the owner sizes pull requests; verifier findings
carry evidence the owner can check (a command for code, location and reasoning for prose
and design); the verifier's Gate line is retired; review pages and reports carry what the
user needs to judge each decision.

### Improvements

- **Design and code** Usage-first interface design is a method the agent may choose, not a required order
- **QA** The five simulated-user behaviours are a reference QA picks from
- **Closure** Researching how others handle an observed problem is welcome; only structure for unobserved problems stays out

## [0.72.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.71.3...byworkflow-0.72.0) (2026-11-09)

**Directives state the result, not the method** — A directive now opens with the result
its slice must deliver, why it matters and who judges it, then gives the facts the
receiver cannot find. Method, tools, format, length, depth, structure, the skills to use
and the shape of the result stay with the receiver; a constraint enters only when it
carries the user's decision, quoted with its source, or guards a named risk. Every
directive asks the receiver to trust its ability and deliver beyond what the user expects.

**Agents work without hidden caps** — Fixed counts ("1–3 outcomes", "two or three
versions", "five rounds", "3–5 hypotheses"), "smallest change" wording, light-change
ceilings and fixed report shapes are gone across task ownership, design rounds, the
experience gate, the worker and verifier, code production, QA, debugging, writing and
the roundtable. Workers and verifiers may start their own sub-agents within their
boundary, workers build prototypes whenever they make the review object better, and QA
decides depth and which automated suites run.

**Design starts from the product, not the current screen** — Experience design now
derives the experience from the project's authorities and the person's job, and uses the
current experience to test that derivation. Familiar interactions stay familiar while the
look, motion and signature components are the product's own.

### Improvements

- **Writing for agents** Documents are built from outcomes and reference; ordered steps stay only where the order is the user's decision or guards a risk
- **Code production** Scope follows the user's scope allowance, so an adjacent bug or improvement can be fixed in the same change and reported
- **Verifier** History, sources and skills are read as far as the judgment needs; the report keeps the machine-read `Gate:` and `Verdict:` lines and frees the rest

## [0.71.3](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.71.2...byworkflow-0.71.3) (2026-11-08)

### Bug Fixes

- **Rule changes** A changed rule, skill or agent definition no longer has to stay as short as before; it still repeats nothing another file states and leads with its key requirement

## [0.71.2](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.71.1...byworkflow-0.71.2) (2026-11-08)

### Bug Fixes

- **Managers** Sessions a Manager starts take the role their work needs rather than inheriting the Manager role by default

## [0.71.1](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.71.0...byworkflow-0.71.1) (2026-11-08)

### Improvements

- **Managers** Small work can stay with the Manager; follow-ups and rework return to the session that did the work while it can continue
- **Session cleanup** Managers end sessions they started after reading their results and completing follow-ups, remove their worktrees, and keep them reachable for later follow-up; user-started sessions stay open
- **Task ownership** Manager-dispatched tasks report the merge SHA and unobserved Acceptance items at merge; the Manager owns post-merge checks and closure

## [0.71.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.70.0...byworkflow-0.71.0) (2026-11-08)

**Fresh eyes polish every new screen** — Each polishing round now starts with a new
walkthrough on the real build: two or three simulated people with a real goal and
one reviewer, none of whom saw how the work was made. Each finding names its place
and a fix, and is reproduced before anyone changes the design. Picking among
candidates, taste and style stay with their owner.

**QA chooses its own automated suites** — QA decides which automated suites run and
when. A device farm with a quota spends it on release candidates first, and a
flow already walked before merge is not walked again after deployment.

## [0.70.0](https://github.com/byheaven/byheaven-skills/compare/byworkflow-0.69.0...byworkflow-0.70.0) (2026-11-07)

**The Manager skill holds the whole role** — Authority, limits, what happens after a
merge and how tasks close now live in the skill, so a Manager needs no separate role
file. A deployment supplies only its project, peers, mandate and any different cap;
without one, a Manager follows five active tasks per project.

**All code goes to its own owner** — Every code task, a bug fix included, now goes to
a `task-owner` session that writes, verifies, merges and releases its claim. A
high-risk change stops before merge for one fresh judge from another model family,
and the same owner settles the findings and merges.

## [0.69.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.68.2...byworkflow-0.69.0) (2026-11-06)

**Renamed to byworkflow, with one definition per role** — The plugin is now
`byworkflow`; reinstall it as `byworkflow@byheaven-skills` and remove `manager`. The
task owner role now lives in the `task-owner` skill and no longer as an agent, so
the same text serves every host. A Claude Code session loads it by linking
`~/.claude/agents/task-owner.md` to the skill.

**Manager drives without producing** — A Manager now selects work, dispatches it,
follows it and closes it. Work the user will discuss goes to a session that owns it;
bounded work with settled Acceptance, such as a bug fix, goes to a worker the Manager
accepts itself.

**One worker** — `code-worker`, `designer` and `knowledge-worker` are now one `worker`
agent whose definition holds the worker's boundaries in its own prompt, with the
differences per kind of slice as sections of it.

## [0.68.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.68.1...manager-0.68.2) (2026-11-05)

**Simulators get shut down** — A task now shuts down the simulators it booted when
it finishes, and so does a QA run. Booted simulators were the largest memory use
observed on a machine running parallel agents, and nothing turned them off.

## [0.68.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.68.0...manager-0.68.1) (2026-11-05)

**Finished worktrees get reclaimed** — Work in a worktree your host created now
stays on the branch the host gave it, with one PR per worktree, and a review moves
that branch to the PR head instead of detaching. A host's automatic cleanup skips
any worktree whose branch has changed, so switching branches used to leave merged
work on disk until someone removed it by hand.

## [0.68.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.67.0...manager-0.68.0) (2026-11-05)

**QA for any change, in any project** — A new `qa` skill tells an agent how to
test a feature, page, flow or fix on the real build: pin what is actually
deployed, plan items from Acceptance and the touched features, cover the hard
states, prove side effects from before-and-after state, and report each item as
PASS, FAIL, NOT RUN or BLOCKED with its evidence. Your project's QA overlay
supplies who runs it, environments, test accounts and secret rules. The
task-owner checklist now sends a person-facing change, a change in an
always-QA class (sign-in, money, user data, privacy, irreversible operations,
a major dependency bump) or an Acceptance item that needs a live observation to
`qa` once it is built or deployed; without an overlay, a fresh worker that did
not produce the change runs it and the task owner accepts its verdicts from the
raw evidence.

## [0.67.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.66.0...manager-0.67.0) (2026-11-05)

**Review findings come with their run** — A verifier now reports a finding only
with the command it ran against the real artifact and the output that shows
the failure; for a document, design or plan, that run is a probe of the current
tree or a prototype. Findings it did not run, and style, naming or structure
preferences, go to Rejected. The task owner reruns each finding's command
before settling it and settles as wrong any finding without a run, or whose
rerun shows no failure.

## [0.66.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.65.0...manager-0.66.0) (2026-11-04)

**One review for brief and draft** — A writing task no longer waits for you to
approve its writing brief before drafting. The writer drafts the brief, checks
it, writes the draft, and hands you the brief and the draft together, so you
review copy once instead of twice. A brief you have reviewed still covers the
task's later revisions, and Knowledge Worker and Designer now write and check a
brief themselves when a directive carries none instead of stopping. Your own
posts, articles and books stay yours to write.

## [0.65.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.64.1...manager-0.65.0) (2026-11-03)

**Pi loads only the role** — The Pi extension now adds the task-owner role to
every run and nothing else: the action reminder and the completion check are
gone, as they went from Claude Code in 0.64.0. The `--manager-role` flag is gone
with them; drop it from your `pi` commands.

## [0.64.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.64.0...manager-0.64.1) (2026-11-03)

**Rule edits land without a review** — A change to a rule, skill, agent
definition or plugin text can be reverted and reaches no other user, so it
closes on its `writing-for-agents` self-check and the deterministic checks
unless you name a judge. A cross-family judge is now required only for
irreversible changes (money, deleting data that cannot be restored) and changes
that reach real users (their authentication, permissions, payments, privacy or
data); your deployment's model routing lists the concrete cases.

## [0.64.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.63.0...manager-0.64.0) (2026-11-03)

**No hooks in Claude Code** — The plugin no longer adds a reminder before
pushes, merges, dispatches or rule edits, and no longer asks a task owner for an
extra pass before it stops. The role still loads from the `agent` setting, and
the task-owner checklist routes each of those actions to its method. The
`pluginConfigs` options for rule paths and the routing table are gone with them;
you can delete them from your settings.

**Pi keeps its extension** — Pi sessions still receive the role, the action
reminder and one completion check from the bundled extension.

## [0.63.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.62.2...manager-0.63.0) (2026-11-03)

**A lighter read for every task** — The task-owner checklist now names each
reference's trigger, and procedures that only some tasks need moved into their
own files: rule changes, review presentation, followup closure, design rounds
(competing candidates and polishing) and consequential plans. The method text every
task reads drops from about 8,600 to 6,200 words, with no rule dropped.

**One shared worker charter** — The code worker, designer and knowledge worker
apply one bounded-worker reference and keep only what is specific to them, and
none of them pins an effort level any more, so your deployment's model routing
alone picks it.

**Quieter hooks** — The action reminder no longer starts for reads and searches;
it runs only for shell, edit, dispatch and connector tools.

## [0.62.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.62.1...manager-0.62.2) (2026-11-03)

**Installs reuse the shared Bun cache** — Code production in a Bun repository
installs offline from the shared `~/.bun` cache, cloning it when it isn't
writable, instead of downloading a fresh copy into a private temporary cache.

## [0.62.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.62.0...manager-0.62.1) (2026-11-03)

**Routing decides the no-route case** — When no cross-family judge is available,
the deployment's routing says what follows; the method no longer grants a
same-family judge on its own. The rule-text reminder asks for the review the
deployment assigns, not a fixed one-round review.

## [0.62.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.61.2...manager-0.62.0) (2026-11-03)

**The host loads the role** — Claude Code sessions take the task-owner role from
the `agent` setting or `--agent manager:task-owner`; the plugin no longer injects
it at session start, so the completion check fires for every session started that
way. Codex, Pi and bot hosts keep their own native role loading.

**Reminders that act** — Hooks now cover publication, merge and dispatch, plus
edits to the rule paths your deployment lists; the dispatch reminder carries
your deployment's model-routing table when you configure its path.

**Method from the first message** — The task-owner skill triggers from the first
substantive message about a piece of work, so discussion and Grill run under its
direction method, not only delivery.

**What a deployment supplies** — One list names the rules the plugin expects
from your always-loaded rules; a generated excerpt can carry them to sessions
that load none. A continuation creates a task record only where the project's
record rules let this owner do so.

## [0.61.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.61.1...manager-0.61.2) (2026-11-03)

**One review, then done** — Every review is a single round. The task owner
settles, repairs and records each finding without asking the verifier to look
again; a finding beyond its authority goes to you. Design polishing rounds
are the task owner's own comparisons against the benchmark.

**Experience checks match your risk rules** — An independent verifier walks
the experience scenarios only when the acceptance rules assign one; otherwise
the task owner renders and walks them itself. Task owners changing the plugin
load its role from the repository.

## [0.61.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.61.0...manager-0.61.1) (2026-11-02)

**One evidence policy** — Task owners respect your goal-confirmation and scope
allowance, and can arrange independent verification of work they produced.
Design feedback no longer introduces an extra acceptance gate.

**Continuation fits your host** — External waits use the host's permitted
continuation mechanism. A temporary yield preserves the result route; a missing
bounded wake remains an explicit capability gap.

## [0.61.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.60.1...manager-0.61.0) (2026-11-02)

**Keep one accountable owner** — A fixed task-owner role holds the goal and
acceptance while writing itself or dispatching for a P3 hand-off reason.
The skill becomes an action checklist, and optional workers stay bounded.
Local lifecycle adapters load the role and add publication, merge and
dispatch context; completion reminders apply only to active task owners.
Pending activity survives compaction, and storage faults retain basic reminders.

**One source for P1–P3** — The deployment's always-loaded rules carry the
principles. The duplicate skill and its role-loading entries are removed;
methods use that source and directives carry it to sessions that lack it.
The task-owner role retains preparation, readable delivery and continuation duties.
Historical entries below describe their released versions, not current loading.

**Resume the same work** — Routed questions return with context and a
recommendation, then the turn ends. Dispatchers finish independent work
without waiting in-turn; writer rework and permitted verifier follow-up
resume their recorded sessions.

**The owner calls the judge** — The owner invokes it through its harness, or
the verification launcher its deployment binds, with the model and effort
deployment routing selects. The carrier
pins exact state, keeps artifacts read-only and verifies them unchanged;
non-zero exit or a missing verdict cannot count as success. Judge lines disclose
any difference between the selected model and the receipt's actual model.

## [0.60.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.60.0...manager-0.60.1) (2026-11-02)

### Bug Fixes

- **Evidence** High-risk rule changes now cover agent permissions and rules guarding credentials or security

## [0.60.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.59.0...manager-0.60.0) (2026-10-31)

**No producer-routed verification** — A directive can no longer hand
verification to the producer it dispatches. The producer-routed route, its
forwarding to a verifier endpoint, and its exempt marking are gone; a
producer returns its work to the task owner.

**Peer duties no longer need a subject key** — Without a default, a duty is
still taken as a task and the first recorded claim wins; the plugin no longer
asks for a stable subject key on that task.

## [0.59.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.58.1...manager-0.59.0) (2026-10-30)

**Share work without a default** — Your project can name peer Managers without
choosing a default. Project-wide work and repairs that would fall to a default
are claimed as tasks under a stable subject, so competing claims find the
same duty and the first recorded claim owns it. Projects with a named default
keep their existing division of work.

## [0.58.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.58.0...manager-0.58.1) (2026-10-30)

**Your rules load once in Pi** — When a Pi host already puts your
cross-agent rules in the prompt, the plugin no longer adds a second copy, so
each run carries them once.

## [0.58.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.57.0...manager-0.58.0) (2026-10-29)

**Questions end the turn** — Questions list recommended-first choices,
answerable in one step or your own words, and end the turn while you
decide; your own rules for questions still come first.

## [0.57.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.56.0...manager-0.57.0) (2026-10-29)

**Ordinary changes merge without an independent review** — Outside the
high-risk class, a predicate now closes on the producer's own check and
deterministic evidence, rule changes included, so a delivery no longer waits
for a second agent unless you name one.

**High-risk reviews run alongside the checks** — The other-family review a
high-risk change still needs runs at the same time as the deterministic
checks of the same state, so its wait overlaps theirs instead of adding to it.

## [0.56.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.55.0...manager-0.56.0) (2026-10-29)

**Install Manager in Pi** — Pi installs the Manager skills straight from
this repository with `pi install git:github.com/byheaven/byheaven-skills`.

**Your global rules in every Pi run** — An included extension reads
`~/.agents/AGENTS.md` at the start of every Pi run and applies it, so Pi
follows the same rules as your other agents, even where its own config
directory is recreated for each run.

## [0.55.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.54.0...manager-0.55.0) (2026-10-29)

**Directives stop prescribing tests** — A directive now describes the
behaviors a slice must get right, not a list of tests to write, so the
producer decides which tests are worth adding under the test rules instead
of turning every listed scenario into one.

### Improvements

- **Task owner** A directive's Acceptance slice names behaviors to judge, never tests to write
- **Code worker** No longer expects the directive to supply its tests

## [0.54.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.53.0...manager-0.54.0) (2026-10-29)

**Fewer, sharper tests** — A task no longer sends a second agent to write
test cases for a decided requirement while the code is being written. The
producer writes those cases from the requirement's own words. The review
before merge now asks whether each new test should exist at all, and a test
that repeats another one across variants, or that the test rules would not
add, comes back as a finding to delete.

### Improvements

- **Code production** A decided requirement's test cases come from its statement and no longer need an author other than the producer
- **Task owner** Directives no longer carry independently written requirement cases, and a task owner producing alone no longer asks a verifier for them first
- **Verifier** Judges whether each new or changed test should exist as well as whether it can fail, and stops asking for every reachable boundary case

## [0.53.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.52.1...manager-0.53.0) (2026-10-29)

**Worktrees no longer pile up after a task** — Each session now removes
the worktrees and scratch it created when its own part of the task ends,
instead of waiting for a close that a session handing the task on never
reaches. A session that runs in a worktree the host made for it names that
worktree when it finishes, and whoever started it ends it once its task
resolves and checks that the directory is gone.

### Improvements

- **Task owner** Each session removes the worktrees and scratch it created when its part of the task ends, and names anything left, its own host-made worktree included, with machine and path
- **Verifier** Removes the worktrees and scratch it created before it returns

## [0.52.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.52.0...manager-0.52.1) (2026-10-28)

### Bug Fixes

- **task-owner** The skill description is quoted, so hosts that read skill frontmatter as strict YAML load the skill instead of rejecting it

## [0.52.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.51.0...manager-0.52.0) (2026-10-28)

**Reviews say whether another round is needed** — Every verdict now opens
with a Gate line listing the open critical or high findings and which of
them need a follow-up. When it lists no follow-up, the remaining findings
are fixed and checked against the diff, and the change merges without
another review. A follow-up looks only at the listed findings and continues
the first reviewer's session, so it does not reread everything.

### Improvements

- **Verifier** The result opens with a Gate line, whatever report format the directive asks for
- **Verifier dispatch** The Gate line decides the next round; a medium or low finding never starts one, and a follow-up resumes the first verifier's session

## [0.51.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.50.0...manager-0.51.0) (2026-10-28)

**Design drafts go straight to you** — A proposal, mockup, or candidate
draft you see before implementation no longer waits on a review by another
model family; you judge it directly. The change that implements it is still
judged before merge as before.

### Improvements

- **Owner acceptance** Design-stage artifacts get no cross-family judge; the implementing change keeps its usual judge
- **Design polishing rounds** Each round's fresh judge may come from any model family

## [0.50.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.49.0...manager-0.50.0) (2026-10-28)

**Derivation on request** — Your first reply with routes no longer waits on
another model family. Every card that asks you to pick a route offers an
option to have another family derive independently; picking it runs one
derivation and brings a new card.

### Improvements

- **Independent derivation** Runs only when the user picks the card option, with one route from one other family; the not-run line is gone
- **Verifier** Checks the `Independent derivation:` line only when the user picked derivation

## [0.49.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.48.0...manager-0.49.0) (2026-10-28)

**Second family on every route list** — Whenever direction offers you more
than one route, one of them comes from another model family's independent
derivation, or the reply says in one line why none ran. A direction with one
sensible route, a factual lookup, or a pure question is unchanged.

### Improvements

- **Independent derivation** The trigger is now "the direction presents more than one route" instead of four decision classes (0.48.0), so no separate classification is left to the producer
- **Verifier** Checks the `Independent derivation:` line whenever the direction presented more than one route

## [0.48.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.47.0...manager-0.48.0) (2026-10-28)

**Cross-model derivation by default** — Decisions
that fix an interface or architecture others depend on, change stored data, are
costly to reverse, or restructure a user journey get a derivation from another
model family before you commit. The reply in which you confirm such a decision
shows that family's routes or divergences, or one line saying none ran and why,
so you can ask for it.

### Improvements

- **Independent derivation** The default classes run by default again instead of only when another family would likely change the choice (the 0.43.0 wording); other decisions keep the conditional trigger
- **Record** The handoff, and the task record or else the delivery report, carry one `Independent derivation:` line naming the families that ran and what they changed, or why none ran
- **Verifier** For a default-class decision, the verifier judges the class itself and checks that line
- **Task owner** The "bring in another family only when it would likely change" sentence now applies only to evidence judges, not to derivation

## [0.47.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.46.0...manager-0.47.0) (2026-10-28)

### Features

- **Task owner** The task owner is the session holding the task's goal, whoever started it, until acceptance closes; before the first change it writes Scope and Acceptance in the project's task record, else in the delivery report, and an item not yet set reads as missing and blocks the change
- **Worktrees** Every sub-agent's result names each worktree it created (machine and path) and whether it removed it; at close (merged, abandoned, or done) the task owner has removed every worktree the task created, wherever it lives, and the report or a recurring job's record says so. Post-merge cleanup removes only the branch, so post-merge verification keeps its worktree
- **Method** A method the user picked binds the task owner and travels in the handoff; the task owner still sets the rest of scope and method
- **Report** A recurring job reports as its definition says

### Removed

- The handoff's independent-derivation line (already dropped in 0.43.0; Synthesis still says what derivation changed), and duplicate sentences in the task-owner skill (the Contract's Goal-change and explicit-request clauses, the read-only allowance, and Intake's continue-unaffected-work line)

## [0.46.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.45.0...manager-0.46.0) (2026-10-28)

### Features

- **P3** The feasible alternatives compared include removing the structure that produces the problem, not only patching on top of the existing structure
- **Contributing** The repository `AGENTS.md` names the owner's global rules file, which now holds the role rules and the full P1–P3, as the source the `principles` P1–P3 mirror

## [0.45.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.44.0...manager-0.45.0) (2026-10-27)

### Features

- **P3** A fix is done only when evidence shows its class will not recur: every path that produces it is blocked or its cause no longer exists, checked against a new case of the class; an interim fix also names where the problem can still recur
- **Intent** For a problem, the Goal's visible result includes its class not recurring; **Owner acceptance** checks a root fix against a new case of the class
- **Context pointers** Placement follows when a rule must act and how long it must hold: session-long rules are always loaded, an action-triggered rule's pointer is always loaded and names the action, and a rule that contradicts a platform default the user may override is always loaded and says it overrides it

## [0.44.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.43.1...manager-0.44.0) (2026-10-27)

### Features

- **Intent is the Goal** Direction locks only the Goal, written as the result visible once done; Boundary and Approach are gone, and the task owner sets scope and method by P1–P3 and Acceptance by P2, escalating what lies beyond its authority. Handoff, Reopen Direction, Grill, the Delivery gate, Direct start, the task-owner contract, and the verifier's cancel verdict follow
- **Direct start** drops its restatement step; the user's own rules say how a direct message is confirmed
- **Owner acceptance** A predicate judged by taste or value has the user as judge and is marked `judged by the user`
- **P1** drops the passage that feedback about current work does not itself authorize a new or changed outcome; inferred intent still authorizes no action by itself

## [0.43.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.43.0...manager-0.43.1) (2026-10-27)

### Bug Fixes

- **Direct start** A task the user starts directly sets out its Intent dimensions and waits for the user to confirm or amend them before a delivery or a costly or hard-to-reverse action, even when Grill had nothing to ask; cheap, reversible work opens with one line on what done looks like and who judges it

## [0.43.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.42.1...manager-0.43.0) (2026-10-27)

**Deliverables instead of steps** — The task-owner method is now a one-page
list of outcomes a reviewer checks, directives open with the outcomes they must
reach, and a cross-family judge is required only where a mistake is hard to
undo. Models are stronger now, so the method states results and drops the
bookkeeping and repeated checks that had piled up.

### Features

- **Task owner** The skill is a one-page deliverables list: contract, outcomes-first directives, evidence, rule changes, integration, escaped bugs, followups, and the report; the fixed basis line becomes "the user can see why", and a delivery with no pull request no longer has to open a task record to hold its evidence
- **Directives** Every directive opens with the 1–3 checkable outcomes its slice must reach; a bare "load skill X" is not an outcome, and the global-rules excerpt no longer copies P2 verbatim
- **Rule changes** The line-by-line keep-or-move audit (0.41.0) is replaced by one outcome: each changed file is not longer, repeats nothing, and states its key requirement first
- **Evidence** Rewritten as a short list of what the evidence must show. A cross-family judge is required for authentication, money, deletion, privacy, irreversible actions, material Vision changes, or a change to an agent's permissions, or to a rule that guards credentials or security; other rule changes can be rolled back and are no longer high-risk
- **Cross-family steps** Shape candidates, competing-candidate scoring, polishing rounds, design versions, and architecture derivation bring in another model family only when it would likely change the choice; design versions get no per-version verifier pre-check

- **Principles** The core of Project foundations (grounding project work in P1–P3 and the Vision, traceable conclusions, named derivation gaps) now lives in the user's global rules so every session gets it; the skill keeps only the mechanics beyond that core

### Removed

- The verifier finding ledger rows, review replay cases and replays, the per-route choice log, and the `Independent derivation:` handoff line; turn such bookkeeping on only for a named experiment
- The repeated "read task-owner/principles first" lines in the manager skill, the task-owner skill, and the loading requirement

## [0.42.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.42.0...manager-0.42.1) (2026-10-27)

### Bug Fixes

- **Principles** P3 now says that when the same correction recurs, you first find why it recurs, such as a rule too long to hold, an outcome not stated clearly, or the wrong owner, and fix that cause without piling on instruction text; an executable check is one option among others, not the default

## [0.42.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.41.0...manager-0.42.0) (2026-10-27)

**Bug diagnosis ships with the plugin** — The `diagnosing-bugs` skill is now
part of the plugin, so every session that installs it builds a feedback loop
before theorizing about a hard bug and classifies a bug that reached users or
production the same way.

### Features

- **diagnosing-bugs** New skill, adapted from mattpocock/skills: build one red-capable, deterministic, fast command that observes the failure, minimize, rank falsifiable hypotheses, fix with a regression test, and classify an escaped bug as a registered-assertion regression or a new behavior gap, recorded on the task record or, without one, in the evidence the report links
- **Evidence** An escaped bug is classified with the `diagnosing-bugs` skill instead of "a bug-diagnosis skill if one is installed"; an install without it reads the skill from the repository

## [0.41.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.40.0...manager-0.41.0) (2026-10-27)

**Rule reviews audit every line** — A change to a rule or an agent definition
now gets a line-by-line review against the `writing-for-agents` tests, with a
keep-or-move verdict for each line, so content that belongs elsewhere is moved
instead of trimmed.

### Features

- **Governed changes** Agent-definition changes now go through Governed changes too, and a rule or agent-definition change names, as an Acceptance item of its review, a line-by-line audit of each touched file against the `writing-for-agents` branch-disclosure, relevance, and no-op tests, with a keep-or-move verdict for every line
- **Global-rules excerpt** Any directive, derivation packet, or verifier hand-over to a session that does not load the user's global rules carries what it needs from them: reply language, the user-owned P1 boundaries and floors, P2's two evidence sentences, and that questions go back to the dispatcher
- **writing-for-agents** The single source of truth states only the current state; every other document links to it, and a summary or synced copy names its source

### Documentation

- **Contributing** The repository `AGENTS.md` names the owner's role rules file as the source the `principles` P1–P3 mirror

## [0.40.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.39.0...manager-0.40.0) (2026-10-27)

**No session-start hook** — The plugin no longer ships a `SessionStart` hook for
Claude Code or Codex, so nothing runs when a session starts and Codex no longer
asks you to review and trust a plugin hook.

### Breaking Changes

- **Hook** The `SessionStart` hook and its git-currency notice are removed; check whether a checkout is behind its remote yourself when it matters

### Bug Fixes

- **README** The cloud-host note names `task-owner`, not `manager`, as the skill a cloud host loads

## [0.39.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.38.0...manager-0.39.0) (2026-10-27)

**No default role at session start** — The `SessionStart` hook no longer tells
Claude Code and Codex sessions to load the `manager` skill. It now only tells an
interactive session when its checkout is behind the remote, and otherwise adds
nothing.

### Breaking Changes

- **Hook** New Claude Code and Codex sessions are no longer told to take the Manager role
- **Hook** A session the hook cannot place as interactive now gets no output at all

## [0.38.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.37.0...manager-0.38.0) (2026-10-27)

**Task owner and Manager are separate roles** — Any session that delivers a task
now uses the new `task-owner` skill: it locks the task, delivers it through
sub-agents, closes acceptance through independent verification, merges under
your standing grant, and reports. The `manager` skill now holds only what a
project's Manager adds on top: receiving handoffs, working inside a standing
delivery mandate, sizing tasks from a queue, and sharing a project with other
Managers. A session is a Manager only when your deployment's own instructions
name it one; a standalone session asks you in its own conversation, records its
work on the pull request, claims an existing issue through the project's own
mechanism, leaves parked and queued work for the project's Manager, and continues
only the followups you select.

### Breaking Changes

- **Skills** The delivery references (`direction`, `evidence`, `experience-gate`, `production`, `repo-integration`, `runtimes`) and `scripts/pr_wait.py` moved from `skills/manager/` to `skills/task-owner/`; update links that point at the old paths
- **Skills** The `manager` skill no longer matches a session that merely delivers a task; load it only where your deployment names the session a project's Manager, and it loads `task-owner` first
- **Evidence** `Manager acceptance` is now `Owner acceptance` (anchor `#owner-acceptance`)
- **Production** Task sizing, Several Managers, and mandate-covered followups moved to `skills/manager/references/project.md`

### Improvements

- **Verification** On the producer-routed route, the verifier endpoint runs one repair round: it sends repairable findings straight to the producer, returns scope, direction, and taste findings to the task owner, and re-verifies only a declared follow-up case

## [0.37.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.36.0...manager-0.37.0) (2026-10-27)

### Improvements

- **Verification** Follow-ups focus on one declared case, mechanical repairs close on checks, and questions still open after two follow-ups return to you

## [0.36.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.35.2...manager-0.36.0) (2026-10-27)

**Direct verification from workers** — Manager can now delegate verification
routing in the directive. Workers make a checkable risk classification, send
required reviews directly to the verifier with the fixed directive fields, and
record every route choice; exempt work arrives marked as not verified. The
verifier chooses its model family and returns all findings and the final verdict
to Manager, who retains acceptance and merging.

### Improvements

- **Verification** Delegated workers route required reviews to the named verifier and record exemptions for Manager acceptance
- **Principles** P1 now lets the agent widen, narrow, or redirect the scope of authorized work within a scope allowance the user sets, reporting each change afterwards; anything outside the allowance stays a recommendation

## [0.35.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.35.1...manager-0.35.2) (2026-10-27)

### Bug Fixes

- **Principles** P2 now treats any agent's account of its own work as a claim rather than evidence, and delegates a decision only where an independent judge or a later trace can check it
- **Principles** P3 now names the five reasons a hand-off between agents can have (authority, independent information, context isolation, concurrency, or a missing capability or environment); relay, role labels, tidiness, and a same-family second look are not reasons

## [0.35.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.35.0...manager-0.35.1) (2026-10-26)

### Bug Fixes

- **Principles** P3 now says the simplicity test holds between agents too: keep chains of hand-offs short, since each hand-off must add new information, such as an independent review or a required authority, and one that adds neither is removed

## [0.35.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.34.1...manager-0.35.0) (2026-10-26)

**Works with any host as is** — The plugin now states what Manager needs
from a host (loading, asking, dispatching sub-agents, isolation,
verification, waiting, review carriers, merging, completion) and lets your
agent meet each need with its host's own tools. Per-host binding files are
gone; a binding your own instructions name still applies, and a need the
host cannot meet is reported as blocked.

**No one person's setup built in** — Roundtable takes its Seat roster,
search requirements, and CLI shapes from your instructions, and Seats reply
in your language; its session file goes to a scratch directory outside the
repository. Writing
you reserve for yourself (your own posts, articles, books) is yours to
write: Content Creator assists, and drafts none of it. It no longer ships
one person's platform limits or skip-and-revision rules, and example paths
are placeholders instead of one machine's layout.

### Breaking Changes

- **Manager** `runtime-claude.md`, `runtime-codex.md`, and `runtime-grokbot.md` are removed; name your host binding in your own instructions if you relied on them
- **Roundtable** The built-in Seat roster and CLI shapes are removed; without a roster in your instructions, the Host offers the model families it can reach and confirms the room with you
- **Content Creator** `references/platforms.md` and `references/anti-perfectionism.md` are removed, along with the built-in procedure for assisting personal posts, articles, and books
- **Principles** The first-reply restatement rule is removed, and Discussion no longer opens with a restatement round

### Improvements

- **Code Production** The shared-checkout rule links the current repository-integration reference on `main` instead of a pinned commit
- **Writing for Agents** Refers to the project instruction file instead of naming host-specific file names

## [0.34.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.34.0...manager-0.34.1) (2026-10-26)

### Bug Fixes

- **Codex** Required confirmations use a question route that keeps dependent work waiting for your answer, with a direct text question when no suitable native tool is available

## [0.34.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.33.0...manager-0.34.0) (2026-10-25)

**Fewer, lighter reviews** — Work that needs an independent judge gets one
review round from another model family by default, and a fix the verifier
spelled out closes on a diff check instead of a second round. A follow-up
runs only for an unresolved critical or high finding, or a fix that changes
behavior beyond what was prescribed. Outside the high-risk class,
documentation and records, corrections that change no meaning, hash-checked
mirrors, version metadata, and test path fixes close on the producer's own
check and deterministic evidence, with no independent judge.

## [0.33.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.32.0...manager-0.33.0) (2026-10-25)

**Related issues travel together** — When Manager dispatches work from a
queue or turns followups into new work, it now groups issues that touch
the same area and are judged the same way into one task instead of sending
one task per issue, so setup and review happen once and your limit on tasks
in flight covers more of the queue. Each task still stays small enough for
one producer: one pull request a reviewer can judge in a single pass, or a
short chain of two or three. Urgent fixes and blockers can still go out on
their own.

## [0.32.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.31.0...manager-0.32.0) (2026-10-25)

**Every request starts with a restatement** — The `principles` skill now
carries the first-reply rule. Your first reply to a request is a restatement
of the intent the agent infers, what you observed, and your assumptions with
evidence, and it acts only after you confirm. The only exceptions are a
factual question about current state, an answer to a question the agent just
asked, and a request to continue the current work. Every host and cloud
session that loads the plugin gets it, not only the ones that read your global
rules.

## [0.31.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.30.1...manager-0.31.0) (2026-10-25)

**Several Managers can share a project** — When your project binding names
more than one Manager working at once, they divide the work by claim. Each
takes only tasks no other Manager has claimed and owns them to closure, and a
limit on work in flight counts each Manager's own dispatches. Every duty has
exactly one owner, with the default Manager your binding names taking
whatever no one owns, including the one list of questions for you. When the
shared branch goes red, only the Manager that merged the failing commit
dispatches the repair, so two Managers no longer fix the same failure.

## [0.30.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.30.0...manager-0.30.1) (2026-10-25)

**Work threads keep their roles** — A session whose project instructions or
starting brief give it a role other than Manager, such as one that delivers a
given task and leaves claiming, dispatch, and closure to a Manager, now takes
that role instead of loading Manager. Conversations you start directly, and
sessions assigned Manager, still load it.

## [0.30.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.29.0...manager-0.30.0) (2026-10-24)

**Restatements cite what you decided before** — Before restating your
request, Manager looks up the decisions, experiments, and records it touches
and cites them as the evidence for the intent it infers and for or against
each of your assumptions. In a blind replay of three real cases this raised
intent capture on both ambiguous requests and left clear questions answered
directly.

## [0.29.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.28.0...manager-0.29.0) (2026-10-24)

**Your real intent comes first** — Every Discussion now opens with a round of
its own that states the intent Manager infers from the whole context, what
you observed, and each assumption your request carries, marked as yours with
the evidence for or against it. You confirm or correct it before any
diagnosis, and confirming it starts no work.

**Cross-model designs by default** — Decisions that fix an interface or
architecture others depend on, change stored data, are costly to reverse, or
restructure a user journey now get derivations from another model family
without anyone first naming a blind spot. Interface routes return a usage
sketch, and that sketch is what you review in Grill. Open shape commitments
in Delivery are drafted by two model families as competing candidates.

**Evidence over abstract plan review** — Open questions in a plan are
answered by probes and prototypes. The "meet Acceptance yet fail its purpose"
review now runs only for plans costly to reverse, and the polishing loop
covers designs, not plans.

### Improvements

- **Competing candidates** Selection fixes its criteria before fan-out, has
  Manager and a judge from another family score independently and compare,
  and reframes the task instead of averaging when candidates diverge too far
  to pick
- **Experience gate** Heavy and medium versions are drafted by producers from
  different model families where available
- **Code production** A new or reshaped interface starts from its README-style
  usage and real call sites, then derives the types from them
- **Basis line** Names only the principles that changed the choice and what
  each ruled in or out
- **Independent derivation** An unavailable or out-of-quota family falls back
  to the next one the deployment's model routing names, and a missing
  cross-family route is stated with the decision it affects
- **Roundtable** Seat models and effort come from the deployment's model
  routing when one is named

## [0.28.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.27.0...manager-0.28.0) (2026-10-24)

**One skill is the role** — The `manager` skill now holds the whole Manager
role and reads the `principles` skill directly, so the role lives in one
place on every host. Claude Code gets it the way Codex already does: the
plugin's startup hook loads the skill.

**Manager without the plugin** — Installing only the skills, for example
with `npx skills add`, now gives you the full Manager role. Worker and
verifier agents still come with the plugin.

### Breaking Changes

- The `manager` agent and its `manager:manager` agent type are gone, so remove
  `"agent": "manager:manager"` from your Claude settings and any
  `--agent manager:manager` flag from your launch commands, since the hook now
  loads the role

## [0.27.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.6...manager-0.27.0) (2026-10-24)

**Manager works in Codex** — A new Codex runtime binding tells Manager how
Codex loads the role and finds the plugin's files, and how it dispatches
workers and verifiers as fresh-context sub-agents and asks you questions. When
Codex cannot resume a long wait, Manager reports the wait as blocked instead
of pretending it waits.

**One method on every host** — The role, skills, and references no longer
name a host, its tools, or a model. Each host's mechanics live in its runtime
binding, listed in one index, and the Claude Code binding now also covers
questions, sub-agents, and waits.

**Your setup stays yours** — The Grok Bot binding describes only Grok Bot's
mechanisms; which bots own direction, take your questions, write, and verify
come from your own deployment binding. `content-creator` no longer bundles a
copy of one person's notes-vault rules or assumes who you are: a workspace's
own document rules load with that workspace.

### Improvements

- The roundtable stays user-invoked in Codex too, keeps its seat roster next
  to its routes, and asks you exact questions through your host's question
  route
- `writing-for-agents` names the user-invoked metadata of each host
- The `content-creator` skill no longer shows a stale version of its own, so
  the manager plugin's version is the only one to compare when updating

## [0.26.6](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.5...manager-0.26.6) (2026-10-23)

**Your runtime binding picks the machine and model** — On Grok Bot, the
writer and verifier CLIs run on whichever machine your runtime binding names
for each one, instead of one fixed machine. The `code-worker` and `verifier`
agents no longer pin a model or effort, so they run on the host's default
unless you choose one. The roundtable seats `@Claude` whenever a logged-in
route exists, like the other families.

**Scripted Claude runs leave the repository alone** — A `claude -p` or Agent
SDK run, such as a writer or judge another agent launches, no longer gets the
Manager loader line or runs the branch-currency fetch, so the hook writes
nothing into that run's repository. `codex exec` runs already worked this way.
The fetch now runs only in a session the hook recognises as interactive; a
session it cannot place still gets the loader line, without the fetch.

## [0.26.5](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.4...manager-0.26.5) (2026-10-23)

**Typed answers on your terms** — When your global rules require option
cards to end with a free-text option, Manager report Decisions and roundtable
questions now include it, so you can type your own answer.

## [0.26.4](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.3...manager-0.26.4) (2026-10-23)

**Scripted Codex runs keep their own role** — A `codex exec` run, such as a
writer or judge another agent launches, no longer receives the Manager
loader line or the branch-currency notice, so it works under the charter its
directive names. Interactive Codex sessions still start as Manager.

## [0.26.3](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.2...manager-0.26.3) (2026-10-22)

**Follow-up rounds stay on the pull request** — A Codex session is told to
move to a fresh worktree only when the branch's own same-named remote branch
has commits it lacks. A branch that merely tracks `main` or another branch now
only hears that that branch has newer commits.
New slice branches are created without tracking `main`, and a follow-up round
on an open pull request works at that pull request's head.

## [0.26.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.1...manager-0.26.2) (2026-10-22)

**Your project's own checks come first** — When a project names its own
decisive check for the screens a change touches, Manager follows it instead of
rerunning every registered end-to-end check before acceptance. When a
repository has a written testing standard, code workers follow it instead of
the plugin's own testing rules.

## [0.26.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.26.0...manager-0.26.1) (2026-10-22)

**Every question for you arrives in one place** — On Grok Bot, a bot sends
every question or decision it needs from you to Flow, even in a chat you
started with that bot; Flow answers it or brings it to you. Grilling,
roundtable, and Manager reports with decisions also follow where your global
rules send such questions, not only their format.

## [0.26.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.6...manager-0.26.0) (2026-10-22)

**Verifiers judge by the producer's standards** — A verifier now loads the
same standard skill the producer applied to that kind of work (code, writing
for people, agent-facing rules, or user-facing design) and cites the rule
behind each finding. Its directive carries the approved writing brief, the
approved review object, and the governed-change excerpt where they apply.

## [0.25.6](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.5...manager-0.25.6) (2026-10-22)

**Problems get fixed at their cause** — P3 now asks agents to find what
produces a problem and fix it there before picking the simplest solution. A
probe, periodic check, monitor, or workaround that leaves the cause in place
counts only as a labeled interim step.

## [0.25.5](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.4...manager-0.25.5) (2026-10-22)

**Your writer choice takes precedence** — On Grok Bot, Manager passes your named
writer to Code Worker, overriding the routing rule. Without a named writer,
Code Worker follows your runtime binding's writer-selection rule.

## [0.25.4](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.3...manager-0.25.4) (2026-10-22)

**A verifier bot can check your work** — On Grok Bot, your runtime binding can
name a shared verifier bot that runs each check on another model family, while
Manager still decides acceptance and merging.

## [0.25.3](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.2...manager-0.25.3) (2026-10-22)

**Questions follow your own format** — When your global rules say how a
message that needs your reply should look, grilling rounds, roundtable
questions, and Manager reports with decisions now use that format.

## [0.25.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.1...manager-0.25.2) (2026-10-22)

**More models can check your code** — Grok Bot uses your runtime binding to
choose writers and read-only verifiers from different model families.

## [0.25.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.25.0...manager-0.25.1) (2026-10-22)

**Writer choice stays yours** — On Grok Bot, only a writer you name overrides
the selection rule, and directives leave both CLI models unchanged.

## [0.25.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.24.4...manager-0.25.0) (2026-10-21)

**Code written on your Mac** — On Grok Bot, the Codex CLI or the Cursor CLI
on your Mac mini writes the code instead of Cursor cloud agents. Manager
verifies that code on the other model.

## [0.24.4](https://github.com/byheaven/byheaven-skills/compare/manager-0.24.3...manager-0.24.4) (2026-10-21)

**Tasks you start with Manager are discussed there** — A task you start
directly with Manager is discussed and locked in that conversation with the
same direction method, then delivered there. Once delivery starts, a decision
that needs you uses the runtime's external ask route when it has one, and
otherwise asks you in that session.

## [0.24.3](https://github.com/byheaven/byheaven-skills/compare/manager-0.24.2...manager-0.24.3) (2026-10-21)

**Questions follow Asking** — In Grok Bot, a question or decision that
needs you follows the runtime Asking rule. A review object stays in a form
your client can open, and a P1 product-direction item stays marked for you
to judge and is never scored. Roundtable and newproject follow that rule.

## [0.24.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.24.1...manager-0.24.2) (2026-10-21)

**Design slices stay with Designer** — A flow, a screen, its states, or its
interface copy belongs to the designer agent. Knowledge Worker returns a
slice like that as out of scope.

## [0.24.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.24.0...manager-0.24.1) (2026-10-21)

**Shared checkout stays put** — A checkout other sessions also use keeps
the branch and commit where a session found it. Coding and verification,
including sub-agents and cloud agents, run in that session's own worktree.
When the branch is behind, the session-start notice tells you to work from
a fresh worktree off the remote branch. The verifier runs its checks only
in a worktree of its own, and cross-family verification follows that same
rule. Permission to work on the current branch applies only to a checkout
this session alone uses. The code-production skill follows that rule before any repository action,
including an install, build, test, or check, and the link is pinned to the
commit that contains the rule so a standalone install does not read an older copy.

## [0.24.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.23.0...manager-0.24.0) (2026-10-21)

**Manager delivers; direction is settled elsewhere** — Manager is now the
delivery role of a project, not the place where you discuss ideas. You settle
direction (Discussion, Grill, independent derivation) with a separate
direction owner, which hands Manager the locked Intent (Goal, Boundary,
Approach, Acceptance, and any observation) together with your quoted go-ahead.
Manager does not ask you to confirm it again: it starts Delivery, creates any
task record, dispatches, verifies, and integrates. It still asks you directly
for small choices inside that Intent, such as approving a review object, a
completion gate, or which followups to take; anything that would change the
direction goes back to the direction owner.

- New `designer` agent: one bounded flow, screen, state set, or interface-copy
  slice from a Manager directive, built with `experience-design`, with
  `content-creator` for interface copy only
- The session-start line in Claude Code and Codex now calls Manager the
  delivery role and says direction is settled with the direction owner

## [0.23.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.22.0...manager-0.23.0) (2026-10-21)

**Short Manager reports** — Manager now reports done, partially done, or
blocked work in a few lines: a one-sentence conclusion, links you can open, and
numbered one-line decisions with a question card only when you have a real
choice. A high-risk change adds one line naming the model family that
verified it, and unfinished work gets one line. Verification details and
evidence stay in the pull request or task record the report links, and the
fixed "Followup: none" line is gone.

## [0.22.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.21.3...manager-0.22.0) (2026-10-20)

- **Roundtable** A new user-invoked `roundtable` skill asks one question of
  several real model families, each answering independently from the same
  packet, then compares them in one saved session file. The default room is
  every family the session can reach: Codex, Grok with X search, and Gemini
  with web search; Claude is paused and joins only when you name it. A
  conclusion you adopt applies to all models, so it lands in shared rules,
  not one model's private setup
- The document-architecture rules bundled with content-creator are
  regenerated from the vault, so their principles links point at the
  `manager:principles` skill sections

## [0.21.3](https://github.com/byheaven/byheaven-skills/compare/manager-0.21.2...manager-0.21.3) (2026-10-20)

- The principles skill now says where P1–P3 come from: they are a synced
  copy of the Human-Agent Principles in your global rules file
  (`AI/AGENTS-global.md` in the byheaven vault), so a change to them starts
  there and is then mirrored into the plugin

## [0.21.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.21.1...manager-0.21.2) (2026-10-20)

- The document-architecture rules bundled with content-creator now link the
  vault's global guidance at its new home, `AI/AGENTS-global`, so their
  Operational Baseline, Human-Agent Principles, and Project Vision links
  resolve again

## [0.21.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.21.0...manager-0.21.1) (2026-10-20)

- A Grok Bot Manager merges an authorized pull request itself, with a squash
  merge through the GitHub connector and the repository's required `Judge:`
  line in the pull request body, instead of sending a cloud agent to merge.
  A platform safety check may still ask you to confirm; that confirmation is
  a platform gate and leaves the recorded authorization unchanged

## [0.21.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.20.1...manager-0.21.0) (2026-10-20)

- **Run Manager in Grok Bot** You can run the same Manager role in Grok Bot,
  alongside Claude Code and Codex. A Grok Bot session reads how asking,
  production, verification, waiting, and merge map onto that host: code slices
  run on your self-hosted Mac mini worker, verification uses Codex there, and
  knowledge outputs carry sha256 for cross-copy checks. Discussion, delivery,
  and evidence stay the rules they already are

## [0.20.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.20.0...manager-0.20.1) (2026-10-20)

- Content Creator loads document-architecture rules from the vault's `AI/`
  folder, and the bundled mirror follows that path, so a session can still
  read them after the vault rename

## [0.20.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.19.1...manager-0.20.0) (2026-10-18)

- **Reviews judge decisions against your own words** When a reviewer checks
  what a record says you decided, it now gets your verbatim words as the
  standard, and any agent-written proposal you replied to arrives labelled as
  agent-written. A detail inside a proposal you agreed to as a whole is no
  longer read as your own decision

## [0.19.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.19.0...manager-0.19.1) (2026-10-18)

- `pr_wait.py` keeps waiting, for up to two minutes, when GitHub reports a PR
  as blocked before any check has registered, instead of returning a gated
  verdict right after a push

## [0.19.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.18.1...manager-0.19.0) (2026-10-18)

- **Plans settle only after routes, tests, and a failure question** A
  consequential product or technical plan now lays out two or three routes
  that differ in mechanism, runs the smallest test of each assumption that
  would change the route before choosing (an untested one keeps its
  dependent commitments provisional), and its review asks how the plan could
  meet its criteria and still fail its purpose
- **Polishing loop for designs and plans** After a candidate is chosen, a
  fresh judge from another model family compares it with the benchmark each
  round and names the largest gaps; the producer fixes those. It stops at
  benchmark level, after two rounds without gain, or after five rounds.
  Correctness review still runs once

## [0.18.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.18.0...manager-0.18.1) (2026-10-18)

- The session-start remote refresh no longer runs programs a checkout's own
  config names. The fetch allows only standard transports and the stock
  upload-pack, with automatic maintenance and lazy object fetches off, and a
  repository whose config sets a credential helper, an ssh command, a
  configured hook, an include, a custom upload-pack, a partial-clone promisor,
  or transport permissions is not fetched; the notice falls back to the last
  fetch and says why

## [0.18.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.17.0...manager-0.18.0) (2026-10-18)

- **You judge quality at the design stage** A heavy or medium change now
  reaches you as two or three clickable high-fidelity versions with real
  copy, realistic data, and every state, each beside the benchmark and
  carrying its experience scenarios. A fresh reviewer renders, compares, and
  walks each version first, so only versions that pass reach you. There is no
  separate wireframe review; when versions differ in flow, a one-page overview
  shows each route and you decide flow and look together. The build is then
  compared, rendered, against the version you approved
- **Games and 3D get playable prototypes** A game mechanic or 3D scene is
  reviewed as a playable graybox on the target device, a visual target, and a
  frame rate measured on a real device

## [0.17.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.16.0...manager-0.17.0) (2026-10-18)

- **An approved draft sets direction, not the ceiling** The draft you approve
  fixes the journey, its steps, states, actions, entry points, information
  priority, and what the copy says. Within that direction, implementation goes
  past the draft's fidelity: visual polish, every viewport, motion and
  feedback, and the states that follow by convention. A new step, action,
  setting, or sentence still comes back to you
- **Designs are judged on the experience, not only on matching the draft** A
  heavy or medium user-visible change names a benchmark and the two or three
  experience scenarios a leading team would not ship without, such as finding
  a remembered moment. A fresh reviewer renders the result and walks those
  scenarios; a candidate that fails one is fixed even if it matches the draft
  and passes every test

## [0.16.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.15.0...manager-0.16.0) (2026-10-18)

- **Escaped bugs become review replay cases** When an escaped bug is one a
  reviewer of the change that introduced it could have reported, Manager
  records it as a fixed case: the reviewed state, what the review was given,
  and the defect it should have reported. Changing the verifier, a review
  checklist, or the verifier-dispatch rules now replays every case under the
  old and the new text, and a case the new text misses blocks the change
  until it is caught again or you accept the loss
- **Every verifier finding gets a recorded resolution** Once each verifier
  finding is settled, Manager marks it fixed, wrong, intentional, or
  immaterial, adds one row per finding to the finding ledger, and reports the
  counts with the delivery, so the false-alarm share can be measured
- **You choose where the records live** Both records go where your own or the
  project's instructions say; without a location, the delivery reply carries
  them instead

## [0.15.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.14.0...manager-0.15.0) (2026-10-17)

- **Acceptance checks the effect, not just the artifact** Every delivery's
  acceptance now includes at least one check that watches the change do what
  it is for: a rule change is run to see an agent behave differently, a script
  is run on a real case. Reviews of the text, passing linters, and a merge no
  longer stand in for that
- **The session-start notice looks at the remote** When a session starts in a
  git checkout, Manager now fetches the remote default branch and the branch's
  upstream, within two seconds per remote, and says when your checkout lacks
  commits either has, even on a branch with no upstream. Each line says whether
  it was refreshed just now or why refreshing failed. The fetch never prompts
  for credentials, runs no repository hooks, and writes only remote-tracking
  refs
- **Acceptance wording for later effects** An effect that only later real use
  can show stays an observation outside Acceptance

## [0.14.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.13.0...manager-0.14.0) (2026-10-17)

- **A writing brief before every draft** Before drafting or revising product
  copy, a post, an article, or a document written to be read, Claude shows you
  who the author and the reader are, what the piece is for, what the reader
  should take away and feel, and the style it recommends with concrete
  references. It drafts only after you approve
- **Your posts, articles, and books stay yours** For anything published under
  your name, Claude assists and writes none of the text: it asks questions that
  draw out your view, gathers what you have already written and read, points
  out gaps in your outline, reads your draft as your reader would, and fixes
  only typos and punctuation. A book gets a workspace with your chapter map,
  material, and a consistency check
- The fixed voice rules are gone: the Paul Graham voice target, the Chinese
  hard rules, the banned-phrase lists, and the fixed lengths and structures per
  platform. Platform notes now carry only each platform's hard limits

## [0.13.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.12.1...manager-0.13.0) (2026-10-17)

- **Goals and acceptance criteria set at an expert's bar** For a product plan,
  a design, or other method-heavy work, Manager finds the fields involved by
  restating the work as verbs, then writes the goal and acceptance criteria
  the way the best practitioner in each field would: the checks they would
  insist on, the raw material and methods those checks use, and a judge other
  than the producer and you where one exists. A field counts only when one of
  its checks could change the result. How hard each criterion is verified
  still follows its risk
- **Designs name the experience to beat** Experience design now names the
  best existing experience for the job and scene and judges the rendered
  result against it quality by quality

## [0.12.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.12.0...manager-0.12.1) (2026-10-17)

- `pr_wait.py` no longer reports a failed check when a run was cancelled and
  replaced by a later run of the same check; only the latest run of each check
  counts

## [0.12.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.11.0...manager-0.12.0) (2026-10-17)

- **A stale checkout says so at session start** When a session opens in a git
  checkout whose branch trails its upstream, Manager is told how many commits
  behind it is and to read the upstream before saying whether something exists

## [0.11.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.10.0...manager-0.11.0) (2026-10-17)

- **One command tells you where a PR stands** `scripts/pr_wait.py` polls a
  GitHub pull request within a time bound and reports a single verdict with
  its own exit code: ready, merged, conflict, review threads open, checks
  failed, waiting on a merge gate, timed out, or query failed. Checks that do
  not gate the change can be left out with `--ignore-check`

## [0.10.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.9.0...manager-0.10.0) (2026-10-16)

- **A third fix waits until the premise is tested** After two fixes built on
  the same assumption fail the same check, agents write the assumption down
  and test it directly before trying again
- **Batch edits checked one unit at a time** A sweep or batch of similar
  edits is checked unit by unit, and reuses an existing command or gets a
  small script a reviewer can rerun
- **Easier code to follow** The structure reference now asks for fewer
  pass-through layers and less hidden state

## [0.9.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.8.0...manager-0.9.0) (2026-10-16)

- **A correction you repeat changes the structure, not the instructions**
  When the same correction comes back, the principles now ask agents to
  change what allowed it (an owner, an interface, or a check where the lesson
  can be formalized) instead of writing more text; text keeps only the lessons
  that need judgment
- **Fewer comments, clearer code** Code changes keep a comment only for what
  the code cannot say. A surprising behavior in our own code is fixed by
  reshaping the code, and agents reread their diff to remove narrating
  comments, needless defensive checks, and type-checker bypasses. A new
  structure reference covers data shape, boundaries, safe reruns, shared
  state, and commit order
- **Every open question says what waits** A question you own now says what
  proceeds and what waits until you answer
- **Safety claims say how far they were checked** A claim that a change is
  safe names whether it was only asserted, traced to a line, walked through,
  run, or reproduced in the product
- **Rule tests run blind** Running a document to test a rule change hides
  that it is a test from the agent and the outputs' origin from the judge

## [0.8.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.7.0...manager-0.8.0) (2026-10-13)

- **Independent followups can run in parallel** When a project's standing
  delivery mandate allows parallel sessions, a followup that depends neither
  on the finished delivery nor on the rest of the continuation becomes its
  own queued record for a new session, within the mandate's concurrency
  limit. Dependent followups still continue in the same conversation

## [0.7.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.6.5...manager-0.7.0) (2026-10-09)

- **Experiences with fewer, better words** A new `experience-design` skill
  guides any work on what people experience in a product. It starts from the
  job the person wants done and the journey: fewer steps and requests, value
  before any ask, a designed peak and ending, and freedom to leave. A list of
  manipulative patterns never ships. On each screen, every element and string
  must earn its place, the system stops explaining itself, and the remaining
  text follows one set of Chinese and English conventions; money, irreversible
  actions, privacy, and what a person cannot see always keep their words.
  Manager and its workers and verifier apply it to every user-facing change

## [0.6.5](https://github.com/byheaven/byheaven-skills/compare/manager-0.6.4...manager-0.6.5) (2026-10-08)

- **"Just do it" still shows you the preview** Telling Manager to go ahead
  now authorizes the build but no longer settles how it looks: anything you
  have not chosen is shown to you before the parts that depend on it, unless
  you say to skip the review. Choices you state in the request stay settled

## [0.6.4](https://github.com/byheaven/byheaven-skills/compare/manager-0.6.3...manager-0.6.4) (2026-10-08)

- **Interface changes to your own tools get a preview** A status line, pane,
  or other interface mod for your own setup now gets the same review object
  as product work before it is built
- **Effects that need real use get named up front** When a delivery's value
  can only show in later use, its opening states what to watch and asks you
  to settle the keep, adjust, and withdraw conditions
- **Sub-agent prompts follow the writing rules** Every prompt Manager hands
  to a sub-agent is now written with the agent-writing rules loaded

## [0.6.3](https://github.com/byheaven/byheaven-skills/compare/manager-0.6.2...manager-0.6.3) (2026-10-08)

- **New tests need a source outside the code** A producer now adds a test
  only for a bug reproduction, a decided requirement whose cases another
  agent writes from the requirement (on trial), or a trust boundary; any
  other change runs the existing checks. Tests that restate the
  implementation, such as copied counts, rosters, copy, or mock-call
  assertions, are deleted or rewritten when an intended change breaks them

## [0.6.2](https://github.com/byheaven/byheaven-skills/compare/manager-0.6.1...manager-0.6.2) (2026-10-08)

- **A fixed basis line** Recommendations, decision requests, and acceptance
  judgments now carry one line right after the conclusion naming the red
  lines and the principle or Vision clause behind them
- **Acceptance written down at the start** A delivery now opens, before
  any action, with its goal, boundary, and acceptance; without a task
  record, the pull request states them too
- **Escaped bugs and high-risk changes caught early** Manager now recognizes
  a defect you report in something already delivered, and a high-risk
  change that needs a reviewer from another model family, from any turn
  instead of only after opening a reference file

## [0.6.1](https://github.com/byheaven/byheaven-skills/compare/manager-0.6.0...manager-0.6.1) (2026-10-08)

- **Followups at every close** Manager now runs its closing steps before
  reporting any finished delivery, including work with no task record, and
  ends that report with its followups, or a line saying there are none.
  Before, these steps were only reached when the agent opened a
  separate reference file, and in practice they were skipped

## [0.6.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.5.0...manager-0.6.0) (2026-10-08)

- **Content creator, bundled** The `content-creator` skill now ships with the
  plugin in Claude Code, cloud sessions, and Codex. It drafts posts, essays,
  and governance documents in the author's voice, and the knowledge worker
  loads it for user-authored content. This plugin is now its only source
- **Codex startup only** Manager's loading reminder now runs only when a new
  Codex session starts. Resuming, clearing, or compacting the session no longer
  injects it again. Claude Code's startup behavior is unchanged.

## [0.5.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.4.0...manager-0.5.0) (2026-10-07)

- **Performance numbers you can trust** Before reporting or acting on a
  performance number, code production now names what limits it, counts
  errors, confirms the timed work actually ran, alternates at least five runs
  per side, and states the share of the end-to-end wait; otherwise the result
  is reported as inconclusive
- **Safety fact** The verifier now names the one fact a code or configuration
  change is safe because of, proves it by running real code, and looks for
  breakage that a symbol search misses

## [0.4.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.3.0...manager-0.4.0) (2026-10-07)

- **Startup hook for Claude Code** Every Claude Code session with the plugin
  enabled now gets the same `SessionStart` reminder Codex uses, so Manager is
  the default role even where the host ignores the `agent` setting, such as
  Claude Code project threads on claude.ai
- **Writing for agents, bundled** The `writing-for-agents` skill now ships
  with the plugin in both Claude Code and Codex, and Manager loads it before
  writing any skill, rule, agent instruction, sub-agent directive, or task
  Acceptance another agent will execute
- **Performance changes** Code production now measures a baseline before the
  first edit, tries remedies cheapest first, keeps only those that move the
  number, and reports baseline, result, delta, and conditions

## [0.3.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.2.0...manager-0.3.0) (2026-10-06)

- **Principles** Derivation anchors only on the principles and the
  commitments of the project's Vision, and begins by stating the red lines
  they or the user draw; current facts (including those a Vision records),
  decision history, and existing practice are references that test a
  conclusion, never its starting point. A recorded
  preference, rule, or past decision settles an owner decision in Grill only
  when it agrees with that derivation; a divergence goes to the user with both

## [0.2.0](https://github.com/byheaven/byheaven-skills/compare/manager-0.1.0...manager-0.2.0) (2026-10-05)

- **Evidence** High-risk predicates (authentication, money, deletion,
  privacy, irreversible actions, and changes to a Vision or a rule) always get
  an independent verifier from another model family by default, with no
  blind-spot reason required; terminal evidence names each predicate's judge
  so a later audit can check the choice

## [0.1.0](https://github.com/byheaven/byheaven-skills/compare/a5b412ebb6d4e4c31be99fda1adb6165460347f7...manager-0.1.0) (2026-10-05)

- **Manager role** A `manager` agent that discusses first, delivers only on
  an explicit request, and closes every Acceptance predicate through a
  qualified judge before claiming completion; it carries the full role and
  the principles from the first turn, and a `manager` skill loads it in
  runtimes that cannot select the agent
- **Principles** The `principles` skill holds the Human-Agent Principles
  P1-P3, project-foundation guidance with first-principles derivation as the
  default, and the operational baseline; CI fails when the agent's copy
  drifts from it
- **Intent** Defines Goal, Boundary, Approach, and Acceptance, the four
  dimensions a settled direction locks
- **Grill** Ships the `grilling` skill, so question rounds work the same on
  every machine
- **Sub-agents** `verifier`, `code-worker`, and `knowledge-worker` agents plus
  a shared `code-production` skill for bounded, independently judged work;
  workers report a material assumption the Acceptance leaves open instead of
  deciding it
- **Evidence** Defines commitment identity: a repair inside the same locked
  Intent and Acceptance keeps it, a change to what is promised does not
- **Governed changes** A temporary capability patch carries its review date
  and exit condition
- **Codex startup** Loads the Manager role in Codex through a session hook,
  without changing Claude Code's agent-based startup
- **Claude worktree note** Describes what the worktree command guard in
  Claude Code 2.1.289 actually refuses
- **Plugin page** Shows the plugin's description on Claude Code's plugin page
  when it is installed from the marketplace
