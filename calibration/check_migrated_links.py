#!/usr/bin/env python3
"""Compare migrated Markdown destinations against the recorded baseline."""

import argparse
import json
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^\s)]+)\)")


def destination(link, source, paths):
    path, _, fragment = link.partition("#")
    prefix = "https://github.com/Double-FW/Cosmos-UX-Design/blob/main/"
    if path.startswith(prefix):
        path = unquote(path[len(prefix):])
    elif re.match(r"^[\w+.-]+:", path):
        return ("external", link)
    else:
        path = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(path))) if path else source
    return (paths.get(path, path), unquote(fragment))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-ref", required=True)
    args = parser.parse_args()
    data = json.loads((ROOT / "index/path-map.json").read_text(encoding="utf-8"))
    paths = data["paths"]
    expected = ("Pattern coverage.md", "community-experiment/README.md", "calibration/README.md")
    checked = 0
    exceptions = 0
    problems = []
    for old, new in paths.items():
        try:
            before = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{args.baseline_ref}:{old}"], stderr=subprocess.PIPE, text=True)
            after = (ROOT / new).read_text(encoding="utf-8")
        except (OSError, subprocess.CalledProcessError) as error:
            problems.append(f"{old}: cannot read source: {error}")
            continue
        original, current = LINK.findall(before), LINK.findall(after)
        if len(original) != len(current):
            problems.append(f"{old}: link count changed ({len(original)} to {len(current)})")
            continue
        for index, (first, second) in enumerate(zip(original, current), 1):
            checked += 1
            old_dest, new_dest = destination(first, old, paths), destination(second, new, paths)
            if old_dest != new_dest:
                if (old, old_dest[0], new_dest[0]) == expected and old_dest[1] == new_dest[1] == "":
                    exceptions += 1
                else:
                    problems.append(f"{old} link {index}: {first} -> {second}")
    if exceptions != 1:
        problems.append(f"Expected one documented community-to-calibration exception, found {exceptions}")
    for problem in problems:
        print(problem)
    print(f"checked {checked} migrated links; documented exceptions {exceptions}; problems {len(problems)}")
    return 1 if problems or not checked else 0


if __name__ == "__main__":
    raise SystemExit(main())
