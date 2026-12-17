---
name: honest-channel-attribution
description: "如实记录每次生成/调用实际走的渠道与模型，请求渠道与实际渠道不一致时显式标记 MISMATCH，不把兜底结果冒充首选渠道产出。Record the channel and model that actually served each generation or API call, and flag any requested-vs-actual mismatch instead of passing a fallback result off as the requested channel. Use when routing across multiple providers, models, or tiers, when fallbacks or retries can silently change who served a request, or when auditing cost, quality, or quota per channel."
---

# Honest Channel Attribution（渠道如实回填）

When several providers, models, or account tiers can serve a request,
the interesting fact is not which one you *asked* for — it is which one
*actually answered*. Fallbacks, retries, quota reroutes, and tier
differences quietly change the answer. If the record says the requested
channel while a fallback did the work, every later decision about
quality, cost, and quota is built on a lie.

## Record three fields, every time

1. `requested_channel` — what the caller asked for, including model
   and tier where they matter.
2. `actual_channel` — what verifiably served the result, taken from
   the response, the serving endpoint, or the job record — never
   copied from the request.
3. `mismatch` — a boolean (or a visible `MISMATCH` marker) set whenever
   the two differ, with the reason when known: quota exhausted,
   timeout fallback, tier downgrade, region reroute.

## Rules

- **Never backfill actual from requested.** If the serving channel
  cannot be determined, record `actual_channel: unknown`. An honest
  unknown can be investigated; a fabricated match cannot.
- **A fallback result is still a result — label it, don't hide it.**
  Deliver the output with its real attribution. The failure mode to
  avoid is silent substitution, not substitution itself.
- **Keep the mismatch visible downstream.** Galleries, ledgers,
  dashboards, and reports must show the marker, not just the raw log.
  If the display layer drops it, the attribution work was wasted.
- **Attribute at the finest level that changes behavior.** If two
  tiers of the same provider differ in resolution, reference limits,
  price, or quality, they are different channels for attribution
  purposes. "Same provider" is not "same channel".
- **Verify channel specs empirically.** Limits and capabilities differ
  per tier and change over time. Probe or read the provider's current
  documentation before encoding a spec table; a remembered spec is a
  hypothesis, and mislabeled specs are how mismatches get rationalized
  away.
- **Audit the mismatch rate.** Periodically count mismatches by
  reason. A rising fallback rate is a capacity or quota signal; treat
  it as data, not as noise to suppress.

## Anti-patterns

- Reporting "generated with model X" because X was requested, when a
  retry quietly served model Y.
- Overwriting the original record after a reroute so history looks
  clean.
- Averaging quality or cost statistics across channels that were
  never separated in the records.

## When not to use

- A single fixed channel with no fallback path: requested and actual
  cannot diverge, so one field suffices — until the day a fallback is
  added, at which point add the other two before shipping it.
