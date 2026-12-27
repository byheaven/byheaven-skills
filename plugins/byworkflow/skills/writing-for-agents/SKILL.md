---
name: writing-for-agents
description: "Write or prune agent docs. Use when creating/editing skills, agent definitions, rules, project instructions, or directives."
---

Reference for writing any document an agent consumes (skill, project instruction file, pointer-reached doc, directive, or brief). Tell the agent the outcome, why it matters, who judges it, and non-discoverable facts; leave method, tools, format, and depth to the agent. Keep a constraint only while it carries a user decision or guards a concrete risk.

For skills, also read [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) (frontmatter, invocation choice, router skills).

## Context pointers

A **context pointer** is an in-context reference naming out-of-context material and the condition for reading it (a skill description, or a project-instruction line naming a doc). Its _wording_ governs how reliably the agent loads the target: a must-have doc behind a weak pointer is a variance bug—sharpen the wording first, and inline only if sharpening fails.

Placement follows who acts on the rule, when, and how long it holds:

- Single-role rules load with that role's definition.
- Whole-session rules live in always-loaded content ("at task start" never fires in standing threads, and one-shot reads vanish on compaction).
- Action-scoped rules may sit on demand when an always-loaded pointer names an observable trigger condition.
- Rules overriding a configurable platform default must be always loaded and explicitly state the override (otherwise the always-present default wins; placement ensures presence, never priority over higher instructions).

A pointer states what the material is and the **branches** triggering it. Because always-loaded pointers pay on every turn, prune them hardest:

- **Front-load the leading word** where triggering happens.
- **One trigger per branch:** collapse synonyms naming the same branch.
- **Cut identity** the body already carries.

## The two loads

Every document and pointer spends one of two budgets:

- **Context load:** always-loaded text sitting in the agent's window every turn (project instructions, skill descriptions), costing tokens and attention whether or not it fires.
- **Cognitive load:** which documents exist and when to reach for each—paid by the human. Do not blindly minimize it; spend it where human judgment matters and remove it where it does not.

Pointer-reached material trades context load for the pointer's line; unpointed material rides entirely on cognitive load.

## Information hierarchy

Documents combine **outcomes** (what must be true when done, and why) and **reference** (definitions, constraints, facts consulted on demand). Ordered **steps** appear only where order itself is a user decision or guards a risk (e.g., checking before an irreversible action). Place each piece on the **information hierarchy** by how immediately the agent needs it:

1. **In-file outcome:** primary tier—what must be true when done.
2. **In-file reference:** consulted on demand (a flat peer set of rules is normal, not a smell).
3. **Disclosed reference:** separate file reached through a context pointer and loaded only when triggered.

**Progressive disclosure** moves branch-specific reference down the ladder so top-level outcomes stay legible and high-signal: inline what every branch needs, disclose what only some branches reach. Burying outcomes under in-file reference turns following them into a coin-flip.

**Co-location** is the within-file companion: keep a concept's definition, rules, and caveats under one heading rather than scattering them. (Distinct from duplication, which repeats one meaning in two places.)

**Sprawl** is a document too long even when every line is live and unique—attention thins across excess. Cure it by disclosing reference behind pointers and splitting by branch or sequence.

## Outcomes and completion criteria

Every outcome and kept step ends on a **completion criterion** that separates done from not-done:

- **Clarity:** vague bounds ("understanding reached") invite **premature completion**, pulled forward by visible **post-completion steps**. Defend by **sharpening the bound first**; only if irreducibly fuzzy _and_ rushing is observed, hide later steps across a real context boundary (hand-off or subagent dispatch; inline calls clear nothing).
- **Demand:** specifies exhaustiveness ("every modified model accounted for" vs. "produce a change list"), driving latent **legwork** across both sequences and flat reference ("every rule applied").

The strongest criteria are both checkable and exhaustive.

## When to split

Split only when it earns its context/cognitive load:

- **By sequence:** when visible post-completion steps tempt premature completion on the current step (beware merging sequences for the same reason).
- **By invocation** (skill-specific): see [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md).

## Leading words

A **leading word** is a compact concept already in pretraining (_lesson_, _fog of war_, _tracer bullets_) repeated as a token—never a restated sentence—to anchor a region of behavior in minimal tokens. Reach for an existing pretrained word before coining a term you must define. It anchors **execution** in the body and **invocation** across prompts, docs, and codebase. Refactor multi-word restatements into single tokens ("fast, deterministic, low-overhead" → _tight_; "a loop you believe in" → _red_).

**Negation** is the mirror trap: steering by prohibition activates the forbidden concept (_don't think of an elephant_). State the **positive** target ("write one-line comments") so the banned behavior is never primed; use prohibitions only for hard guardrails that cannot be phrased positively, paired with the positive target.

**Check-before-use abstractions:** treat `contract`, `boundary`, `shape`, `surface`, `seam`, `gate`, and `vocabulary` as terms to check before use, not banned words. First ask whether the exact rule, API, field set, type, validation, timing point, component split, or failure states the fact more directly; keep the term only when it names the exact technical subject (such as a caller/callee contract or security/process boundary).

## Pruning

On substantive rule edits or pruning, grow the deployment's persistent rule-regression dataset with sanitized cases covering the change. Run it against the prior and proposed rules. Compare actual behavior, retain counterexamples and report regressions or missing evidence before landing.

- **Check the codebase first.** Remove bad precedents and close deterministic gaps in code or CI before adding prose.
- **Single source of truth & cross-file semantic coherence:** state each rule once and link to it—never patch one copy while sibling files repeat the same policy. Before landing a substantive rule, skill, or prompt edit, run a **cross-file semantic coherence review** with a qualified independent reader inspecting the candidate diff alongside always-loaded global rules, user preferences, and sibling authorities for duplicate definitions (collapse to pointers), unscoped polarity tensions (explicitly scope competing principles to their domain/stage), and equivalent revivals of retired prose; verify combined behavior on joint-bundle dilemma cases in the deployment's rule-regression suite rather than relying on brittle regex word-bans. A leading word may recur without repeating the definition.
- **Leave the environment uncached:** do not copy cheap one-file or one-command lookups (`package.json`, directory layout, `--help`). Cache only what the agent cannot find by looking: unwritten conventions, rationale, and hidden gotchas.
- **Cut sediment while preserving complete propositions:** check every line for active relevance; remove mere exposition, stale rules, and branches that belong behind a pointer before sediment buries live rules. Smaller word count alone is not an improvement—before trimming any passage, identify every factual proposition (actor/action, condition/timing/ordering, modality `must`/`may`/`never`, negative guarantees and exceptions, ownership, side effects, failure modes, and consequences) and cut only when every load-bearing clause survives.
- **No unapproved static mechanical caps:** never add static mechanical caps on rules or workflows—byte, word, line, paragraph, or fixed-round limits, prose shrink-only gates, or blanket rule/repo freezes—without explicit user approval naming the concrete risk and exit condition (real external platform, billing, and security limits are separate). Judge rules by effectiveness, harm, and real-world usage rather than total prose length.
- **Hunt no-ops blindly:** instructions the model already follows by default waste load. Settle model-relative disagreements by blind comparison (ordinary prompt with no mention of tests or rules; anonymous judging)—not debate—and delete failing sentences outright rather than trimming words. Upgrade weak leading words (_be thorough_ → _relentless_).
- For dated model workarounds or stale rules in existing prompts, skills, rules, or tool catalogs, load [`references/prompt-audit.md`](references/prompt-audit.md).
