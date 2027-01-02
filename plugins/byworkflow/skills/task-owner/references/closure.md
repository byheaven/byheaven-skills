# Followup closure

## Architecture impact

Re-check architecture impact on the final integrated candidate against live authority and project doc-routing rules. When it changes stable topology, semantic authority or state ownership (rules, roles, lifecycle, or evidence), a trust invariant, or a durable decision, update the owning architecture doc in the same candidate. Otherwise leave one concise disposition on the PR or delivery summary naming the admission reason or owner, with no extra task-record field or parallel record.

Machine checks cover entry, links, and structure only; semantic accuracy needs a qualified reader.

## Followup routing

Read the project's learning-record branch when one exists; research retention and executable followup stay separate. Reconcile locked Intent, delivery, qualified findings, user corrections, deferred work, and material execution incidents (failures, retries, costly waits, handoffs, context loss) against existing records—deepening traces only for concrete questions and reporting missing observations. Route each supported material delta once:

1. **Repair now** when any agent-reachable Acceptance predicate stays open; only an objectively unreachable predicate under [Predicate closure](evidence.md#predicate-closure) leaves this route as a labeled staged handoff.
2. **Reopen Direction** when the Goal must change; return to the direction owner under [Handoff](direction.md#handoff).
3. **Continue-now candidate** when valuable work outside locked Acceptance has no concrete blocker (locked Intent stays unchanged).
4. **Blocked candidate** when valuable work outside locked Acceptance faces a named concrete blocker (including evidence only later real use can supply).
5. **Discard** when evidence or expected value does not warrant action.

**Process-delta bar.** Raise a process candidate only when observation shows actual rework, delay, or risk, a recurrence gap, and an independently valuable fix removing its cause (stating evidence, cost, recurrence rationale, and remedy; external precedent counts). Discard one-offs, low-cost transient faults, tracked issues, speculative structure, and faults fixed at their recurrence layer—an in-task workaround leaves the cross-session gap open.

**Visibility and selection.** Apply scope allowance and Manager standing mandate to routes 3–4. Route mandate-covered followups and observations silently to the Manager, project queue, or observation record so covered items and empty sweeps add zero lines to the user report (no `Followup: none` filler). Only uncovered candidates needing user selection block closeout and appear as numbered **Decisions** (value, why outside Acceptance, blocker for route 4), asked per [Asking](runtimes.md#asking) and kept separate from delivered-outcome judgment ("needs adjustment" reruns the sweep after repair). If a covered blocked item lacks a queue, note it on the unfinished line with linked evidence. Unauthorized candidates create no task; useful hypotheses stay in research records.

**Defaults for authorized or selected candidates:**

1. **No blocker — continue now.** Keep user dialogue and task ownership continuous in this task owner (recorded as a parent-linked owned record when rules allow, else via PR or report). Continue directly only for uncompacted same-PR work; dispatch any newly appended PR, distinct subsystem, or post-compaction phase to a fresh execution context per [Fresh execution context](production.md#fresh-execution-context) rather than coding a second PR or continuing edits inside a hot or compacted session. Standalone owners start no extra task-owning session and route bounded work through [Topology](production.md#topology).
2. **Blocked — queue or observe.** Record with its blocker unowned in the project queue for the Manager (otherwise report). When only later real use supplies evidence, record an observation under [Predicate closure](evidence.md#predicate-closure).
3. **Deferred only on user instruction.** Never self-defer without a start condition.

**Terminal micro-retro.** Only on material rework, delay, user correction, or failed continuation, retain a concise factual note (effect, evidence ref, remedy, unresolved recurrence gap) at source without padding absent data. Flag high-signal post-delivery friction—post-delivery escape, human revert, or confirmed cross-day rework cascade—explicitly on the terminal receipt for the owning Manager's autonomous improvement route (pre-merge review storms settled cleanly stay diagnostic-only; skip self-improvement tasks themselves).
