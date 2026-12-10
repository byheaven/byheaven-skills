# Review presentation

Present a concrete review object to the user only when visual or interaction direction is genuinely open, when the user asks to compare options, or when an irreversible or user-reserved product choice remains. When direction is already settled, deliver directly to finished craft under `experience-design` instead of bouncing routine layout, copy, or settings decisions back to the user.

## Open-direction candidates

When visual, layout, interaction, or architectural direction is genuinely open—a new surface, a major redesign, or a user-requested comparison—split fast direction picking from implementation so losing directions never pay full engineering cost:

- **Stage 1 — Fast static visual keyframes (visual style & layout):** Default to **two distinct model families in parallel**, drafting concurrently on disjoint surfaces without seeing peers' drafts from a lean Soul Brief (Vision, brand ethos, hard red lines, real user job). Each candidate delivers **one standalone, un-boxed set of 1–3 static high-craft keyframe screens** at the target viewport—pure visual composition, spatial architecture, typography, color, depth, and realistic copy rendered to inspectable full-page previews, omitting interactive state machines, multi-state modals, and simulation engines so the user picks macro style and layout within minutes (never pack multiple miniature options into one boxed comparison wrapper). Run a quick render-integrity self-check (no clipping, overlap, or broken layout) before presenting; full independent 5-second blind scan and journey QA run on the chosen direction's real implementation.
- **Stage 2 — Direct real-code build (or single-track playable proof when feel is the open risk):** Once the user selects a direction (optionally grafting clean strengths from peers), skip throwaway interactive prototypes for ordinary UI and build straight into production code, surfacing live previews or real-runtime builds early in the task conversation. Reserve a **single-track** chrome-free playable graybox or end-to-end interactive proof strictly for open risks static frames cannot settle—such as gameplay tension, 3D motion/feel, or an unfamiliar multi-step interaction loop—before scaling multi-PR production code.
- Push past incremental status-quo tweaks: at least one candidate takes a bold, first-principles step-change bet inside the project's red lines.
- Candidates never co-write a shared target. Only the chosen direction enters integration; losing candidates leave the integration path.

## Presentation contract

Before asking the user to judge a concrete object, present that exact version-bound object in a form the user can open in their current client, including during remote control:

- For Stage 1 visual and layout selection, full-page rendered keyframe captures (or an openable static preview) directly in the user's client satisfy presentation. When interaction feel or flow itself governs the decision (Stage 2 playable proofs or live builds), the user must be able to operate it in the presented object or inspect an end-to-end walkthrough capture; a localhost-only URL, host-only file path, prose description, or source code does not present a rendered UI.
- When extending an existing surface, render from that surface's real styles and structure so approval binds to the actual product.
- Show the object at the reviewer's target viewport and surface only genuine open user decisions (options, recommendation, and deciding consequence)—keep process chatter and engineering evidence in the task record.
- Establish carrier accessibility in the current client; if unavailable, pick an authorized equivalent, and never expand publishing, data-sharing, or release authority.

A periodic review's concise conversational outcome commitment may itself be the review object, carried in ordinary rendered chat.
