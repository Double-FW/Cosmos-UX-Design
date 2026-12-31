#!/usr/bin/env python3
"""Compare migrated Markdown destinations against the recorded baseline."""

import argparse
import json
import posixpath
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

from approved_revisions import approved_source

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^\s)]+)\)")
BASELINE_TREE = "306f3760dc327e8498d23372528df258692ac029"
# Exact path, original destination and replacement destination. No wildcard
# or prefix allowance for unrelated external link changes.
EXPECTED_MIGRATIONS = {
    ("Pattern coverage.md", ("community-experiment/README.md", ""), ("calibration/README.md", "")):
        "Retired community experiment, replaced by calibration guidance",
    ("Baskets and Checkout.md",
     ("external", "https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/main/E-Commerce%20Customer%20Lifecycle.md"),
     ("external", "https://github.com/Double-FW/Design_Thinking/blob/main/applications/customer-and-commercial-experience/whole-relationship.md")):
        "PR #143, 1996e543314d428d57a0761ef6e5b8005f71b9c6",
}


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
    try:
        tree = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{args.baseline_ref}^{{tree}}"],
                                       stderr=subprocess.PIPE, text=True).strip()
    except subprocess.CalledProcessError:
        print("blocked: pinned baseline is unavailable")
        return 1
    if tree != BASELINE_TREE:
        print("blocked: baseline tree does not match approved source revision")
        return 1
    checked = 0
    exceptions = dict.fromkeys(EXPECTED_MIGRATIONS, 0)
    problems = []
    for old, new in paths.items():
        try:
            before = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{args.baseline_ref}:{old}"], stderr=subprocess.PIPE, text=True)
            after = (ROOT / new).read_text(encoding="utf-8")
            approved = approved_source(old, new)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            problems.append(f"{old}: cannot read source: {error}")
            continue
        # Approved revisions are already at the current path; resolve their
        # relative links from that path, not from the historical filename.
        compare_source = new if approved is not None else old
        original, current = LINK.findall(approved if approved is not None else before), LINK.findall(after)
        # A later approved source can already include a documented migration.
        # Keep verifying that exact old-to-new destination against the pinned
        # historical baseline, approved source and current source. Do not
        # count an already-incorporated migration as a new link difference.
        if approved is not None:
            baseline_destinations = [destination(link, old, paths) for link in LINK.findall(before)]
            approved_destinations = [destination(link, new, paths) for link in original]
            current_destinations = [destination(link, new, paths) for link in current]
            for key in EXPECTED_MIGRATIONS:
                source, old_dest, new_dest = key
                if source != old:
                    continue
                if (baseline_destinations.count(old_dest) == 1
                        and baseline_destinations.count(new_dest) == 0
                        and approved_destinations.count(old_dest) == 0
                        and approved_destinations.count(new_dest) == 1
                        and current_destinations.count(old_dest) == 0
                        and current_destinations.count(new_dest) == 1):
                    exceptions[key] += 1
        if len(original) != len(current):
            problems.append(f"{old}: link count changed ({len(original)} to {len(current)})")
            continue
        for index, (first, second) in enumerate(zip(original, current), 1):
            checked += 1
            old_dest, new_dest = destination(first, compare_source, paths), destination(second, new, paths)
            if old_dest != new_dest:
                key = (old, old_dest, new_dest)
                if key in exceptions and approved is None:
                    exceptions[key] += 1
                else:
                    problems.append(f"{old} link {index}: {first} -> {second}")
    for key, count in exceptions.items():
        if count != 1:
            problems.append(f"Expected exactly one documented migration ({EXPECTED_MIGRATIONS[key]}), found {count}")
    for problem in problems:
        print(problem)
    print(f"checked {checked} migrated links; documented exceptions {sum(exceptions.values())}; problems {len(problems)}")
    return 1 if problems or not checked else 0


if __name__ == "__main__":
    raise SystemExit(main())
