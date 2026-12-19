---
name: docs-audit
description: "Evidence-driven documentation and knowledge-base audit, drift reconciliation, deduplication, and safe cleanup. Use when asked to audit, clean up, tidy, deduplicate, or reorganize repository documentation or a personal Markdown/wikilink knowledge base, check documentation drift against live code or state, or tighten doc hygiene into shrink-only checks."
---

# Documentation audit

Audit a repository's documentation or a Markdown/wikilink knowledge base for high-leverage entropy and turn verified findings into bounded, reversible cleanups and durable checks. **Audit mode is read-only by default**; edit, move, or archive files only after cleanup scope is authorized, using [references/remediation.md](references/remediation.md).

Stay distinct from sibling skills: source-code debt lives in [`codebase-audit`](../codebase-audit/SKILL.md), auditing or pruning agent instructions, rules, skills, and prompts lives in [`writing-for-agents`](../writing-for-agents/SKILL.md) (and its [`prompt-audit.md`](../writing-for-agents/references/prompt-audit.md)), and drafting human-read prose lives in [`content-creator`](../content-creator/SKILL.md).

## Leverage bar

Documentation debt is worth fixing when it **actively misleads current readers or buries live authority**:

- **Truth drift:** current docs contradicting live code, schemas, commands, or verified reality (stale verification pins, outdated product or architecture descriptions, broken commands).
- **Authority collision:** multiple active documents claiming ownership of the same scope or copying facts instead of linking one semantic owner.
- **Zombie and unretired surface:** `archived`-staged notes lingering in active folders, completed task records sitting in live queues, stale drafts, or unreferenced task-period design and evidence packages.
- **Prescriptive bleed (authority overreach):** Tier-1 direction, alignment, blueprint, or governance docs hardcoding UI control checklists, fixed layout slots, sample copy, or implementation steps that constrain future design/execution beyond true outcomes and red lines—or Tier-2 current-product snapshots framed as binding constraints on new work.
- **Navigation and contract breaks:** broken relative links or wikilinks, unreachable authorities missing from their entry index or manifest, or shrink-only allowlists carrying resolved or unpruned debt.

**Quiet notes stay.** Historical archives, journals, reading clips, and stable personal notes that neither compete for active authority nor mislead current work stay untouched; cosmetic reshuffling and speculative taxonomy rewrites break links without compounding value. **A short or empty finding list is a valid outcome** when a surface is already clean.

## Audit workflow

1. **Ground in surface authority and safety model.** Read the target's instruction file (`AGENTS.md`, doc architecture rules, manifests, or index docs) and classify the surface:
   - **Versioned repository docs:** live code and executable contracts are truth; Git history provides undo; record manifest/CI gates, governance boundaries, and active overlapping branches.
   - **Personal or wikilink knowledge base:** the user's own notes and decisions are truth; confirm whether version control exists, which native link-preserving move command and sync/version recovery apply, and which directories are read-only archives or raw inputs.
   List existing deterministic doc, link, or hygiene checks so the audit reuses them instead of duplicating them.
   *Done when authority files, surface type, existing checks, undo mechanism, and excluded passive/archive directories are named.*

2. **Target with deterministic signals before reading prose.** Run the target's existing doc/link/hygiene checks first, then run the bundled zero-dependency read-only probe from this skill's directory:

   ```bash
   python3 <skill-dir>/scripts/doc_signals.py <target-root>
   ```

   Pass `--scope <subdir>` to focus on active trees (repeatable), `--exclude <dir>` for additional passive directories, or `--format json` for structured output. The probe measures broken Markdown links and wikilinks, active-directory `archived`/`done`/stale-`draft` mismatches, exact duplicates and active title collisions, lagging or unreachable `verified-at` commit pins, unreferenced mockup/prototype directories, and existing guardrails without mutating any file.
   *Done when existing check outputs and measured probe signals are recorded with exact commands, scope, and counts.*

3. **Inspect top candidates against ground truth and filter ruthlessly.** Read the highest-leverage files and their ground truth directly (live code, Git history, canonical owners, link targets) to discard false positives such as template placeholders, example paths, intentional historical quotes, or valid derived views. Every surviving finding must clear this filter:
   - Grounded in exact `file:line` (or path) and directly observed contradiction, break, or duplication.
   - Names a concrete cost to current readers or agents—never cosmetic preference, bare file age, raw length alone (where trimming would drop a factual condition, exception, ownership, or failure mode), or invented taxonomy.
   - Keeps verified facts, inferences, and unchecked areas explicitly distinct.
   - Maps to the simplest root fix and states blast radius (backlinks, manifests, CI contracts, derived dashboards, or sibling runtimes).
   *Done when every surviving finding is independently checkable and low-signal noise has been discarded.*

4. **Classify by action class and reversibility.** Assign each surviving finding one primary action class:
   - **Subtract:** archive or retire zombie artifacts, completed task records, unreferenced task-period bundles, or obsolete copies.
   - **Consolidate:** merge competing active authorities into one canonical owner, demoting predecessors with explicit supersession pointers.
   - **Reconcile:** update drifted current docs to match verified live truth, strip prescriptive UI/implementation checklists out of Tier-1 direction docs (or clearly mark current-state snapshots as non-constraining compatibility records), repair broken links/anchors, or register missing index/manifest entries.
   - **Ratchet:** shrink an existing allowlist or encode a recurring mechanical class into a deterministic check rather than adding prose rules.
   - **Keep quiet:** note checked areas intentionally left untouched, with the reason, so readers know they were not missed.

   Tag each candidate as **reversible under target rules** (executable directly once cleanup is authorized, including in team Git repositories) vs. **irreversible or human-owned** (permanent deletion of unversioned personal content, changing commitments/Vision/policy prose, ambiguous competing content judgments, or repo-reserved human approval gates).
   *Done when every finding carries an action class, blast radius, and reversibility/authority label.*

5. **Deliver a decision-ready report.** Present the audit report in the conversation or task record (keeping scratch artifacts out of the audited tree) containing:
   - **Baseline snapshot:** surface type, scope, existing checks run, probe summary, and headline metrics.
   - **Ranked findings:** ordered by leverage (highest impact-to-risk first), each with exact location, observed evidence, reader/agent cost, blast radius, recommended root fix, and reversibility tag.
   - **Recommended wave plan:** Wave 0 (reversible subtractions, mechanical link/index repairs, allowlist shrinks) before Wave 1+ (semantic drift reconciliations and authority consolidations), separating reversible slices ready to execute directly from items requiring human judgment.
   - **Intentional exclusions and unknowns:** quiet archives/notes left alone and any surface not directly checked.
   *Done when a decision-maker can authorize cleanup—or accept a clean verdict—directly from the report without re-investigating.*

## Executing authorized cleanup

Load [references/remediation.md](references/remediation.md) before the first edit, move, or archive whenever cleanup is authorized. Keep audit mode strictly read-only until cleanup scope is settled.
