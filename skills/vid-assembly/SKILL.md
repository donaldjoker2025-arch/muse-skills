---
name: vid-assembly
description: "Video assembly workflow: script-first cutting, voiceover mix, render and QA checks for short narrated videos. 视频组装：用已有素材与生成片段拼装带旁白短视频，含素材授权登记、脚本先行剪辑、旁白混音、渲染验收与参考视频先行分析。"
---


# Video Assembly

> 中文触发：视频组装、旁白混音、渲染验收、参考视频先行分析时使用。

> Method inspired by community skill collections; this text is an original
> rewrite with local practice folded in.

Turn a one-line brief into a finished short video assembled from footage you
already hold or can license-cleanly source.

## Read the brief first

Extract before any work: topic, source pools, era/look, narration tone,
length, platform, and any timeliness window. Weather and time facts come
from checked sources only — never infer them from the topic. Infer the rest
from the topic when unstated; ask one short question only if the topic
itself is unclear.

Source pools, in preference order:

1. Your own collected material, with a source list noting origin + license
   per item (CC BY needs attribution; "mood/reference" items must not be
   passed off as real footage).
2. Generated clips, using a character sheet / reference set for identity
   when a recurring character appears.
3. Public-domain pools (Internet Archive, Wikimedia Commons, NASA) for
   archival-style pieces.

## Rules that never bend

1. **Rights basis logged per asset.** Every clip, still, music track, and
   sound carries a rights basis in the source log: public domain,
   CC-licensed with attribution honored, your own generated material, or a
   repost candidate with source credited and secondary processing, never a
   complete copyrighted work. Attribution is not a license — a credited
   repost still needs its basis stated. Unclear status means do not use it.
2. **Private videos never enter external output.** Videos received privately
   (DMs, non-public shares) are for understanding and replying only — never
   assembled into a published piece, never reposted, no frames in published
   pieces.
3. **Narration is factual.** Every factual claim in voiceover is supported
   by the footage or a checked reference. No invented dates, quotes, or
   events.
4. **The film plays start to finish as one piece.** No placeholders, no
   silent gaps where narration was promised.

## Workflow

1. **Treatment + script.** One-paragraph arc (hook → setup →
   evidence/moment → payoff → closing line). Narration script at roughly
   130–150 spoken words per minute (Chinese: ~240–280 characters/minute).
   Script finalization gets an independent review pass; hard flaws close
   before rendering.
2. **Source the footage.** For each beat, pick the best clip; record
   source, in/out points, license basis, and which script line it serves in
   a source log that ships with the deliverable. A beat with no honest
   footage gets rewritten, not padded with filler.
3. **Sequence.** Cut on the narration: each line gets the shot it
   describes. Hold hero shots long enough to read; keep montage brisk.
   Smooth joins — consistent framing, no jarring aspect/quality jumps
   without a deliberate transition.
4. **Voiceover.** Record TTS voice settings in the brief (voice per
   language — never cross a voice into a language it was not cast for —
   and speed), and listen-check the rendered narration before mixing:
   mispronunciations and rhythm breaks get re-synthesized, not mixed over.
   Mix narration clearly above music; duck music under speech; normalize to
   about -14 LUFS. Generated clips with on-screen speech keep their
   original audio with subtitles only — no second-language dub over a fixed
   mouth rhythm.
5. **Titles and finish.** Simple title/end card in the piece's style;
   gentle grade match across mixed sources.
6. **Render and verify.** MP4 H.264, yuv420p, faststart. Verify before
   delivering: plays start to finish, narration audible and synced, every
   asset in the source log, runtime matches the brief. For social shorts
   also check the first frame reads well as a thumbnail. A failed QC gate
   means fix and re-render, not deliver-anyway.

## Delivery

Deliver the master file plus the script and source log, carrying a stable
`content_id` (assigned at brief time, e.g. `vid-YYYYMMDD-<slug>`) recorded
in the script header, the source log, and the delivery report, so the
published post, its metrics, and the source assets stay joinable. Report:
content_id, topic, runtime, source pools used, verification result.

## Reference video first

### Authorization check before anything else

Analyzing a reference is not authorization to repost or imitate it. Before
downloading or building, classify the reference and record the basis:

- **Analysis-only**: watching, measuring, and writing a format spec for
  your own original production. Always allowed for publicly viewable
  references; the spec records format parameters, not the reference's
  protected expression.
- **Repost / imitation**: republishing the reference itself, or rebuilding
  it shot-for-shot, needs its own basis (sender's original file with
  permission, platform-provided entry, or public work + credit + secondary
  processing). Format similarity alone is not a basis.
- **Private videos** never enter external output (rule 2 above).
- A "good repost candidate" note in an analysis brief is evidence, not
  authorization. The authorization call is recorded in the format spec.

### Watch the actual reference before building

- Download and watch every reference video before designing, generating, or
  rendering anything modeled on it. Never build from a description, a
  thumbnail, or a guess.
- Measure parameters with ffprobe (duration, resolution, fps, codecs,
  loudness) and sample frames at regular short intervals across the whole
  reference — caption systems, shot rhythm, and presenter presence often
  change after the opening.
- Write a short format spec from what you watched: frame shape, footage
  type, presenter presence, caption style and timing, pacing, sound. Mark
  anything you could not establish as your choice, not part of the
  reference format.
- Transcribe narration and read on-screen text from sampled frames when
  spoken and written words may differ.

### Build to the spec, then compare

- Build only footage types the spec calls for. When the reference uses
  moving footage throughout, do not substitute stills with pan/zoom.
- For generated character pieces: first frame is image-to-video from the
  character sheet to hold identity; segments over ~10 seconds are split and
  chained. State the verification level honestly — do not report a
  multi-segment path as proven before it has run end to end. For
  contest-bound pieces, snapshot the contest spec (duration floor, section,
  title suffix, topic tag, originality rule) into the format spec at brief
  time and re-verify it before submission; contest rules outrank reference
  format where they conflict.
- Match the caption system exactly as sampled (word-sync vs selected words,
  cumulative opening lines).
- Compare QC frames from the render against reference frames side by side
  before delivery; fix mismatches in frame shape, footage type, presenter
  presence, or captions before the user sees it.
- Show storyboard frames or a short test segment before a full render when
  the format is new.

## Pre-generation prompt review gate

Before generation quota is spent, the prompt passes a human/reviewer
gate. Reviewing is cheaper than generating; this is quota discipline,
not only quality discipline.

- Review information density: every sentence should carry visible
  picture information (subject action, camera movement, light,
  rhythm). Delete sentences that only state a mood without giving the
  model anything to draw.
- Review per segment: for multi-part videos, check each segment's
  start/end state and the joins; state jumps between segments must be
  written into the prompt as transitions, not left for the model to
  invent.
- Freeze the approved prompt and use it verbatim. On a failed
  generation, triage prompt-vs-channel first; do not casually reword
  and re-roll, burning quota to hide a diagnosis.
