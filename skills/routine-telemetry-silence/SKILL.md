---
name: routine-telemetry-silence
description: Keep routine background polling, probes, and watchdog results out of user-visible chat, escalating only anomalies, state changes, and decisions, once. Use when handling scheduled checks, cron or watchdog reports, health probes, heartbeats, or dashboard readbacks, or when the user complains about status-message spam.
---


# Keep Routine Telemetry Silent

## Classify the result before reporting

- Treat scheduled polling, health probes, dashboard readbacks, watchdog
  checks, and heartbeat results as routine telemetry by default. A
  successful or unchanged result is a log entry, not a message.
- Reserve user-visible reporting for an anomaly, a genuine state change, a
  blocker, a completed deliverable the user asked for, or a decision only
  the user or the coordinating chat can make.
- Distinguish routine background work from long work the user is actively
  waiting on. Checkpoints are owed for the latter; silence is correct for
  the former.

## Handle routine results

- Record routine successes and unchanged readings in the relevant log,
  ledger, or state file only. Send no chat message, probe counter, or
  confirmation that a push or readback worked.
- Compare each result against the last recorded state before deciding it is
  news. An unchanged hash, count, balance, or status is not news even when
  the check itself is new.
- Batch routine outcomes into the next scheduled summary instead of
  reporting them as they land.

## Escalate anomalies once

- Escalate a new anomaly, blocker, or state change once, with what changed,
  its impact, what is being done, and what decision is needed if any.
- Stay silent about the same unresolved item until its state, impact,
  expected recovery, or required action changes. Merge repeat sightings
  into the record instead of re-reporting them.
- Resolve warning items by fixing the underlying condition. Refreshing a
  timestamp or re-running the same check does not close a warning.
- Surface a buried anomaly promptly even when surrounding checks pass. One
  clear escalation beats a stream of routine confirmations that hides it.

## When not to use

- Long or delegated work the user is actively waiting on; checkpoints are
  owed there even when nothing changed.
- A deliverable or answer the user explicitly asked to be told about when
  it lands.
- A first-time setup or repair where the user needs confirmation that the
  check itself now works; report that once, then go silent.
- Anything time-sensitive where waiting for the next summary would cost
  the user a deadline or a decision window.

## Alternatives for better results

- Add a content hash or state comparison to a recurring check so unchanged
  sources are never resubmitted or re-reported.
- Lower a polling cadence that produces more messages than decisions, and
  keep the faster cadence only while an incident is open.
