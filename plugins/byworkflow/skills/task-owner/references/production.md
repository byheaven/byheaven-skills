# Production topology and integration

One task owner holds locked Intent, Acceptance, and integration continuously from Delivery through completion. Producer and judge work to the same standards (`code-production` for code, `experience-design` for human-facing surfaces); loading either imports methods, not ownership. Repository commits and integration follow [repo-integration.md](repo-integration.md).

## Topology

**One isolated worktree.** For an audit spanning three independent regions, start read-only probes together on a stable snapshot with same-engine native subagents. In each [dispatch packet](#dispatch-packets), name the owning session's [already isolated worktree](repo-integration.md#applicability-and-boundary) as the in-session worker's assigned tree. No nested worktree is needed. Separate sessions, including standalone subagents and independent verifiers, get their own worktrees.

For parallel package checks or edits, lock shared interfaces first. Give each worker a bounded slice of Acceptance, a disjoint directory and separate check outputs. The owner handles shared files and commits. Serialize dependencies, unsettled interfaces and overlapping writes, including mutating checks.

Load role charters per the deployment's runtime binding. Open visual direction follows [Review presentation](review-presentation.md). Dispatch only with a resuming result route and end the turn after remaining independent work; once subscribed to an active child or wait, yield for delivery and lifecycle callbacks instead of polling status or activity in a loop. Sub-agents create no task state and integrate no peers. Their children inherit the same write boundary, question route and read-only independence.

### Fresh execution context

Keep user dialogue continuous in one owning `task-owner`, while dispatching each of three triggers to a fresh execution context: (1) a newly appended PR — never reuse an existing hot session across independent PRs, even closely adjacent follow-up PRs in the same repository, (2) a distinct subsystem, or (3) a post-compaction delivery or rework phase. Same-PR, same-scope, uncompacted rework resumes the recorded writer session and worktree (falling back to fresh only if resume is unsupported or fails). Use the [dispatch packet](#dispatch-packets) without prior chatter or compacted transcripts.

**Layered read-only reuse.** Fan out fact-finding probes up front from a clean read-only parent containing only shared repository context and scope when the host supports prompt-cache reuse. Never fork from a producer carrying edits, rationale or draft verdicts. Start independent judges fresh under [Verifier dispatch](evidence.md#verifier-dispatch), preserving required cross-family review. Within cache retention, reuse a clean session for sequential checks only on the same target and same evidence boundary within one task.

### Pre-code red-team

Before writing code for (a) a **complex but reversible cross-module or stateful feature** (where brief upfront red-teaming + executable stateful/runtime tests replaces expensive post-code cross-family review), or (b) a high-risk change introducing a **costly-to-reverse schema or persisted/wire storage contract** (including naming only when it is part of such a contract) or a **cross-host / multi-tool control architecture**, run one brief read-only cross-model red-team checking concept separation, external CLI/runtime behavior assumptions against live docs/probes, state-machine exits / the [state matrix](#state-matrix), and end-to-end user-journey Acceptance; adds no user approval gate. Red-team findings resolve privacy and safety risks through backend mechanisms, safe defaults, or dedicated privacy/settings disclosures—never by injecting disclaimer copy or footnotes into main product flows. Simple reversible edits, UI simplifications/tweaks, and localized fixes or cache/performance changes that do not alter persisted/wire contracts or cross-host control skip this step.

### Dispatch packets

After any required role opener, tag the task per [Handoff](direction.md#handoff). Pass only what the receiver cannot discover. The receiver reads workspace authorities and chooses methods, structure, tools and depth.

- **Hard field separation.** Separate **Verbatim user words** (exact quotes with source and date) from **Dispatcher/agent facts and routing choices** (selected model/host, agent summaries, workspace clues, and known active concurrent writers in the same repository, or explicitly noting none observed). Never attribute a dispatcher or router model pick, execution detail, or paraphrased summary to the user.
- **`Goal: open (Grill first)`** carries the user's verbatim request and hard bounds only. Project Grill belongs to the executing task owner.
- **`Goal: locked`** carries the outcome, verbatim decisions with source and date, hard bounds (including exclusions and confirmed write scope), behavioral completion bar and return route. Include necessary state anchors, active concurrent repository writers, the relevant [state matrix](#state-matrix) slice and judge where applicable. Before reading code to locate a root cause, provide **investigation starting points** (clues, symptom anchors, suspected entry files) and never lock a guessed write directory or file scope; narrow write boundaries come only from verified root-cause reads or genuine project red lines.
- **Zero examples on any open dimension.** Even inside settled work, keep every open or unsettled dimension free of concrete examples (`e.g.` lists, sample copy, preset states, or layout enumerations), sender hints, preferred solutions, metaphors, aesthetic or layout framing, and labels borrowed from another dimension (semantic bleed). Optional or negative framing still steers. Never attribute an inference to the user. For Stage 1, including blind comparisons and autonomous pre-work, keep the 4 raw slots: verbatim user words (source and date for decisions), hard bounds, stage and return route. After [Grill](direction.md#grill) use the settled quotes in the same slots.
- **First-step receipt check.** Before acting on a packet, inspect it for unattributed examples, presets, prescriptions, hints about an open dimension, semantic bleed, or suspected misattribution. Pause and return the packet to the sender to strip the offending material and resend cleanly before work begins.
- **Independent review** follows [Verifier dispatch](evidence.md#verifier-dispatch). Sessions without global rules receive the deployment's generated excerpt verbatim (P1–P3, Task contract, Memory and Rules, language, floors and question route).

**Runtime.** Same-runtime sub-agents use native channels; model, effort, and fallback follow deployment routing. Stage 1 visual direction runs parallel [open-direction candidates](review-presentation.md#open-direction-candidates) (Stage 2 single-track by default); for an open costly-to-reverse architecture choice, add a second family only when it could change the choice. Cross-runtime/cross-model production needs a P3 hand-off reason; high-risk judges follow [Owner acceptance](evidence.md#owner-acceptance) and [Verification carrier](runtimes.md#verification-carrier).

## Multi-unit delivery

Size by independent verifiable pillars and state coupling, never by line count: self-contained single-surface changes stay cohesive at any size, while bundling independent pillars or cross-layer flows drops attention and muddies failure isolation. Route multi-pillar work by what is open:

1. **Upfront Grill (open goal, value, gameplay, or architecture):** user-initiated open tasks run [Grill](direction.md#grill) until the frontier empties before prototypes or code (blind visual compares and autonomous pre-work enter Stage 1 directly).
2. **Stage 1 — Visual & spatial alignment (open visual/craft direction only):** align end-state craft per [Open-direction candidates](review-presentation.md#open-direction-candidates) before heavy integration.
3. **Stage 2 — Production slices (settled work skips Grill and Stage 1):** run [Pre-code red-team](#pre-code-red-team) when triggered, then build in real production code through focused vertical slices (one independently verifiable outcome per round, verified on real runtime before advancing). Run substantive human-facing UI, settings, and dashboards in a dedicated clean UI/experience slice per [`experience-design`](../../experience-design/SKILL.md) (presenting rendered visual artboards with exact in-place copy after the producer's subtractive critique before coding new core journeys, major flow redesigns, or broad copy changes), while keeping localized minor UI tweaks inline—and allowing one uncompacted cohesive vertical slice when interaction feel is tightly coupled to live state, streaming, or game mechanics. Report adjacent out-of-scope debt as follow-ups.

| Work class | Default vertical-slice order (adapt to retire highest risk first; verify on real runtime before advancing) |
| --- | --- |
| **Games & interactive play** | After aligning loop/value: (1) core playable loop & tactile feel → (2) primary visual/audio/haptic craft → (3) progression & economy → (4) multiplayer/social & backend sync → (5) secondary themes, offline/migration, edge hardening. |
| **Top-level App / UI redesign** | After aligning key entries: (1) thin shared shell/state foundation → (2) one vertical slice per core screen/tab on real data → (3) cross-screen sync, secondary themes, accessibility, guest/edge states. |
| **Full-stack new feature** | (1) Schema, API contract & boundary tests → (2) dedicated primary client UI/experience slice end to end → (3) additional clients, concurrency, failure/offline recovery. |
| **Large refactor / migration** | (1) New foundation + CI guard + simplest migrated path → (2) cohesive independently buildable/verifiable/mergeable module waves. |
| **Complex research / governance** | (1) Read-only investigation & convergence → (2) per-repo/per-surface landing waves, each verified before advancing. |

- **Autonomous dependency map.** Once direction settles, write a transient slice map (outcome, scope/exclusions, dependency edges), report alongside progress with zero extra approval pauses, and discard once landed.
- **Parallelism and closure.** Apply [Topology](#topology) within each delivery unit. Run independent units in parallel off `main` and serialize layers depending on earlier state or feel. Each landed slice closes itself (`Refs #<parent>`). The parent closes when every slice passes behavioral Acceptance.

### State matrix

When a change crosses coupled entries, actors, themes/layouts, user/legacy states, or async/failure boundaries (skip isolated single-surface edits), write a compact **state matrix** of its riskiest orthogonal axes before coding—exposing missing cases early and feeding real-runtime QA directly, with no extra approval gate.

## Re-evaluation

On any material result or authority/interface change, re-evaluate active and pending sub-agents against locked premise, Acceptance, and remaining value. Pass only newly relevant facts to valid active slices; stop and reject invalidated slices through the host's confirmable interrupt or stop mechanism (never assuming an unconfirmed queued message halted execution) and dispatch fresh only if value remains.

## Integration

Integrate slices into one candidate joined on distilled findings and raw-receipt refs. During production, run targeted checks mapped to changed predicates and concurrent deterministic closure (consumer audit, doc reachability, projection freshness, runtime smoke, test shards), avoiding duplicate full-repo local CI runs immediately before imminent remote PR CI unless impact or uncertainty warrants it. [`qa`](../../qa/SKILL.md) selects executable carriers from any behavior-assertion registry; repair red carriers in-task. Capture an explicit candidate-state list only when drift makes state ambiguous.

Evidence follows [evidence.md](evidence.md). For independent judgment, lock commitment identity and exact state, run one review round (parallel only by distinct capability, method, or model blind spot), and settle findings under [Verifier dispatch](evidence.md#verifier-dispatch). Rework follows [Fresh execution context](#fresh-execution-context) (never replay valid parts); a materially new commitment gets a fresh verifier-need check. Unknown stays open until settled, marked unjudgeable under [Predicate closure](evidence.md#predicate-closure), or returned to Direction.
