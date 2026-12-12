---
name: experience-design
description: Method for designing human-facing features, UIs, dashboards, and flows that deliver real clarity, finished craft, smart defaults, and ethical red lines matched to the product's Vision and moment. Use when creating, redesigning, or reviewing any interface.
---

# Experience design

Every human-facing surface earns the person's attention through real clarity and finished craft matched to the product's Vision and moment. Absorb avoidable complexity through smart defaults and direct interaction (progressive disclosure for the rest), keep ethical and privacy invariants silent in behavior or live at the point of choice instead of disclaimer walls, and leave visual composition, density, and styling to domain judgment rather than rigid aesthetic recipes.

The project's Vision, brand ethos, official marks, and ethical red lines always hold; read them directly from project sources instead of copying them into checklists.

## Core principles

- **Start from Vision and the person's moment, not code menus or backend schemas.** For brand, onboarding, world-building, or flagship consumer experiences, conceive top-down from the product Vision's core thesis and brand soul, weaving real product capabilities naturally into that experience—never assembling a bottom-up Feature Tour from existing code screens or menus. For operational tools and dashboards, lead with the judgment or action the person needs now and keep controls real and operable, never dumping raw internal fields or duplicating controls the host platform already provides in the same place.
- **Absorb avoidable complexity.** Pick the safest reversible default automatically and tuck infrequent tuning behind progressive disclosure; expose a top-level control only when the person genuinely steers it in regular use.
- **Aim for leading finished-product craft without aesthetic formulas.** Match visual voice and density to the Vision and surface—calm utility for operational tools, expressive craft for consumer or game worlds—without prescribing or forbidding specific visual techniques across all contexts.

## Delivery route

1. **Settled direction — deliver directly.** When direction is settled (extending an existing surface, localized improvement, or deterministic fix), build directly in production code to leading finished-work quality without Grill or Stage 1 detours.
2. **Open direction — route by openness: Grill unsettled premises first, Stage 1 for visual alignment, Stage 2 for full-craft slices.** For user-initiated open-ended products, games, or major redesigns where goal, value, gameplay, or architecture premises are still open, one direction owner first runs [Grill](../task-owner/references/direction.md#grill) across rounds until the design-tree frontier clears before producing prototypes or code. Pure blind visual comparisons (thesis already clear) and autonomous Manager pre-work enter **Stage 1** directly to lock end-state aesthetics, narrative, and spatial hierarchy with standalone, un-boxed fullscreen visuals plus core tradeoffs. Let the executing model pick whichever lightweight real medium best demonstrates leading finished-work craft for that target (no image-generation models, never forcing throwaway single-file HTML shells or degrading into low-fi sketches or downgraded 2D canvas for speed), while keeping full-repo integration, multi-entry wiring, accessibility matrices, automated unit tests, and long scripted recordings in Stage 2 (a hollow stripped skeleton still cannot prove whole-product or whole-game value). Run parallel candidates under [Open-direction candidates](../task-owner/references/review-presentation.md#open-direction-candidates) via the Stage 1 packet contract in [Topology](../task-owner/references/production.md#topology) (4 raw slots for blind compares or autonomous pre-work, adding a concise 1-page Grill direction summary after a Grill, with zero restated rules or aesthetic/UI checklists). Once direction locks, enter **Stage 2** directly in production code on a single track by default through focused sequential vertical slices under [Multi-unit delivery](../task-owner/references/production.md#multi-unit-delivery), updating specs to follow the chosen design.

## Verification

Inspect **full-page** renders across target viewports and themes with realistic live states (never above-the-fold crops alone). Before presenting open-direction visuals or native prototypes, run a quick zero-context clarity check so visibly broken or cluttered drafts do not reach the user. Every new or substantially redesigned shipped surface closes in real implementation through a **fresh independent observer without producer context** running the **5-second blind scan** and live journey check ([QA walkthrough](../qa/references/walkthrough.md)); minor localized edits scale verification to risk under P2. Both genuine clutter/noise (redundant controls, prose walls, raw field dumps, crowded competing elements, fabricated decorative micro-copy, pseudo-technical parameter tags, or stacked redundant subtitles) and unfinished, under-crafted output mismatched to Vision are blocking `BELOW BAR` defects under [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar).

## On-demand references

Load only when the surface enters that domain:

- [`references/red-lines.md`](references/red-lines.md): ethical red lines and deceptive patterns that never ship (money, sharing, permissions, notifications, pressure, leaving).
- [`references/games.md`](references/games.md): how games and playful worlds differ from tools in challenge, pacing, feedback, and in-world teaching.
- [`references/language.md`](references/language.md): Chinese and English punctuation, spacing, number formatting, and button-verb conventions.
