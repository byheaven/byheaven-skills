# Evidence assignment

P2 sets the evidence standard; this page defines what delivery evidence proves and how reviewers judge it.

## Highest-standard bar

Set the task's highest-standard bar before producing, combining applicable dimensions below with [Practitioner's bar](direction.md#practitioners-bar) and owning standards (producers, QA, and reviewers use the same rubric):

1. **Core premise & value truth:** artifacts, examples, and claims prove the product promise, not a stand-in.
2. **Factual & third-party authenticity:** facts, citations, brands, icons, and assets come from verified primary sources; zero fabricated marks or data.
3. **Audience, locale & ecosystem fit:** language, idioms, references, and supported platforms match real users in every supported locale.
4. **Craft (design, motion, copy, code):** leading-finished-work polish per `code-production` and `experience-design`; apply [one-round visual review](#one-round-visual-review) to new or substantially redesigned surfaces and visual deliverables (minor edits scale under P2).
5. **Functional, edge-case & runtime soundness:** real-layer behavior, error paths, hard states, responsiveness, and migrations work end to end.
6. **Locked intent & authorities:** settled decisions, scope bounds, rules, and owning product/architecture docs hold throughout.

Every QA pass and review closes with one concise **Highest-standard verdict** line under [Finding filter and falsification](#finding-filter-and-falsification), naming only blocking gaps or unverified dimensions rather than filling a mandatory per-dimension scorecard table:

- `MEETS BAR`: observed at leading-finished-work quality on the exact candidate with no blocking defect (optional `medium`/`low` polish never blocks).
- `BELOW BAR`: observed **blocking** gap (`critical`/`high`—broken premise/value, fabricated asset, core-journey failure, red-line/intent violation, broad visual breakdown, or failing `experience-design`/5-second blind scan), naming defect and impact.
- `UNVERIFIED`: applicable dimension whose judging layer or prerequisite was blocked/unobserved, naming gap and next owner (never passes).

Never trade quality for speed: close substantive gaps in-pass. **Independent review** runs in **one round with no re-review**: the owner settles blocking (`critical`/`high`) findings and diff-checks repairs in place, and judges optional `medium`/`low` suggestions by marginal cost-benefit (taking trivial zero-risk cleanups on touched lines while skipping speculative edge-case hardening, defensive bloat, or separate test scaffolds—neither fixing every nit mechanically nor banning worthwhile small cleanups); if Round 1 exposes systemic architectural failure or scope blow-up, stop-loss immediately (open a draft or escalate to the user) rather than stacking re-review rounds.

**Functional QA** stays convergence-driven. Cover the full journey first, batch blocking fixes, then recheck repaired paths and affected states until they meet the bar. Escalate when blockers fail to converge, require a direction or tradeoff decision, or exceed remaining risk or authority. Follow [one-round visual review](#one-round-visual-review) for visual judgments.

## One-round visual review

Use this sequence for acceptance of human-facing UI, design canvases and artboards, promotional media and other visual deliverables. For exploratory research and inspiration samples, use [reference checks and triage](exploration.md#reference-checks-and-triage). Group variants, viewports and frames of the same work together. Review pre-code artboards and the running implementation separately because only the latter can demonstrate live behavior.

1. **System 1 pre-screen** — Before dispatch, the producer runs the host's fast multimodal check by default on rendered captures within privacy and budget limits. Inspect flags against the render and fix confirmed defects first. If the check is unavailable, inconclusive or unauthorized, record the gap and inspect locally. A clean result never substitutes for independent judgment.
2. **One blind round** — Use a fresh cross-family observer for the [visual walkthrough](../../qa/references/walkthrough.md) under [Verifier dispatch](#verifier-dispatch). Keep pre-screen findings out of the packet. Never commission a second blind scan or blind review of the same deliverable, even after a new build or export. If the architecture fails systemically or the medium cannot meet the bar, stop and escalate immediately with the evidence and options.
3. **Repair verification** — The producer fixes blockers in place. On each revision, repeat the fast pre-screen with the same fallback. Run deterministic checks on affected geometry, overflow, layout and frame boundaries. Inspect the resulting renders or playback and exercise affected interactions. The owner closes only on exact-state evidence. Escalate any gap these checks cannot resolve as `UNVERIFIED`.

## Owner acceptance

Acceptance predicates state observable real-world behaviors (who, under what conditions, acts and observes what), infra/CI/deps included; green CI, unit tests, builds, wiring, and deploy logs are prerequisites, never completion proof. Close every agent-reachable predicate at its **earliest real layer** (PR head/local real runtime when sufficient, else deployed/distributed build before closing). Request only unavoidable user-only observations; the user judges value, taste, risk, and irreversible authorization after objective checks (`judged by the user`).

Each predicate requires:

1. **Predicate & exact state:** candidate, environment, and representative input or stored state.
2. **True judge:** machine, live authority, independent judge, or user. Classify risk honestly under the 3-tier shift-left split: simple reversible changes skip both pre-code red-team and post-code cross-family review; complex reversible cross-module or stateful features rely on a brief [Pre-code red-team](production.md#pre-code-red-team) plus executable stateful/runtime tests instead of post-code cross-family review; **high-risk** covers irreversible actions (money, unrestorable deletion), real-user changes (auth, permissions, payments, privacy, data), **and any tool, plugin, or script (including personal/single-user repos) modifying credential, login/auth, billing/quota guardrail, irreversible-deletion, or cross-host execution control paths** (ordinary UI, display, cache, or local UX edits that do not affect those protected paths are not high-risk and skip cross-family review)—all high-risk changes require one read-only cross-family review regardless of labels. Plain prose, rule, skill, or doc edits stay reversible on `writing-for-agents` self-check and deterministic checks **only with no material permission, sandbox, approval, or write-scope impact and when neither the user nor deployment model routing requires an independent judge**. Deployment routing selects the judge and handles missing cross-family carriers (note gaps in the [report](../SKILL.md#records-and-closure)). Derive auth, billing, deletion, and privacy cases from locked Acceptance before seeing implementation.
3. **Discriminating power:** expected outcomes trace to authority (never implementation) and distinguish required behavior from failure (preferably red on unfixed code); root fixes add a new failure-class case alongside P3 path coverage. A stand-in proves only its own layer; reworded prose is judged by a qualified reader, not a test. For filtering, cleanup, archiving, or blocking mechanisms, verify **paired outcomes** against real or read-only host data before claiming closure—prove zero false drops (safety) and inspect remaining or retained items in kind so silent false blocks cannot hide behind aggregate skip counts.
4. **Settled result:** missing, empty, refused, timed-out, pending, stale, or wrong-state evidence is unknown and blocks completion.

Safety claims state the strongest level reached (`asserted`, `cited line`, `failure path`, `executed`, `reproduced`). Independent judgment requires a fresh verifier; the owner's read never substitutes.

## Predicate closure

Each predicate closes **confirmed**, **refuted**, or **unjudgeable**. Refuted predicates or refused required actions block completion until repaired or Direction changes. A predicate is unjudgeable only when objectively unreachable by agents (physical device feel, external human/vendor gate, or non-existent users—never a reachable live environment, test account, or vendor round-trip within budget), naming missing layer and settling observation. When reachable predicates pass while a required behavioral predicate stays unjudgeable, close only as a labeled **staged handoff** leading with each unverified behavior, reason, and next owner.

Only remaining value, taste, risk, or irreversible-authorization predicates keep a blocking completion gate (done / needs adjustment / pause); reversible deliveries close asynchronously. Distinguish **delivery-time live behavior** (part of closure) from **later-real-use effects** (retention, multi-run efficiency), which hand to the Manager with baseline, refuting observation, and keep/adjust/withdraw conditions ([After delivery](../../manager/SKILL.md#after-delivery)). Any defect known to have reached a user or production closes only when root-fixed and escape-classified via [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md).

## Evidence reuse

Evidence carries forward only when all inputs and observation conditions stay unchanged. Across a rebase, equal `git patch-id --verbatim` proves unchanged content (still re-run deterministic checks on composed head). At release, bind receipts to the released artifact and re-observe only what deployment can change.

## Verifier dispatch

Isolate each verification packet by review class (adding the [global-rules excerpt](production.md#topology) if the receiver does not load global rules):

- **Blind scan / blind review (visual, UX, cold-impression):** fresh context isolated from source code and code review, carrying only artifact paths/rendered target, commit SHA/state anchor, raw primary authorities (Vision, product intent, verbatim user words), logistics, and result route—omitting feature/screen lists, Locked Scope summaries, known-defect tables, waiver dichotomies, implementation details, producer reasoning, checklists, and reply templates.
- **Cross-family code / conformance review:** locked commitment, exact artifact state (SHA / base..head / paths), raw authorities, locked Acceptance, scope boundary, writing brief/approved review object if applicable, and needed skill excerpts; quote user decisions with date and place. **Trace complete end-to-end user journeys and cross-layer seams** (e.g., auth/login → cache invalidation → UI refresh → live use), never static `git diff` alone, and apply [Finding filter and falsification](#finding-filter-and-falsification). Omit producer reasoning, pre-populated defect lists, waiver dichotomies, step checklists, and reply templates.

Prompt-cache reuse never waives fresh-context isolation: blind scans, blind UX reviews, cross-family independent judges across distinct commitments or high-risk changes, and cross-task verifications must always start fresh without inheriting producer reasoning, prior verdicts, or another task's context.

Join findings once with stable IDs (dispatching disjoint independent verification tracks—such as cross-family code review and a fresh blind visual scan—in parallel rather than serially), authenticate evidence on the exact candidate (rerunning cited commands), and settle each as fixed, wrong, intentional, or immaterial; unsupported findings or checks showing no Intent/Acceptance failure are wrong. Settle blocking findings in place without a second review round, weighing optional `medium`/`low` items by marginal cost-benefit; never write 1-to-1 per-finding regression test suites (fold only an unguarded high-severity invariant gap into an existing behavioral or stateful suite as a minimal assertion), diff-check blocking repairs, and re-run invalidated checks/paths; unresolved authority questions go to the user. Gates read `no open critical or high finding on <object>`, never an approve verdict.

### Finding filter and falsification

Every candidate passes this filter before reaching Findings; filtered or disproved items move to Rejected with a one-line reason. Resist nitpick inflation—when only nits survive, state plainly that the artifact is sound:

- **Evidence, reachability & abstraction:** reject candidates lacking verifiable evidence of Intent/Acceptance failure (command + output for code; location + reasoning for prose/design), style/naming/structure preferences, unreachable hypotheticals, and proposed abstractions unless the artifact already varies a second way. Security/correctness candidates survive on weaker reach evidence and are rejected for reach only on positive proof of unreachability.
- **Independent falsification (broad-scan or multi-finding passes):** whenever a review or QA run is a broad scan OR surfaces multiple candidate findings, test each candidate through an **independent evidence path** (live repro on the exact artifact, real call/reader-path trace, or verifying whether an existing guard/caller constraint already blocks it—never repeating the initial inference). Partition explicitly: (a) **survives** → emit in Findings; (b) **disproved** → move to Rejected with one-line reason; (c) **un-disproved security/correctness invariant violation, or blocked decisive probe** → never silently reject; emit scoped with observed evidence level or mark `UNVERIFIED` / `NOT RUN` / `BLOCKED`.

## Failure diagnosis

Diagnose cause first (changed commitment, implementation defect, environment fault, stale evidence, or correlated error). After two fixes on one premise fail the same check, test the premise directly before a third. Use [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md) for hard or recurring bugs; reopen Direction only when the remedy changes a user-owned dimension.

## Dependency waits

Before repairing a blocking fault, check if another agent is already repairing it; if so, arm a bounded wait on its terminal result, verify the live outcome, and continue (timeout wakes the owner to act, never to mark success). Otherwise repair within authority and escalate out-of-bounds choices via [Handoff](direction.md#handoff).
