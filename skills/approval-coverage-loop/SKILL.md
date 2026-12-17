---
name: approval-coverage-loop
description: "已授权的审批自动化遇到未覆盖的新卡类型时必须显式诊断并升级给人、补全覆盖后再放行，绝不静默漏过或对未知类型自动批准。When authorized approval automation meets an unrecognized prompt or card type, diagnose it explicitly, escalate to a human, and extend coverage deliberately — never silently miss it and never auto-approve the unknown. Use when maintaining any script or agent that handles approval prompts, permission dialogs, or confirmation cards, or when approvals keep timing out despite automation running."
---

# Approval Coverage Loop（审批覆盖闭环）

Approval automation fails in a specific, dangerous way: it keeps
running, keeps reporting healthy, and quietly stops seeing the cards
it was built for — because a new card type appeared, a panel stopped
refreshing, or a detection predicate matches page text instead of the
real element. The human discovers it by finding expired approvals.
This skill is the loop that prevents that.

Scope note: this covers automation the account owner has explicitly
authorized for their own approvals. Unknown or high-stakes prompts
always go back to a human; extending coverage is a deliberate,
reviewed act, never an automatic one.

## The loop

1. **Inventory the types you cover.** List every prompt/card variant
   the automation recognizes: its identifying signal, the action taken,
   and the evidence that the action landed. If a type is not on the
   list, it is not covered — no matter how similar it looks.
2. **Detect the unmatched, loudly.** Anything approval-shaped that
   matches no known type must produce an explicit `unmatched`
   diagnostic: timestamp, a fingerprint of what was seen (title, button
   labels, structure), and where it was seen. Silence is the bug;
   an unmatched event is the system working.
3. **Escalate unmatched to a human, once, with the fingerprint.**
   The human decides the new type; the automation does not guess.
   Repeat sightings of the same fingerprint merge into one escalation.
4. **Extend coverage deliberately.** Add the new type with its own
   identifying signal and action, reviewed like code — because it is
   code that approves things. Broad-scope or irreversible variants
   deserve a stricter default (for example downgrading "always allow"
   to "allow once", or refusing to automate them at all).
5. **Verify with a real card.** Coverage is proven when a genuine
   prompt of the new type is seen, acted on, and confirmed in the
   decision record — with timestamps. A synthetic test proves the
   matcher; only a real card proves the pipeline.
6. **Watch the blind spots, not just the matcher.** Most misses are
   not matcher failures: the panel did not refresh, the tab was
   backgrounded and stopped receiving updates, the pending item never
   entered the visible list, or the health check matched the word
   "approvals" in page text and reported healthy. Instrument each
   stage — seen, acted, verified — so a stall names its stage.
7. **Reconcile against the decision record.** Periodically compare
   what the automation claims it handled with the authoritative
   history. Decisions with no automation record, and automation
   records with no decision, are both findings.

## Diagnostics that pay for themselves

- A heartbeat that reports *what it can see* (counts by type, age of
  the freshest item), not merely that it is alive.
- Stage timestamps per card, so detection lag is measurable instead
  of anecdotal.
- A ledger entry for every unmatched fingerprint, kept after coverage
  is extended, so regressions are recognizable.

## When not to use

- Approvals that policy or the owner requires a human to decide every
  time: automate the *notification*, not the decision.
- One-off manual approvals with no recurring automation to maintain.
