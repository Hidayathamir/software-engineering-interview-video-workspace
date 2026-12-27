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

## Review

Check sources and assumptions, then approve the question, answer and script
before rendering. After rendering, review playback, any captions and the profile
cover on the target platform. Automated checks alone cannot establish that the
video is readable or synchronized.
