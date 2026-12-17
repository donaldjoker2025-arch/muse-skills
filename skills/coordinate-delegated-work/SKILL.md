---
name: coordinate-delegated-work
description: Keep delegated work moving across chats and subagents by naming an owner and decision route, reporting stalls and stage results immediately, and notifying receivers instead of relying on polling. Use when delegating to subagents, side chats, or teammates, when a delegated task stalls or goes silent, when nobody knows who owns a decision, or when setting up reporting and handoff routes.
---


# Coordinate Delegated Work Without Stalls

## Assign the owner and the decision route first

- Name one owner for every delegated task before work starts. A task waiting
  with no named owner is already stalled.
- Name the decision maker for choices the owner cannot settle. Send decision
  requests and blockers to that coordinator, not straight to the user,
  unless the user set a different route.
- Put the reporting route in the assignment itself: where stage results,
  blockers, and handoffs go, and what counts as a stage result worth
  reporting.
- Keep red-line items on the coordinator route. Personal payment, personal
  passwords, identity verification, phone verification, and irreversible
  actions go to the coordinator first, who decides whether the user must be
  reached.

## Report stalls and stage results at once

- Report a blocker as soon as work stops, and no later than the agreed
  stall window. Do not sit on a problem while waiting for the user or a
  periodic patrol to notice.
- State what is blocked, what or who it is waiting on, since when, what was
  already tried, and the options with a recommendation. Never report a bare
  waiting state with nobody named.
- Report stage results before the whole task finishes. A key step done, an
  intermediate conclusion, or a route change is reportable even when the
  final deliverable is not ready.
- Keep working on any part that does not depend on the blocked decision
  while the report is pending. A blocker on one step does not freeze the
  rest of the task.
- Ask the user directly only for what only the user can supply, and only
  through the route the user set. Registration, login, and decision work
  the coordinator can settle never goes back to the user as a request to do
  it themselves.

## Notify the receiver; do not rely on polling

- A report sitting in an inbox unread is a delayed decision. Writing the
  report must actively notify/wake the receiver (watcher, hook, or direct
  message), with standard fields such as `id / ts / from / type / summary`
  so reports can be triaged mechanically.
- Treat delivery as unproven until the receiver acknowledges it. Re-notify
  once when no acknowledgment arrives inside the agreed window, then
  escalate to the coordinator.
- Summarizing/routing and deciding are different jobs; keep them with
  different owners when volume warrants it.
- Apply the same immediate notification to transfers between delegated
  chats. The receiving side should learn about new work from the transfer
  itself, not from discovering it later.
- Verify the notification path end to end after setting it up or changing
  it. A reporting rule written down is not a mechanism until a real report
  is seen to arrive, get acknowledged, and get decided.

## Close the loop once

- Send one message that carries both the dispatch and what is already
  known. Do not send a placeholder acknowledgment and then a second
  near-duplicate with the real answer.
- Relay a delegated result promptly once it arrives. Holding a finished
  report while composing a fuller summary reads as silence to the user.
- Sync each coordinator decision to every chat it affects, so no side keeps
  working from the superseded rule.
- Deduplicate before sending: check whether the same result, blocker, or
  decision was already delivered, and merge repeats into one update.

## When not to use

- Solo work one agent or person completes in a single pass; there is no
  handoff to coordinate.
- A one-off question with an immediate answer and no owner, blocker, or
  follow-up state.
- The user explicitly wants to decide and be asked directly; follow their
  route instead of inserting a coordinator.
- Pure status reporting on long work the user is waiting on, with no
  delegation involved; use status checkpoints instead.

## Alternatives for better results

- Keep a single shared state record for delegated work when several chats
  report at once, and let the coordinator read decisions from that record
  instead of reconciling scattered messages.
- Shorten the stall window for deadline work and lengthen it for background
  work, so escalation speed matches the cost of waiting.
- Review a sample of past stalls after changing the route, and check
  whether each one would now surface through notification rather than
  through the user noticing.
