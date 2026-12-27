"""Estimate word timestamps from a local narration or video."""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def decode_audio(path, runner=subprocess.run):
    result = runner(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(path),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-f",
            "f32le",
            "pipe:1",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    if not result.stdout:
        raise ValueError("The input contains no decodable audio.")
    return result.stdout


def serialize_words(segments):
    return [
        {
            "word": word.word.strip(),
            "start": word.start,
            "end": word.end,
            "probability": word.probability,
        }
        for segment in segments
        for word in (segment.words or [])
    ]


def write_result(path, data):
    with path.open("x", encoding="utf-8") as output:
        json.dump(data, output, indent=2, ensure_ascii=False)
        output.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Local audio or video")
    parser.add_argument("output", type=Path, help="New JSON output file")
    parser.add_argument(
        "--model", default="base.en", help="Whisper model (default: base.en)"
    )
    parser.add_argument("--threads", type=int, default=4)
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input does not exist: {args.input}")
    if args.output.exists():
        parser.error(f"Output already exists: {args.output}")
    if args.threads < 1:
        parser.error("--threads must be positive")

    try:
        import numpy as np
        from faster_whisper import WhisperModel

        audio = np.frombuffer(decode_audio(args.input), dtype="<f4").copy()
        model = WhisperModel(
            args.model, device="cpu", compute_type="int8", cpu_threads=args.threads
        )
        segments, info = model.transcribe(audio, word_timestamps=True, beam_size=5)
        words = serialize_words(segments)
        if not words:
            raise ValueError("No words recognized; no output was written.")
        write_result(
            args.output,
            {
                "input": str(args.input),
                "model": args.model,
                "language": info.language,
                "words": words,
                "notice": "Estimated transcription and timing; review against the script and video.",
            },
        )
    except (ImportError, OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Alignment failed: {error}", file=sys.stderr)
        return 1
    print(f"Wrote {len(words)} estimated words to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
