---
name: long-work-status-checkpoints
description: Keep the user informed during long or delegated work with result-first, quantified status checkpoints, so work never goes silent and 'done' always means verified. Use when a task will run long, in the background, or through delegation, when the user asks for progress updates or whether it is done yet, or when resuming handed-off work.
---


# Long Work Status Checkpoints

> Method inspired by community skill collections; this text is an original
> rewrite with local practice folded in.

Long or delegated work never goes silent; the user never has to ask whether
it is done.

## Workflow

1. At the start of work expected to run long, span restarts, or be
   delegated, state in one line: what counts as done, the current
   milestone, and when the next checkpoint comes.
2. Report at every milestone, result first: first line says done or not
   done plus the concrete result, then blocker or next step.
3. Never let active long work sit silent past a checkpoint: post a short
   status at each completed stage, even if it is "still on step X, no
   result yet".
4. If the reporting chain breaks (restart, finished subagent, handed-off
   run), re-establish status proactively from the last recorded milestone
   before doing more silent work.
5. When the user asks "done?", treat it as a missed checkpoint: answer the
   state plainly in the first line, then what remains and when the next
   update lands.
6. Close with the verified result and how it was verified — not "building
   now" or a promise.

## Output contract

Each checkpoint is short: state (done / in progress / blocked), result or
milestone reached, what remains, next checkpoint time or trigger. No long
narrative, no restated plan.

## Operating rules

1. A status update is owed even when nothing changed; silence is never the
   update.
2. Result before explanation.
3. "Done" means the deliverable exists and was verified — not build
   started, code written, or job queued.
4. If a checkpoint will be missed, say so before it passes, with the new
   time.

## Quantified checkpoints (machine-readable progress)

Each checkpoint record carries: `milestone`, `done_units/total_units` (or a
defined stage enum when counting is meaningless — never fake a percentage),
`evidence_paths`, `blocker_type` (or none), `next_trigger` (time or event),
and `last_meaningful_change`.

Real progress vs fake-alive: real progress = deliverable, test result,
verified hypothesis, or narrowed problem scope changed, with evidence.
Fake-alive = only timestamps updated, plan restated, or the same attempt
repeated with no new evidence. Judge "recently active" from activity
timestamps and "recently productive" from progress records — never conflate
the two.

## Two-minute handoff pack

The progress file opens with a handoff summary a fresh instance can act on
within two minutes: goal + sole deliverable; done items with evidence paths;
current state/blocker + approaches already tried; next step + trigger; hard
constraints; key file entry points. Detail stays in the underlying records;
the pack only points to it. Update the pack at every checkpoint, not at
handoff time.

## Global status snapshot

Before answering "what's outstanding", assemble one snapshot from the
progress records: per task — role, milestone, quantified progress, last
meaningful change, blocker type, next trigger, owning instance. Answer from
the snapshot; only re-verify tasks whose fields are stale or changed.
Same-blocker dedupe: a blocker is identified by task + blocker type +
blocker object; report it again only when its state, impact, expected
recovery, or required user action changed.

## Progress is not heartbeat: three kinds of waiting

A fresh heartbeat only proves the process is alive, not that work is
advancing. Classify waiting, because the criteria and deadlines differ:

| Type | Signal | Handling |
|---|---|---|
| Waiting on remote | Request sent, connection alive, no new step receipt | Annotate "long call in progress, expected: <duration>"; silence is not death; only a long total silence (e.g. an hour) means a dead connection. Do not kill/resend on silence |
| Blocked locally | Waiting on a local resource (queue, lock, quota reservation, human confirmation) | Record the blocker in the progress file; past the task deadline, park the task and release the slot |
| Spinning | Heartbeat fresh but the progress signature (step count / artifact bytes / checkpoint count) unchanged past the stage deadline | Escalate on the stage deadline: nudge first, then hand off to a fresh instance. A long-call annotation does not exempt the stage deadline |

Annotate long calls in the progress-file header: "long call in progress,
expected: <minutes or time>; stage deadline: <minutes or time>". The stage
deadline is the latest moment this stage should show progress, set by the
dispatch brief or declared by the executor from the task size.

**Check the remote result before resuming.** Before a handoff/resume,
check step receipts and the remote system's actual state (was the request
accepted, did the post land, was quota charged?). A side-effecting step with
a receipt is never re-run; unknown outcomes are reconciled first, then
resumed. Acceptance test for any watchdog: a task with a fresh heartbeat, an
unchanged progress signature, and a passed stage deadline must be reported
as stalled; the same task before its deadline must not be.

## Checkpoint quality rubric (0–2 each, 10 max; 8–10 = batch-ready)

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Result & progress | status word only | done items, no denominator/stage | done/total, or defined stage with completion evidence |
| Evidence traceability | none, or "tested" | evidence described, path unclear | openable path + locator that verifies the claim |
| Blocker & impact | not stated | blocker stated, impact/type unclear | type + impact + tried approaches; "none" when none |
| Next step triggerable | "keep working" | action without completion condition/trigger | action + completion condition + time/event trigger |
| Handoff recoverability | must re-read everything | summary exists, constraints/entries missing | goal, results, constraints, next entry point identifiable |

## When not to use

- Short tasks that finish in one pass; just deliver the result.
- Routine background polling, probes, and watchdog checks nobody is
  waiting on; those stay silent unless something changes.
- A single question-and-answer exchange with no ongoing work to track.
- Reporting a delegated task's blocker or decision route between agents;
  that is coordination, and checkpoints only carry the user-facing state.
