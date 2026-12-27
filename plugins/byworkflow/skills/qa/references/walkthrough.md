# Visual and first-time-user walkthrough

The producer starts [one-round visual review](../../task-owner/references/evidence.md#one-round-visual-review) before handing off any renders. A fresh independent observer—running in a **separate context isolated from code review** and receiving **only** the rendered target or artifact paths, exact commit SHA, and raw primary authorities (Vision, product intent)—inspects every new or substantially redesigned human-facing feature, UI, dashboard, or flow on the real rendered build and judges visual deliverables in their intended medium (packet boundary in [Verifier dispatch](../../task-owner/references/evidence.md#verifier-dispatch); never pass source code, Locked Scope summaries, expected UI feature/screen names, known-defect lists, waiver dichotomies, or producer reasoning).

## 1. Five-second blind scan (first pass, visual-only)

Inspect **full-page** renders across target viewports and themes with realistic live data, or full artboards at intended viewing size. For promo media, watch the export at speed and inspect key frames, cuts and the end card. Judge the first impression before reading any implementation details or author notes. Apply interaction criteria only to interactive work.

1. **Five-second verdict:** within five seconds of looking at the screen, can a cold person state what this surface is for, grasp its primary signal or focal point, and see what is interactive or actionable next?
2. **Clarity and complexity audit:** check whether avoidable choices or host-duplicated controls are absorbed into smart defaults and whether the screen communicates cleanly without clutter/noise (prose walls, raw backend-field dumps, overcrowded competing elements, fabricated decorative micro-copy, pseudo-technical parameter tags, stacked redundant subtitles, or disclaimer walls).
3. **Craft and Vision fit:** check whether the overall screen (below the fold included, never hero-only) holds up as a leading finished product matched to the product's Vision and moment—without judging by rigid style formulas.

## Subtractive critique

In the same independent cold pass (and before coding on major flow/copy artboards per [`experience-design`](../../experience-design/SKILL.md)), challenge every visible step, modal, control, and line of copy against deletion—flagging any of the following as blocking **`BELOW BAR`** defects (never downgraded to minor polish):

- **Main-flow privacy or disclaimer leakage:** privacy caveats, data-scope/retention notes, or "can disable anytime" footnotes printed inside routine chat bubbles, cards, popups, or beneath buttons instead of dedicated privacy/settings screens and policy pages.
- **Avoidable steps, modals, or editors:** intermediate confirmation dialogs, extra text-entry/edit modals, or setup narration for work the system already captured or can handle via smart defaults and direct in-place manipulation.
- **Tell-instead-of-show prose & generic AI copy:** explanatory subtitles, feature-list narration, or interchangeable AI-template phrasing ("logo-off": could belong to any app) where visual state, icon/motion affordance, or product-authentic speech belongs.
- **Misused ephemeral feedback:** auto-dismissing hints carrying errors, recovery steps, irreversible consequences, or facts required to decide.

Any visual deliverable that fails the blind scan, subtractive critique, or Vision craft bar scores **`BELOW BAR`** (blocking).

## 2. Live journey and hard states

After the blind scan, operate interactive builds end to end as a newcomer trying to complete the core job across target viewports:

- Confirm every primary action and interactive element gives immediate proportional feedback and completes without dead ends, layout jumps, clipping, or console/runtime errors.
- Probe relevant hard states: empty, loading, failure/retry, rapid repeat action, restart/reopen, narrow viewport, and light/dark theme.
- Check ethical red lines ([`red-lines.md`](../../experience-design/references/red-lines.md)) whenever the flow touches cost, irreversible actions, privacy, sharing, or leaving.

## Findings

Each finding names the exact screen, state, artboard or timecode, what breaks clarity, craft, or functionality, its severity (`critical`/`high` blocking vs `medium`/`low` optional polish), evidence path, and the simplest fix. Separate **product** defects from **harness noise**. Return findings to the owner for [repair verification](../../task-owner/references/evidence.md#one-round-visual-review).
