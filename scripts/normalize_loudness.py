#!/usr/bin/env python3
"""Two-pass loudness normalization to the workspace reference level.

Default target: -18.9 LUFS integrated, -1.0 dBTP true-peak ceiling.
This level was measured from the user's approved reference video.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(
            f"command failed: {' '.join(cmd[:3])}...\n{r.stderr[-1500:]}"
        )
    return r.stderr


def measure(path):
    err = run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(path),
            "-vn",
            "-af",
            "loudnorm=I=-18.9:TP=-1.0:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ]
    )
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err, re.S)
    if not m:
        raise RuntimeError("could not read loudnorm measurements")
    return json.loads(m.group(0))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--target", type=float, default=-18.9)
    p.add_argument("--tp", type=float, default=-1.0)
    a = p.parse_args()
    if a.output.exists():
        p.error(f"output exists: {a.output}")
    m = measure(a.input)
    filt = (
        f"loudnorm=I={a.target}:TP={a.tp}:LRA=11"
        f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
        f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
        f":offset={m['target_offset']}:linear=true"
    )
    run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(a.input),
            "-af",
            filt,
            "-ar",
            "48000",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            str(a.output),
        ]
    )
    v = measure(a.output)
    print(
        f"measured: {m['input_i']} LUFS -> {v['input_i']} LUFS, "
        f"peak {v['input_tp']} dBTP (target {a.target} / {a.tp})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
