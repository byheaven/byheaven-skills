# Evidence assignment

P2 in always-loaded rules sets the evidence standard. This page defines what delivery evidence must prove and how reviewers judge it.

## Highest-standard bar

Every task—self-produced or dispatched—sets its highest-standard bar before producing, combining applicable core dimensions below with domain dimensions from [Practitioner's bar](direction.md#practitioners-bar) and owning standards. Producers, QA, and independent reviewers judge against that same rubric, never omitting an applicable dimension:

1. **Core premise and value truth:** every artifact, example, or claim proves the product promise rather than staging a hollow stand-in.
2. **Factual and third-party asset authenticity:** facts, citations, brands, icons, and assets come from verified primary sources; zero fabricated marks or invented data.
3. **Target-audience, locale, and ecosystem fit:** language, idioms, references, and supported platforms match the real user in every supported locale.
4. **Craft of design, motion, copy, and code:** visual hierarchy, motion, prose, and code reach leading-finished-work polish per `code-production` and `experience-design`; new or substantially redesigned surfaces are judged on full-page renders across viewports and themes by a fresh independent observer running the [5-second blind scan](../../qa/references/walkthrough.md) (minor edits scale under P2).
5. **Functional, edge-case, and runtime soundness:** real-layer behavior, error paths, hard states, responsiveness, and migrations work end to end.
6. **Adherence to locked intent and authorities:** settled user decisions, scope bounds, rules, and owning product/architecture documents hold throughout.

Every QA pass and independent review closes with an explicit **Highest-standard verdict** scoring every applicable dimension across four states, applying the nitpick filter ([Finding filter](../../../agents/verifier.md#checklist)) so minor polish never blocks delivery or opens extra rounds:

- `MEETS BAR`: directly observed at leading-finished-work quality on the exact candidate with no blocking defect; minor polish (`medium`/`low`) may be noted alongside `MEETS BAR` for optional cleanup without blocking.
- `BELOW BAR`: observed **blocking** gap (`critical`/`high`—broken premise/value proof, fabricated asset, functional/core-journey failure, red-line or locked-intent violation, broad visual/interaction breakdown, or failing `experience-design` / fresh 5-second blind scan), naming defect and impact.
- `UNVERIFIED`: applicable dimension whose judging layer or prerequisite was blocked or unobserved, naming the gap and next owner (never passes).
- `N/A`: genuinely inapplicable, with a one-line reason.

Never trade quality for speed: close substantive gaps in-pass, stopping once every applicable dimension meets the bar or polish adds no gain. **Independent review** runs in **one round with no re-review**—the task owner settles findings and diff-checks repairs in place. **QA** caps at **2 rounds by default**: Round 1 observes the full journey, the owner batches blocking repairs, and Round 2 runs a **targeted re-check** covering repaired paths, affected dimensions, and minimal regression smoke. If a blocking defect remains after Round 2, stop and escalate options to the user; only a real functional failure with a newly identified root cause permits one final targeted Round 3 (hard cap: 3 rounds).

## Owner acceptance

Acceptance predicates state observable real-world behaviors (who, under what conditions, acts and observes what result), including infra, CI, and dependency changes. Engineering checks (green CI, unit tests, builds, wiring, deploy logs) are prerequisites, never completion proof. Close every agent-reachable behavioral predicate at the **earliest real layer** that exhibits it: PR head or local real runtime before merge when sufficient, else deployed target or distributed build before closing. Request only unavoidable user-only observations. The user judges value, taste, risk, and irreversible authorization after objective checks (`judged by the user`).

For each predicate, evidence shows:

1. **Predicate and exact state:** candidate, environment, and representative input or stored state.
2. **True judge:** a machine, live authority, independent judge, or the user for value/taste/risk/irreversible authorization. Classify semantic effect honestly: **high-risk** covers irreversible actions (money, unrestorable deletion), changes reaching real users (auth, permissions, payments, privacy, or data), **and any tool, plugin, or script—even in a personal or single-user repo—touching credentials, login/auth flows, billing/quota guardrails, irreversible deletion, or cross-host execution**; all require one read-only cross-family review regardless of labels. Plain prose, rule, skill, or doc edits remain reversible on their `writing-for-agents` self-check and deterministic checks **only when they carry no material permission, sandbox, approval, or write-scope impact and neither the user nor deployment model routing requires an independent judge**. Deployment model routing selects the judge and handles missing cross-family carriers (note any gap in the [report](../SKILL.md#records-and-closure)). Derive auth, billing, deletion, and privacy cases from locked Acceptance before seeing implementation.
3. **Discriminating power:** expected outcomes come from authority, never implementation, and the check distinguishes required behavior from failure (preferably failing red on unfixed code); root fixes include a new case of the failure class alongside P3 path coverage. A stand-in proves only the layer it exercised. Reworded prose is judged by a qualified reader, not a test.
4. **Settled result:** missing, empty, refused, timed-out, pending, stale, or wrong-state evidence is unknown and blocks completion.

Safety claims state the strongest level reached: asserted, cited line, failure path walked, real code executed, or reproduced in the running product. Independent judgment means a fresh verifier is the judge; the owner's own read never substitutes for it.

## Predicate closure

Each predicate closes as **confirmed**, **refuted**, or **unjudgeable**. A refuted predicate or refused required action blocks completion until repaired or Direction changes. A predicate is unjudgeable only when its layer is objectively unreachable by agents (physical device feel, external human/vendor gate, or non-existent users—never a live environment, test account, or vendor round-trip within budget), naming the missing layer and settling observation. When reachable predicates pass but a required behavioral predicate remains unjudgeable, close only as a labeled **staged handoff** leading with each unverified behavior, why it was unreachable, and its next owner.

Only remaining value, taste, risk, or irreversible-authorization predicates keep a blocking completion gate (done / needs adjustment / pause). Otherwise reversible deliveries close asynchronously (complete, or labeled staged handoff).

Distinguish **delivery-time live behavior** (observable immediately on deployed/distributed builds within test budget—part of delivery closure) from **later-real-use effects** (retention, multi-run efficiency). Only later-real-use effects sit outside Acceptance: record baseline, refuting observation, and keep/adjust/withdraw conditions, and hand to the project Manager ([After delivery](../../manager/SKILL.md#after-delivery)).

Any defect known to have reached a user or production completes only when fixed at its root and classified with [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md) explaining why it escaped.

## Evidence reuse

Evidence carries to a new state only when every input and observation condition is unchanged. Across a rebase, equal `git patch-id --verbatim` proves unchanged content; still run deterministic checks on the composed head. At release, bind receipts to the released artifact and re-observe only what deployment can change.

## Verifier dispatch

Isolate each verification packet by review class, supplying the [global-rules excerpt](production.md#topology) whenever the receiver does not load global rules:

- **Blind scan / blind review (visual, UX, or cold-impression):** run in a **fresh context isolated from source code and code review**. Carry only artifact paths or rendered target, commit SHA/state anchor, raw primary authorities (Vision, product intent, verbatim user words), safety/output logistics, and result route. Omit feature/screen lists, Locked Scope summaries, known-defect tables, waiver dichotomies, implementation details, producer reasoning, checklists, and reply templates.
- **Cross-family code / conformance review:** pass locked commitment, exact artifact state (SHA / base..head / paths), raw authorities, locked Acceptance, scope boundary, writing brief/approved review object if applicable, and required excerpts of this skill; quote user decisions with date and place. **Require verifiers to trace complete end-to-end user journeys and cross-layer seams** (e.g., auth/login → cache invalidation → UI refresh → live use), never treating a static `git diff` scan alone as sufficient for multi-layer flows. Omit producer reasoning, pre-populated defect lists, waiver dichotomies, step checklists, and reply templates.

Join all findings once, assign stable IDs, verify each finding's evidence on the exact candidate (rerunning cited commands), and settle each as fixed, wrong, intentional, or immaterial; unsupported findings or checks showing no failure of Intent/Acceptance are wrong.

Every review is one round with no re-review and closes with an explicit [Highest-standard bar](#highest-standard-bar) verdict. The owner settles every finding in place, diff-checks blocking repairs, and re-runs invalidated deterministic checks and affected behavioral paths; unresolved authority questions go to the user. A gate reads `no open critical or high finding on <object>`, never an approve verdict.

## Failure diagnosis

On failure or recurrence, diagnose cause first: changed commitment, implementation defect, environment fault, stale evidence, or correlated reasoning error. After two fixes on the same premise fail the same check, test the premise directly before a third. Use [`diagnosing-bugs`](../../diagnosing-bugs/SKILL.md) for hard or recurring bugs. Reopen Direction only when the remedy changes a user-owned dimension.

## Dependency waits

Before repairing a blocking fault, check whether another agent is already repairing it. If so, arm a bounded wait bound to its terminal result, verify the live outcome on completion, and continue; a timeout wakes the owner to act, never to mark success. Otherwise repair within authority and escalate out-of-bounds choices via [Handoff](direction.md#handoff).
