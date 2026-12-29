import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("classifier", Path(__file__).resolve().parents[2] / "tools/release_gate/classify_changes.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class ClassificationTests(unittest.TestCase):
    def test_docs(self):
        self.assertEqual(mod.classify(["README.md", "docs/example.md"]), set())
    def test_platform(self):
        self.assertEqual(mod.classify(["platform/android/a", "ui/a"]), {"platform"})
    def test_release(self):
        self.assertEqual(mod.classify(["releases/a", "ci/a"]), {"historical-release"})
    def test_unknown(self):
        self.assertEqual(mod.classify(["unknown", ".github/workflows/quality.yml"]), {"review"})
    def test_mixed(self):
        self.assertEqual(mod.classify(["README.md", "app/a", "releases/a", "unknown"]), {"platform", "historical-release", "review"})
    def test_invalid_sha(self):
        with self.assertRaises(ValueError):
            mod.changed_paths("main", "a"*40)
    def test_rename_sides(self):
        with patch.object(mod.subprocess, "check_output", return_value=b"platform/old\x00docs/new.md\x00") as call:
            self.assertEqual(mod.classify(mod.changed_paths("a"*40, "b"*40)), {"platform"})
            self.assertIn("--no-renames", call.call_args.args[0])
    def test_truncated(self):
        with patch.object(mod.subprocess, "check_output", return_value=b"partial"):
            with self.assertRaises(ValueError):
                mod.changed_paths("a"*40, "b"*40)

if __name__ == "__main__":
    unittest.main()
