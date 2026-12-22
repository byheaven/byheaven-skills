---
name: codebase-audit
description: "Evidence-driven codebase health audit and targeted technical-debt removal. Use when asked to review a repository or subsystem for technical debt, architectural drift, dead code, hotspots, or best-practice gaps, or when executing an authorized structural cleanup and encoding its guardrail into repository checks."
---

# Codebase audit

Audit a repository or subsystem for high-leverage technical debt and turn verified findings into bounded, contract-pinned cleanups and permanent repository guardrails. **Audit mode is read-only by default**; edit source files only after the target slices and authority are settled, using [references/remediation.md](references/remediation.md).

Stay distinct from sibling skills: single-change implementation and local structure live in [`code-production`](../code-production/SKILL.md) (and its [`structure.md`](../code-production/references/structure.md)), single-PR independent judgment lives in [`verifier`](../../agents/verifier.md), and reproducing live defects lives in [`diagnosing-bugs`](../diagnosing-bugs/SKILL.md).

## Leverage bar

Technical debt is worth fixing when it actively taxes current or imminent work—measured by **churn × load** (high change frequency colliding with oversized modules, tangled boundaries, or duplicated state owners), **inner-quality entropy** hidden behind passing tests (duplicated complex logic re-implementing an existing owner, scattered conditionals missing a narrow waist, or undocumented regrettable tradeoffs), **dead surface** (unused files, exports, dependencies, or retired paths), **broken invariants** (missing boundary validation, type-system escapes, or untested trust seams), or **guardrail blind spots** (workspaces or layers outside existing lint, typecheck, or ratchet checks).

**Boring code stays.** Stable, local, rarely touched code that works cleanly is explicitly excluded from cleanup; cosmetic sweeps and speculative abstractions create regression risk without compounding value. **A short or empty finding list is a valid outcome** when a repository is already well-guarded.

## Audit workflow

1. **Ground in repository authority.** Read the repository's instruction file (`AGENTS.md` or `CLAUDE.md`), architecture and engineering standards, CI/lint/ratchet configuration, and active open pull requests or branches. Record team ownership boundaries, governance rules, and concurrent work in progress so the audit enforces the repository's real contracts rather than a generic checklist and avoids colliding with active teammate changes.
   *Done when authority files, existing deterministic guards, governance boundaries, and active overlapping work are named.*

2. **Target with deterministic signals before reading prose.** Run fast, rerunnable repository measurements instead of guessing from a directory tree:
   - **Evolution hotspots:** recent git commit churn crossed with file or module size to locate oversized files on active paths.
   - **Dead and orphan surface:** existing static analyzers (unused files/exports/dependencies, dead scripts, unreachable tests, or superseded configs); run what the repository already ships or a zero-mutation read-only probe.
   - **Escape hatches and coverage gaps:** type-checker escapes, lint suppressions, disabled tests, and workspaces missing lint, typecheck, or boundary enforcement that sibling workspaces carry.
   - **Boundary and coupling drift:** circular dependencies, cross-layer imports bypassing owning modules, duplicated schemas/helpers or re-implemented complex logic, scattered conditionals lacking a narrow waist, regrettable local workarounds, and governance or CI sprawl.
   Record exact commands, scope, and observed counts. *Done when candidate targets are ranked from measured repository output.*

3. **Inspect top candidates and filter ruthlessly.** Read the highest-leverage files and call paths directly, confirming raw probe hits against actual code, script definitions, and non-code consumers (runbooks, manifests, workflows) to drop false positives before reporting. Every candidate finding must clear this filter; drop anything that fails it:
   - Grounded in exact `file:line` locations and directly observed code or runnable command output.
   - Names a concrete maintenance, correctness, or velocity cost on current or imminent work—never a style preference, textbook ideal, or hypothetical future scale.
   - Distinguishes verified facts from inferences and marks unchecked layers as unknown.
   - Maps to the simplest root remedy and states its blast radius (callers, generated artifacts, wire/storage contracts, sibling runtimes).
   *Done when every surviving finding is independently checkable and low-signal noise has been discarded.*

4. **Classify by action class and ratchet potential.** Assign every surviving finding one primary action class:
   - **Subtract:** delete dead code, orphan exports, unused dependencies, retired flags, or single-caller pass-through layers (lowest risk, highest clarity gain).
   - **Reshape:** split high-churn god modules, unify duplicated state owners, or isolate leaked boundaries into independently verifiable slices.
   - **Ratchet:** encode a recurring mechanical class into a deterministic check, boundary test, or shrink-only ratchet list so the debt cannot grow back (prefer executable checks over adding prose rules).
   - **Keep boring:** note high-visibility areas checked and intentionally left untouched, with the reason, so readers know they were not missed.
   *Done when every finding carries an action class, relative effort/risk, and whether a repository check should permanently guard its class.*

5. **Deliver a decision-ready audit report.** Write the report to the task record or scratch path (never committing scratch artifacts into a repository unless requested) containing:
   - **Baseline snapshot:** scope, commands run, existing guardrails, and headline metrics.
   - **Ranked findings:** ordered by leverage (highest impact-to-risk first), each with `file:line`, observed evidence, concrete cost, blast radius, any regrettable tradeoff or missing narrow waist (with simpler alternative or why load-bearing), recommended root fix, and ratchet opportunity.
   - **Recommended wave plan:** Wave 0 (read-only guardrails and zero-behavior-change subtractions) before Wave 1+ (contract-pinned reshapes), explicitly separating work safe to execute now from work gated by team or governance approval.
   - **Before-vs-after visual comparison (architecture cleanup & cross-module refactor proposals only):** include a low-text, large-visual before-vs-after diagram per [Presentation contract](../task-owner/references/review-presentation.md#presentation-contract) so the decision-maker grasps the structural change at a glance (skip for small fixes or routine edits).
   - **Intentional exclusions and unknowns:** boring code left alone, active teammate PRs avoided, and any layer not directly measured.
   *Done when a decision-maker can approve individual slices directly from the report without re-investigating.*

## Executing authorized cleanup

Load [references/remediation.md](references/remediation.md) before the first source edit whenever a task authorizes executing one or more audit slices or adding a repository health ratchet. Keep audit and remediation strictly separated in scope: never expand a read-only audit into source edits without explicit authorization.
