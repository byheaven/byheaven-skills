---
name: qa
description: "Real-layer QA of changes at PR/local or deployed/distributed builds (env, bindings, vendors, release candidates). Use for QA passes, regressions, or walkthroughs."
---

# QA

QA observes one change on the real build and returns a **verdict** per item with raw evidence, closing with an explicit verdict under [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar). For human-facing interactive surfaces, observe the complete end-to-end journey (transitions, responsiveness, layout stability, live feel), not static snapshots alone. QA is read-only unless the project overlay grants a write; every finding returns to the sender, while Acceptance stays with the task owner ([Owner acceptance](../task-owner/references/evidence.md#owner-acceptance)).

## Verdicts

Each item ends **PASS**, **FAIL**, **NOT RUN** or **BLOCKED**:

- **PASS:** required outcome observed on the stated build by a check able to fail. Separate real-layer passes from qualified stand-in passes (`PASS (emulated 320 px)`, `PASS (stubbed 410)`); ground any stand-in contract (inputs, defaults, and override precedence) in the real target so it cannot mask real-layer defects, and observe the real layer directly whenever reachable. A stand-in pass on an [always-QA](#always-qa) class never satisfies `MEETS BAR` on its own—leave the unverified real layer `UNVERIFIED` until observed directly or handed off explicitly.
- **FAIL:** observed outcome contradicting expected behavior, with reproducing steps.
- **NOT RUN:** unexecuted, unsettled evidence ([Owner acceptance](../task-owner/references/evidence.md#owner-acceptance) item 4), unread, skipped, unqualified stub, or correlated repeat.
- **BLOCKED:** prerequisite outside QA's reach is missing (account, device, access, quota); name it and what unblocks it.

## Always-QA

Always run at **full** depth for: sign-in/identity; money/payments/balances; writing or deleting user data (including saves and migrations); privacy/sharing/permissions; irreversible operations; major version bumps of shipped dependencies. A project overlay may add classes, never remove one.

## Project overlay

The deployment's QA overlay declares: runner, carriers, non-production environments and build/backend verification, test identities and sign-in route, identifiers to mask and secrets never to print, request guard, paid/metered budgets, feature-map location/format, extra [always-QA](#always-qa) classes, shared-machine rules, evidence location, result route, and issue filer. If identity, environment, or secret rules are undeclared, stop before the first request and ask per [Asking](../task-owner/references/runtimes.md#asking): "The QA overlay for <project> does not declare <item>. What should this run use?" Other gaps use this skill's defaults and are named in the report.

## Steps

1. **Pin the subject.** Observe at the earliest real layer per [Owner acceptance](../task-owner/references/evidence.md#owner-acceptance) (PR head/local build when sufficient; deployed/distributed build when deployed env, live bindings/secrets, external vendors, or release-candidate QA apply). For deployed builds, verify merge/release SHA, CI, deploy run, served version/SHA, presence of the change, and intended non-production backend (a local build requires a stand-in qualifier); open the report with exact observed SHA, build/deploy, and environment.
2. **Plan the items.** Derive items from Acceptance and diff-reached features via real consumers and the feature map (name unmapped features with substitute coverage), scaling depth and carrier weight to breakage risk (P2): human-facing interactive changes and [always-QA](#always-qa) classes get **full** depth on Round 1 (every step and transition of every touched feature), with targeted functional rechecks per [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar); reserve heavy isolated daemon or multi-host test harnesses for lifecycle, IPC/boot, cross-host runtime, or safety-isolation needs where no lighter real layer suffices. For new or substantially redesigned UI, artboards and visual deliverables including promo media, follow the producer's [visual checks](../task-owner/references/evidence.md#visual-checks). Scale minor edits under P2 and reuse evidence only for the same flow and build.
3. **Plan the hard states.** Start from the task's [state matrix](../task-owner/references/production.md#state-matrix) when present, and derive only reachable failure/boundary states from what the change actually alters (retry/idempotency, restart/reopen recovery, revoked/expired/deleted data, cross-identity or multi-device isolation). For blocking policies, include the [paired guard tests](../task-owner/references/evidence.md#blocking-guards). For authentication, authorization, or state-writing changes, require the applicable legs of the [auth and state-write triad](../task-owner/references/evidence.md#auth-and-state-write-triad). For new or changed model-invoked tools, optional structured fields, or model-supplied labels, run the paired cold real-model probe under [agent-invoked protocols](../task-owner/references/evidence.md#agent-invoked-protocols). Prefer the real cause, qualify any stand-in, and name unreachable states with reason.
4. **Arm the run.** Route temporary outputs to [per-run scratch](../task-owner/SKILL.md#delivery). Test sign-in through the real sign-in route (sanctioned test sign-in for downstream routes; pre-seeded sessions never prove sign-in). Whenever a client could carry a real identity, place and verify a **request guard** marker before the first request so only test-identity requests hit the non-production host. Declare paid/metered budgets (default 0), take any shared-machine lock, and record baseline state before mutation.
5. **Run each item.** Drive through the overlay's carrier as a user (device farm first for multi-device compatibility/crash/startup when available; keep identity/save/time-window checks where identity is controlled). For interactive builds and media, follow the [walkthrough](references/walkthrough.md). When a result surprises, run a **control** (pre-change build, alternate font, machine, or identity) before calling it a regression. On broad scans or multi-defect passes, apply [Finding filter and falsification](../task-owner/references/evidence.md#finding-filter-and-falsification) (clean independent repro on the exact build plus control) before emitting FAILs. Delegated runs follow [Delegating execution](references/delegating.md).
6. **Close & report.** Delete intermediate frame dumps once final evidence is saved, re-read baseline invariants, record spent budgets, restore environment (windows, builds, simulators, storage, processes, scratch), verify signed-in sessions, and scan all evidence for secrets or unmasked identifiers before sharing. Report per [report shape](references/report.md) via the result route, separating product defects, harness noise, and QA brief errors, and returning stale feature-map steps as corrected `action | command | observable` triples.

## Codifying E2E journeys

An implicit check that lives only in human memory does not exist for coding agents. Whenever QA exercises a critical user journey (high-impact flows and their failure paths) or catches an escaped or manual-only pre-release check, codify it into a deterministic one-command E2E test—or return it as a concrete codification candidate when QA is read-only. Keep automated journeys flake-free and hard to game: per-test seeded data, hermetic dependencies, user-facing semantic selectors, state-based waits (never fixed sleeps), multi-point outcome assertions, and a one-time fault-injection check proving the test fails when the feature breaks.

## Guardrails

- Test identities and non-production environments only; any check needing production or a real person's account is BLOCKED.
- Keep tokens, tickets, cookies, signatures, session values, and launch payloads out of commands, outputs, and files; mask user identifiers.
- One run at a time per shared physical device, foreground app, or shared sign-in; isolated headless browser runs with separate test identities may run concurrently while leaving personal apps/settings/sign-ins untouched. Stop immediately if a shared sign-in drops.
- Exceeding a declared budget stops the run and is reported.
