---
name: experience-design
description: Method for designing human-facing features, UIs, dashboards, and flows with high signal, effortless clarity, finished craft, smart defaults, spatial depth, and preattentive visual encoding matched to the product's Vision and moment. Use when creating, redesigning, or reviewing any interface.
---

# Experience design

Every human-facing surface earns the person's attention through **high signal, effortless clarity, and finished craft**. Absorb avoidable complexity into smart defaults and direct interaction (progressive disclosure for the rest), let visual hierarchy, spatial depth, and preattentive visual encoding speak before prose, and match aesthetic tone—from calm utility to warm, expressive craft—to the product's Vision and moment.

The project's Vision, brand ethos, official mark, and ethical red lines always hold; where they are silent, rely on design judgment rather than template habits.

## Core principles

- **Visual encoding and hierarchy before prose.** Decouple the view from the backend schema: start from the judgment or action the person needs right now. Express comparisons, trends, proportions, and state through preattentive visual channels (position, length, scale, semantic color) and interactive overview-to-detail exploration (overview first, filter/hover/drill down on demand) rather than prose walls or raw text-and-number collages.
- **Absorb avoidable complexity.** Defaults are decisions made on the person's behalf. Pick the best, safest reversible behavior automatically, never duplicate controls the host platform already provides (such as a plugin's own enable switch), and tuck infrequent tuning behind progressive disclosure; keep a top-level control only when the person genuinely steers it in regular use.
- **Depth, signifiers, and finished craft.** Clarity comes from deliberate spatial grouping, subtle layering and surface contrast, unmistakable interactive signifiers, crisp typography, and responsive feedback—not from stripping the screen into a bare, flat wireframe. Every screen should feel like a finished product at first glance.
- **Match aesthetic tone to Vision and moment.** Adapt visual voice—from calm, crisp utility for operational tools and dashboards to warm, expressive, or playful craft for consumer, social, or game surfaces—to the product's Vision and human moment. Keep behavioral invariants and irreversible-risk, cost, or privacy guards in silent behavior or live controls at the point of choice, never as disclaimer walls.

## Delivery route

1. **Settled direction — deliver directly.** When the surface or direction is settled (extending an existing UI, plugin, dashboard, or feature), build directly to leading finished-work craft in real code without an exploratory sandbox detour or interim choice gates.
2. **Open direction — fast static keyframes, then direct build.** When visual or layout direction is genuinely open (a new surface, major redesign, or user-requested comparison), run independent parallel candidates under [Open-direction candidates](../task-owner/references/review-presentation.md#open-direction-candidates) (default two model families). Feed each candidate only a lean Soul Brief (Vision, brand ethos, official mark, hard red lines, real user job)—never compliance checklists or legacy token lints—and deliver **1–3 standalone, un-boxed static keyframe screens** focused on macro style, spatial hierarchy, and craft, omitting interactive state machines so direction settles in minutes. Once chosen, build straight into real code (keeping a single-track playable graybox only when gameplay tension, 3D motion, or a novel high-risk interaction loop cannot be judged from static frames), integrate real data, and update stale specs/tokens to fit the chosen design rather than diluting it back into old constraints.

## Verification

Render **full-page** captures across target viewports and themes with realistic live states (never above-the-fold crops alone). Stage 1 open-direction static keyframes run only a quick render-integrity self-check before selection; every new or substantially redesigned human-facing surface closes in real implementation through a **fresh independent observer without producer context** running the **5-second blind scan** and live journey check ([QA walkthrough](../qa/references/walkthrough.md))—never producer self-approval alone; minor localized edits scale verification to risk under P2. Both noise (prose walls, backend-field dumps, decorative clutter, redundant choices) and under-crafted austerity (flat wireframes, missing interactive signifiers, bare text-and-number collages, or tone mismatched to Vision) are blocking `BELOW BAR` defects under [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar).

## On-demand references

Load only when the surface enters that domain:

- [`references/red-lines.md`](references/red-lines.md): ethical red lines and deceptive patterns that never ship (money, sharing, permissions, notifications, pressure, leaving).
- [`references/games.md`](references/games.md): how games and playful worlds differ from tools in challenge, pacing, feedback, and in-world teaching.
- [`references/language.md`](references/language.md): Chinese and English punctuation, spacing, number formatting, and button-verb conventions.
