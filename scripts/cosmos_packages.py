#!/usr/bin/env python3
"""Discover and retrieve authoritative Cosmos packages as JSON."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "index/catalogue.json"


def revision():
    try:
        head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], stderr=subprocess.PIPE, text=True).strip()
        dirty = bool(subprocess.check_output(["git", "-C", str(ROOT), "status", "--porcelain"], stderr=subprocess.PIPE, text=True).strip())
        return {"head": head, "working_tree_modified": dirty}
    except (OSError, subprocess.CalledProcessError):
        return {"head": None, "working_tree_modified": None}


def section(text, heading):
    """Return the exact level-two section, including its nested content."""
    lines = text.splitlines(keepends=True)
    start = None
    fenced = False
    for i, line in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
            continue
        if fenced:
            continue
        match = re.match(r"^##\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        if start is not None:
            return "".join(lines[start:i])
        if match.group(1).casefold() == heading.casefold():
            start = i
    return "".join(lines[start:]) if start is not None else None


def get_package(name):
    entries = json.loads(CATALOGUE.read_text(encoding="utf-8"))["packages"]
    matches = [entry for entry in entries if name.casefold() in {
        entry["name"].casefold(), Path(entry["manifest"]).parent.name.casefold()
    }]
    if len(matches) != 1:
        raise ValueError("Package not found or ambiguous: " + name)
    entry = matches[0]
    manifest_path = (ROOT / entry["manifest"]).resolve()
    if not manifest_path.is_relative_to(ROOT):
        raise ValueError("Manifest is outside the repository")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    package_dir = manifest_path.parent
    result = {"name": manifest["name"], "kind": manifest["kind"],
              "manifest": entry["manifest"], "sections": {},
              "scenario_ids": manifest["sections"]["scenarios"]["ids"],
              "status": manifest["status"], "source_revision": revision()}
    for name, spec in manifest["sections"].items():
        source = (package_dir / spec["path"]).resolve()
        if not source.is_relative_to(package_dir) or not source.is_file():
            raise ValueError("Invalid package source: " + spec["path"])
        text = source.read_text(encoding="utf-8")
        path = source.relative_to(ROOT).as_posix()
        if name == "scenarios":
            content = re.findall(r"```gherkin\s*\n(.*?)```", text, re.DOTALL)
        else:
            candidates = [spec["heading"]] if "heading" in spec else spec["heading_candidates"]
            content = next((value for heading in candidates if (value := section(text, heading)) is not None), None)
            if content is None:
                raise ValueError("Missing section in " + path + ": " + ", ".join(candidates))
        result["sections"][name] = {"source_path": path, "text": content}
    guide = (package_dir / "guide.md").read_text(encoding="utf-8")
    guide_checks = section(guide, "Testing Approach and ACT Scripts")
    if guide_checks is None:
        raise ValueError("Missing guide verification section: " + entry["manifest"])
    result["guide_verification"] = {"source_path": (package_dir / "guide.md").relative_to(ROOT).as_posix(), "text": guide_checks}
    # Return complete authoritative documents as well as the focused sections:
    # guides can contain additional requirements outside the common headings.
    result["documents"] = [
        {"source_path": (package_dir / filename).relative_to(ROOT).as_posix(),
         "text": (package_dir / filename).read_text(encoding="utf-8")}
        for filename in ("guide.md", "build.md")
    ]
    linked = []
    legacy_paths = json.loads((ROOT / "index/path-map.json").read_text(encoding="utf-8"))["paths"]
    for filename in ("guide.md", "build.md"):
        source = package_dir / filename
        for label, target in re.findall(r"\[([^\]]+)\]\(([^\s)]+)\)", source.read_text(encoding="utf-8")):
            path, _, fragment = target.partition("#")
            if not path:
                continue
            prefix = "https://github.com/Double-FW/Cosmos-UX-Design/blob/main/"
            if path.startswith(prefix):
                repo_path = unquote(path[len(prefix):])
                resolved = (ROOT / legacy_paths.get(repo_path, repo_path)).resolve()
            elif re.match(r"^[a-zA-Z][\w+.-]*:", path):
                continue
            else:
                resolved = (source.parent / unquote(path)).resolve()
            if resolved.is_relative_to(ROOT) and resolved.is_file() and not resolved.is_relative_to(package_dir):
                item = {"label": label, "source_path": resolved.relative_to(ROOT).as_posix(), "fragment": fragment}
                if item not in linked:
                    linked.append(item)
    result["linked_sources"] = linked
    result["note"] = "Linked sources need applicability review. Scenarios and verification are design expectations, not observed results."
    return result


def get_journey(name):
    if name.casefold() != "interrupted-checkout":
        raise ValueError("Journey route not found: " + name)
    route = json.loads((ROOT / "journeys/interrupted-checkout/route.json").read_text(encoding="utf-8"))
    documents = []
    for source in route["sources"]:
        path = (ROOT / source["path"]).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError("Invalid journey source: " + source["path"])
        documents.append({**source, "text": path.read_text(encoding="utf-8")})
    return {**route, "source_revision": revision(), "documents": documents,
            "note": "Read scenarios with verification. Simulations and planned checks are not observed evidence."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["list", "get", "journey"])
    parser.add_argument("name", nargs="?")
    args = parser.parse_args()
    try:
        if args.action == "list":
            value = json.loads(CATALOGUE.read_text(encoding="utf-8"))["packages"]
        elif args.action == "journey":
            value = get_journey(args.name or "")
        else:
            value = get_package(args.name or "")
        print(json.dumps(value, ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError) as error:
        print("Cannot retrieve package:", error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
