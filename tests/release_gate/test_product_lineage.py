import copy
import shutil
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("lineage", ROOT / "tools/release_gate/verify_product_lineage.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class LineageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "registry").mkdir()
        self.baseline = json.loads((ROOT / "registry/PRODUCT_BASELINE.json").read_text())
        self.version = json.loads((ROOT / "registry/VERSION.json").read_text())
        self.write()
        for relative in mod.PINS:
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)

    def write(self):
        for name, value in (("PRODUCT_BASELINE", self.baseline), ("VERSION", self.version)):
            (self.root / "registry" / (name + ".json")).write_text(json.dumps(value))

    def test_valid(self):
        with patch.object(mod.subprocess, "run", side_effect=[subprocess.CompletedProcess([],0,"false",""), subprocess.CompletedProcess([],0,"","")]):
            mod.verify(self.root)

    def test_invalid_contracts(self):
        for key, value in (("schema_version", 0), ("product_version", "9"), ("acceptance", {}), ("feature_freeze", False), ("release_status", "GO"), ("lineage", {"required_ancestor_sha":"z"*40})):
            with self.subTest(key=key):
                old = copy.deepcopy(self.baseline)
                self.baseline[key] = value
                self.write()
                with self.assertRaises((ValueError, KeyError)):
                    mod.verify(self.root)
                self.baseline = old

    def test_missing(self):
        (self.root / "registry/PRODUCT_BASELINE.json").unlink()
        with self.assertRaises(OSError):
            mod.verify(self.root)

    def test_shallow(self):
        with patch.object(mod.subprocess, "run", return_value=subprocess.CompletedProcess([],0,"true","")):
            with self.assertRaises(ValueError):
                mod.verify(self.root)

    def test_wrong_ancestry(self):
        with patch.object(mod.subprocess, "run", side_effect=[subprocess.CompletedProcess([],0,"false",""), subprocess.CalledProcessError(1,["git"])]):
            with self.assertRaises(subprocess.CalledProcessError):
                mod.verify(self.root)

    def test_pins(self):
        mod.verify_pins(self.root)
        for relative in mod.PINS:
            with self.subTest(relative=relative):
                target = self.root / relative
                original = target.read_bytes()
                target.write_bytes(original + b"\n")
                with self.assertRaises(ValueError):
                    mod.verify_pins(self.root)
                target.unlink()
                with self.assertRaises(OSError):
                    mod.verify_pins(self.root)
                target.write_bytes(original)

    def test_json_rejection(self):
        target = self.root / "registry/PRODUCT_BASELINE.json"
        for content in ('{', '{"a":1,"a":2}', '{"a":{"b":1,"b":2}}'):
            with self.subTest(content=content):
                target.write_text(content)
                with self.assertRaises(ValueError):
                    mod.verify(self.root)

    def test_symlink(self):
        target = self.root / "registry/PRODUCT_BASELINE.json"
        target.unlink()
        target.symlink_to(ROOT / "registry/PRODUCT_BASELINE.json")
        with self.assertRaises(ValueError):
            mod.verify(self.root)
        target.unlink()
        (self.root / "registry").rename(self.root / "other")
        (self.root / "registry").symlink_to(self.root / "other", target_is_directory=True)
        with self.assertRaises(ValueError):
            mod.verify(self.root)
        with self.assertRaises(ValueError):
            mod.safe_file(self.root, "../outside")

    def test_real_git_ancestry(self):
        def git(*args):
            return subprocess.check_output(["git", "-C", str(self.root), *args], text=True, timeout=30).strip()
        git("init", "-q")
        git("config", "user.email", "test@example.invalid")
        git("config", "user.name", "Test")
        git("commit", "--allow-empty", "-qm", "anchor")
        anchor = git("rev-parse", "HEAD")
        git("commit", "--allow-empty", "-qm", "descendant")
        mod.verify_ancestry(self.root, anchor)
        descendant = git("rev-parse", "HEAD")
        git("checkout", "--detach", anchor)
        with self.assertRaises(subprocess.CalledProcessError):
            mod.verify_ancestry(self.root, descendant)

if __name__ == "__main__":
    unittest.main()
