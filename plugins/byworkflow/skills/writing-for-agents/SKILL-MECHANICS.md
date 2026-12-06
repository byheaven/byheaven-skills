# Skill mechanics

The skill-specific branch of [`writing-for-agents`](SKILL.md): what changes when the document is a skill (frontmatter, the invocation choice, and router skills). Everything else about writing it is the universal reference in `SKILL.md`.

## Invocation

Default every skill to **model-invoked** so the agent discovers and triggers it autonomously and the human never has to act as a manual command index:

- A **model-invoked** skill keeps a crisp `description`, so the agent can fire it autonomously and other skills can reach it. The human can still type its name directly: model-invocation always _includes_ user reach, and a description only adds agent discovery without removing manual entry. Because the description stays loaded in context, keep it lean and branch-precise (the pointer-writing rules in `SKILL.md` apply in full). A model-invoked skill whose content is all reference also gives shared reference one home other skills can reach. Mechanics: keep model invocation enabled in each host's packaging metadata, for every host the skill ships for.
- Avoid **user-only** locks (`disable-model-invocation: true` / `allow_implicit_invocation: false`) as a routine context-saving shortcut: hiding a skill from the agent pushes routing and recall onto the human and breaks autonomous closed-loop execution. Use a user-only lock only when an explicit safety boundary or external deployment policy requires human-only entry; when forced to keep one, keep any shared reference in a plain external file any skill can point at.

## Splitting by invocation

The invocation cut of splitting (the sequence cut lives in `SKILL.md`): split off a separate skill when you have a distinct leading word or branch that should trigger on its own, or another skill must reach it. Because every skill stays model-invoked, split only when the independent discovery earns its always-loaded description line.

## Router skills

If a deployment still carries multiple user-only skills, a **router skill** names them and when to reach for each so the human remembers one entry instead of many. Prefer keeping skills model-invoked with sharp descriptions so the agent routes directly without a manual router.
