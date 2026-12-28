---
name: interview-question-video
description: Create or revise vertical software engineering interview question explainer videos.
---

# Interview question videos

Create one video per question for senior engineers by default. Support coding,
system design, and behavioral questions. The user may supply a question or ask
for suggestions. Target two to three minutes, allowing more time when needed.

## Interview format

Open with an interviewer describing a concrete problem and asking the question.
Use two distinct voices: an interviewer asks relevant follow-up questions and
a candidate explains the answer, assumptions, trade-offs, and failure cases.
Default to `af_heart` for the interviewer and `am_echo` for the candidate;
change voices on request. The dialogue must sound like an interview, not one
person presenting a lecture. Present the full dialogue for approval before
rendering.

## Research and approval

0. Before suggesting or creating a video, read `projects/INDEX.md` and check
   for the same or a very similar topic. If found, tell the user and ask
   whether to revise the existing video or create a new one. Do not create a
   duplicate without explicit approval. Exclude suggested topics that are
   already listed. If `projects/INDEX.md` does not exist (for example, on a
   fresh clone, where it is git-ignored and stays local), create it first
   with the header, status legend, and table below. A fresh clone starts
   with an empty index and no memory of topics made elsewhere.

   ```markdown
   # Video topic index

   Check this file before suggesting or creating a video. Do not create a
   duplicate topic without explicit user approval.

   Status: `draft` (folder created) → `approved` (user approved script) →
   `rendered` (video file exists) → `published` (optional).

   | Folder | Topic | Type | Date | Status |
   |---|---|---|---|---|
   ```
1. Create a separate folder in `projects/` for each video. Keep research,
   scripts, code, assets, timelines, captions, and outputs there. Add one row
   to `projects/INDEX.md` when you create the folder, and update its status
   when the video is approved or rendered.
2. Research technical claims with reliable sources. Record links and the claims
   each source supports. State assumptions and avoid unsupported guarantees.
3. Prepare the question, a senior-level answer with reasoning and trade-offs,
   relevant follow-up questions, narration, and a matching visual sequence.
   For behavioral topics, give an adaptable example rather than inventing the
   user's personal experience.
4. Ask the user to approve the question, answer, and script. Do not render until
   approval. Incorporate requested changes and obtain approval again.

## Production

Use the tools and setup in this workspace's README. Use Manim and FFmpeg for a
vertical video. No music or captions by default; add captions only on request.
Design visuals for the question: diagrams for mechanisms,
code walkthroughs for coding, or structured examples for behavioral answers.
Show cause and effect, build visuals progressively, and synchronize each visible
change with narration. Use readable captions and explain jargon.

Every narrated action, observation, and state change must have a corresponding
visible event at the moment it is spoken. Map each narration beat to its visual
action and timing before rendering. Animate concrete entities and changes:
requests moving, rows examined, values changing, and consequences appearing.
Use labels only to support those actions; text cards or static diagrams alone
are not an explanation. For a new visual direction, show the user a short
complete mechanism sample and get feedback before producing the full video.
The user liked the two-voice cache-stampede interview. Its source and dialogue
are in `examples/approved-cache-interview/`. Use its dark background,
recognizable outlined system icons, restrained neon colors, and moving
requests and responses as a direction, not a fixed layout. Its source is
available in a fresh clone; the rendered video is not tracked. The reference is
not proof that a new video's timing or clarity is correct.

## Design a layout for the topic

Before animating, identify the entities, state changes, and relationships the
viewer must follow. Choose a visual structure that makes this particular
mechanism clear, and record that choice in the storyboard. Keep the visual
language consistent, but do not default to the reference's arrangement of
components or reuse its scene as the layout for an unrelated question.

For example, a worker-retry question might use a queue timeline with visible
job and stock states; a payment question might follow a single payment and its
provider record; a coding question might follow values through an array. These
are possible approaches, not fixed templates. Change composition only when it
improves the explanation; never add variation merely for decoration.

Do not use the same layout for every video. Before coding, compare the chosen
layout with recent approved samples. If the arrangement, focal object, or main
action is substantially the same, redesign it unless the topic genuinely needs
that structure. Consistent colors, typography, and icon style are allowed;
a repeated composition is not.

Start with a clear question on the first frame that can serve as a cover. Leave
space for platform controls. Generate and measure narration in sections to
inform timing; if captions are requested, estimated captions are not word-level
alignment.
Keep all production files in the video project folder.

For finer timing, use the optional word-timing tool in the root README. Compare
its recognized words with the approved script and check uncertain timestamps.
Use the estimated phrase onsets for visual actions, then inspect frames around
those actions. If the tool is unavailable or fails, disclose that word-level
timing was not checked. A timestamp does not prove visual meaning or sync.

## Review

Verify claims, assumptions, visible steps, dimensions, duration, audio and
caption timing. Inspect frames throughout and listen to the final audio when
possible. Report any checks not performed; rendering alone does not prove
readability, synchronization, or platform compatibility. Ask the user to review
the video and its cover on the target platform.

Normalize narration loudness with `scripts/normalize_loudness.py` to the
workspace reference level (−18.9 LUFS, −1.0 dBTP) and re-measure with FFmpeg
or Earshot before delivery. Never ship raw Kokoro voice levels: they measured
about −25 LUFS, roughly 6 dB below the reference. Do not rely on a one-pass
`loudnorm` result; verify the output file itself.
