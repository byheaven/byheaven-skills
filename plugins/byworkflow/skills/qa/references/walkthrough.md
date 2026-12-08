# Visual and first-time-user walkthrough

A fresh independent observer—with **zero producer reasoning and without reading source code first**—inspects every new or redesigned human-facing feature, UI, dashboard, or flow on the real rendered build and returns grounded findings.

## 1. Five-second blind scan (first pass, visual-only)

Open **full-page** renders across target viewports and themes with realistic live data before reading any implementation details or author notes:

1. **Five-second verdict:** within five seconds of looking at the screen, can a cold person state what this surface is for, what the single takeaway is, and what (if anything) to do next?
2. **Occam's razor audit (global Design standard):** flag every element that fails to earn human attention—unnecessary words, subtitles, section hints, methodology footers, decorative charts, nested cards, backend-field dumps (`·`-joined metric strings), or toggles/settings/choices the system should have resolved silently.
3. **Restraint and elegance:** check whether visual hierarchy, spacing, typography, and contrast feel calm and effortless across the entire page (below the fold included, never hero-only).

Any screen that forces reading prose to understand the takeaway, dumps raw backend fields, stacks unnecessary charts/cards/choices, or feels visually noisy scores **`BELOW BAR`** (blocking—never downgraded to minor polish).

## 2. Live journey and hard states

After the blind scan, operate the real build end to end as a newcomer trying to complete the core job across target viewports:

- Confirm every primary action gives immediate proportional feedback and completes without dead ends, layout jumps, clipping, or console/runtime errors.
- Probe relevant hard states: empty, loading, failure/retry, rapid repeat action, restart/reopen, narrow viewport, and light/dark theme.
- Check ethical red lines ([`red-lines.md`](../../experience-design/references/red-lines.md)) whenever the flow touches cost, irreversible actions, privacy, sharing, or leaving.

## Findings

Each finding names the exact screen/state, what breaks human attention or functionality, its severity (`critical`/`high` blocking vs `medium`/`low` optional polish), evidence path, and the simplest cut or repair. Separate **product** defects from **harness noise**. Run the full blind scan and journey on Round 1; on Round 2, re-check only repaired paths and affected visuals within the bounded QA round cap in [Highest-standard bar](../../task-owner/references/evidence.md#highest-standard-bar).
