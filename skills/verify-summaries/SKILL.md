---
name: verify-summaries
description: Verify delegated work, research, and subagent summaries against the full source before reporting conclusions; grade each atomic claim and correct wrong relayed claims plainly. Use when relaying a subagent, research, or delegated-work summary, when a report claims something is blocked, unavailable, free, or done, or when the user asks whether a reported conclusion is actually true.
---


# Verify Summaries Against the Full Source

> Method inspired by community skill collections; this text is an original
> rewrite with local practice folded in.

## Treat the summary as a lead, not the finding

- Read the full report, transcript, or primary source behind any delegated
  run, research pass, or subagent result before relaying its conclusion.
- Give blocking claims extra scrutiny — login expired, service free/paid,
  feature unavailable, move impossible. Verify those in the full output or
  at the live source before repeating them.
- Check whether the full output contains the very data the summary says is
  missing. A run that returned complete data cannot support a claim that
  access was blocked.
- Reconcile numbers in the summary against numbers in the full report.
  Report only figures that agree; name the disagreement when they do not.
  For counts (works, covers, images), verify by decoding/listing the
  actual assets, not by trusting a record count.

## Report what you verified

- State the source you checked, in plain words, when confirming or
  correcting a summary claim. The full report governs when the two
  disagree.
- Carry research claims about price, availability, or limits as unverified
  until a live check confirms them.
- Label any claim you could not verify as unverified and say what check
  would settle it.
- Correct a wrong relayed claim in one plain line as soon as the full
  source shows it.
- When the full report is ambiguous, open the underlying artifact, file, or
  browser result itself and let that primary record settle the claim; or
  ask the delegated worker one narrow follow-up instead of rerunning the
  whole task.

## Verify assertions, not documents

Split every summary into atomic claims and grade each separately. A handoff
is never uniformly "verified".

### 1. Risk-tiered verification scope

Tier by impact, reversibility, external dependency, and evidence freshness:

- **Deep-verify (always)**: claims that block work or change a user
  decision — login/account restriction, failure attribution, free/paid,
  feature unavailable, quota/limits, task done/failed, key data missing;
  anything touching real user actions, money, safety, or external platform
  state; any claim with conflict, inference, or unknown source.
- **Sample-verify**: repeated low-impact claims from the same method and
  source with no new anomaly; stratify by source/task type, raise the rate
  for new tools, recent failures, and method changes. One error in a sample
  expands verification to the whole source/method/batch.
- **Quote directly**: only for "the report says X" claims with a locatable
  source — never as "X is established".

### 2. Summary-chain contamination check (trace to the earliest source)

For any consequential claim, search memory for its terms, numbers, dates,
and earlier phrasings; order hits by time and separate direct observation
from inference from relay. Repetition does not add credibility: a claim with
no new observation behind it is an inherited assertion. When sources
conflict, compare observation target, time, and directness — never
majority-vote. (Worked failure pattern: a "daily check-in bonus" claim
propagated through summaries for a day and spawned scripts, while the
earliest record — an in-site verification — already said no check-in entry
exists. The chain was self-consistent and wrong.)

### 3. Evidence grades (per atomic claim)

- **Established**: the verifier directly inspected the primary artifact, or
  independently re-ran/recomputed with a reproducible result.
- **Corroborated**: related records/screenshots/producer reports exist, but
  the key fact was not independently confirmed.
- **Inferred**: an explanation fits the evidence but main alternatives are
  not excluded.
- **Unverified**: no locatable evidence, unresolved conflict, or current
  state unchecked.

Grades combine per claim: "Established: the request was never sent;
Inferred: caused by a popup race" is a valid, preferred form. Failure
attribution is two claims (what happened / why), graded separately.

### 4. Numbers by type

- **Counts**: define the counted object and dedupe rule; report records
  only as leads — count by enumerating actual assets, decode files to
  verify type/readability, report record count / valid count / missing
  count separately.
- **Money**: keep currency, period, tax/discount basis, price-source time;
  recompute totals against line items.
- **Time**: record timezone, observation time, event time, validity
  window; recompute durations from endpoints; an old verification is not a
  current state.

### Credibility rubric (0–2 each, 10 max)

Unresolved key counter-evidence or unlocatable evidence caps the score at 5.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Source directness | summary/relay only | handoff record/screenshot, key primary material unchecked | primary log/original/actual artifact inspected |
| Independence & reproducibility | producer's conclusion adopted | material viewed, not re-runnable | independently re-run/recomputed/re-decoded |
| Locatability & auditability | no source | file/page named, position unclear | exact position, log path, timestamp/input, recheck method |
| Basis & coverage | object/dedupe/time/basis unclear | basis partial, gaps remain | basis explicit; fully accounted or sampling scope stated |
| Freshness & counter-evidence | stale, or conflicts ignored | recent but incomplete | freshness fits the claim; key counter-evidence adjudicated |

9–10 → established (given first-hand, reproducible evidence); 6–8 → usually
corroborated; 3–5 → inferred or unverified; 0–2 → no usable basis. Score
never overrides the risk tier: a high-risk claim keeps deep verification
regardless of score.

## When not to use

- You read the primary source yourself in this session; report it directly
  instead of verifying your own reading as a summary.
- Quoting what a report says, explicitly as a quote, with no claim that it
  is established fact.
- Opinion, brainstorming, or drafting work where there is no factual claim
  to grade.
- Low-stakes conversational recap the user themselves just provided.
