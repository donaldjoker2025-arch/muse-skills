---
name: scripted-backfill-no-transcription
description: "状态/额度/价格等数据回填走固化脚本机械投递文件，禁止 agent 把大 JSON 转录进上下文再转发；投递后回读校验计数与哈希。Backfill status, quota, and price data with a fixed script that delivers files mechanically — never let an agent transcribe large JSON through its context and re-emit it — then read back and verify counts and hashes. Use when syncing machine-generated data into a dashboard, space, or store, or when values keep arriving corrupted, truncated, or subtly wrong."
---

# Scripted Backfill, No Transcription（脚本化回填）

An agent that reads a large JSON file and re-types it into a tool call
is a lossy channel: fields get renamed, units get "corrected", arrays
get truncated, numbers get rounded. The corruption is subtle, plausible,
and discovered late. Machine-generated data should travel machine to
machine; the agent's job is to trigger, verify, and report — not to be
the pipe.

## Pattern

1. **One fixed script per data flow.** The script fetches or reads the
   source, writes the payload to a file, and delivers that file (or a
   reference to it) to the destination. The payload bytes never pass
   through the agent's context.
2. **Pass references, not contents.** Where the destination accepts a
   file path, upload handle, or "sync from this file" operation, use
   it. The agent passes the reference unchanged; it does not open the
   file to "check" it into the call.
3. **Freeze the contract.** Field names, units, and shapes are defined
   once, in the script and the destination schema — not re-decided per
   run. A unit that changes meaning between runs (`image` vs
   `segment`) is a contract bug; fix the contract, not the data.
4. **Read back and verify mechanically.** After delivery, the script
   (or a companion check) re-reads the destination state and compares
   the cheap invariants: generated-at timestamp, record counts, and a
   hash or checksum of the payload. Report match or mismatch with
   those numbers.
5. **Fail loudly, keep the old value honest.** If fetch or delivery
   fails, the destination keeps its previous data *labeled with its
   age* — it never receives a partial or agent-reconstructed payload
   to fill the gap.
6. **Schedule the script, not the agent.** Recurring backfills belong
   in a scheduler running the script directly. Agent turns are for
   anomalies: mismatch, stale source, contract drift.
7. **Reuse sessions inside the script.** If the source needs a login,
   the script reuses its stored session/cookies instead of logging in
   fresh each run — fewer prompts, fewer lockouts, and credentials
   stay out of agent context and out of backups.

## What the agent still does

- Decide *whether* a sync should run and handle the exceptions.
- Read the verification summary (counts, hash, timestamp) — small,
  human-scale numbers — and report anomalies.
- Change the contract deliberately, in code, when the schema evolves.

## Anti-patterns

- "I'll just paste the JSON into the update call" for anything larger
  than a handful of fields.
- Hand-editing one value in a generated payload instead of fixing the
  generator.
- Verifying delivery by the success response alone, without readback.
- A different ad-hoc sync procedure every time, depending on which
  agent happens to run it.

## When not to use

- Tiny, human-authored updates (a title, a flag) where the agent *is*
  the author of the content.
