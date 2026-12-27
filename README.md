# Software engineering interview video workspace

Create vertical interview explainer videos with `@interview-question-video`.
Each video answers one question for a senior engineer, with reasoning, trade-offs,
sources, two-voice interview narration, and visuals. Target 2–3 minutes when
practical. Captions are optional and off by default.

Create one folder per video under `projects/`. Supply a question or ask for
suggestions. Approve the question, answer, and script before rendering.

## Independent setup

The baseline is Linux x86_64 with Python 3.14.4, `uv`, Docker and FFmpeg. Install
those tools before starting. From this workspace on a fresh installation:

```sh
uv venv --python 3.14.4 .kokoro-venv
uv pip install --python .kokoro-venv/bin/python -r requirements.lock
python3 scripts/download_models.py
docker pull "$(cat manim-image.txt)"
python3 -m unittest discover -s tests -v
```

Do not recreate an existing environment you want to keep. The model download is
approximately 353 MB; the script checks its files and does not overwrite an
invalid existing model. The default voice is `am_echo`; request a different
voice if needed. Model weights, virtual environments and generated media are
local and are not included in Git.

The setup files and reusable helpers were adapted from the adjacent
`system-design-video-workspace`; that folder is not needed to use this one.
The source workspace did not contain a license file.

## Optional word timing

Use a separate environment; this does not modify `.kokoro-venv`. FFmpeg and
Python 3.12 are required. From the workspace root:

```sh
uv venv --python 3.12 .align-venv
uv pip install --python .align-venv/bin/python 'faster-whisper==1.2.1'
.align-venv/bin/python scripts/align_words.py projects/example/narration.wav projects/example/words.json
```

Do not recreate an existing environment you want to keep. The first run
downloads the `base.en` speech model. Specify `--model` for another model.
The command refuses to overwrite an existing output. It processes local audio;
model downloads need network access.

Word recognition and timestamps are estimates, not verified synchronization.
Compare the recognized words with the approved script, check uncertain words,
and inspect frames around each visual action. This tool does not check whether
the visuals explain the speech.

## Loudness

Normalize finished narration to the reference level with the two-pass tool:

```sh
python3 scripts/normalize_loudness.py projects/example/video.mp4 projects/example/video-loud.mp4
```

Default target: **−18.9 LUFS integrated, −1.0 dBTP true peak**, measured from
the user's approved reference video. This is a user-approved reference level,
not a platform specification. One-pass `loudnorm` missed its target on our
voice (−16.3 LUFS for a −14 target), so always use two passes and re-measure
before delivery.

## Review

Check sources and assumptions, then approve the question, answer and script
before rendering. After rendering, review playback, any captions and the profile
cover on the target platform. Automated checks alone cannot establish that the
video is readable or synchronized.
