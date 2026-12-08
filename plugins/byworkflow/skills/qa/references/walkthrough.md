# Visual and first-time-user walkthrough

A fresh independent observer—with **zero producer reasoning and without reading source code first**—inspects every new or substantially redesigned human-facing feature, UI, dashboard, or flow on the real rendered build and returns grounded findings.

## 1. Five-second blind scan (first pass, visual-only)

Open **full-page** renders across target viewports and themes with realistic live data before reading any implementation details or author notes:

1. **Five-second verdict:** within five seconds of looking at the screen, can a cold person state what this surface is for, grasp its primary signal or pattern, and see what is interactive or actionable next?
2. **Signal, encoding, and complexity audit:** check whether preattentive visual channels (hierarchy, position, proportion, color, interactive overview-to-detail) carry meaning before prose and whether avoidable choices or host-duplicated controls are absorbed into smart defaults—flagging both noise (prose walls, backend-field dumps, decorative chartjunk, redundant toggles) and bare text-and-number collages.
3. **Depth, signifiers, and craft fit:** check whether spatial layering, surface contrast, interactive signifiers, typography, and aesthetic tone feel like a finished product matched to the product's Vision across the entire page (below the fold included, never hero-only)—not a sterile, flat wireframe.

Any screen that fails on either side—forcing prose reading, dumping raw backend fields, exposing redundant controls/choices, or collapsing into a flat, dry, signifier-poor text-and-number collage that lacks finished craft—scores **`BELOW BAR`** (blocking—never downgraded to minor polish).

## 2. Live journey and hard states

After the blind scan, operate the real build end to end as a newcomer trying to complete the core job across target viewports:

- Confirm every primary action and interactive visualization gives immediate proportional feedback and completes without dead ends, layout jumps, clipping, or console/runtime errors.
- Probe relevant hard states: empty, loading, failure/retry, rapid repeat action, restart/reopen, narrow viewport, and light/dark theme.
- Check ethical red lines ([`red-lines.md`](../../experience-design/references/red-lines.md)) whenever the flow touches cost, irreversible actions, privacy, sharing, or leaving.

## Findings

Each finding names the exact screen/state, what breaks clarity, craft, or functionality, its severity (`critical`/`high` blocking vs `medium`/`low` optional polish), evidence path, and the simplest fix. Separate **product** defects from **harness noise**. Run the full blind scan and journey on Round 1; on Round 2, re-check only repaired paths and affected visuals within the bounded QA round cap in [Highest-standard bar](../../task-owner/references/evidence.md#highest-standard-bar).
