---
name: code-production
description: Code editing and checking method for one bounded change. Use when producing or editing code under a locked objective and Acceptance, whether as the coordinating agent or as a dispatched worker.
---

# Code production

Before the first edit: if adding or reshaping a type, module, stored data, or file/record-writing command, read [references/structure.md](references/structure.md); for performance targets (speed, latency, memory, size, frame rate, cost), read [references/performance.md](references/performance.md); before any repository action (install, build, test, check, edit, git), follow [Shared checkout](../task-owner/references/repo-integration.md#applicability-and-boundary).

- In Bun repos, use `~/.bun/install/cache` with `bun install --offline` (`BUN_INSTALL_CACHE_DIR` if needed; if unwritable, copy-on-write clone with `cp -cR` on macOS or `cp -R --reflink=always` elsewhere). Never fresh-install into `/tmp`.
- Make the simplest coherent edit hitting [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar) in-pass: modify or delete before adding, retire superseded paths in the same candidate, and preserve unrelated or concurrent work (apply always-loaded P3 Methods for foundation rewrites vs. worker write bounds).
- Apply always-loaded code/comment clarity rules (`@ts-expect-error`, `/* @vite-ignore */`, `/// <reference />` tooling directives, legal headers, and brief `why` notes only); fix lint issues in code rather than suppressing correctness rules.
- Review your own diff once before handover to cut narrating comments, defensive checks on trusted internal paths, and type bypasses.
- For sweeps, migrations, or multi-unit checks, make breaks identify the causing unit using the smallest rerunnable script and keep the invocation as a receipt.
- Human-facing surfaces follow `experience-design` in a dedicated UI/experience slice. Loaded skills never widen scope or alter Acceptance.
- Repo testing standards add to—never weaken—the rules below.
- **Red-First (Acceptance-First) for trust boundaries & cross-layer state journeys:** before implementing a **trust boundary** (auth, credentials, billing/money, deletion, privacy, host/permission floors) or a **cross-layer state journey** (async/cache/UI-sync/recovery transitions), write a failing (**red**) behavioral test or real probe from locked Acceptance first so an executable referee proves the fix turns it green. Also add behavioral tests for bug repros (red on unfixed code), decided requirements, and complex pure-logic invariants (parsers, schedulers, property tests). Keep UI visuals, motion/frame-rate, and ordinary localized edits free from mechanical TDD, and skip redundant tests when existing checks already cover the behavior.
- Test through public interfaces and real seams. Never add self-confirming or restating tests (fake protocol mocks asserting outgoing payloads or invented upstream responses, constant/copy/roster mirrors, mock-call-only assertions, or expectations recomputed like the implementation); delete or rewrite broken restating tests instead of mirroring updated copy. Committed tests run production code or formal contracts; one-time observations stay in evidence.
- Run the smallest checks directly judging changed predicates, broadening only when impact or uncertainty warrants it. Record exact command, exit status, and raw output path; silence, timeout, malformed output, or skips are never a pass.
- Any started wait (probe, check, deploy, process) stays owned until terminal state or its bound.
