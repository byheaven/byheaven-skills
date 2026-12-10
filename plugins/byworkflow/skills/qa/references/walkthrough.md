# Visual and first-time-user walkthrough

A fresh independent observer—with **zero producer reasoning and without reading source code or the producer's brief first**—inspects every new or substantially redesigned human-facing feature, UI, dashboard, or flow on the real rendered build and returns grounded findings.

## 1. Five-second blind scan (first pass, visual-only)

Open **full-page** renders across target viewports and themes with realistic live data before reading any implementation details or author notes:

1. **Five-second verdict:** within five seconds of looking at the screen, can a cold person state what this surface is for, grasp its primary signal or focal point, and see what is interactive or actionable next?
2. **Clarity and complexity audit:** check whether avoidable choices or host-duplicated controls are absorbed into smart defaults and whether the screen communicates cleanly without forcing prose walls, raw backend-field dumps, overcrowded competing elements, or disclaimer walls.
3. **Craft and Vision fit:** check whether the overall screen (below the fold included, never hero-only) holds up as a leading finished product matched to the product's Vision and moment—without judging by rigid style formulas.

Any screen that fails clarity (overcrowded noise, prose walls, raw field dumps, redundant controls) or clearly falls short of finished-product craft matched to its Vision scores **`BELOW BAR`** (blocking—never downgraded to minor polish).

## 2. Live journey and hard states

After the blind scan, operate the real build end to end as a newcomer trying to complete the core job across target viewports:

- Confirm every primary action and interactive element gives immediate proportional feedback and completes without dead ends, layout jumps, clipping, or console/runtime errors.
- Probe relevant hard states: empty, loading, failure/retry, rapid repeat action, restart/reopen, narrow viewport, and light/dark theme.
- Check ethical red lines ([`red-lines.md`](../../experience-design/references/red-lines.md)) whenever the flow touches cost, irreversible actions, privacy, sharing, or leaving.

## Findings

Each finding names the exact screen/state, what breaks clarity, craft, or functionality, its severity (`critical`/`high` blocking vs `medium`/`low` optional polish), evidence path, and the simplest fix. Separate **product** defects from **harness noise**. Run the full blind scan and journey on Round 1; on Round 2, re-check only repaired paths and affected visuals within the bounded QA round cap in [Highest-standard bar](../../task-owner/references/evidence.md#highest-standard-bar).
