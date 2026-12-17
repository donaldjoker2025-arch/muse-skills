---
name: prompt-lexicon-first
description: "写生图/生视频提示词前先检索已有提示词索引，借鉴服装、表情、动作、姿势、镜头等具体写法再动笔，不凭记忆现编。Search a prompt lexicon or index of proven prompts before writing an image or video prompt, borrowing concrete wording for wardrobe, expression, pose, action, and camera instead of inventing from memory. Use when drafting generation prompts, when outputs look generic or expressions look empty, or when a reusable prompt library exists."
---

# Prompt Lexicon First（词库先行）

A model writing prompts from memory repeats its own average: generic
outfits, empty expressions, stock poses. A lexicon of prompts that
already produced good images is evidence. Search it first, then write.

## Workflow

1. **Define the shot before searching.** Scene, subject, story beat,
   mood, and what the viewer should notice first. Searching without a
   shot in mind returns decoration, not direction.
2. **Search by facet, not by whole prompt.** Query the index separately
   for each facet you need: wardrobe, expression, action/pose, camera
   and framing, lighting, setting details. One query per facet beats
   one long query that matches nothing well.
3. **Borrow wording, not whole prompts.** Lift the concrete phrases
   that carry the effect ("sleeves pushed to the elbow", "glancing
   back over one shoulder, caught mid-turn") and recombine them for
   your shot. Copying an entire prompt imports someone else's story.
4. **Prefer entries with proven results.** If the index records which
   prompts actually generated good outputs, weight those over untested
   text. A phrase that survived generation is worth more than a phrase
   that merely sounds good.
5. **Check coverage honestly.** If a facet returns weak or irrelevant
   hits, say so and write that facet yourself — do not force a poor
   match into the prompt just because the lexicon returned it. Note
   the gap so the lexicon can be extended later.
6. **Keep the negative list separate.** Terms collected from negative
   prompts must never leak into the positive index or the positive
   prompt. Index and search them apart.
7. **Filter before searching.** Exclude categories you must never
   generate (for example adult or identity-document content) at index
   level, so they cannot surface as "inspiration" mid-task.
8. **Record what you borrowed.** Keep the facet queries and the phrases
   taken alongside the final prompt. When an output succeeds or fails,
   you can trace which borrowed wording helped — and the lexicon gets
   smarter instead of just bigger.

## Expression and gaze

- Write the motivation before the muscle: why the subject feels this,
  then what the face does. "Embarrassed, looking away" produces a
  different face than a bare list of facial features.
- Give the gaze a landing point: a specific object, person, or
  direction. Eyes aimed at nothing read as empty no matter how
  detailed the rest of the prompt is.
- Keep intensity readable rather than maximal. Exaggerated expressions
  collapse into the same stock face; a mild, specific one survives.

## When not to use

- No lexicon exists yet and the task is a one-off: write the prompt,
  and save it (with its result) as the first lexicon entry instead.
- The prompt is dictated verbatim by the user or a frozen style
  template: frozen text wins; search only for the facets left open.
