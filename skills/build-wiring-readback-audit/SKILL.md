---
name: build-wiring-readback-audit
description: Audit a built or updated app, screen, or tool for real data wiring and verified saves before calling it done; inventory every control, trace each save to its canonical store, verify by readback, not by response code. Use when finishing or delivering an app, page, dashboard, or tool, when a button or save seems to do nothing, when values look like placeholders, or before saying a build is done.
---


# Build Wiring and Readback Audit

> Method inspired by community skill collections; this text is an original
> rewrite with local practice folded in.

Never deliver a screen or tool as finished when a control is unwired, a
value is a placeholder, or a save never landed. Sandbox checks are not
settlement — the live surface is.

## Workflow

1. **Inventory** every visible element and control. For each: data source,
   action it triggers, store it writes to. For observation-only surfaces,
   inventory only real data-consumption points and existing interactions —
   a correctly bound read-only element is a valid end state (write target:
   none), and pure decoration needs no per-node audit. Do not invent
   add/edit buttons to satisfy a generic checklist.
2. **Classify** each as wired, read-only by explicit design, or deferred.
   Name every deferred item to the user as deferred; never present a
   placeholder or read-only port as complete.
3. **Trace each save** to the canonical store. Confirm writes hit the
   current canonical copy, not a stale local copy, and no
   clear-and-replace sync can wipe records that have not reached the server.
4. **Verify by readback, not response code.** After a save, re-read the
   value from the store, server, or a second surface and confirm it is
   present and correct. A success response alone is not verification. For
   image assets, decode the actual bytes and look at the image — a
   non-empty record is not a valid image.
5. **Exercise the failure path** for each data source. On failure the UI
   shows the honest missing state; it never invents, estimates, carries
   over, or silently downgrades a value. Do not rehearse failure by
   damaging live data.
6. **Inspect the built artifact itself**, live, not only source and tests.
   When source, tests, and built output disagree, the built output is
   ground truth. For user-facing flows, reproduce the flow in the user's
   actual viewport/device shape; a simulated viewport pass is not a
   real-device pass.
7. **Re-run the checklist** on anything the audit changed before delivery.

## Reinstall / import hard gate (when replacing a deployed build)

1. **Allowed-difference list**: which scenes/resources may change this
   round; API/schema contracts unchanged; the live database is never
   written, replaced, or overwritten from an old snapshot. State how
   existing images and references are preserved — if you cannot prove it,
   do not deploy.
2. **Field wiring table** (for imports): `field → existing contract → old
   validation/mapping → persistence → existing readback point`, compared by
   record ID, expected vs live. Missing fields, nulls, and default
   substitutions must be explained; a field the contract rejects is a
   blocker, not a reason to change the schema to pass.
3. **Before/after counts**: same-caliber counts and ID diffs per table
   before and after. Normal new records must be traceable; unknown diffs
   block delivery.

## Output contract

The delivery message includes a short wiring list: each control/value, its
source and write target, wired / read-only / deferred status, and the
readback result for every save claimed. Each piece of evidence carries
`slug / deployed version / read source and time / expected → actually read
/ conclusion`. Unverified items are labeled unverified with the reason —
never filled with 0 or carried-over old values — and live verification is
reported separately from sandbox/file validation. Do not write test records
into live data, or clear-and-reimport, to prove a path.

## Operating rules

1. No control ships silently dead — a button, refresh, toggle, or add/edit
   affordance that does nothing is a blocker, not a follow-up.
2. No claim of an external action (added, deleted, saved, synced) without a
   readback or a receipt from the system that performed it.
3. Archived, ended, or filtered-out records must not surface on unrelated
   screens; check each list against its filter rule.
4. Behavior is consistent across item types; a type that silently fails to
   save/log is a blocker.
5. This audit covers behavior and data flow; styling stays with design
   review.

## When not to use

- Pure styling, layout, or copy review with no data flow or save path;
  that belongs to design review.
- A throwaway prototype or mockup the user explicitly wants unwired;
  label it a mockup instead of auditing it as a product.
- Backend-only changes with no user-facing surface; verify with tests and
  data checks rather than a control inventory.
- Read-only research or reporting about an existing app where nothing is
  being built, changed, or delivered.
