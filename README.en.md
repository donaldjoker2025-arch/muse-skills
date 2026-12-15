# Agent Skills — A General-Purpose Pack

[中文](README.md) | **English** | [日本語](README.ja.md)

A set of general-purpose Agent Skills distilled from real daily use and
sanitized for public release. They use the common `SKILL.md` format
(YAML frontmatter with `name` + `description`, followed by operating
procedures written for the agent). Compatible with Muse, Muse,
and other tools that support the SKILL.md format.

The pack contains three kinds of content, each attributed per skill in
its file and in `skills-lock.json`: original work (MIT), third-party
skills kept with their original attribution and license (Apache-2.0 /
MIT / CC-BY-4.0), and original rewrites inspired by community methods.
No personal accounts, internal mechanisms, or local paths are included.

## Skills (22)

| Skill | What it does |
|---|---|
| [active-learning](skills/active-learning/SKILL.md) | Lightweight learn-when-stuck loop: trigger checks, candidate scoring, method-library capture |
| [build-wiring-readback-audit](skills/build-wiring-readback-audit/SKILL.md) | Pre-delivery wiring audit: control inventory, save tracing, readback verification instead of trusting status codes |
| [coordinate-delegated-work](skills/coordinate-delegated-work/SKILL.md) | Multi-agent delegation: named owners and decision routes, report stalls immediately, notify + ack |
| [frontend-design](skills/frontend-design/SKILL.md) | Distinctive frontend visual design (third-party, Apache-2.0) |
| [long-work-status-checkpoints](skills/long-work-status-checkpoints/SKILL.md) | Long-task status checkpoints: results first, quantified progress, progress ≠ heartbeat |
| [motion-design](skills/motion-design/SKILL.md) | UI motion design: timing/easing/choreography, Disney's twelve principles (third-party LottieFiles, MIT) |
| [reverse-api-debugging](skills/reverse-api-debugging/SKILL.md) | Layered debugging for reverse-engineered / unofficial APIs: auth → quota → proxy → payload → upstream |
| [routine-telemetry-silence](skills/routine-telemetry-silence/SKILL.md) | Silent routine checks: log successes, report each anomaly once |
| [search-tutorial-eval](skills/search-tutorial-eval/SKILL.md) | Search before acting: six-column evaluation of tutorials/tools and a candidate pipeline |
| [verify-summaries](skills/verify-summaries/SKILL.md) | Summary verification: atomic-claim grading, trace to earliest source, check numbers by type |
| [vid-assembly](skills/vid-assembly/SKILL.md) | Short-video assembly: rights log, script first, voiceover mixing, reference-video-first |
| [video-understanding](skills/video-understanding/SKILL.md) | Lightweight video-understanding pipeline: direct read vs. indexing by length; receiving ≠ redistribution rights |
| [web-research](skills/web-research/SKILL.md) | Research orchestration: decompose by deliverable shape, multilingual query expansion, three retrieval rounds, evidence grading |
| [apple-design-space](skills/apple-design-space/SKILL.md) | Apple-style web UI: unified surfaces + hairlines, controlled semantic color, Chinese typography |
| [canvas-ui-design](skills/canvas-ui-design/SKILL.md) | Dark node-canvas UI: palette, node cards, inspector, run drawer, acceptance checks |
| [dialogue-authoring-fidelity](skills/dialogue-authoring-fidelity/SKILL.md) | Script-conversion fidelity: verbatim dialogue, flag gates, reachability checker |
| [cloud-deploy](skills/cloud-deploy/SKILL.md) | Cloud deployment for small always-on services: platform choice, persistence verification, expiry plan |
| [account-registration-preflight](skills/account-registration-preflight/SKILL.md) | Account-registration preflight: settle mailbox, password ownership, and surface first to avoid stalls and stray password prompts |
| [operate-browser-accounts-safely](skills/operate-browser-accounts-safely/SKILL.md) | Safe browser account operation: fixed surface, low pace, serialized writes, stop at warnings |
| [verify-space-updates-live](skills/verify-space-updates-live/SKILL.md) | Live acceptance for deployed-app updates: live baseline, readback reconciliation, snapshot-diff regression gate |
| [social-post-editor-readback](skills/social-post-editor-readback/SKILL.md) | Social-post editor readback: exclusive editor, empty-state check, post once and read back to confirm |
| [character-continuity](skills/character-continuity/SKILL.md) | Character continuity bible for AI film (third-party Nagacash, CC-BY-4.0) |

> Note: skill bodies are currently written in Chinese; this README is
> available in Chinese, English, and Japanese. Translations of
> individual skills may follow.

## Install

### Option 1: `npx skills` tools

Tools in the `npx skills` ecosystem can install directly from this
repository:

```bash
npx skills add donaldjoker2025-arch/muse-skills
# or a single skill:
npx skills add donaldjoker2025-arch/muse-skills --skill verify-summaries
```

### Option 2: Manual copy

Copy the whole `skills/<name>/` directory into your agent's skills
folder (for example `~/.claude/skills/<name>/`, or wherever your tool's
docs specify), keeping `SKILL.md` and any `references/` / `scripts/`
relative structure intact. Tools typically decide when to load a skill
from the frontmatter `description`.

## Maintenance

- Synced weekly: only improvements verified in real tasks enter the
  pack; unverified changes are not chased.
- Every sync passes a sanitization review (see CONTRIBUTING.md) and
  updates the sha256 entries in `skills-lock.json`; third-party skills
  track upstream releases with attribution kept.
- Skills that go stale or are superseded upstream are removed with the
  retirement reason noted — never silently dropped.

## License

Original content is MIT; see [LICENSE](LICENSE). Third-party skills
keep their own licenses: `frontend-design` is Apache-2.0 (see the
LICENSE.txt in its directory), `motion-design` is MIT (LottieFiles),
`character-continuity` is CC-BY-4.0 (Nagacash), and
`apple-design-space` derives from an MIT-licensed project with
attribution in the file. The root MIT license does not cover that
third-party content.
