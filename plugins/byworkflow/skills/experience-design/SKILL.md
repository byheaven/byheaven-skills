---
name: experience-design
description: Method for designing human-facing features, UIs, dashboards, and flows that deliver real clarity, finished craft, smart defaults, and ethical red lines matched to the product's Vision and moment. Use when creating, redesigning, or reviewing any interface.
---

# Experience design

Every human-facing surface earns attention through real clarity and finished craft matched to the product's Vision and moment. Absorb avoidable complexity via smart defaults and direct interaction (progressive disclosure for the rest), keep ethical and privacy invariants silent in behavior or live at the point of choice instead of disclaimer walls, and leave visual composition, density, and styling to domain judgment rather than rigid aesthetic recipes.

Project Vision, brand ethos, official marks, and ethical red lines always hold; read them directly from project sources rather than copying them into checklists.

## Core principles

- **Start from Vision and the person's moment, not code menus or backend schemas.** Conceive brand, onboarding, world-building, and flagship consumer experiences top-down from the Vision's core thesis and brand soul, weaving real capabilities in naturally—never assembling a bottom-up Feature Tour from code menus. For operational tools, plugin settings, and dashboards, lead with the judgment or action needed now and keep controls real and operable, never dumping raw internal fields, internal ID prefixes, or controls the host already provides.
- **Absorb avoidable complexity.** Pick the safest reversible default automatically and tuck infrequent tuning behind progressive disclosure; expose a top-level control only when steered regularly.
- **Aim for leading finished-product craft without aesthetic formulas.** Match visual voice and density to Vision and surface—calm utility for operational tools, expressive craft for consumer or game worlds.

## Delivery route

1. **Dedicated UI/experience slice.** Treat human-facing surfaces—including operational settings pages, plugin UIs, and dashboards—as their own **dedicated UI/experience slice** executed in a clean visual/design context rather than tacked onto the end of a backend-heavy round.
2. **Settled direction — deliver directly.** When direction is settled (extending an existing surface, localized improvement, or deterministic fix), build directly in production code to leading finished-work quality without Grill or Stage 1 detours.
3. **Open direction — Grill first, Stage 1 visual alignment, Stage 2 vertical slices.** On user-initiated open tasks with unsettled goal, value, gameplay, or architecture premises, run [Grill](../task-owner/references/direction.md#grill) until the design-tree frontier clears before prototypes or code. Pure blind visual comparisons and autonomous Manager pre-work enter **Stage 1** directly to lock end-state aesthetics, narrative, and spatial hierarchy via standalone un-boxed fullscreen visuals plus tradeoffs in whichever lightweight real medium best demonstrates leading craft (no image-gen, forced throwaway HTML, or downgraded 2D/low-fi shortcuts), keeping full-repo integration, wiring, AX matrices, automated tests, and long recordings in Stage 2. Run parallel candidates per [Open-direction candidates](../task-owner/references/review-presentation.md#open-direction-candidates) and the [Topology](../task-owner/references/production.md#topology) Stage 1 packet contract. Once direction locks, build single-track in production code via [Multi-unit delivery](../task-owner/references/production.md#multi-unit-delivery) and update specs to match.

## Verification

Inspect **full-page** renders across target viewports and themes with realistic live states (never above-the-fold crops alone). Run a quick zero-context clarity check before showing open-direction visuals or native prototypes. Every new or substantially redesigned shipped surface—including plugin settings pages and operational dashboards—closes in real implementation through a **fresh independent observer without producer context** running the **5-second blind scan** and live journey check ([QA walkthrough](../qa/references/walkthrough.md)); minor localized edits scale verification under P2. Both genuine clutter/noise (redundant controls, prose walls, raw field dumps, competing elements, decorative micro-copy, pseudo-technical tags, stacked redundant subtitles) and under-crafted output mismatched to Vision are blocking `BELOW BAR` defects under [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar).

## On-demand references

Load only when the surface enters that domain:

- [`references/red-lines.md`](references/red-lines.md): ethical red lines and deceptive patterns that never ship (money, sharing, permissions, notifications, pressure, leaving).
- [`references/games.md`](references/games.md): how games and playful worlds differ from tools in challenge, pacing, feedback, and in-world teaching.
- [`references/language.md`](references/language.md): Chinese and English punctuation, spacing, number formatting, and button-verb conventions.
