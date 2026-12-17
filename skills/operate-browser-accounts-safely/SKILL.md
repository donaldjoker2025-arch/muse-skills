---
name: operate-browser-accounts-safely
description: Run recurring browser sign-ins and social account browsing on the assigned browser surface at a low pace, with write serialization and a platform state gate, stopping at verification or restriction warnings. Use when signing in to or browsing a social or web account in the browser, running a recurring account patrol or check-in routine, or an account shows a verification, restriction, or unusual-activity warning.
---


# Operate Browser Accounts Safely

## Fix the browser surface before you start

- Read the task definition and current memory for the browser surface
  assigned to this account or site before you open anything. A cloud
  browser, the user's computer browser, and a native app are different
  device and session surfaces; the assigned surface is part of the task.
- Start sign-ins and account browsing on the assigned surface even when
  another surface is already open or looks faster.
- Stop and report the mismatch when the assigned surface is unavailable. Do
  not fall back to another surface for an account task unless the task
  definition or the user explicitly allows that fallback.
- Carry the assigned surface, the account, and the stop conditions into any
  delegated browser task in explicit words.
- Observe before acting: enter the page, screenshot or read the DOM to judge
  current state, then operate. Prefer DOM/CDP paths over native-window
  automation; native UI automation only where CDP cannot reach. When you
  must operate a visible desktop, use a privacy screen first, and leave
  resident tabs/windows open when done — reuse the already-open tab next
  time instead of reopening; close temporary tabs at task end.

## Platform state gate (check before any write)

Before any write operation (post/reply/like/follow/join/DM/sign-in submit),
check the platform state gate. Any hit forbids writes — read-only patrol
and a report only:

- **Global pause**: a shared state file (single source of truth) says
  paused/maintenance → all account writes forbidden until it is lifted by
  whoever owns that file.
- **Account under verification/restriction**: that account takes no writes
  on any surface until verification finishes and resumption is approved.
- **Login pending user action** (e.g. waiting for a QR scan): patrol of
  that platform pauses; do not repeatedly nag for the scan.
- State comes only from existing state files/records, never a newly
  invented source; unreadable or contradictory state → follow the stricter
  side and report.

## Write serialization

- Writes are globally exclusive per account/tab: one writer at a time.
  Implement with a claim/lock (holder, intent, TTL, resource); reads yield
  to writes.
- Claim conflict means stop: do not force the write or open a second editor
  in parallel; report the conflicting holder and wait or escalate.
- Never fill text and media into the same editor concurrently; one write
  action completes and is read back before the next begins.

## Work at a low pace

- Pacing means human-like spacing between actions. Post volume is bounded
  by task authorization and the state gate — not unlimited. Stop on
  risk-control signals.
- Read first and interact only a little. Space likes, comments, follows,
  reposts, joins, and sign-in attempts out instead of doing them in a
  rapid sequence.
- Do one account action, then verify the result on the page before the
  next one.
- Keep a new or recently restricted account to reading until resumption is
  approved through the coordinator route, or by the user where a platform
  gate requires the user.
- Mute notifications for newly joined groups or channels when the task
  allows joining, so routine browsing does not disturb the user.

## Stop at warnings instead of retrying

- Stop that platform immediately on an unusual-activity notice,
  account-level verification demand (SMS code / account binding),
  restriction, or ban warning — on **every surface**; do not switch surface
  to continue. Routine human-verification challenges (checkbox/Turnstile
  class) are a different category from account-level risk control; only
  the latter stops the platform, and neither is bypassed by surface
  switching.
- Registration / binding / verification flows run exactly once: no
  mid-flow account or device switching, no repeated submits or refreshes.
  Personal and hosted account passwords are set and owned by the user —
  never fill, invent, or store one; login uses saved logins. Agent-owned
  accounts follow the account-registration-preflight skill instead.
- Report the exact warning state, what you had already completed, and the
  one action needed to resume, to the coordinator. Report the routine as
  paused awaiting that action; do not report it as completed and do not
  keep re-running it in the same session.

## Egress failure recurrence

- Assigned-surface tasks that hit repeated connection-closed errors on the
  target site: stop hard-retrying after the second consecutive failure,
  release the browser claim, and report with the exact step reached, what
  already succeeded, and what remains. Do not silently fall back to another
  surface, and do not keep the claim while waiting.
- Recovery is not proven by one successful probe. The fixing side
  broadcasts maintenance before touching the shared channel, picks the
  steadiest node without unilaterally leaving the assigned region, and
  verifies **two consecutive rounds** covering the actual target sites
  before broadcasting restored.
- A recurrence within the same night reopens the same root-cause report
  instead of starting a fresh retry loop; resume from the recorded step,
  never redo a completed registration or claim.

## When not to use

- Public web research or reading pages that need no login; ordinary search
  and page reading carry no account risk.
- Work a connected API or connector already covers on the assigned account,
  where no browser session is involved at all.
- Creating a new account; registration routing and password ownership are
  decided by the account-registration preflight first.
- Composing and sending a specific post; the editor claim, packet check,
  and readback belong to the social post editor workflow.

## Alternatives for better results

- Prefer a connector or API route the user already connected over browser
  automation only when it covers the same read/action and the assigned
  surface rule and any restriction pause allow that route. Never use a
  connector route to bypass an assigned surface, a no-fallback rule, or a
  paused account.
- Split multi-platform routines into one platform per run so a warning on
  one account cannot spill rushed actions onto the others.
