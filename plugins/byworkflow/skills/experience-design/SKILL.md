---
name: experience-design
description: "Human-facing UI, dashboard, and flow craft with smart defaults and ethical red lines. Use when creating, redesigning, or reviewing UI."
---

# Experience design

Every human-facing surface earns attention through clarity and finished craft matched to the product's Vision and moment. Lead with visuals, live state, direct manipulation, and motion so text is the last channel; absorb avoidable steps and complexity with smart defaults; keep privacy invariants live in behavior and policy/settings screens instead of main-flow disclaimers. Read project Vision, brand ethos, official marks, and ethical red lines directly from project sources.

## Core principles

- **Visual, state, and motion first (Show, Don't Tell).** Express affordance, hierarchy, state change, and feedback through visual design, direct manipulation, motion, sound, or haptics before adding a word—preferring icon-and-motion clarity even on routine or secondary controls (accepting a higher initial icon learning curve over defensive prose labels). Preserve consumer brand voice and character lines as content, and honor `Reduce Motion` plus accessibility semantics.
- **Subtractive first.** Before tightening wording or polishing layout, ask whether each step, modal, editor, subtitle, or control can be deleted outright via smart defaults, inline direct manipulation, or silent background mechanics.
- **Necessary UI text meets the highest bar (Clear · Concise · Actionable · Human).** Speak in natural human language with zero internal jargon, legal/support boilerplate, or feature-list narration; write for scanning, advance the current action directly, and stay honest about limits and refusals.
- **Layered disclosure by consequence.**
  - *Silent defaults & dedicated policy/settings:* routine privacy invariants, policy rules, data scope, retention, and "can disable anytime" live solely in background defaults, dedicated privacy/settings screens, and `/privacy`—never in main-flow bubbles, card subtitles, popups, or button footnotes.
  - *On-demand detail:* genuinely needed explanations or rare tuning stay hidden by default and appear in place on explicit tap/expand without auto-dismissing.
  - *Ephemeral vs. persistent feedback:* auto-dismissing hints are strictly limited to harmless, zero-consequence confirmations; error recovery, irreversible deletion, real charges, and pre-permission facts stay brief and persistent in place until resolved.
- **Start from Vision and the person's moment, not code menus or backend schemas.** Conceive brand, onboarding, world-building, and flagship consumer surfaces top-down from the Vision's thesis and brand soul with real capabilities woven in—never a bottom-up Feature Tour. For operational tools, settings, and dashboards, lead with the decision or action needed now and keep controls real, omitting raw internal fields, internal ID prefixes, and host-duplicated controls.
- **Craft matched to Vision, never formulas.** Calm utility for operational tools; expressive craft for consumer or game worlds.
- **Friction-backed structure vs. live-gated pure motion.** On an existing shipped product, feature, flow, or information-architecture changes must name the concrete user friction they solve—never novelty for its own sake. Pure motion, physics, tactile feel, and micro-interaction craft need no upfront utilitarian proof or case-study justification; gate them instead on the real device or live rendered surface: fitting the product's tone, smooth without jank or blocking primary actions, honoring `reduced-motion`, and introducing zero regret or anxiety.

## Delivery route

1. **Dedicated UI/experience slice.** Run substantive human-facing flows, screens, settings, and dashboards in their own clean design/visual context rather than tacking them onto backend or migration rounds; localized minor UI tweaks stay inline.
2. **Major flow or broad copy changes — visual artboards before code.** Before coding a new core user journey, major flow redesign, or broad user-facing copy change, produce rendered visual design artboards carrying the exact in-place copy per [Presentation contract](../task-owner/references/review-presentation.md#presentation-contract) (never a bare text-only copy list), run an independent [subtractive critique](../qa/references/walkthrough.md#subtractive-critique), and confirm the stripped-down artboards with the user before implementation. Settled routine or localized UI edits skip this pause and build directly in production code.
3. **Open direction — Grill first, Stage 1 visual alignment, Stage 2 vertical slices.** User-initiated open tasks with unsettled goal, value, gameplay, or architecture premises run [Grill](../task-owner/references/direction.md#grill) before prototypes or code. Pure blind visual comparisons and autonomous pre-work enter Stage 1 directly per [Open-direction candidates](../task-owner/references/review-presentation.md#open-direction-candidates) and the [Stage 1 packet contract](../task-owner/references/production.md#topology). Once direction locks, build single-track in production code via [Multi-unit delivery](../task-owner/references/production.md#multi-unit-delivery) and update specs.

## Verification

Inspect **full-page** renders across target viewports and themes with realistic live states (never above-the-fold crops alone). Run any deployment-configured fast multimodal UI pre-screen when available before full blind scans. Every new or substantially redesigned shipped surface closes in real implementation through a fresh independent observer running the [5-second blind scan, subtractive critique, and live walkthrough](../qa/references/walkthrough.md) (minor localized edits scale under P2); failing that clarity, subtractive, or Vision craft bar is a blocking `BELOW BAR` defect under [Highest-standard bar](../task-owner/references/evidence.md#highest-standard-bar).

## On-demand references

Load only when the surface enters that domain:

- [`references/ui-research.md`](references/ui-research.md): optional pre-build empirical UI research when designing or refining a mature interaction pattern (4 reference buckets, 6 dimensions, provenance labels, untrusted-content guardrail, single recommendation).
- [`references/red-lines.md`](references/red-lines.md): ethical red lines and deceptive patterns that never ship (money, sharing, permissions, notifications, pressure, leaving).
- [`references/games.md`](references/games.md): challenge, pacing, feedback, and in-world teaching for games and playful worlds.
- [`references/language.md`](references/language.md): Chinese/English punctuation, spacing, number formatting, and button-verb conventions.
