#!/usr/bin/env python3
"""Check local Markdown links and links to the repository's main branch."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "https://github.com/Double-FW/Cosmos-UX-Design/blob/main/"


def anchors_from_text(text):
    ids = set()
    seen = {}
    fenced = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
            continue
        if fenced:
            continue
        ids.update(re.findall(r"\bid=[\"']([^\"']+)[\"']", line))
        heading = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if heading:
            title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", heading.group(1))
            title = re.sub(r"<[^>]*>", "", title).strip().lower()
            slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
            count = seen.get(slug, 0)
            seen[slug] = count + 1
            ids.add(slug if not count else f"{slug}-{count}")
    return ids


def anchors(path):
    return anchors_from_text(path.read_text(encoding="utf-8"))


def main():
    bad = []
    checked = 0
    cache = {}
    for source in ROOT.rglob("*.md"):
        if ".git" in source.parts:
            continue
        fenced = False
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            if re.match(r"^\s*(```|~~~)", line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for target in re.findall(r"\]\(([^\s)]+)\)", line):
                if target.startswith(PREFIX):
                    target, base = target[len(PREFIX):], ROOT
                elif re.match(r"^[a-zA-Z][\w+.-]*:", target) or target.startswith("/"):
                    continue
                else:
                    base = source.parent
                path, _, fragment = target.partition("#")
                path = path.split("?", 1)[0]
                destination = (base / unquote(path)).resolve() if path else source
                if not destination.is_relative_to(ROOT):
                    bad.append((source.relative_to(ROOT), number, "outside repository", target))
                    continue
                checked += 1
                if not destination.exists():
                    bad.append((source.relative_to(ROOT), number, "missing path", target))
                elif fragment and destination.is_file() and destination.suffix == ".md":
                    if destination not in cache:
                        cache[destination] = anchors(destination)
                    if unquote(fragment) not in cache[destination]:
                        bad.append((source.relative_to(ROOT), number, "missing anchor", target))
    for item in bad:
        print(*item, sep=" | ")
    print("checked", checked, "problems", len(bad))
    return 1 if bad or not checked else 0


if __name__ == "__main__":
    sys.exit(main())
