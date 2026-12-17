# Agent Skills Pack

A set of general-purpose Agent Skills distilled from real daily use and
rewritten to remove private details, in the standard `SKILL.md` format
(YAML frontmatter: `name` + `description`, body = operating procedure
for the agent). Works with Muse, Muse, Cursor, Copilot and
other SKILL.md-compatible tools.

[中文](README.md) · [日本語](README.ja.md)

## Why install this

These are not prompt templates; they are **pitfall-prevention
procedures**. Each one maps to a failure that actually happened: a post
sent while its image silently vanished, summary numbers that were
invented, delegated work that went silent, empty receipts displayed as
a perfect score. With them installed, the agent follows the procedure
(preflight, readback, verification, silence) instead of declaring
success on vibes.

- 25 original skills (MIT), methodology and tooling alike;
- 3 third-party skills included as a free bonus with attribution and
  original licenses, not part of any paid bundle;
- no personal accounts, internal mechanisms or local paths inside;
- bilingual (EN/中文) descriptions with trigger phrases matching how
  users actually ask.

## Original skills (25)

| Skill | Selling point | Best for | Trigger example |
|---|---|---|---|
| [dialogue-authoring-fidelity](skills/dialogue-authoring-fidelity/SKILL.md) | Verbatim line/beat fidelity, flags-gate design, reachability checker script | VN/interactive-fiction authors converting scripts to playable dialogue | 「Convert this chapter to a node graph without changing any line」 |
| [web-research](skills/web-research/SKILL.md) | Full pipeline from search to conclusion: multi-source, evidence grading, citation discipline | Research reports, fact-checking, source tracing | 「Verify this claim with traceable sources」 |
| [verify-summaries](skills/verify-summaries/SKILL.md) | Auditable summary-to-source verification; stops AI fabrication | Long docs, meeting notes, relaying delegated reports | 「Are the numbers in this summary actually checked?」 |
| [build-wiring-readback-audit](skills/build-wiring-readback-audit/SKILL.md) | Prevents 'looks done but isn't wired': control inventory + save readback | Indie devs before shipping an app/page | 「This button does nothing, check the wiring」 |
| [long-work-status-checkpoints](skills/long-work-status-checkpoints/SKILL.md) | Result-first quantified checkpoints; long work never goes silent | Anyone running long/background/delegated agent work | 「Where are we, is it done yet?」 |
| [coordinate-delegated-work](skills/coordinate-delegated-work/SKILL.md) | Dispatch/ack/nudge/escalate loop; no silent stalls | Multi-agent orchestration, cross-chat delegation | 「The subagent task went silent」 |
| [account-registration-preflight](skills/account-registration-preflight/SKILL.md) | Mailbox/password-owner/surface decided first; no OTP stalls | Bulk sign-ups, new services, agent accounts | 「Register me for this service and get an API key」 |
| [operate-browser-accounts-safely](skills/operate-browser-accounts-safely/SKILL.md) | Low pace, serialized writes, stop at warnings; avoids risk control | Hosted social-account daily operations | 「Check this account every day for me」 |
| [social-post-editor-readback](skills/social-post-editor-readback/SKILL.md) | Independent post-send readback proves media really landed | Posting with images via web editors | 「Post this, and make sure the image lands」 |
| [verify-space-updates-live](skills/verify-space-updates-live/SKILL.md) | Preserve live data, verify deployed result by readback | Updating deployed web apps/spaces | 「Update this page without losing user data」 |
| [active-learning](skills/active-learning/SKILL.md) | Lightweight learn-only-when-stuck loop; no context burn on routine work | Repeated failures, evaluating new tools | 「This approach keeps failing, find a better way」 |
| [apple-design-space](skills/apple-design-space/SKILL.md) | Ready Apple-style design rules: unified surfaces, hairlines, controlled color | Single-page apps/spaces aiming for refined restraint | 「Restyle this page in Apple style」 |
| [canvas-ui-design](skills/canvas-ui-design/SKILL.md) | Dark node-canvas component patterns: cards, edges, inspector, run states | Building visual workflow editors | 「Build a node-canvas editor UI」 |
| [cloud-deploy](skills/cloud-deploy/SKILL.md) | Free-tier routes and pitfall checklists (dated, verify before use) | Indie devs shipping small always-on services | 「Deploy this service on a free cloud tier」 |
| [reverse-api-debugging](skills/reverse-api-debugging/SKILL.md) | Failure-mode patterns for undocumented APIs: auth/quota/proxy/upstream triage | 401/422/502s, account-pool failures | 「This API suddenly returns 502」 |
| [search-tutorial-eval](skills/search-tutorial-eval/SKILL.md) | Search-before-you-build discipline with an evaluation framework | Before adopting new tools/skills/domains | 「Check if this tool is worth using first」 |
| [video-understanding](skills/video-understanding/SKILL.md) | Duration-tiered lightweight pipeline with bounded cost | Short-video reading, long-video transcript+frame index | 「Summarize what this video says」 |
| [vid-assembly](skills/vid-assembly/SKILL.md) | Script-first cutting, voiceover mix, render QA, rights log | Assembling short narrated videos | 「Assemble these clips into a narrated short」 |
| [routine-telemetry-silence](skills/routine-telemetry-silence/SKILL.md) | Report anomalies only; routine checks stay silent | Cron/watchdog/probe reports flooding chat | 「Stop spamming me with 'all normal'」 |
| [prompt-lexicon-first](skills/prompt-lexicon-first/SKILL.md) | Search a verified prompt lexicon by facet before writing; no inventing from memory | Image/video prompt writing | 「Write an image prompt with a readable expression」 |
| [honest-channel-attribution](skills/honest-channel-attribution/SKILL.md) | Requested/actual dual fields + explicit MISMATCH; fallbacks never pose as primary | Multi-channel/multi-tier generation routing | 「Which channel actually produced this?」 |
| [approval-coverage-loop](skills/approval-coverage-loop/SKILL.md) | Unmatched-card diagnosis, escalate to human, verify with a real card | Maintaining authorized approval automation | 「An approval card slipped past the script」 |
| [no-fake-metrics](skills/no-fake-metrics/SKILL.md) | Unknown stays unknown, null receipts invalid, estimates carry calibration | Self-reported dashboards/health scores | 「How was this perfect score computed?」 |
| [scripted-backfill-no-transcription](skills/scripted-backfill-no-transcription/SKILL.md) | Scripted file-reference delivery + readback hash/count checks; agents never transcribe big JSON | Status/quota/price sync backfills | 「Sync this big JSON into the app」 |
| [tunnel-fast-fail-reconnect](skills/tunnel-fast-fail-reconnect/SKILL.md) | Short timeouts, capped backoff, single-owner rebuild with end-to-end verify | SSH tunnel/port-forward operations | 「The tunnel died and took forever to recover」 |

