# Evidence assignment

P2 sets the evidence standard; this page defines what delivery evidence proves and how reviewers judge it.

## Highest-standard bar

Set the task's highest-standard bar before producing, combining applicable dimensions below with [Practitioner's bar](direction.md#practitioners-bar) and owning standards (producers, QA, and reviewers use the same rubric):

1. **Core premise & value truth:** artifacts, examples, and claims prove the product promise, not a stand-in.
2. **Factual & third-party authenticity:** facts, citations, brands, icons, and assets come from verified primary sources; zero fabricated marks or data.
3. **Audience, locale & ecosystem fit:** language, idioms, references, and supported platforms match real users in every supported locale.
4. **Craft (design, motion, copy, code):** leading-finished-work polish per `code-production` and `experience-design`; apply [visual checks](#visual-checks) to new or substantially redesigned surfaces and visual deliverables (minor edits scale under P2).
5. **Functional, edge-case & runtime soundness:** real-layer behavior, error paths, hard states, responsiveness, and migrations work end to end.
6. **Locked intent & authorities:** settled decisions, scope bounds, rules, and owning product/architecture docs hold throughout.

Scope verdicts to the requirements the judge can verify. Every QA pass and review closes with one concise **Highest-standard verdict** line under [Finding filter and falsification](#finding-filter-and-falsification), naming only blocking gaps or unverified dimensions rather than filling a mandatory per-dimension scorecard table:

- `MEETS BAR`: observed at leading-finished-work quality on the exact candidate with no blocking defect (optional `medium`/`low` polish never blocks).
- `BELOW BAR`: observed **blocking** gap (`critical`/`high`—broken premise/value, fabricated asset, core-journey failure, red-line/intent violation, or broken rendering or playback that defeats delivery), naming defect and impact.
- `UNVERIFIED`: applicable dimension whose judging layer or prerequisite was blocked/unobserved, naming gap and next owner (never passes).

Never trade quality for speed: close substantive gaps in-pass. **Independent review** runs in **one round with no re-review**: the owner settles blocking (`critical`/`high`) findings and diff-checks repairs in place, and judges optional `medium`/`low` suggestions by marginal cost-benefit (taking trivial zero-risk cleanups on touched lines while skipping speculative edge-case hardening, defensive bloat, or separate test scaffolds—neither fixing every nit mechanically nor banning worthwhile small cleanups); if Round 1 exposes systemic architectural failure or scope blow-up, stop-loss immediately (open a draft or escalate to the user) rather than stacking re-review rounds.

**Functional QA** stays convergence-driven. Cover the full journey first, batch blocking fixes, then recheck repaired paths and affected states until they meet the bar. Escalate when blockers fail to converge, require a direction or tradeoff decision, or exceed remaining risk or authority.

## Visual checks

For UI, design canvases, artboards, promotional media and other visual deliverables, the producer checks the work directly. The user alone judges aesthetics, creative direction, pacing and appeal from the [actual work](review-presentation.md#presentation-contract). Technical verdicts cover observable requirements only. Never dispatch a separate visual reviewer or use a model to rank or veto creative choices.

- **Screen for defects.** On each version, use only the deployment's locally invoked decision-model check in the matching mode on rendered captures, within privacy and budget limits. Confirm flags on the artifact. If unavailable, unauthorized or inconclusive, record the gap and inspect locally.
- **Verify the result.** Run the [walkthrough](../../qa/references/walkthrough.md) even when the screen flags nothing. Use deterministic checks for geometry, frame boundaries and audio/video integrity. Check each format and verify the running build separately from pre-code artboards. Repair confirmed blockers and repeat affected checks on the revised work. Keep confirmed defects open until fixed. Mark any required visual, layout, or playback dimension lacking qualified observation `UNVERIFIED` (never `MEETS BAR`). If the medium or architecture cannot meet the commitment, escalate immediately with evidence and options.

Keep functional QA and required independent code or governance review under [Owner acceptance](#owner-acceptance). Exploratory research and inspiration samples follow [reference checks and triage](exploration.md#reference-checks-and-triage).

## Owner acceptance

Acceptance predicates state observable real-world behaviors (who, under what conditions, acts and observes what), infra/CI/deps included; green CI, unit tests, builds, wiring, and deploy logs are prerequisites, never completion proof. Close every agent-reachable predicate at its **earliest real layer** (PR head/local real runtime when sufficient, else deployed/distributed build before closing). Request only unavoidable user-only observations; the user judges value, taste, risk, and irreversible authorization after objective checks (`judged by the user`).

Each predicate requires:

1. **Predicate & exact state:** candidate, environment, and representative input or stored state.
2. **True judge:** machine, live authority, independent judge, or user. Classify risk honestly under the 3-tier shift-left split by the highest-consequence path or state the change touches (diff size and hotfix urgency never downgrade risk): simple reversible changes skip both pre-code red-team and post-code cross-family review; complex reversible cross-module or stateful features rely on a brief [Pre-code red-team](production.md#pre-code-red-team) plus executable stateful/runtime tests instead of post-code cross-family review; **high-risk** covers irreversible actions (money, unrestorable deletion), real-user changes (auth, permissions, payments, privacy, data), **and any tool, plugin, or script (including personal/single-user repos) modifying credential, login/auth, billing/quota guardrail, provider auth-health or quota-alert filtering, irreversible-deletion or durable write-ahead/archive-deletion guard, or cross-host execution control paths** (ordinary UI, display, cache, or local UX edits that do not affect those protected paths are not high-risk and skip cross-family review)—all high-risk changes require one read-only cross-family post-code review regardless of labels, and a pre-code red-team never replaces it. Plain prose, rule, skill, or doc edits stay reversible on `writing-for-agents` self-check and deterministic checks **only with no material permission, sandbox, approval, or write-scope impact and when neither the user nor deployment model routing requires an independent judge**. Deployment routing selects the judge and handles missing cross-family carriers (note gaps in the [report](../SKILL.md#records-and-closure)); whenever required cross-family independence or required reasoning effort is unavailable or degraded on a high-risk change, standing merge authorization does not apply—open a draft PR or obtain explicit user risk sign-off before merging. Derive auth, billing, deletion, and privacy cases from locked Acceptance before seeing implementation.
3. **Discriminating power:** expected outcomes trace to authority (never implementation) and distinguish required behavior from failure (preferably red on unfixed code); root fixes add a new failure-class case alongside P3 path coverage. A stand-in proves only its own layer; reworded prose is judged by a qualified reader, not a test. For filtering, cleanup, archiving, or [blocking guards](#blocking-guards), verify **paired outcomes** against real or read-only host data before claiming closure—prove zero false drops (safety) and inspect remaining or retained items in kind so silent false blocks cannot hide behind aggregate skip counts.
4. **Settled result:** missing, empty, refused, timed-out, pending, stale, or wrong-state evidence is unknown and blocks completion.

Safety claims state the strongest level reached (`asserted`, `cited line`, `failure path`, `executed`, `reproduced`). Independent judgment requires a fresh verifier; the owner's read never substitutes. Match verification depth to P2 credible harm and recoverability: invest full depth in genuine hazards, hard builds, and root fixes while omitting zero-risk-reduction ceremony; closeout cleanup and record-keeping follow [Records and closure](../SKILL.md#records-and-closure).

### Auth and state-write triad

For authentication, authorization, or access-controlled state-writing features (create, save, favorite/bookmark, update, or delete), acceptance requires all three observed on the real target layer:

1. **Unauthorized or guest denial:** unauthenticated or disallowed requests are rejected cleanly with zero unintended state write.
2. **Real authenticated positive success:** an authorized test identity completes the actual write operation successfully end to end.
3. **Independent persistence readback:** a subsequent independent read confirms the persisted record and associations match expected state (cleaning up test data afterward).

For unauthenticated or local-only state writes with no access boundary under governing policy, acceptance requires legs 2 (real positive write) and 3 (independent persistence readback). Missing any applicable leg forces `UNVERIFIED` and blocks advancing to the next stage or claiming closure. Negative denial alone never establishes positive write availability.

### Blocking guards

For every change to a blocking or fail-closed guard, use the governing policy to identify who must be blocked and who may proceed. This includes admission, billing and quota isolation, permissions and approvals, circuit breakers, backoff, brakes, validation and safety checks.

Test that each real hazard is blocked. Pair every denial test with a positive test under the same conditions showing that unaffected subjects can complete ordinary operations and ongoing foreground work can continue.

Where telemetry or a read-only dependency can fail, go stale or report an unknown result, exercise both outcomes through the fault and recovery in the same session. Missing required proof still blocks the protected action. Verify that a latch stays within its scope and clears without a restart or manual reset once the policy permits the action again.

### Agent-invoked protocols

Before introducing a model-invoked tool, optional structured parameter, or model-supplied label, apply P3 design filtering first: prefer host- or server-side safe defaults and deterministic hooks whenever the system can infer the invariant reliably. Add or change an agent-invoked protocol only when the model itself must supply semantic intent; ship its discovery surface (system-prompt guidance, owning rule, or runtime instruction visible at decision time) and reconcile or retire competing rules in the same change.

Unit and schema tests verify plugin plumbing only, never real model discovery or harness serialization. For any new or changed agent-invoked protocol, delivery Acceptance at the earliest real layer requires one paired cold real-model probe through the target harness with its real loaded instructions and tool-exposure mode (omitting tool or field name hints from the user prompt unless the feature itself injects them):

1. **Natural positive scenario:** a fresh session independently discovers and invokes the protocol on the first attempt with valid wire arguments (exposing lazy-load blindness, competing rules, generation-order conflicts, and harness serialization quirks).
2. **Negative abstention control:** a paired scenario where the condition does not apply completes cleanly without false invocation or prompt bloat.

Skip this probe for ordinary UI, display, cache, or internal changes that do not alter an agent-invoked protocol. When a structured protocol ships alongside a legacy text or heuristic fallback, pair it with a read-only post-deploy diagnostic observation comparing structured adoption against fallback usage and first-attempt errors on settled sessions using sample-based sequential early-stopping (triggering repair investigation as soon as mathematical futility is reached rather than waiting out a fixed calendar window, while remaining diagnostic—never a hard pass-rate target that invites prompt stuffing) so dead protocols get repaired or deleted and redundant legacy fallbacks can be retired once adoption stabilizes.

## Predicate closure

Each predicate closes **confirmed**, **refuted**, or **unjudgeable**. Refuted predicates or refused required actions block completion until repaired or Direction changes. A predicate is unjudgeable only when objectively unreachable by agents (physical device feel, external human/vendor gate, or non-existent users—never a reachable live environment, test account, or vendor round-trip within budget), naming missing layer and settling observation. When reachable predicates pass while a required behavioral predicate stays unjudgeable, close only as a labeled **staged handoff** leading with each unverified behavior, reason, and next owner.

Only remaining value, taste, risk, or irreversible-authorization predicates keep a blocking completion gate (done / needs adjustment / pause); reversible deliveries close asynchronously. Changes modifying live runtimes, plugins, or hooks run an immediate isolated deployment canary on the first updated host before broader rollout. Distinguish **delivery-time live behavior** (part of closure) from **later-real-use effects** (retention, multi-run efficiency), which hand to the Manager with baseline, refuting observation, sample-based stopping criteria (reserving fixed calendar windows strictly for effects objectively constrained by natural calendar cycles), and keep/adjust/withdraw conditions ([After delivery](../../manager/SKILL.md#after-delivery)). Any defect known to have reached a user or production closes only when root-fixed and escape-classified via [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md).

## Evidence reuse

Evidence carries forward only when all inputs and observation conditions stay unchanged. Across a rebase, equal `git patch-id --verbatim` proves unchanged content (still re-run deterministic checks on composed head). At release, bind receipts to the released artifact and re-observe only what deployment can change.

## Verifier dispatch

For cross-family code or conformance review, send a **zero-spoiler review envelope** using **Claim-Check artifact handoffs** ([Verification carrier](runtimes.md#verification-carrier)): pass immutable pinned references (exact commit SHA or file SHA-256 plus the zero-spoiler envelope path) and receive back a structured verdict path instead of scraping or relaying raw child activity transcripts. Include only the locked commitment, exact artifact state (SHA / base..head / paths), raw authorities, locked Acceptance, scope boundary, writing brief or approved review object if applicable, and needed skill excerpts. Quote user decisions verbatim with source and date, cleanly separated from dispatcher notes. Add the [global-rules excerpt](production.md#topology) if the receiver does not load global rules. Omit producer reasoning, fix defenses ("all defects fixed"), pre-populated defect lists or verdict/conclusion columns, waiver dichotomies, step checklists, reply templates, and target brand or identity hints inside blind or logo-off evaluations.

Prompt-cache reuse never waives fresh-context isolation. Each independent judge starts fresh for each commitment, high-risk change or separate task, without prior verdicts or another task's context. **Trace complete end-to-end user journeys and cross-layer seams** (e.g., auth/login → cache invalidation → UI refresh → live use) beyond the static diff and apply [Finding filter and falsification](#finding-filter-and-falsification).

Run disjoint independent verification tracks in parallel. Join findings once with stable IDs, authenticate evidence on the exact candidate (rerunning cited commands), and settle each as fixed, wrong, intentional, or immaterial; unsupported findings or checks showing no Intent/Acceptance failure are wrong. Settle blocking findings in place without a second review round, weighing optional `medium`/`low` items by marginal cost-benefit; never write 1-to-1 per-finding regression test suites (fold only an unguarded high-severity invariant gap into an existing behavioral or stateful suite as a minimal assertion), diff-check blocking repairs, and re-run invalidated checks/paths; unresolved authority questions go to the user. When post-review repairs change the head commit or any `critical`/`high` finding is dismissed as wrong, intentional, or immaterial, record the post-review diff scope and dismissed-finding rationale concisely in the PR or closeout summary. Gates read `no open critical or high finding on <object>`, never an approve verdict.

### Finding filter and falsification

Every candidate passes this filter before reaching Findings; filtered or disproved items move to Rejected with a one-line reason. Resist nitpick inflation—when only nits survive, state plainly that the artifact is sound:

- **Evidence, reachability & abstraction:** reject candidates lacking verifiable evidence of Intent/Acceptance failure (command + output for code; location + reasoning for prose/design), style/naming/structure preferences, unreachable hypotheticals, and proposed abstractions unless the artifact already varies a second way. Security/correctness candidates survive on weaker reach evidence and are rejected for reach only on positive proof of unreachability.
- **Independent falsification (broad-scan or multi-finding passes):** whenever a review or QA run is a broad scan OR surfaces multiple candidate findings, test each candidate through an **independent evidence path** (live repro on the exact artifact, real call/reader-path trace, or verifying whether an existing guard/caller constraint already blocks it—never repeating the initial inference). Partition explicitly: (a) **survives** → emit in Findings; (b) **disproved** → move to Rejected with one-line reason; (c) **un-disproved security/correctness invariant violation, or blocked decisive probe** → never silently reject; emit scoped with observed evidence level or mark `UNVERIFIED` / `NOT RUN` / `BLOCKED`.

## Failure diagnosis

Diagnose cause first (changed commitment, implementation defect, environment fault, stale evidence, or correlated error). After two fixes on one premise fail the same check, test the premise directly before a third. Use [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md) for hard or recurring bugs; reopen Direction only when the remedy changes a user-owned dimension.

## Dependency waits

Before repairing a blocking fault, check if another agent is already repairing it; if so, arm a bounded wait on its terminal result, verify the live outcome, and continue (timeout wakes the owner to act, never to mark success). Otherwise repair within authority and escalate out-of-bounds choices via [Handoff](direction.md#handoff).
