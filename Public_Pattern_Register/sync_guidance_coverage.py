#!/usr/bin/env python3
"""Render/check Cosmos guidance coverage in the public register.

The JSON is authoritative for guidance coverage only. Existing source evidence
and variant display cells in the Markdown are retained verbatim.
"""
import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
REGISTER = ROOT / "Public_Pattern_Register"
JSON_PATH = REGISTER / "Public_Pattern_Register.json"
MD_PATH = REGISTER / "Public_Pattern_Register.md"
LABELS = {
    "covered": "Covered",
    "partial": "Partially covered",
    "gap": "Guidance gap",
    "scope_review": "Scope requires review",
    "specialist": "Specialist scope (external)",
}
ROLES = {
    "guidance": "Guidance",
    "partial_guidance": "Partial guidance",
    "dependency": "Dependency only",
    "review_draft": "Review draft",
}
START = "<!-- guidance-coverage:start -->"
END = "<!-- guidance-coverage:end -->"
COLUMN = "Cosmos guidance coverage"
ROW = re.compile(r"^\| [^\n]*?\x60(pat-[a-z0-9-]+)\x60")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def anchors(path):
    # Reuse the repository's Markdown anchor implementation.
    sys.path.insert(0, str(ROOT / "scripts"))
    from check_links import anchors as existing_anchors
    return existing_anchors(path)


def validate(data):
    review = data["guidance_coverage_review"]
    require(review["schema_version"] == "1.1", "Unsupported coverage schema")
    require(set(review["statuses"]) == set(LABELS), "Coverage status mismatch")
    require(set(review["reference_roles"]) == set(ROLES), "Reference role mismatch")
    require(review["status"] == "review draft", "Coverage review status must be explicit")
    evidence = {entry["id"]: entry for entry in data["evidence"]}
    by_id = {}
    cached_anchors = {}
    for pattern in data["patterns"]:
        pid = pattern["id"]
        require(re.fullmatch(r"pat-[a-z0-9-]+", pid), f"Invalid ID: {pid}")
        require(pid not in by_id, f"Duplicate pattern ID: {pid}")
        coverage = pattern["guidance_coverage"]
        status = coverage["status"]
        require(status in LABELS, f"{pid}: unknown coverage status")
        require(isinstance(coverage["note"], str) and coverage["note"].strip(),
                f"{pid}: missing coverage note")
        refs = coverage["references"]
        require(isinstance(refs, list), f"{pid}: references must be a list")
        roles = set()
        targets = set()
        for ref in refs:
            role = ref["role"]
            require(role in ROLES, f"{pid}: invalid reference role")
            roles.add(role)
            path = PurePosixPath(ref["path"])
            require(not path.is_absolute() and ".." not in path.parts and
                    str(path) == ref["path"] and path.suffix == ".md",
                    f"{pid}: invalid relative Markdown path: {path}")
            require(len(path.parts) >= 2, f"{pid}: not a guidance path")
            require(path.parts[0] in ("patterns", "journeys", "practices", "Public_Pattern_Register"),
                    f"{pid}: unexpected guidance path: {path}")
            require((path.parts[0] == "Public_Pattern_Register") == (role == "review_draft"),
                    f"{pid}: register-local material must be marked review draft")
            target = (ROOT / path).resolve()
            require(target.is_relative_to(ROOT) and target.is_file(),
                    f"{pid}: missing guidance path: {path}")
            fragment = ref.get("fragment", "")
            require((str(path), fragment) not in targets, f"{pid}: duplicate target")
            targets.add((str(path), fragment))
            require(isinstance(ref["title"], str) and ref["title"].strip(),
                    f"{pid}: missing descriptive link title")
            if fragment:
                if target not in cached_anchors:
                    cached_anchors[target] = anchors(target)
                require(fragment in cached_anchors[target], f"{pid}: missing anchor {path}#{fragment}")
        require(status != "covered" or "guidance" in roles,
                f"{pid}: covered needs substantive guidance")
        require(status != "partial" or "partial_guidance" in roles,
                f"{pid}: partial needs partial guidance")
        require(status != "gap" or roles <= {"dependency", "review_draft"},
                f"{pid}: gap cannot claim substantive guidance")
        require(status != "scope_review" or roles <= {"dependency", "review_draft"},
                f"{pid}: unresolved scope cannot claim substantive guidance")
        if status == "specialist":
            require(roles == {"dependency"}, f"{pid}: specialist scope needs dependency-only routes")
            require(pattern["taxonomy"]["record_kind"] == "platform_pattern",
                    f"{pid}: specialist scope requires a platform pattern")
            disposition = coverage.get("scope_disposition", {})
            for field in ("responsible_role", "authority", "integration_boundary", "reopen_if"):
                require(isinstance(disposition.get(field), str) and disposition[field].strip(),
                        f"{pid}: missing specialist {field}")
            source_ids = disposition.get("source_evidence_ids", [])
            require(isinstance(source_ids, list) and source_ids and len(set(source_ids)) == len(source_ids)
                    and set(source_ids) <= set(pattern["evidence"])
                    and all(i in evidence and evidence[i]["pattern_id"] == pid for i in source_ids),
                    f"{pid}: specialist source evidence missing or unrelated")
        else:
            require("scope_disposition" not in coverage, f"{pid}: unexpected specialist disposition")
        by_id[pid] = coverage
    require(by_id, "No canonical patterns")
    return by_id


