---
name: verify-space-updates-live
description: Use when updating an existing deployed app/space/artifact; capture the live baseline, preserve user data, prove the deployed result by readback, and run a snapshot-diff regression gate on data-layer changes. Use when redeploying, migrating, or importing into an app people already use, when saves, settings, or records must survive an update, or when checking whether an update broke or wiped anything.
---


# Verify Space Updates Live

## Capture the live baseline

- Inspect the deployed app/artifact before you edit it. Read its available
  read-only actions/endpoints and their schemas before calling any.
- Record the counts and stable identifiers for records, settings, saves,
  in-progress work, generated assets, and sync destinations that should
  survive the update.
- Write down which values may change and which must stay unchanged.
- Create or request a backup/export before a migration, reset, import, or
  storage change when one is offered. Stop and surface the risk when no
  backup route exists and the update can overwrite live user state.

## Prove the deployed result

- Treat builder success and sandbox success as preliminary evidence only.
- Reopen or reread the live surface after deployment before reporting
  completion. Compare live counts, identifiers, settings, and current state
  with the baseline.
- Investigate every missing item, reset value, defaulted setting, or
  changed current state before continuing.
- Run one harmless end-to-end path in the live runtime when the update
  touches generation, import, sync, playback, download, or another
  user-facing action. Use the smallest reversible live test that proves the
  path; clean up test data when cleanup is safe. Do not create-then-delete
  live test records, or export-reimport/migrate, as a routine proof.
- For images, decode the actual live bytes and confirm they show the
  expected image (not a placeholder or stale cache); a non-empty URL or
  HTTP 200 is not proof. If you cannot prove the reinstall preserves the
  live database, images, and references, do not reinstall, and never roll
  back by overwriting live data with an old snapshot.

## Live reconciliation sheet

After each deployment fill one sheet: `previous version / target release |
sampling source and time | per-table before/after counts | stable-ID diff |
diff attribution`. Sample only from existing authorized read-only entry
points; normal new records during operation must each be attributable, and
pre-existing records must not be missing. No live read-only evidence means
"to verify" — do not add probe actions/schema to get it, and do not fill
the sheet with report counts or sandbox counts.

Three regression lines, triggered by change type (each marked
pass/fail/to-verify; not-applicable needs a reason; the count sheet is
never waived):

1. **Field readback**: by stable ID, expected value → persisted readback
   value. Missing fields, nulls, and default substitutions must be
   explained. Pure scene/presentation updates verify stock-field
   preservation instead of importing for the test.
2. **Image decode**: as above, record-to-image mapping checked item by
   item.
3. **Mobile viewport reproduction**: rerun the historical failing viewport
   and trigger path; record visible anchors/container position before and
   after scrolling. Desktop pass does not substitute for mobile; uncovered
   real-device checks are listed as pending, not reported as fixed.

Sealing rule: version mismatch, unexplained data diff, undecodable
must-check image, or pending must-run regression — any one blocks
reporting the segment complete.

## Reconcile items and syncs

- Count requested, completed, failed, and pending items separately for
  batch work. Match each expected item by stable identifier, title, or
  source before calling the batch complete.
- Keep the primary result separate from each downstream sync result. Check
  the destination for an existing item before inserting/copying/regenerating
  for a sync; reuse a completed asset for a copy-only sync.
- Resolve a stuck pending state by checking the underlying job and asset
  state rather than adding another pending entry.

## Snapshot-diff regression gate (data-layer changes)

Applies to any update touching the data layer/schema/actions/backfill/
migration — it exists to catch "page looks fine, fields got wiped".
Presentation-only changes may be exempted, noted on the sheet.

1. **Baseline full snapshot**: before the change, read back the full data
   via read-only actions into a snapshot JSON (collections aligned by
   stable id; long text fields stored in full or as sha256, consistently).
   Counts alone are not a snapshot.
2. **Protected-field list**: declared in the change brief. User-content
   fields (notes, body text, titles, saves, settings) are protected by
   default — any change rejects. The target-field allowlist is what this
   change declares it will modify (narrowable by id); fields allowed to be
   cleared are listed separately as `clear_fields`, so explicit-null
   clearing is distinguishable from omitted-field no-change. A field
   becoming null outside `clear_fields` always rejects.
3. **After-diff**: after deployment, read back the same way and diff
   before/after against the allowlist. Exit clean = all changes inside the
   allowlist. Any non-target change, protected-field change, unauthorized
   clearing, or undeclared record add/remove rejects. Attribute each
   rejected item: either a change defect (fix and rerun) or an allowlist
   omission (amending the allowlist needs basis in the change brief, never
   post-hoc loosening to mask a defect).
4. **File the diff report** with the snapshot and allowlist; the
   reconciliation sheet's field-readback line cites the diff conclusion.

Three acceptance cases (replay at least the relevant one per data-layer
change):

- **Omitted means unchanged**: under patch semantics, sending one field
  leaves all other fields at zero diff.
- **Explicit clearing is distinguishable**: a field nulled outside the
  allowlist rejects; clearing inside `clear_fields` passes.
- **Stale version never overwrites**: backfills/migrations are idempotent
  (flag or equality-skip); repeating them yields zero diff; old snapshots
  never overwrite new data.

## Report the verified state

- Report what changed, what was preserved, and which live checks passed.
  Name each pending/failed item and the next retry path when work is
  partial; avoid a whole-batch failure label when only some items failed.
- Leave completion unclaimed when live counts, preserved state, or sync
  state remain unresolved.
- Ask the user to test only the parts that need their real data, account,
  device, or judgment.

## When not to use

- A brand-new build with no live users or data yet; audit its wiring and
  readbacks instead of capturing a baseline.
- Read-only investigation of a deployed app where nothing will be changed
  or redeployed.
- A local prototype or sandbox copy that holds no real user state;
  ordinary tests are enough.
- A copy-only text fix on a surface with no persistence, settings, or sync;
  a quick live readback of the changed text suffices.

## Alternatives for better results

- Split a risky update into smaller batches when one deploy would change
  storage, generation, and sync behavior at once.
- Test a migration on copied data first when the live surface holds work
  that would be hard to recreate.
- Round-trip an export and import before a format change when the surface
  supports both operations.
