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
        self.assertEqual(mod.classify(["unknown", ".github/workflows/quality.yml"]), {"review", "unknown"})
    def test_mixed(self):
        self.assertEqual(mod.classify(["README.md", "app/a", "releases/a", "unknown"]), {"platform", "historical-release", "unknown"})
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

    def test_platform_enforced(self):
        with patch.object(mod.shutil, "which", return_value="/tool"), patch.object(mod.subprocess, "run") as run:
            mod.enforce({"platform"})
            run.assert_called_once_with(["bash", "RUN_MOBILE_RUNTIME_ACCEPTANCE.sh"], check=True, timeout=300)
    def test_platform_failure(self):
        with patch.object(mod.shutil, "which", return_value="/tool"), patch.object(mod.subprocess, "run", side_effect=mod.subprocess.CalledProcessError(1, ["bash"])):
            with self.assertRaises(mod.subprocess.CalledProcessError):
                mod.enforce({"platform"})
    def test_historical_blocked(self):
        with patch.object(mod.subprocess, "run") as run:
            with self.assertRaises(RuntimeError):
                mod.enforce({"historical-release"})
            self.assertEqual(run.call_count, 3)
    def test_docs_no_extra(self):
        with patch.object(mod.subprocess, "run") as run:
            mod.enforce(set())
            run.assert_not_called()

    def test_missing_toolchain(self):
        with patch.object(mod.shutil, "which", return_value=None), patch.object(mod.subprocess, "run") as run:
            with self.assertRaises(RuntimeError):
                mod.enforce({"platform"})
            run.assert_not_called()

    def test_unknown_blocked(self):
        with self.assertRaises(RuntimeError):
            mod.enforce({"unknown"})

    def test_historical_workflows(self):
        for name in ("pre-autosave-v0.3.16-r3", "naqya-release-v0.3.16", "pre-autosave-firefox-diagnose-r3"):
            self.assertEqual(mod.classify([".github/workflows/" + name + ".yml"]), {"historical-release"})

    def test_historical_result_matrix(self):
        for required in (True, False):
            expected = "success" if required else "skipped"
            for package in ("success", "failure", "skipped", "cancelled", None, ""):
                for evidence in ("success", "failure", "skipped", "cancelled", None, ""):
                    with self.subTest(required=required, package=package, evidence=evidence):
                        if package == evidence == expected:
                            mod.verify_historical_results(required, package, evidence)
                        else:
                            with self.assertRaises(RuntimeError):
                                mod.verify_historical_results(required, package, evidence)

    def test_historical_success(self):
        with patch.object(mod.subprocess, "run") as run:
            mod.enforce({"historical-release"}, "success", "success")
            self.assertEqual(run.call_count, 3)

    def test_native_result_matrix(self):
        for required in (True, False):
            groups = {"platform"} if required else set()
            expected = "success" if required else "skipped"
            for result in ("success", "failure", "skipped", "cancelled", "", "unknown"):
                with self.subTest(required=required, result=result), patch.object(mod.subprocess, "run") as run:
                    if result == expected:
                        mod.enforce(groups, platform_result=result)
                    else:
                        with self.assertRaises(RuntimeError):
                            mod.enforce(groups, platform_result=result)
                    run.assert_not_called()

if __name__ == "__main__":
    unittest.main()
