#!/usr/bin/env python3
"""Check migrated Cosmos sources and machine retrieval without inventing results."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from cosmos_packages import get_journey, get_package  # noqa: E402
from check_links import anchors_from_text  # noqa: E402
from approved_revisions import APPROVED_REVISIONS, approved_source  # noqa: E402

BASELINE_TREE = "306f3760dc327e8498d23372528df258692ac029"
# PR #142 created compatibility stubs; subsequent commits retired them.
# Preserve the original bookmark-anchor assertions at the actual historical
# stub revision, not by requiring obsolete duplicate pages on main.
STUB_REVISION = "f7d5b6a7538567ed6d62f13a2dbf9391d7b3c921"
RETIREMENT_REVISION = "99a67768139ecd510ae489070d07874c113c2a42"

# PR #143 (1996e543314d428d57a0761ef6e5b8005f71b9c6) changed one source label.
# Exact and path-scoped: unrelated wording changes remain failures.
MIGRATED_SOURCE_LABEL = {
    "path": "Baskets and Checkout.md",
    "old": "[Double-FW: Accessibility Across the E-Commerce Customer Lifecycle]",
    "new": "[Design Thinking: customer and commercial experience (draft for review)]",
    "reason": "PR #143 migrated the source to Design Thinking.",
}


def source_at(ref, path):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], stderr=subprocess.PIPE).decode("utf-8")


def without_link_targets(text):
    """Compare source text while allowing Markdown destinations to change."""
    result = []
    fenced = False
    for line in text.splitlines(keepends=True):
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
        elif not fenced:
            line = re.sub(r"(\]\()([^\s)]+)(\))", r"\1<target>\3", line)
        result.append(line)
    return "".join(result)


def scenario_tags(text):
    in_gherkin = False
    pending = []
    result = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_gherkin = stripped == "```gherkin" if not in_gherkin else False
            pending = []
        elif in_gherkin and stripped.startswith("@"):
            pending.extend(part[1:] for part in stripped.split() if part.startswith("@"))
        elif in_gherkin and (stripped.startswith("Scenario:") or stripped.startswith("Scenario Outline:")):
            result.extend(pending)
            pending = []
        elif in_gherkin and stripped.startswith("Feature:"):
            pending = []
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-ref", required=True)
    args = parser.parse_args()
    try:
        tree = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{args.baseline_ref}^{{tree}}"], stderr=subprocess.PIPE, text=True).strip()
    except subprocess.CalledProcessError:
        print(json.dumps({"status": "blocked", "reason": "Pinned baseline is not available locally."}))
        return 1
    if tree != BASELINE_TREE:
        print(json.dumps({"status": "blocked", "reason": "Baseline tree does not match the approved source revision."}))
        return 1
    inventory = json.loads((ROOT / "index/path-map.json").read_text(encoding="utf-8"))
    mapping = inventory["paths"]
    errors = []
    source_scenarios = []
    expected_current_scenarios = []
    checked_historical_stubs = 0
    try:
        retired_tree = set(subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", RETIREMENT_REVISION],
            stderr=subprocess.PIPE, text=True).splitlines())
        for older, newer in ((args.baseline_ref, STUB_REVISION),
                             (STUB_REVISION, RETIREMENT_REVISION),
                             (RETIREMENT_REVISION, "HEAD")):
            subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", older, newer],
                           check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError:
        print(json.dumps({"status": "blocked", "reason": "Pinned compatibility history is unavailable or not ancestral."}))
        return 1
    wording_changes = [*inventory.get("intentional_wording_changes", []), MIGRATED_SOURCE_LABEL]
    for old, new in mapping.items():
        try:
            before = source_at(args.baseline_ref, old)
            after = (ROOT / new).read_text(encoding="utf-8")
            stub = source_at(STUB_REVISION, old)
            approved = approved_source(old, new)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            errors.append(f"Missing mapped source {old}: {error}")
            continue
        if old in retired_tree:
            errors.append(f"Legacy path not retired at pinned revision: {old}")
        if (ROOT / old).exists():
            errors.append(f"Retired compatibility path has been reintroduced: {old}")
        for change in wording_changes:
            if change["path"] == old:
                if before.count(change["old"]) != 1:
                    errors.append(f"Intentional change is not uniquely located: {old}")
                else:
                    before = before.replace(change["old"], change["new"], 1)
        expected = approved if approved is not None else before
        expected_tags = scenario_tags(before)
        if approved is not None:
            expected_tags += APPROVED_REVISIONS[old]["added_scenarios"]
            if scenario_tags(approved) != expected_tags:
                errors.append(f"Approved scenario additions differ: {old}")
            for anchor in sorted(anchors_from_text(before) - anchors_from_text(after)):
                errors.append(f"Missing current bookmark anchor {old}#{anchor}")
        if without_link_targets(expected) != without_link_targets(after):
            errors.append(f"Source wording differs: {old}")
        checked_historical_stubs += 1
        for anchor in anchors_from_text(before):
            if anchor not in anchors_from_text(stub):
                errors.append(f"Missing historical bookmark anchor {old}#{anchor}")
        if expected_tags != scenario_tags(after):
            errors.append(f"Scenario tags differ: {old}")
        if old.startswith("build-patterns/"):
            source_scenarios.extend(scenario_tags(before))
            expected_current_scenarios.extend(expected_tags)
    if len(source_scenarios) != len(set(source_scenarios)):
        errors.append("Duplicate baseline scenario tags")
    catalogue = json.loads((ROOT / "index/catalogue.json").read_text(encoding="utf-8"))["packages"]
    package_scenarios = []
    for entry in catalogue:
        try:
            package = get_package(entry["name"])
            package_scenarios.extend(package["scenario_ids"])
            for tag in package["scenario_ids"]:
                if tag not in package["sections"]["verification"]["text"]:
                    errors.append(f"Scenario missing verification reference: {tag}")
        except (OSError, ValueError, KeyError) as error:
            errors.append(f"Package {entry['name']}: {error}")
    if len(expected_current_scenarios) != len(set(expected_current_scenarios)):
        errors.append("Duplicate expected current scenario tags")
    if sorted(expected_current_scenarios) != sorted(package_scenarios):
        errors.append("Package scenario tags do not match baseline and approved additions")
    cases = json.loads((ROOT / "calibration/retrieval-cases.json").read_text(encoding="utf-8"))["cases"]
    for case in cases:
        try:
            if "package" in case:
                package = get_package(case["package"])
                actual = set(package["scenario_ids"])
                if any(not package["sections"].get(key, {}).get("text") for key in case["required_sections"]):
                    errors.append(f"Missing retrieval section: {case['task']}")
            else:
                route = get_journey(case["journey_route"])
                actual = {tag for doc in route["documents"] for tag in scenario_tags(doc["text"])}
            missing = set(case["expected_scenarios"]) - actual
            if missing:
                errors.append(f"Missing retrieval scenarios for {case['task']}: {sorted(missing)}")
        except (OSError, ValueError, KeyError) as error:
            errors.append(f"Retrieval case {case['task']}: {error}")
    result = {"status": "fail" if errors else "pass", "baseline_ref": args.baseline_ref,
              "baseline_tree": tree, "mapped_sources": len(mapping), "packages": len(catalogue),
              "build_scenarios": len(source_scenarios), "current_build_scenarios": len(expected_current_scenarios),
              "approved_content_revisions": APPROVED_REVISIONS, "retrieval_cases": len(cases),
              "intentional_wording_changes": wording_changes,
              "historical_stub_revision": STUB_REVISION,
              "historical_stubs_checked": checked_historical_stubs,
              "retirement_revision": RETIREMENT_REVISION,
              "retired_sources": inventory.get("retired", []),
              "errors": errors, "semantic_equivalence": "not run", "real_agent_build": "not run",
              "human_and_assistive_technology": "not run"}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
