#!/usr/bin/env python3
"""Classify both sides of changes; unknown paths require additional checks."""
import argparse
import re
import shutil
import tempfile
import os
import sys
import subprocess

DOCS = frozenset({"README.md", "TODO.md", "CHANGELOG.md", "BRAIN.md",
                  "UPGRADE_POTENZIAL.md", "GPT_TAGE_UND_WISSENSBUCH.md"})
def classify(paths):
    groups = set()
    for path in paths:
        if path in DOCS or (path.startswith("docs/") and path.endswith(".md")):
            continue
        if path.startswith(("releases/", "ci/")) or path in {".github/workflows/pre-autosave-v0.3.16-r3.yml", ".github/workflows/naqya-release-v0.3.16.yml", ".github/workflows/pre-autosave-firefox-diagnose-r3.yml"}:
            groups.add("historical-release")
        elif path.startswith(("platform/", "app/", "core/", "ui/", "dist/")):
            groups.add("platform")
        elif path.startswith(("tools/", "tests/", "registry/", ".github/")):
            groups.add("review")
        else:
            groups.add("unknown")
    return groups

def changed_paths(base, head):
    for sha in (base, head):
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ValueError("Invalid commit SHA")
    raw = subprocess.check_output(
        ["git", "diff", "--no-renames", "--name-only", "-z", base, head, "--"],
        timeout=30)
    if raw and not raw.endswith(b"\0"):
        raise ValueError("Incomplete diff")
    return [p.decode("utf-8", errors="surrogateescape") for p in raw.split(b"\0") if p]

def verify_historical_results(required, package, evidence):
    expected = "success" if required else "skipped"
    if package != expected or evidence != expected:
        raise RuntimeError("Historical workflow result mismatch")

def enforce(groups, package=None, evidence=None, platform_result=None):
    if groups - {"platform", "historical-release", "review"}:
        raise RuntimeError("Unclassified change; explicit gate mapping required")
    # Historical evidence is not interchangeable with current platform evidence.
    if "historical-release" in groups:
        helper = "ci/pre_autosave_v0.3.16_r3/cloud_gate_helper.py"
        with tempfile.TemporaryDirectory(prefix="naqya-integrity-") as temp:
            env = dict(os.environ, RUNNER_TEMP=temp)
            for args in (["reconstruct", "--out-base", temp], ["source-lock"], ["syntax"]):
                subprocess.run([sys.executable, "-S", helper, *args],
                               env=env, check=True, timeout=120)
        verify_historical_results(True, package, evidence)
    if platform_result is not None:
        expected = "success" if "platform" in groups else "skipped"
        if platform_result != expected:
            raise RuntimeError("Native platform workflow result mismatch")
    elif "platform" in groups:
        missing = [name for name in ("bash", "node", "python3", "kotlinc", "swiftc", "plutil") if shutil.which(name) is None]
        if missing:
            raise RuntimeError("Missing platform tools: " + ", ".join(missing))
        subprocess.run(["bash", "RUN_MOBILE_RUNTIME_ACCEPTANCE.sh"],
                       check=True, timeout=300)
    # Review-class changes still require all ordinary source-contracts steps.
    print("Conditional gate: source checks only; no device PASS claimed")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("head")
    args = parser.parse_args()
    groups = classify(changed_paths(args.base, args.head))
    print("Change classes:", ",".join(sorted(groups)) or "documentation-only")
    enforce(groups, os.environ.get("PACKAGE_RESULT"), os.environ.get("EVIDENCE_RESULT"), os.environ.get("PLATFORM_RESULT"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
