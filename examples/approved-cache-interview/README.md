# Approved cache interview reference

The user liked the locally rendered cache-stampede interview with two voices,
no captions, outlined system icons, and animated requests. These files preserve
its dialogue, narration generator, and animation source as a reference for fresh
clones. The video, audio, timing data, and models are not tracked.

After setting up the workspace as described in the root README, generate the
audio and timing with:

```sh
.kokoro-venv/bin/python examples/approved-cache-interview/interview_voice.py
```

Then render from the workspace root:

```sh
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/manim" -w /manim/examples/approved-cache-interview "$(cat manim-image.txt)" manim --disable_caching -qm --resolution 720,1280 interview_scene.py CacheInterview
```

This is a reference, not a template for every question. Audio and animation
sync still require review. The source uses separate segments and approximate
visual cues, not verified word-level timing.
