#!/usr/bin/env python3
"""Classify both sides of changes; unknown paths require additional checks."""
import argparse
import re
import subprocess

DOCS = frozenset({"README.md", "TODO.md", "CHANGELOG.md", "BRAIN.md",
                  "UPGRADE_POTENZIAL.md", "GPT_TAGE_UND_WISSENSBUCH.md"})
def classify(paths):
    groups = set()
    for path in paths:
        if path in DOCS or (path.startswith("docs/") and path.endswith(".md")):
            continue
        if path.startswith(("releases/", "ci/")):
            groups.add("historical-release")
        elif path.startswith(("platform/", "app/", "core/", "ui/", "dist/")):
            groups.add("platform")
        else:
            groups.add("review")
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

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("head")
    args = parser.parse_args()
    groups = classify(changed_paths(args.base, args.head))
    print("Change classes:", ",".join(sorted(groups)) or "documentation-only")
    # Classification is evidence only until the corresponding gates are wired.
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
