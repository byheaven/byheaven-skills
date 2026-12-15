---
name: code-production
description: Code editing and checking method for one bounded change. Use when producing or editing code under a locked objective and Acceptance, whether as the coordinating agent or as a dispatched worker.
---

# Code production

Before the first edit, if the change adds or reshapes a type, module, stored data, or file/record-writing command, read [references/structure.md](references/structure.md) first.

Before any Git repository action (install, build, test, check, edit), follow [Shared checkout](../task-owner/references/repo-integration.md#applicability-and-boundary).

- In Bun repos, use `~/.bun/install/cache` with `bun install --offline` (setting `BUN_INSTALL_CACHE_DIR` if needed; if unwritable, copy-on-write clone with `cp -cR` on macOS or `cp -R --reflink=always` elsewhere). Never fresh-install into `/tmp`.
- Make the simplest coherent change that hits the settled [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar) in-pass. Modify or delete before adding; remove the superseded path in the same candidate. Bring substandard foundations the change builds on up to standard—rewriting cleanly and reporting reversible scope after (ask first only for irreversible actions or team-repo boundaries)—without touching unrelated or concurrent work.
- Express intent through naming, types, and structure; put broader rationale and contracts in commits, PRs, or docs. Keep comments to brief `why` notes for non-obvious invariants or external constraints, tooling directives (`@ts-expect-error`, `/* @vite-ignore */`, `/// <reference />`), and legal headers; fix lint issues in code rather than suppressing correctness rules.
- Before handing over, review your own diff once and cut narrating comments, defensive checks on trusted internal paths, and type bypasses.
- In a sweep, migration, or repeated multi-unit check, make breaks point to the causing unit; reuse an existing script or write the smallest rerunnable one and keep the invocation as a receipt (trivial visible edits need none).
- Stay inside your round's locked boundary and report outside debt as follow-ups (owners widen only within allowance and report why). Human-facing surfaces follow `experience-design` in a dedicated UI/experience slice.
- Repo testing standards add to—never weaken—the rules below.
- **Red-First (Acceptance-First) for trust boundaries & cross-layer state journeys:** before implementing a **trust boundary** (auth, credentials, billing/money, deletion, privacy, host/permission floors) or a **cross-layer state journey** (async/cache/UI-sync/recovery transitions), write a failing (**red**) behavioral test or real probe from locked Acceptance first so an external executable referee proves the fix turns it green. Also add behavioral tests for bug repros (red on unfixed code), decided requirements, and complex pure-logic invariants (parsers, schedulers, property tests). Keep UI visuals, motion/frame-rate, and ordinary localized edits free from mechanical TDD, and skip redundant tests when existing checks already cover the behavior.
- Test through public interfaces and real seams. Never add self-confirming or restating tests (fake protocol mocks asserting your own outgoing payload or invented upstream responses, constant/copy/roster mirrors, mock-call-only assertions, or expectations recomputed like the implementation). Delete or rewrite broken restating tests instead of mirroring updated copy. Committed tests run production code or formal contracts; one-time observations belong in result evidence.
- Run the smallest checks directly judging changed predicates; broaden to regression/build only when impact or uncertainty warrants it. Record exact command, exit/result, and raw output location. Silence, timeout, malformed output, or skipped checks are never a pass.
- For performance targets (speed, latency, memory, size, frame rate, cost), read [references/performance.md](references/performance.md) before the first edit.
- Loaded domain skills do not widen scope or alter Acceptance.
- Any wait you own (probe, check, deploy, started process) stays owned until terminal state or its stated bound.
