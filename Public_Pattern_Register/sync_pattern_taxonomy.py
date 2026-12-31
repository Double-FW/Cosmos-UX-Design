#!/usr/bin/env python3
"""Validate, render and query the public pattern discovery taxonomy (stdlib only)."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
REGISTER = HERE / "Public_Pattern_Register.json"
PUBLIC_MD = HERE / "Public_Pattern_Register.md"
TAXONOMY = HERE / "Public_Pattern_Taxonomy.md"
RISK_MD = HERE / "Public_Pattern_Risk_Register.md"
MARKER_START = "<!-- pattern-taxonomy:start -->"
MARKER_END = "<!-- pattern-taxonomy:end -->"
ROW = re.compile(r"^\| .*?\x60(pat-[a-z0-9-]+)\x60 \|")
COVERAGE = {
    "covered": "Covered", "partial": "Partially covered",
    "gap": "Guidance gap", "scope_review": "Scope requires review",
    "specialist": "Specialist scope (external)",
}
RECORD_KINDS = {
    "interaction_contract": "Interaction contract",
    "behaviour_variant": "Behaviour variant",
    "capability": "Capability",
    "state": "State",
    "composition": "Composition",
    "journey": "Journey",
    "design_practice": "Design practice",
    "implementation_mechanism": "Implementation mechanism",
    "platform_pattern": "Platform pattern",
}
TERM_TYPES = {"synonym", "narrower_term"}


def require(condition, note):
    if not condition:
        raise ValueError(note)


def normalise(value):
    value = unicodedata.normalize("NFKC", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", value).casefold()
    return " ".join(re.sub(r"[\W_]+", " ", value).split())


def cell(value):
    return value.replace("|", r"\|").replace("\n", " ")


def ids_for(items, prefix):
    result = {}
    for item in items:
        ident = item["id"]
        require(re.fullmatch(prefix + r"[a-z0-9-]+", ident), f"Invalid ID: {ident}")
        require(ident not in result, f"Duplicate ID: {ident}")
        result[ident] = item
    return result


def validate(data, risk_text):
    review = data["taxonomy_review"]
    require(review["schema_version"] == "1.0", "Unsupported taxonomy schema")
    require(review["status"] == "review draft", "Review status must be explicit")
    require(set(review["record_kinds"]) == set(RECORD_KINDS), "Record kind mismatch")
    require(set(review["term_types"]) == TERM_TYPES, "Term type mismatch")
    patterns = ids_for(data["patterns"], "pat-")
    families = ids_for(data["pattern_families"], "fam-")
    evidence = ids_for(data["evidence"], "e")
    family_members = defaultdict(list)
    label_targets = defaultdict(set)
    for family_id, family in families.items():
        require(all(isinstance(family[k], str) and family[k].strip()
                    for k in ("name", "scope", "boundary")), f"Missing family description: {family_id}")
    family_labels = [normalise(f["name"]) for f in families.values()]
    require(len(family_labels) == len(set(family_labels)), "Duplicate family name")
    for pid, p in patterns.items():
        entry = p["taxonomy"]
        require(entry["family_id"] in families, f"{pid}: unknown family")
        family_members[entry["family_id"]].append(pid)
        require(entry["record_kind"] in RECORD_KINDS, f"{pid}: unknown record kind")
        labels = {normalise(p["name"])}
        label_targets[normalise(p["name"])].add(pid)
        for term in entry["terms"]:
            key = normalise(term["label"])
            require(key and key not in labels, f"{pid}: empty or duplicate term {key}")
            labels.add(key)
            label_targets[key].add(pid)
            require(term["type"] in TERM_TYPES, f"{pid}: invalid term type")
            refs = term["evidence_ids"]
            require(refs and len(refs) == len(set(refs)), f"{pid}: missing/duplicate term evidence")
            for eid in refs:
                require(eid in evidence and eid in p["evidence"],
                        f"{pid}: unrelated alias evidence {eid}")
                require(normalise(evidence[eid]["name"]) == key,
                        f"{pid}: term does not match source evidence {eid}")
        related = entry["related_pattern_ids"]
        require(len(related) == len(set(related)), f"{pid}: duplicate relationship")
        for target in related:
            require(target != pid and target in patterns, f"{pid}: invalid related ID {target}")
            require(pid in patterns[target]["taxonomy"]["related_pattern_ids"],
                    f"{pid}: non-reciprocal relation {target}")
        require(p["guidance_coverage"]["status"] in COVERAGE, f"{pid}: unknown coverage")
    require(set(families) == set(family_members), "Empty or missing family")
    ambiguities = {}
    for entry in review["ambiguous_terms"]:
        key = normalise(entry["term"])
        require(key and key not in ambiguities, f"Duplicate ambiguous term: {key}")
        ids = entry["pattern_ids"]
        require(len(ids) >= 2 and len(ids) == len(set(ids)) and set(ids) <= set(patterns),
                f"{key}: invalid ambiguous candidates")
        require(label_targets[key] <= set(ids), f"{key}: missing matching candidate in ambiguity")
        require(entry["note"].strip(), f"{key}: missing ambiguity explanation")
        ambiguities[key] = entry
    for key, targets in label_targets.items():
        if len(targets) > 1:
            require(key in ambiguities, f"Unreviewed label collision: {key}")
    risk_ids = set(re.findall(r"\bpat-[a-z0-9-]+\b", risk_text))
    require(risk_ids <= set(patterns), "Unknown pattern ID in risk register")
    return patterns, families, family_members, ambiguities


def result_record(p):
    t = p["taxonomy"]
    return {"id": p["id"], "name": p["name"], "family_id": t["family_id"],
            "record_kind": t["record_kind"], "guidance_coverage": p["guidance_coverage"],
            "related_pattern_ids": t["related_pattern_ids"]}


def result_family(f, members):
    return {"id": f["id"], "name": f["name"], "scope": f["scope"],
            "boundary": f["boundary"], "member_pattern_ids": members}


def resolve(query, patterns, families, members, ambiguities):
    """Exact stable ID first; never select an ambiguous or fuzzy term automatically."""
    exact = query.strip().casefold()
    if exact in patterns:
        return {"status": "record", "record": result_record(patterns[exact])}
    if exact in families:
        return {"status": "family", "family": result_family(families[exact], members[exact])}
    key = normalise(query)
    if key in ambiguities:
        ambiguity = ambiguities[key]
        return {"status": "ambiguous", "note": ambiguity["note"],
                "candidates": [result_record(patterns[p]) for p in ambiguity["pattern_ids"]]}
    records, groups = [], []
    for p in patterns.values():
        if normalise(p["name"]) == key:
            records.append({"match_type": "registered_name", "record": result_record(p)})
        for term in p["taxonomy"]["terms"]:
            if normalise(term["label"]) == key:
                records.append({"match_type": term["type"], "term": term["label"],
                                "evidence_ids": term["evidence_ids"], "record": result_record(p)})
    for fid, family in families.items():
        if normalise(family["name"]) == key:
            groups.append(result_family(family, members[fid]))
    if records and groups:
        return {"status": "family_and_record", "note": "Choose family discovery or the named record.",
                "families": groups, "records": records}
    if groups:
        return {"status": "family", "family": groups[0]}
    if records:
        return {"status": "record", **records[0]}
    return {"status": "not_found", "note": "No exact reviewed ID or term; inspect the taxonomy."}


def render_taxonomy(data, patterns, families, members, ambiguities):
    counts = Counter(p["taxonomy"]["record_kind"] for p in patterns.values())
    term_count = sum(len(p["taxonomy"]["terms"]) for p in patterns.values())
    lines = [
        "# Public pattern families and taxonomy", "",
        "Review draft · " + data["taxonomy_review"]["review_date"], "",
        f"{len(families)} discovery families group {len(patterns)} retained register records.",
        f"The register contains {term_count} reviewed source terms and {len(ambiguities)} ambiguity routes.",
        "Families consolidate discovery and potential guidance ownership, not interaction contracts.",
        "Existing IDs, evidence, variant records, risk associations and coverage assessments remain intact.",
        "A family can have several distinct task contracts; a variant or capability does not imply that all members are covered.",
        "Use the [public register](Public_Pattern_Register.md) for source evidence and coverage",
        "and the [risk register](Public_Pattern_Risk_Register.md) for conditional risks.",
        "This is not implementation, QA or conformance evidence.", "",
        "## Record classifications", "", "| Classification | Records | Meaning |", "| --- | ---: | --- |",
    ]
    for k, label in RECORD_KINDS.items():
        lines.append(f"| {label} | {counts[k]} | {cell(data['taxonomy_review']['record_kinds'][k])} |")
    lines += ["", "## Family index", "", "| Family | Records | Task |", "| --- | ---: | --- |"]
    for fid, family in families.items():
        lines.append(f"| [{cell(family['name'])}](#{fid}) | {len(members[fid])} | {cell(family['scope'])} |")
    lines += ["", "## Families and retained records", ""]
    for fid, family in families.items():
        lines += [f'<span id="{fid}"></span>', "", f"### {family['name']}", "",
                  f"Family ID: \x60{fid}\x60. {family['scope']}", "", f"**Boundary:** {family['boundary']}", "",
                  "| Retained record | Classification | Coverage | Reviewed source terms | Related records |",
                  "| --- | --- | --- | --- | --- |"]
        for pid in members[fid]:
            p = patterns[pid]
            t = p["taxonomy"]
            terms = "; ".join(cell(term["label"]) + (" (narrower)" if term["type"] == "narrower_term" else "") for term in t["terms"]) or "—"
            related = "; ".join(f"[{cell(patterns[r]['name'])}](#{r})" for r in t["related_pattern_ids"]) or "—"
            lines.append(f'| <span id="{pid}"></span>[{cell(p["name"])}](Public_Pattern_Register.md#{pid}) · \x60{pid}\x60 | {RECORD_KINDS[t["record_kind"]]} | {COVERAGE[p["guidance_coverage"]["status"]]} | {terms} | {related} |')
        lines.append("")
    lines += ["## Ambiguous terms", "", "Do not select a contract from these words alone. Use the actual user task, state, modality and platform.",
              "", "| Term | Candidate records | Decision boundary |", "| --- | --- | --- |"]
    for entry in ambiguities.values():
        candidates = "; ".join(f"[{cell(patterns[p]['name'])}](#{p})" for p in entry["pattern_ids"])
        lines.append(f"| {cell(entry['term'])} | {candidates} | {cell(entry['note'])} |")
    lines += ["", "## Maintenance", "", "Source: [JSON register](Public_Pattern_Register.json).",
              "Terms are deliberately curated rather than harvested from every named example. The JSON retains the supporting source evidence IDs and reciprocal related-record links.",
              "See the [maintenance instructions](README.md) for validation and exact-term lookup.", ""]
    return "\n".join(lines)


def render_register(text, patterns, families):
    block = "\n".join([
        MARKER_START,
        f"Browse the [{len(families)} pattern families and taxonomy](Public_Pattern_Taxonomy.md) to find consolidated names,",
        "reviewed terminology, variants and related contracts. All existing pattern IDs remain valid;",
        "the family is a discovery group, not proof of equivalence or family-wide coverage.",
        MARKER_END, "",
    ])
    if MARKER_START in text or MARKER_END in text:
        require(text.count(MARKER_START) == text.count(MARKER_END) == 1, "Malformed taxonomy marker")
        text = re.sub(re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END) + r"\n",
                      lambda _: block, text, count=1, flags=re.S)
    else:
        target = "<!-- guidance-coverage:start -->"
        require(text.count(target) == 1, "Missing coverage summary marker")
        text = text.replace(target, block + "\n" + target, 1)
    rows = set()
    output = []
    for line in text.splitlines():
        match = ROW.match(line)
        if match:
            pid = match.group(1)
            require(pid in patterns and pid not in rows, f"Unknown/duplicate Markdown ID: {pid}")
            rows.add(pid)
            name = patterns[pid]["name"]
            first, rest = line.split(" | ", 1)
            original = f"| {name} · \x60{pid}\x60"
            updated = f'| <span id="{pid}"></span>[{name}](Public_Pattern_Taxonomy.md#{pid}) · \x60{pid}\x60'
            require(first in {original, updated}, f"{pid}: unexpected registered name/cell")
            output.append(updated + " | " + rest)
        else:
            output.append(line)
    require(rows == set(patterns), "JSON and public register IDs differ")
    return "\n".join(output) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true", help="Generate the family view and public-register links")
    modes.add_argument("--resolve", metavar="TERM", help="Resolve a reviewed ID, name or term as JSON")
    args = parser.parse_args()
    try:
        data = json.loads(REGISTER.read_text(encoding="utf-8"))
        patterns, families, members, ambiguities = validate(data, RISK_MD.read_text(encoding="utf-8"))
        if args.resolve is not None:
            print(json.dumps(resolve(args.resolve, patterns, families, members, ambiguities), ensure_ascii=False, indent=2))
            return 0
        new_taxonomy = render_taxonomy(data, patterns, families, members, ambiguities)
        old_register = PUBLIC_MD.read_text(encoding="utf-8")
        new_register = render_register(old_register, patterns, families)
        if args.write:
            TAXONOMY.write_text(new_taxonomy, encoding="utf-8")
            PUBLIC_MD.write_text(new_register, encoding="utf-8")
        else:
            require(TAXONOMY.read_text(encoding="utf-8") == new_taxonomy, "Family view drift; run --write")
            require(old_register == new_register, "Public register taxonomy drift; run --write")
        term_count = sum(len(p["taxonomy"]["terms"]) for p in patterns.values())
        print(f"Validated {len(patterns)} records, {len(families)} families, {term_count} reviewed terms and {len(ambiguities)} ambiguity routes.")
        return 0
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Taxonomy validation failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
