import importlib.util
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "align_words", ROOT / "scripts/align_words.py"
)
align_words = importlib.util.module_from_spec(spec)
spec.loader.exec_module(align_words)


class WordAlignmentTests(unittest.TestCase):
    def test_words_keep_times_and_confidence(self):
        word = SimpleNamespace(word=" hello", start=1.2, end=1.8, probability=0.9)
        segment = SimpleNamespace(words=[word])
        self.assertEqual(
            align_words.serialize_words([segment]),
            [{"word": "hello", "start": 1.2, "end": 1.8, "probability": 0.9}],
        )

    def test_existing_output_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "words.json"
            output.write_text("keep")
            with self.assertRaises(FileExistsError):
                align_words.write_result(output, {"words": []})
            self.assertEqual(output.read_text(), "keep")

    def test_decoder_failure_propagates(self):
        def fail(*args, **kwargs):
            raise RuntimeError("ffmpeg failed")

        with self.assertRaisesRegex(RuntimeError, "ffmpeg failed"):
            align_words.decode_audio(Path("anything"), runner=fail)


if __name__ == "__main__":
    unittest.main()
