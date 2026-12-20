# Safe documentation remediation

Load before editing, moving, archiving, or deleting any file for an authorized slice from a [`docs-audit`](../SKILL.md) report. Observe the target repository or knowledge base's own rules, manifests, and governance boundaries throughout.

## Authorization and reversibility

- **Execute reversible cleanup directly once authorized.** In both personal knowledge bases and team Git repositories, apply reversible fixes directly under the target's own rules and record the exact undo path (Git revert / PR close, native move back, or sync-history restore) in durable records. Reversible cleanup covers mechanical link and anchor repairs, archiving `archived`-staged notes or completed task records, syncing drifted current docs to verified live code or state, retiring confirmed dead task-period bundles in versioned repositories, updating indexes/manifests, and shrinking allowlists.
- **Pause for user confirmation only on irreversible or human-owned choices:**
  - Permanent deletion of unversioned personal notes, raw thoughts, or unique sources lacking reliable history recovery;
  - Changing durable human commitments (Vision mission/principles, strategy, external legal/policy wording) or resolving genuinely ambiguous competing content where live truth does not settle which version wins;
  - Crossing a repository's explicit human-approval gate (such as a protected governance approval rule).

## Surface tracks

Follow the safety contract that matches the target surface:

- **Versioned repository docs:** verify every factual claim against live code, schemas, or runnable commands before editing prose; update owning manifests, surface maps, and code anchors in the same change; remove confirmed dead task-period packages (unreferenced mockups, retired task audits, superseded guides) cleanly through Git rather than keeping parallel legacy folders; run the repository's doc, link, and contract checks on the exact final diff.
- **Non-Git or wikilink knowledge bases:** preserve unique user-authored thinking by demoting superseded notes to archive with an explicit supersession pointer (`superseded_by`) instead of deleting unconfirmed; move or rename exclusively through the knowledge base's native link-preserving move command (never raw filesystem `mv` when backlinks exist); leave tool-managed timestamps untouched; verify backlinks, sync recovery availability, and any local hygiene tests after edits.

## Sequence

1. **Verify undo and blast radius first.** Confirm a clean Git worktree or working sync/version recovery, then check indirect consumers beyond plain grep: backlinks, manifests, navigation sidebars, CI doc-binding scripts, templates, and generated portals.
   *Done when undo path and indirect consumers are confirmed before any write.*

2. **Subtract and re-home before rewriting.** Archive lingering `archived`-staged notes and completed task records, retire confirmed dead task-period bundles, repair broken links and heading anchors, and drop resolved entries from shrink-only allowlists before editing active prose.
   *Done when dead or misplaced surface is cleared and links stay resolvable.*

3. **Consolidate competing authorities to one owner.** Establish or update the single canonical owner, migrate active links and consumers to it, and mark every predecessor archived with a clear supersession pointer so two active owners never remain.
   *Done when one authoritative document owns each cleaned scope and predecessors point to it.*

4. **Reconcile drifted truth and restamp pins honestly.** Rewrite drifted sections directly from verified code or live state, linking to live owners instead of copying volatile lists. When trimming or tightening prose, preserve every factual proposition and prefer concrete rules, APIs, types, or failures over check-before-use abstractions per [`writing-for-agents`](../../writing-for-agents/SKILL.md#pruning) and [`Leading words`](../../writing-for-agents/SKILL.md#leading-words). Restamp verification commit pins (such as `verified-at`) only after actually comparing the whole document against that commit—never bump a pin mechanically without verifying content.
   *Done when reconciled statements match verified live state and every updated pin reflects a full check.*

5. **Tighten ratchets and prove entropy dropped.** Shrink allowlists for every fixed entry, encode recurring mechanical classes into deterministic checks rather than adding prose rules, and re-run both the target's checks and `scripts/doc_signals.py` on the final state to verify net signal reduction with zero new breaks.
   *Done when target checks pass and before/after probe counts confirm net reduction.*

## Handoff receipt

Return: the slice cleaned, files edited/archived/retired, before-and-after probe counts and target check outputs, links to recorded undo paths, any ratchet tightened, and items held for human confirmation or intentionally kept quiet.
