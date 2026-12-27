"""Produce the approved interview and timing cues for the mechanism scene."""

from pathlib import Path
import json
import wave
import numpy as np
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
opening = (
    "A popular product page gets thousands of visitors. Its cache expires, "
    "and suddenly every request hits the database. How would you stop the database from crashing?"
)
beats = [
    (None, "interviewer", opening),
    (
        4,
        "candidate",
        "That is a cache stampede. First, I would ask whether users can accept a slightly old result.",
    ),
    (5, "candidate", "A product listing might allow it; an account balance might not."),
    (
        None,
        "interviewer",
        "Suppose the product listing can be stale for a limited time. What would you do?",
    ),
    (6, "candidate", "I would keep the old value beyond its fresh period."),
    (
        7,
        "candidate",
        "When a request finds it stale, the service can return it immediately and try to start a refresh.",
    ),
    (8, "candidate", "A per-key lock lets one worker query the database."),
    (9, "candidate", "Other workers continue serving the old value."),
    (
        10,
        "candidate",
        "Once the refresh succeeds, the worker stores the new value, and later requests receive fresh data.",
    ),
    (None, "interviewer", "What if the worker holding the lock crashes?"),
    (11, "candidate", "The lock needs an expiry."),
    (
        12,
        "candidate",
        "It also needs a unique ownership token, so an old worker cannot release another worker's lock.",
    ),
    (
        13,
        "candidate",
        "But a lease can expire while a refresh is still running. I would use version checks or fencing, enforced by the destination, to stop an old worker from overwriting a newer result.",
    ),
    (14, "interviewer", "What if there is no cached value, or it is too old to serve?"),
    (
        15,
        "candidate",
        "I would combine requests for the same key, wait for a short, bounded time, then return a controlled error or fallback.",
    ),
    (
        16,
        "candidate",
        "I would cap concurrent database refreshes and use timeouts and backoff.",
    ),
    (17, "candidate", "That protects the database if the cache or lock service fails."),
    (18, "interviewer", "Would adding random expiry times solve the problem?"),
    (
        19,
        "candidate",
        "Jitter spreads refreshes across different keys, but it does not solve a stampede on one hot key by itself.",
    ),
    (
        20,
        "candidate",
        "I would monitor cache misses, stale responses, refresh latency, lock contention, and database load.",
    ),
    (
        21,
        "candidate",
        "The right freshness limit and failure behavior depend on the product's requirements.",
    ),
]
model = Kokoro(
    str(ROOT / "kokoro-models/kokoro-v1.0.onnx"),
    str(ROOT / "kokoro-models/voices-v1.0.bin"),
)
samples = []
cues = {}
segments = []
rate = 24000
position = 0.0
for action, speaker, line in beats:
    voice = "af_heart" if speaker == "interviewer" else "am_echo"
    audio, rate = model.create(line, voice=voice, speed=0.94, lang="en-us")
    duration = len(audio) / rate
    segments.append(
        {"speaker": speaker, "start": position, "duration": duration, "text": line}
    )
    if action is not None:
        cues[action] = position
    else:
        if not cues:
            for i, fraction in enumerate((0, 0.25, 0.52, 0.76)):
                cues[i] = position + duration * fraction
    samples.append(audio)
    samples.append(np.zeros(int(rate * 0.55), dtype=np.float32))
    position += duration + 0.55
output = np.concatenate(samples)
with wave.open(str(HERE / "interview-narration.wav"), "wb") as out:
    out.setnchannels(1)
    out.setsampwidth(2)
    out.setframerate(rate)
    out.writeframes((np.clip(output, -1, 1) * 32767).astype("<i2").tobytes())
(HERE / "interview-timing.json").write_text(
    json.dumps({"cues": cues, "duration": position, "segments": segments}, indent=2)
)
print(f"Generated {len(segments)} dialogue turns in {position:.1f} seconds.")
