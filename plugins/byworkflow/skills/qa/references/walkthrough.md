# Rendered work and live journeys

The producer runs [visual checks](../../task-owner/references/evidence.md#visual-checks) on the exact version for delivery. Check the rendered work against the agreed content and behavior.

## Render and playback

- **UI and canvases.** Inspect full pages across target viewports and themes with realistic live data. View each artboard at its intended size. Measure bounds, overflow, clipping and overlap, including below the fold. Verify that required content and actions remain visible and legible.
- **Promotional media.** Check the dimensions, crop and text bounds of each export. For video, play it at normal speed and verify duration, frame rate, cut boundaries, captions and end cards against the delivery requirements. Check expected audio streams, levels and synchronization. Inspect the first and last frames and any discontinuities.

## Subtractive critique

For interactive surfaces and their pre-code artboards, the producer applies [experience design](../../experience-design/SKILL.md) directly. Check whether removing a step, modal, control or line of copy preserves the user's ability to act. Treat confirmed violations of the following requirements as blocking:

- **Main-flow privacy or disclaimer leakage.** Keep routine policy in dedicated settings and policy pages. Preserve facts needed for consent at the decision.
- **Avoidable steps, modals or editors.** Use existing input, smart defaults and direct manipulation where they remove redundant work safely.
- **Explanatory filler.** Remove generic narration that duplicates visible state or actions. Preserve necessary instructions and accessible names.
- **Misused ephemeral feedback.** Keep errors, recovery steps, irreversible consequences and facts required to decide visible until resolved.

## Live journey and hard states

Operate interactive builds end to end as a newcomer trying to complete the core job across target viewports:

- Confirm every primary action and interactive element gives immediate proportional feedback and completes without dead ends, layout jumps, clipping, or console/runtime errors.
- Probe relevant hard states: empty, loading, failure/retry, rapid repeat action, restart/reopen, narrow viewport, and light/dark theme.
- Check ethical red lines ([`red-lines.md`](../../experience-design/references/red-lines.md)) whenever the flow touches cost, irreversible actions, privacy, sharing, or leaving.

## Findings

For each defect, name the screen, state, artboard or timecode, violated requirement, severity (`critical`/`high` blocking or `medium`/`low` optional), evidence path and simplest fix. Separate product defects from harness noise. Return findings to the owner for repair and verification.
