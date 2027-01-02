# Runtime capabilities

Meet each capability through the host's native mechanism or the deployment binding; report an unavailable layer as blocked. A binding maps mechanisms and adds no policy; bot ids, machines, accounts and model CLIs stay outside this plugin.

## Loading

The host's own role setting loads the role for the whole session (the README names each host's form); reload it after context loss, or read the installed or repository copy where no setting exists.

## Deployment rules

The plugin carries method only; the deployment's always-loaded rules supply P1–P3, the question route and answer form, model routing for writers, sub-agents, verifiers, judges and derivation routes, the merge grant, floors, the rule-change review route, and the record store a task uses. A session loading none of them gets the [Global-rules excerpt](production.md#topology) in its directive; a missing item is a gap to report, never a default to invent.

## Asking

Each question goes to whoever can decide it, and only there. A bounded worker or verifier returns every question to its dispatcher in its result. A task owner sends what the coordinator's mandate covers to that coordinator, through its result or the deployment's ask route, and asks the user himself, in its own conversation through the runtime's question route, what only he can decide, wherever the runtime lets him reach this session; otherwise that question too goes through the coordinator, who asks him. A session without a coordinator asks the user in its own conversation. Every question carries its context, recommendation and any exact wording proposed, and then the turn ends; the answer resumes this same session. The user's own rules for such questions set their form; without them, give the choices, the recommended one first, answerable in one step where the host offers it and always in the user's own words. Until the answer arrives only independent, already-authorized work proceeds; an empty or preselected answer is not an answer.

## Sub-agent dispatch

Dispatch bounded work with fresh context and the focused directive. A verifier always receives the plugin's verifier role and its listed skills, without producer reasoning; follow the deployment's runtime binding for how each role charter loads when the host does not auto-inject it. Use a registered role only when the host registered it from this plugin; otherwise supply its body and skills. Without sub-agents, run the assembled prompt as a one-shot in its own worktree, or keep the slice yourself; verification always uses [Verification carrier](#verification-carrier).

A registered role's body resolves no relative link, so the directive names the absolute path of the installed charter directory (the candidate's during development) for every reference the role must read before producing. A same-family sub-agent is never a cross-family judge.

## Isolation

Repository work that needs isolation, and every session in a shared checkout, gets its own worktree per [Applicability and boundary](repo-integration.md#applicability-and-boundary): the host's native worktree surface when the session's instructions allow it, otherwise `git worktree add`; every git operation then targets that worktree. The host's sandbox and approval policy decide what a session may write and run; a role or directive cannot widen them, and a refused action is reported as blocked. A sub-agent directive for the worktree carries any command restriction the deployment's binding records.

## Verification carrier

The task owner, including one that produced the artifact and one a Manager dispatched, commissions the judge required by [Owner acceptance](evidence.md#owner-acceptance) and settles the findings. A verdict grants no action authority or waiver of P1. Risk classification follows Owner acceptance item 2; required family, model and effort follow deployment routing, never producer preference. Use a permitted native sub-agent/task, the selected family's CLI or a deployment launcher, which may apply the selection but not replace it.

Run fresh and isolated with the [verifier](../../../agents/verifier.md) charter, listed skills, and the packet in [Verifier dispatch](evidence.md#verifier-dispatch). The verifier derives checks and judgment independently. Use a Claim-Check handoff: pin code to exact head/base commit SHAs in a clean worktree and documents plus the zero-spoiler envelope to immutable SHA-256-verified paths with read-only access, and read results from the designated structured verdict path rather than scraping raw child activity transcripts. Follow [repository isolation](repo-integration.md#applicability-and-boundary) for branch attachment and [closure](../SKILL.md#records-and-closure) for cleanup; only agent-created verification trees detach and are removed directly. Authenticate unchanged candidate and envelope hashes, a clean tree, and the verdict artifact after completion. Non-zero exit, timeout, changed artifacts or missing verdict yields no valid verdict. Report any difference between selected and observed model/effort in the Judge line; degraded-carrier merge limits follow [Owner acceptance](evidence.md#owner-acceptance).

## Wait and wake

An external wait needs a terminal signal, a deadline and a supported route that resumes its owner on either result, through the host's permitted continuation mechanism; a pending snapshot or queued callback is not a result. Across every agent engine and runtime hosted on an event-driven delivery channel, once subscribed child workers, independent verifiers, or bounded external waits are dispatched with a resuming callback or result route, finish remaining independent local work and end the turn with zero further tool calls so completion and lifecycle callbacks resume the owner reactively—never busy-polling child status, activity transcripts, or sleep/check loops within a single turn. Reserve a permitted bounded same-turn wait strictly for synchronous one-shot invocations or runtimes without event-driven resume callbacks. Without bounded continuation, report the missing capability rather than an unsupported watcher or a timeout claimed as delivery.

## Review carrier

For [Review presentation](review-presentation.md), put the exact object and version in a form the user's current client can open: inline content, an openable file, a rendered attachment or artifact, or an authorized accessible page; remote control alone proves none of these. Provide operable interaction when the decision depends on it. Use another sufficient authorized carrier when one is unavailable; only the absence of any leaves the review gate open. No carrier grants publishing or sharing authority.

## Merge

When [Merge authorization](repo-integration.md#merge-authorization) allows the merge, the task owner merges the pull request itself through an interface to the repository host the session can use, following the repository's own merge rules. A platform safety check may still ask the user to confirm; that confirmation is a platform gate and leaves the recorded authorization unchanged.

## Completion

After the terminal readback the conversation stays as the deployment's binding leaves it; this plugin closes none.
