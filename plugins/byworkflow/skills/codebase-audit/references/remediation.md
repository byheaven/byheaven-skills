# Contract-pinned remediation

Load before editing code for an authorized slice from a [`codebase-audit`](../SKILL.md) report. Apply [`code-production`](../../code-production/SKILL.md) and [`structure.md`](../../code-production/references/structure.md) throughout, and observe the repository's own integration and governance boundaries.

**The structure changes; intended behavior stays intact.** When cleanup uncovers a real bug or missing feature, split it into its own task or commit and land the structural change first against the pinned contract.

## Sequence

Follow this order; skipping ahead turns refactoring into blind breakage:

1. **Pin behavior before moving structure.** Locate existing behavioral tests covering the slice's public contract. When coverage is missing or shallow, add a characterization test or runnable equivalence check that captures current observable behavior before reshaping anything (typecheck and lint are not behavior pins).
   *Done when a runnable check exercises the slice's public contract and passes on the unmodified baseline.*

2. **Check blast radius beyond grep.** Trace indirect consumers that symbol search misses: wire or JSON schemas, database columns, generated manifests, build/CI selectors, other runtimes or languages reading the same bytes, and feature flags. Identify the single safety fact the slice depends on and prove it as far down the evidence ladder as is cheap—ideally by running code against the real artifact (see [safety-fact verification](../../../agents/verifier.md#soundness--reality)).
   *Done when indirect consumers are accounted for and the slice's key safety fact is proven or explicitly bounded.*

3. **Subtract before adding, and complete the migration.** Delete dead code, collapse single-caller wrappers, drop redundant checks on trusted internal paths, and remove orphan references before introducing any new shape. When reshaping an internal API, migrate every caller and delete the legacy path in the same wave—leave no compatibility shims or parallel old-and-new implementations. Spot-check string references, docs, and manifests that renames miss.
   *Done when the old path is gone and only one supported shape remains.*

4. **Prove equivalence and reader-load gain.** Run the pinned behavior checks and affected repository gates on the exact final diff. Verify that the change demonstrably reduces reader and agent load (fewer layers, smaller active files, clearer ownership, or removed dead surface); revert any speculative tweak that fails this bar. Order commits so the history argues the change (behavior pin → subtraction → reshape → ratchet).
   *Done when behavior equivalence is observed on the final state and net reader load decreased.*

5. **Encode recurring classes into a ratchet.** Whenever the cleaned debt belongs to a mechanical class that future changes can reintroduce (unused exports, forbidden cross-layer imports, unchecked workspaces, runaway file growth on active paths), add or tighten a deterministic check or **shrink-only ratchet** (an allowlist or baseline that rejects new entries while permitting existing entries to shrink) instead of adding prose rules. Keep checks fast, deterministic, and grounded in zero-noise predicates so they never become maintenance sediment.
   *Done when the check fails on a newly introduced violation of the same class and passes on the cleaned tree.*

## Handoff receipt

Return: the slice cleaned, the behavior pin and equivalence output, the safety fact and how far it was proved, the net reader-load delta (lines/files/wrappers removed or modules decoupled), any ratchet added, and anything intentionally left untouched or reverted.
