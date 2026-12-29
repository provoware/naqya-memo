#!/usr/bin/env python3
"""Check the current baseline, not the historical recovery qualification."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ANCHOR = "d2c30ad6c1c7c346d4f0d665d58e150c849e8c69"

PINS = {
    "registry/VERSION.json": "9b0ccdefc9f862d46cf5e9bd39e340dc264c674d",
    "tests/ui_consistency/test_v01222_static_ui_consistency.py": "b2ff2d47c1464ff812e0dc5db78317d8d7c993a9",
    "tests/ui_consistency/test_v01223_simplification_guidance.py": "ba79b845ecc17e81c4a790583a2015b9473cd097",
}

def safe_file(root, relative):
    path = root
    for part in Path(relative).parts:
        if part in ("..", ".", "/"):
            raise ValueError("Unsafe path")
        path = path / part
        if path.is_symlink():
            raise ValueError("Symlink in contract path")
    if not path.is_file():
        raise FileNotFoundError(path)
    return path

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key: " + key)
        result[key] = value
    return result

def verify_pins(root):
    for relative, expected in PINS.items():
        data = safe_file(root, relative).read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\x00" + data).hexdigest()
        if actual != expected:
            raise ValueError("Contract blob mismatch: " + relative)

def read_object(path):
    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if not isinstance(value, dict):
        raise ValueError("Expected JSON object")
    return value

def verify(root=ROOT):
    baseline = read_object(safe_file(root, "registry/PRODUCT_BASELINE.json"))
    version = read_object(safe_file(root, "registry/VERSION.json"))
    lineage = baseline["lineage"]
    if not isinstance(lineage, dict):
        raise ValueError("Invalid lineage")
    ancestor = lineage["required_ancestor_sha"]
    if not isinstance(ancestor, str) or not re.fullmatch(r"[0-9a-f]{40}", ancestor) or ancestor != ANCHOR:
        raise ValueError("Invalid baseline anchor")
    if baseline["schema_version"] != 3 or baseline["product_id"] != "naqya-memo":
        raise ValueError("Invalid product contract")
    if baseline["legacy_version_contract"] != version["version"] or baseline["product_version"] != "0.12.2.3" or baseline["ui_contract_version"] != "0.12.2.3":
        raise ValueError("Version mismatch")
    if baseline["acceptance"] != {"track": "PRE-AUTOSAVE-R3", "revision": "0.3.16"}:
        raise ValueError("Acceptance mismatch")
    if any(v["feature_freeze"] is not True or v["release_status"] != "NO-GO" for v in (baseline, version)) or lineage["historical_recovery_pending"] is not True:
        raise ValueError("Unauthorized release state")
    verify_pins(root)
    verify_ancestry(root, ancestor)

def verify_ancestry(root, ancestor):
    def git(*args):
        return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True, timeout=30).stdout.strip()
    if git("rev-parse", "--is-shallow-repository") != "false":
        raise ValueError("Incomplete Git history")
    git("merge-base", "--is-ancestor", ancestor, "HEAD")

if __name__ == "__main__":
    try:
        verify()
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"FAIL baseline: {exc}", file=sys.stderr)
        sys.exit(2)
    print("PASS current baseline; historical recovery remains pending")
