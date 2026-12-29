import copy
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

if __name__ == "__main__":
    unittest.main()
