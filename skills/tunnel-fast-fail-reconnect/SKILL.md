---
name: tunnel-fast-fail-reconnect
description: "SSH 隧道快速判死与重连：短连接超时、存活探针、退避有上限、判死后自动重建并验证端到端可用，不让任务挂在半死隧道上。Fast-fail SSH tunnels: short connect timeouts, keepalive probes, capped backoff, automatic rebuild after a tunnel is declared dead, and end-to-end verification before resuming work. Use when agents or scripts depend on an SSH tunnel or port forward, when calls hang instead of failing, or when a tunnel silently dies and every task fails one by one."
---

# Tunnel Fast-Fail and Reconnect（隧道快速判死重连）

A half-dead tunnel is worse than a dead one: connections hang, tasks
time out one by one, and each failure looks like a problem with the
task instead of the pipe. The fix is to make the tunnel fail fast,
prove liveness continuously, and rebuild itself — so dependents see a
short, honest outage instead of a long, confusing one.

## Configuration principles

- **Short connect timeout.** Set an explicit connect timeout (seconds,
  not minutes) so a dead endpoint is declared dead quickly instead of
  hanging every caller. Tune it to the link: long enough for a slow
  handshake, far shorter than a task timeout.
- **Keepalive probes with a death threshold.** Send periodic
  keepalives and declare the tunnel dead after a small number of
  missed replies. The product of interval × misses is your detection
  latency — choose it deliberately, and make it shorter than the
  patience of anything waiting on the tunnel.
- **Exit on forward failure.** If a requested port forward cannot be
  established, the tunnel process should exit rather than run
  half-configured. A tunnel that is up but not forwarding is a trap.
- **Batch mode for automation.** Non-interactive runs must never block
  on a password or host-key prompt; fail immediately and surface the
  reason in the log.

## Reconnect discipline

1. **One owner rebuilds.** A single supervisor (service manager,
   watchdog, or wrapper script) owns the tunnel lifecycle. Dependents
   never each spawn their own replacement tunnels.
2. **Capped exponential backoff.** Retry with growing delays up to a
   ceiling, and reset the delay after a verified-healthy period.
   Uncapped backoff hides recovery; no backoff hammers a struggling
   endpoint and can trigger rate limits or lockouts.
3. **Verify end-to-end, not just process-up.** After rebuild, probe
   through the tunnel to the actual service (a health endpoint, a
   trivial request) before declaring recovery. A running SSH process
   with a dead forward is not recovery.
4. **Share the failure state.** Dependents check a common health
   signal before starting work, so during an outage they wait or fail
   fast together instead of each discovering the dead tunnel
   independently — and a job that was mid-flight reconciles its state
   (did the request land?) instead of blindly resubmitting.
5. **Log every death and rebuild** with timestamps and the reason
   (timeout, missed keepalives, forward failure). Restart frequency
   is the signal that distinguishes a flaky link from a dying one.

## Anti-patterns

- Default timeouts that let a single call hang for minutes.
- Retrying the *task* against a tunnel nobody has checked.
- Reconnect loops with no ceiling and no logging.
- Declaring recovery because the tunnel process exists.

## When not to use

- Interactive human SSH sessions, where the human is the supervisor
  and aggressive keepalive death thresholds just cause annoyance.
