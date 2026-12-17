---
name: no-fake-metrics
description: "指标未知就显示未知，绝不默认满分或用估算冒充实测；回执必须带实测数值，null 判无效；阈值必须可达且经真实数据校准。Unknown metrics display as unknown — never as a perfect score or an estimate dressed as a measurement; receipts must carry measured values, null means invalid, and thresholds must be reachable and calibrated on real data. Use when building dashboards, health scores, status reports, or any system where agents or services self-report their state."
---

# No Fake Metrics（未知不假满分）

A dashboard that shows 100 for "no data" is worse than no dashboard:
it converts missing information into false confidence, and every
threshold, alert, and decision downstream inherits the lie. This skill
is the discipline that keeps reported numbers honest.

## Rules

1. **Unknown is a first-class value.** If a metric was not measured,
   display `unknown` (or leave it blank with a reason) — never a
   default of 100, 0, or last period's value presented as current.
   Averages and scores computed over unknowns must say how many
   inputs were missing.
2. **Receipts must carry measurements.** A status receipt that reports
   `null`, empty, or placeholder fields is invalid, not "healthy".
   Reject it, re-issue the request, and keep the subject in unknown
   state until a real measurement arrives.
3. **Estimates are labeled, and calibrated.** When estimation is
   unavoidable, mark the value as estimated wherever it appears, and
   keep a calibration ledger: estimate vs later measurement, per
   source. An estimate that is never checked against reality will
   drift into fiction; one that is checked becomes a useful signal.
4. **Detect fake reporting.** Cross-check self-reported values
   against independent signals where possible (timestamps, counts,
   artifacts). A receipt that is always perfect, always identical, or
   inconsistent with observable state is a finding, not a pass.
5. **Thresholds must be reachable.** Before shipping an alert or
   action threshold, run it against the real distribution of the
   metric. A threshold no real input can cross is decoration; a
   threshold everything crosses is noise. Show the validation: which
   real values land in which band.
6. **Staleness expires values.** Every reported metric carries its
   measurement time. Past a stated age, the value reverts to unknown
   (or "stale since …") instead of posing as current. Pick the age
   from how fast the underlying state actually changes.
7. **Escalate persistent unknown.** Unknown that survives a defined
   window stops being a display state and becomes an incident with an
   owner. Silence about a missing reporter is how a dead component
   hides behind a green board.
8. **Prove the loop end-to-end in isolation.** Before trusting an
   automated response (restart, compaction, failover) driven by these
   metrics, run it once against a synthetic subject and verify the
   before/after measurements. A chain that has never fired is a
   hypothesis.

## Anti-patterns

- `score = measured ?? 100` anywhere in the pipeline.
- Backfilling a missing receipt by copying a previous one.
- Tuning thresholds by intuition, then never checking which band
  real inputs fall into.
- Treating "no alerts fired" as evidence of health when the inputs
  were unknown.

## When not to use

- Purely decorative displays with no decision attached — though if a
  number is shown, someone will eventually decide by it.
