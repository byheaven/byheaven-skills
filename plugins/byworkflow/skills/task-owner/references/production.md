# Production topology and integration

One task owner holds locked Intent, Acceptance, and integration continuously from Delivery through completion. Producer and judge work to the same standards (`code-production` for code, `experience-design` for human-facing surfaces); loading either imports methods, not ownership. Repository commits and integration follow [repo-integration.md](repo-integration.md).

## Topology

Choose self-production or bounded dispatch under P3's hand-off reasons; accountability stays with the owner. Load role charters per the deployment's runtime binding rather than duplicating charter text. Open visual direction follows [Review presentation](review-presentation.md).

Concurrent writers require locked interfaces, bounded Acceptance slices, and disjoint write surfaces (including mutating judges); unresolved interfaces, overlapping writes, and dependent slices stay serial. Dispatch only with a resuming result route and end the turn after remaining independent work. Sub-agents create no task state and integrate no peers; any sub-agents they spawn inherit their write boundary, question route, and read-only independence.

### Fresh execution context

Keep user dialogue continuous in one owning `task-owner`, while dispatching each of three triggers to a fresh execution context: (1) a newly appended PR, (2) a distinct subsystem, or (3) a post-compaction delivery or rework phase. Same-scope, uncompacted rework resumes the recorded writer session and worktree (falling back to fresh only if resume is unsupported or fails). Fresh dispatches use the Stage 2 directive packet below—carrying locked Goal, unrecorded user decisions, write/scope authority, completion criterion, compact [state matrix](#state-matrix), code entry points, result route, and any required global-rules excerpt—without dragging prior PR chatter or compacted transcripts.

**Layered read-only reuse (strict isolation bounds).** When a host supports native child/forked subagents that inherit prompt-cache affinity, parallel read-only repository probes or non-independent audit slices may fan out from a single **clean read-only baseline parent** holding only shared repository context and read-only scope—never from a producer session carrying implementation rationale, draft verdicts, or mutated state. Sequential read-only fact checks against the **same target object and same evidence boundary** may reuse one clean read-only session within prompt-cache retention instead of cold-spawning per query. Cache retention never relaxes [Verifier dispatch](evidence.md#verifier-dispatch) isolation for blind scans, independent judges across distinct commitments, or cross-task boundaries.

### Pre-code red-team

Before writing code for (a) a **complex but reversible cross-module or stateful feature** (where brief upfront red-teaming + executable stateful/runtime tests replaces expensive post-code cross-family review), or (b) a high-risk change introducing a **costly-to-reverse schema or persisted/wire storage contract** (including naming only when it is part of such a contract) or a **cross-host / multi-tool control architecture**, run one brief read-only cross-model red-team checking concept separation, external CLI/runtime behavior assumptions against live docs/probes, state-machine exits / the [state matrix](#state-matrix), and end-to-end user-journey Acceptance; adds no user approval gate. Red-team findings resolve privacy and safety risks through backend mechanisms, safe defaults, or dedicated privacy/settings disclosures—never by injecting disclaimer copy or footnotes into main product flows. Simple reversible edits, UI simplifications/tweaks, and localized fixes or cache/performance changes that do not alter persisted/wire contracts or cross-host control skip this step.

**Directive.** Match each packet to its dispatch class—tagging task dispatches `Goal: open (Grill first)` or `Goal: locked` (process/model picks never lock an open Goal) after any runtime-required role opener:

- **Stage 1 open exploration / redesign:** omit restated workspace rules, aesthetic recipes, UI control inventories, and legacy code lists so receivers read repo rules, Vision, brand, and code directly. For **blind visual comparisons** or **autonomous Manager pre-work**, send only 4 raw slots: (1) `VerbatimUserWords` — exact user words with zero paraphrase/commentary; (2) `HardBounds` — non-discoverable physical, write, permission, isolation, and environment bounds only; (3) `Stage` — bare `Stage 1` label only; (4) `ReturnTo` — delivery path, user async question route, and terminal receipt target. After an upfront [Grill](direction.md#grill), carry those 4 slots plus one **concise Grill direction summary** (`GrillSummary` — locked Goal, settled tradeoffs, hard bounds, and open creative space only, still with zero aesthetic recipes, UI checklists, or restated rules).
- **Stage 2 / settled production slice:** pass `Goal: locked`, concrete visible outcome, write/scope boundary (worktree, branch, output dir) and exclusions, completion criterion, verbatim unrecorded user decisions, non-discoverable environment anchors (Issue/PR/commit, concurrent active threads/PRs, review object, governed-change excerpt), observable Acceptance slice (with [state matrix](#state-matrix) slice when applicable), settled [Highest-standard bar](evidence.md#highest-standard-bar), result route, and—for non-mechanical execution slices—one capability reminder: *"Outside hard boundaries (user authority, write scope, safety/privacy, and project red lines), treat loaded methods and prompt details as defaults, not ceilings—exercise full model capability toward a leading finished work and flag any rule that actively degrades the outcome."*
- **Blind scan / blind review & cross-family verification:** follow [Verifier dispatch](evidence.md#verifier-dispatch).

Leave implementation steps, checklists, templates, aesthetic/layout/copy choices, tools, and depth to the receiver's role and skills; let repo files, CI gates, and worktree isolation enforce project red lines without paraphrasing. Omit the capability reminder from Stage 1, read-only/blind verification, and mechanical tasks. **Global-rules excerpt:** any directive to a session not loading global rules carries the deployment's generated excerpt verbatim (P1–P3, Task contract, Memory and Rules, reply language, floors, and returning questions to its dispatcher).

**Runtime.** Same-runtime sub-agents use native channels; model, effort, and fallback follow deployment routing. Stage 1 visual direction runs parallel [open-direction candidates](review-presentation.md#open-direction-candidates) (Stage 2 single-track by default); for an open costly-to-reverse architecture choice, add a second family only when it could change the choice. Cross-runtime/cross-model production needs a P3 hand-off reason; high-risk judges follow [Owner acceptance](evidence.md#owner-acceptance) and [Verification carrier](runtimes.md#verification-carrier).

## Multi-unit delivery

Size by independent verifiable pillars and state coupling, never by line count: self-contained single-surface changes stay cohesive at any size, while bundling independent pillars or cross-layer flows drops attention and muddies failure isolation. Route multi-pillar work by what is open:

1. **Upfront Grill (open goal, value, gameplay, or architecture):** user-initiated open tasks run [Grill](direction.md#grill) until the frontier empties before prototypes or code (blind visual compares and autonomous pre-work enter Stage 1 directly).
2. **Stage 1 — Visual & spatial alignment (open visual/craft direction only):** align end-state craft per [Open-direction candidates](review-presentation.md#open-direction-candidates) before heavy integration.
3. **Stage 2 — Production slices (settled work skips Grill and Stage 1):** run [Pre-code red-team](#pre-code-red-team) when triggered, then build in real production code through focused vertical slices (one independently verifiable outcome per round, verified on real runtime before advancing). Run substantive human-facing UI, settings, and dashboards in a dedicated clean UI/experience slice per [`experience-design`](../../experience-design/SKILL.md) (presenting rendered visual artboards with exact in-place copy after independent subtractive critique before coding new core journeys, major flow redesigns, or broad copy changes), while keeping localized minor UI tweaks inline—and allowing one uncompacted cohesive vertical slice when interaction feel is tightly coupled to live state, streaming, or game mechanics. Report adjacent out-of-scope debt as follow-ups.

| Work class | Default vertical-slice order (adapt to retire highest risk first; verify on real runtime before advancing) |
| --- | --- |
| **Games & interactive play** | After aligning loop/value: (1) core playable loop & tactile feel → (2) primary visual/audio/haptic craft → (3) progression & economy → (4) multiplayer/social & backend sync → (5) secondary themes, offline/migration, edge hardening. |
| **Top-level App / UI redesign** | After aligning key entries: (1) thin shared shell/state foundation → (2) one vertical slice per core screen/tab on real data → (3) cross-screen sync, secondary themes, accessibility, guest/edge states. |
| **Full-stack new feature** | (1) Schema, API contract & boundary tests → (2) dedicated primary client UI/experience slice end to end → (3) additional clients, concurrency, failure/offline recovery. |
| **Large refactor / migration** | (1) New foundation + CI guard + simplest migrated path → (2) cohesive independently buildable/verifiable/mergeable module waves. |
| **Complex research / governance** | (1) Read-only investigation & convergence → (2) per-repo/per-surface landing waves, each verified before advancing. |

- **Autonomous dependency map.** Once direction settles, write a transient slice map (outcome, scope/exclusions, dependency edges), report alongside progress with zero extra approval pauses, and discard once landed.
- **Parallelism and closure.** Run disjoint modules in parallel off `main`; serialize layers depending on earlier state or feel. Each landed slice closes itself (`Refs #<parent>`); the parent closes when every slice passes behavioral Acceptance.

### State matrix

When a change crosses coupled entries, actors, themes/layouts, user/legacy states, or async/failure boundaries (skip isolated single-surface edits), write a compact **state matrix** of its riskiest orthogonal axes before coding—exposing missing cases early and feeding real-runtime QA directly, with no extra approval gate.

## Re-evaluation

On any material result or authority/interface change, re-evaluate active and pending sub-agents against locked premise, Acceptance, and remaining value. Pass only newly relevant facts to valid active slices; stop and reject invalidated slices and dispatch fresh only if value remains.

## Integration

Integrate slices into one candidate joined on distilled findings and raw-receipt refs. During production, run targeted checks mapped to changed predicates and concurrent deterministic closure (consumer audit, doc reachability, projection freshness, runtime smoke, test shards), avoiding duplicate full-repo local CI runs immediately before imminent remote PR CI unless impact or uncertainty warrants it. [`qa`](../../qa/SKILL.md) selects executable carriers from any behavior-assertion registry; repair red carriers in-task. Capture an explicit candidate-state list only when drift makes state ambiguous.

Evidence follows [evidence.md](evidence.md). For independent judgment, lock commitment identity and exact state, run one review round (parallel only by distinct capability, method, or model blind spot), and settle findings under [Verifier dispatch](evidence.md#verifier-dispatch). Rework follows [Fresh execution context](#fresh-execution-context) (never replay valid parts); a materially new commitment gets a fresh verifier-need check. Unknown stays open until settled, marked unjudgeable under [Predicate closure](evidence.md#predicate-closure), or returned to Direction.
