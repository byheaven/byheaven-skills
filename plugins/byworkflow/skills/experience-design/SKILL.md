---
name: experience-design
description: Method for designing any human-facing feature, UI, dashboard, flow, or screen to save human attention above all else—minimal words and charts, silent defaults instead of choices, and restrained elegance. Use when creating, redesigning, or reviewing any interface.
---

# Experience design

Every human-facing feature, UI, dashboard, or flow shares one highest standard: **save human attention above all else**. Cut every unnecessary entity—words, charts, cards, controls, settings, and choices—and resolve defaults silently rather than asking the person to choose. Aim for restrained, effortless elegance where structure, hierarchy, and direct interaction speak at a glance.

The project's Vision, brand ethos, official mark, and ethical red lines always hold; where they are silent, rely on design judgment rather than template habits.

## Core principles

- **Decouple the view from the backend schema.** Start from the single decision or action the person needs right now—never by laying backend JSON fields, counts, or config keys onto the screen. If a number, chart, or field does not change what the person understands or does, cut it.
- **Resolve choices silently.** Defaults are decisions made on the person's behalf. Pick the best, safest reversible behavior automatically instead of exposing toggles, filters, modes, or setup forms; keep a control only when the person genuinely needs to steer behavior.
- **Let structure and state carry meaning.** Replace subtitles, section hints, methodology footers, formulas, and system-vouching disclaimers (storage, sync, backup, non-billing notices) with silent correct behavior, clear hierarchy, or progressive disclosure on demand. Keep only what changes the person's action or guards real irreversible risk, cost, or privacy—expressed at the point of choice through live state or controls, never prose walls.
- **One focal point, restrained craft.** Show order through space, scale, alignment, and contrast. Use graphics only when they compress comprehension faster than a single clean number; never add decorative charts, nested cards, or `·`-joined metric sentences.

### Structural bar

| Avoid | Deliver |
| --- | --- |
| KPI card rows packed with tags, 2-line caveats, and `·`-joined backend fields | One scannable focal view with clean numbers, generous breathing room, and secondary detail tucked away |
| Exposed thresholds, knobs, and explanatory paragraphs explaining system internals | Silent optimal defaults; only the rare control a person truly adjusts |
| Welcome banners, setup tours, and prose walls explaining how to use the screen | First screen is the working product; direct action teaches by doing |

## Delivery route

1. **Settled direction — deliver directly.** When the surface or direction is settled (extending an existing UI, plugin, dashboard, or feature), build directly to leading finished-work craft in real code without an exploratory sandbox detour or interim choice gates.
2. **Open direction — independent parallel full artifacts.** When visual or interaction direction is genuinely open (a new surface, major redesign, or user-requested comparison), run independent parallel candidates under [Open-direction candidates](../task-owner/references/review-presentation.md#open-direction-candidates) (default two model families). Feed each candidate only a lean Soul Brief (Vision, brand ethos, official mark, hard red lines, real user job)—never compliance checklists or legacy token lints—and deliver **one complete, standalone, un-boxed interactive artifact** per candidate. Once chosen, integrate real data and update stale specs/tokens to fit the chosen design rather than diluting it back into old constraints.

## Verification

Render **full-page** captures across target viewports and themes with realistic live states (never above-the-fold crops alone). Every human-facing surface closes through a **fresh independent observer without producer context** running the **5-second blind scan** and live journey check ([QA walkthrough](../qa/references/walkthrough.md))—never producer self-approval alone. Failing to save human attention (prose walls, chart/card clutter, backend-field dumps, or avoidable choices) is a blocking `BELOW BAR` defect under [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar).

## On-demand references

Load only when the surface enters that domain:

- [`references/red-lines.md`](references/red-lines.md): ethical red lines and deceptive patterns that never ship (money, sharing, permissions, notifications, pressure, leaving).
- [`references/games.md`](references/games.md): how games and playful worlds differ from tools in challenge, pacing, feedback, and in-world teaching.
- [`references/language.md`](references/language.md): Chinese and English punctuation, spacing, number formatting, and button-verb conventions.