## Third-party free bonus (3, attribution & licenses retained)

| Skill | Selling point | Best for | Trigger example | License |
|---|---|---|---|---|
| [frontend-design](skills/frontend-design/SKILL.md) | Distinctive visual design direction and typography | New/reshaped UI that shouldn't look templated | 「This UI looks too templated」 | Apache-2.0 |
| [motion-design](skills/motion-design/SKILL.md) | Motion timing/easing/choreography (Disney principles for UI) | Animation, transitions, micro-interactions, Lottie | 「Add a polished micro-interaction to this button」 | MIT (LottieFiles) |
| [character-continuity](skills/character-continuity/SKILL.md) | Character consistency bible across AI film shots | Multi-shot AI film/ads, face-drift diagnosis | 「The lead's face drifted in shot three」 | CC-BY-4.0 (Nagacash) |

## Install

### Option 1: npx skills

```bash
npx skills add donaldjoker2025-arch/muse-skills
# or a single skill:
npx skills add donaldjoker2025-arch/muse-skills --skill verify-summaries
```

### Option 2: copy manually

Copy the whole `skills/<name>/` directory into your agent's skills
folder (e.g. `~/.claude/skills/<name>/`, or wherever your tool's docs
say), keeping `SKILL.md` and sibling `references/` / `scripts/`
structure intact. Tools usually decide when to load a skill from the
frontmatter `description`.

## Maintenance

- Synced weekly: only verified improvements from the source skills are
  merged; no chasing unverified changes.
- Every sync passes a de-identification review (see CONTRIBUTING.md)
  and refreshes sha256 in `skills-lock.json`; third-party skills track
  upstream releases with attribution kept.
- Retired skills are removed with a stated reason, never silently.

## License

Original content is MIT, see [LICENSE](LICENSE). Third-party skills
keep their own licenses: `frontend-design` Apache-2.0 (LICENSE.txt in
its folder), `motion-design` MIT (LottieFiles, LICENSE in its folder),
`character-continuity` CC-BY-4.0 (Nagacash), `apple-design-space`
principles from MIT projects, credited in-file. The root MIT does not
cover third-party content.
