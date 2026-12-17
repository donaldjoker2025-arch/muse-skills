---
name: social-post-editor-readback
description: Publish social posts through a web editor safely; claim one editor, start from a verified empty state, prove text/media/mentions belong together, send once, and confirm by profile/post readback. Use when publishing a post with text, images, video, or mentions through a web editor, when a draft or editor looks stale or mixed up, or when checking whether a post actually went through.
---


# Social Post Editor Readback

## Respect the governing publish route

- If a scripted/connector publish route covers the platform, use it; run
  the checks below as its pre-checks (claim, empty editor, packet pairing)
  and the profile/post readback as its post-check. Do not bypass a covering
  script to fill an editor by hand.
- Use the manual editor steps below only where no script or connector
  covers the route.
- Before any send, check the platform state gate (see
  operate-browser-accounts-safely): global pause, account under
  verification, login pending user action. A gated platform takes no
  writes — report the gate state instead of composing.

## Result state machine (scripted or manual, same semantics)

- `CONFIRMED(id)`: landing verified by the new post's ID/URL.
- `UNCONFIRMED`: submitted but landing unverified — read-only reconcile,
  never auto-resubmit.
- `NEEDS_HUMAN`: gate/container/hit-test/schema/risk refusal, draft
  preserved.
- Publish intent states: PREPARED → SUBMITTED → PUBLISHED / RECONCILE. A
  published effect is never resubmitted. Freeze the approved copy with a
  content hash at review time; at publish, compare the live text hash and
  record MATCH / MISMATCH — a mismatch at minimum flags for review.
- Preflight before any browser work: platform length limits (weighted
  length where applicable), image count/size limits, and any hard gates
  the task sets (e.g. required media). Tab/editor resolution is
  fail-closed: zero or multiple matches means stop, not guess. A click that
  sends no request is distinguished from a server rejection by captured
  network responses — screenshot and read the popup text before any retry.

## Claim one editor for the post

- Run only one posting worker at a time for the same platform and account.
  Check for an active posting run or an open editor with unsaved content
  before you compose.
- Treat a second open editor, a stale draft, or another worker on the same
  account as a collision risk. Resolve which run owns the post before you
  type anything.
- Keep the approved copy, the exact media files, and the required mentions
  together as one posting packet. Stop if any part of the packet is still
  changing.

## Start from a verified empty editor

- Open the editor and read its current state before you fill it. Confirm
  the text area is empty and no earlier media or draft text is attached.
- Clear a stale draft deliberately when the editor is not empty. Read the
  editor again after clearing so the empty state is observed, not assumed.
- Fill the editor once from the posting packet. Read the filled text back
  from the editor and compare it with the approved copy before touching the
  send control. Never fill text and media concurrently into one editor.

## Prove the text, media, and mentions belong together

- Check the editor preview as one unit. Confirm the visible text, each
  attached image or video, and every mention match the same posting packet.
- Enter a mention in segments and select the matching suggestion with a
  real click on the suggestion item. Confirm the selected handle in the
  editor after the click.
- Wait about one minute and retype the mention once when the suggestion
  list stays empty. Stop the mention attempt after that one retype instead
  of typing repeatedly.
- Use plain handle text without a linked mention only when the task rules
  accept an unlinked handle as proof. Report the post as blocked when the
  task requires a linked mention and the suggestion never appears.
- Diagnose a greyed or rejected send control before you retry. Separate a
  posting rate limit, a missing mention, an unfinished upload, and a length
  problem because each one needs a different response.
- Stop on a rate limit or restriction warning and record when a later
  attempt may run. Do not keep sending to test whether the limit has
  lifted.

## Send once and read the result back

- Send the post once after the preview check passes. Treat an unclear send
  result as unknown rather than failed.
- Read the account profile or the post page before any second send attempt.
  Resend only when the readback proves the post is absent.
- Compare the published post with the posting packet after it appears.
  Confirm text, media, mentions, and account all match; record the live
  post link, and register it for later metrics backfill if you track them.
- Do not delete or hide a mismatched post on your own authority. Deletion
  requires pre-authorization for that exact post, or the user's
  confirmation after seeing the exact link and the mismatch. Without
  either, leave the post untouched and report it. (Pre-authorized cleanup,
  e.g. test posts the user already agreed to remove, is the only standing
  exception.)
- Report what was removed or what still awaits confirmation, what the
  correct packet was, and whether a corrected post still needs to go out.
- Report success only from the readback. Name the live link and the mention
  outcome, including a plain-handle fallback when one was used.

## When not to use

- Drafting or reviewing post copy only, with no publishing step; no editor
  claim or readback is needed.
- Reading feeds, analytics, or comments without posting anything.
- Direct messages and private replies, which have different editors,
  recipients, and confirmation surfaces than a public post.
- Bulk scheduling inside a dedicated scheduling platform whose own queue
  and confirmation UI govern the send; verify there instead of in the
  platform editor.

## Alternatives for better results

- Prefer a connected posting connector over the web editor only when it
  publishes on the assigned account and surface the task allows, and only
  where no governing script already covers the route. Keep the same preview
  check and post readback on that route.
- Split a batch of proof posts into one post per run when mentions or rate
  limits make the editor unstable. A slower batch keeps each result
  attributable to one send.