def escape_cell(value):
    return value.replace("|", r"\|").replace("\n", " ")


def render_cell(coverage):
    links = []
    for ref in coverage["references"]:
        path = "../" + quote(ref["path"], safe="/")
        if ref.get("fragment"):
            path += "#" + quote(ref["fragment"], safe="-_")
        label = escape_cell(ref["title"])
        if ref["role"] != "guidance":
            label = ROLES[ref["role"]] + ": " + label
        links.append(f"[{label}]({path})")
    fields = [f"**{LABELS[coverage['status']]}**", *links, escape_cell(coverage["note"])]
    if coverage["status"] == "specialist":
        disposition = coverage["scope_disposition"]
        fields += ["Responsible role: " + escape_cell(disposition["responsible_role"]),
                   "Reopen if: " + escape_cell(disposition["reopen_if"])]
    return " · ".join(fields)


def summary(by_id):
    counts = Counter(c["status"] for c in by_id.values())
    in_scope = sum(counts[s] for s in ("covered", "partial", "gap"))
    lines = [
        START, "## Cosmos guidance coverage", "",
        "Editorial review of the core user task, not proof of full variant coverage,",
        "implementation, testing or conformance. This coverage is independent of the",
        "source evidence and variant counts. References marked dependency only or",
        "review draft are not owning package guidance.", "",
        "| Coverage status | Patterns | Meaning |",
        "| --- | ---: | --- |",
        f"| Covered | {counts['covered']} | Substantive Cosmos guidance for the core user task. |",
        f"| Partially covered | {counts['partial']} | Relevant guidance, with missing behaviour or variants. |",
        f"| Guidance gap | {counts['gap']} | No substantive internal guidance identified for the task. |",
        f"| Scope requires review | {counts['scope_review']} | Platform or ownership needs review. |",
        f"| Specialist scope (external) | {counts['specialist']} | Native platform ownership route; excluded from Cosmos coverage, not counted as covered. |",
        f"| In-scope guidance records | {in_scope} | Covered + partially covered + guidance gap. |",
        f"| Total | {len(by_id)} | Canonical IDs retained. |",
        "",
        f"In-scope guidance coverage: {counts['covered']}/{in_scope} ({100 * counts['covered'] / in_scope:.1f}%)." if in_scope else "In-scope guidance coverage: not applicable (no in-scope records).",
        f"Unresolved scope records: {counts['scope_review']}. Specialist records remain in the total.",
        "Specialist ownership identifies the responsible role, not a named assignment or verified implementation.",
        "", "The links and notes in the pattern tables below are generated from the",
        "[JSON register](Public_Pattern_Register.json). See [maintenance instructions](README.md)",
        "for how to update and validate them.", END, "",
    ]
    return "\n".join(lines)


def render_markdown(text, by_id):
    block = summary(by_id)
    if START in text or END in text:
        require(text.count(START) == text.count(END) == 1, "Malformed coverage summary")
        text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n",
                      lambda _: block, text, count=1, flags=re.S)
    else:
        require(text.count("## Source coverage\n") == 1, "Missing source coverage heading")
        text = text.replace("## Source coverage\n", block + "\n## Source coverage\n", 1)
    rows = set()
    out = []
    next_separator = False
    for line in text.splitlines():
        if next_separator:
            require(line in ("| --- | --- | --- | --- |", "| --- | --- | --- | --- | --- |"),
                    "Unexpected canonical table divider")
            out.append("| --- | --- | --- | --- | --- |")
            next_separator = False
            continue
        if line.startswith("| Pattern and ID | User task | "):
            cells = line.split(" | ")
            require(len(cells) in (4, 5), "Unexpected canonical table header")
            if len(cells) == 5:
                require(cells[-1] == COLUMN + " |", "Unexpected fifth column")
            out.append(" | ".join(cells[:4]).removesuffix(" |") + f" | {COLUMN} |")
            next_separator = True
            continue
        match = ROW.match(line)
        if match:
            pid = match.group(1)
            require(pid in by_id, f"Markdown ID not in JSON: {pid}")
            require(pid not in rows, f"Duplicate Markdown ID: {pid}")
            rows.add(pid)
            # The first four source columns remain byte-for-byte unchanged.
            cells = line.split(" | ", 4)
            require(len(cells) in (4, 5), f"{pid}: unexpected source columns")
            first_four = " | ".join(cells[:4]).removesuffix(" |")
            out.append(first_four + " | " + render_cell(by_id[pid]) + " |")
        else:
            out.append(line)
    require(rows == set(by_id), f"Missing Markdown IDs: {sorted(set(by_id) - rows)}")
    require(not next_separator, "Missing canonical table divider")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate coverage cells and summary")
    args = parser.parse_args()
    try:
        data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        by_id = validate(data)
        old = MD_PATH.read_text(encoding="utf-8")
        new = render_markdown(old, by_id)
        if args.write:
            MD_PATH.write_text(new, encoding="utf-8")
        else:
            require(old == new, "Coverage markup differs from JSON; run with --write")
        counts = Counter(c["status"] for c in by_id.values())
        print(f"Validated {len(by_id)} canonical IDs; {sum(len(c['references']) for c in by_id.values())} guidance references; {dict(counts)}")
        return 0
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Coverage validation failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
