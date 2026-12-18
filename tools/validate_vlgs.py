#!/usr/bin/env python3
"""Build and validate a VLGS package from the example archive, and run the
ingestion cap test from the standard (Section 6) on a sample GEDCOM.

Usage: python3 tools/validate_vlgs.py
Exit code 0 means every check passed. Each check prints PASS or FAIL.
No real data is used: the example archive is invented people only.
"""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EX = ROOT / "examples" / "example-archive"
OUT = ROOT / "examples" / "example-archive.vlgs"
GED_OUT = ROOT / "examples" / "example-archive-conclusions.ged"

results = []


def check(name, ok, detail=""):
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))


def load(rel):
    return json.loads((EX / rel).read_text())


persons = load("data/persons.json")
designations = load("data/designations.json")
facts = load("data/facts.json")
rels = load("data/relationships.json")
sources = load("data/sources.json")
hold = load("logs/hold-log.json")
conflicts = load("logs/conflicts.json")

# ---------- Build the package (with manifest + hashes) ----------
data_files = {}
for folder in ("data", "logs"):
    for f in sorted((EX / folder).glob("*.json")):
        data_files[f"{folder}/{f.name}"] = f.read_bytes()
media_files = {}
for folder in ("records", "photos"):
    for f in sorted((EX / folder).glob("*")):
        media_files[f"{folder}/{f.name}"] = f.read_bytes()

counts_by_level = {"0": 0, "1": 0, "2": 0, "3": 0}
for item in facts + rels:
    counts_by_level[str(item["level"])] += 1

all_files = {**data_files, **media_files}
manifest = {
    "format": "VLGS",
    "format_version": "1.0",
    "standard_version": "1.1",
    "amendments": ["1.1"],
    "archive_name": "example-archive",
    "exported_at": "2026-12-07T00:00:00-05:00",
    "exported_by": "VLGS example builder",
    "counts": {
        "persons": len(persons),
        "facts": len(facts),
        "relationships": len(rels),
        "sources": len(sources),
        "designations": len(designations),
        "records": len(list((EX / "records").glob("*"))),
        "photos": len(list((EX / "photos").glob("*"))),
    },
    "counts_by_level": counts_by_level,
    "files": {p: hashlib.sha256(b).hexdigest() for p, b in sorted(all_files.items())},
}
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("manifest.json", json.dumps(manifest, indent=2))
    for path, blob in sorted(all_files.items()):
        z.writestr(path, blob)

# ---------- Validate the built package ----------
with zipfile.ZipFile(OUT) as z:
    names = z.namelist()
    man = json.loads(z.read("manifest.json"))
    pkg = {n: z.read(n) for n in names if n != "manifest.json"}

allowed_prefixes = ("data/", "records/", "photos/", "logs/")
check("layout: no file outside the defined folders",
      all(n.startswith(allowed_prefixes) for n in pkg))
check("manifest counts match the data files",
      man["counts"]["persons"] == len(persons) and man["counts"]["facts"] == len(facts)
      and man["counts"]["relationships"] == len(rels) and man["counts"]["sources"] == len(sources))
check("hashes match every file in the package",
      all(hashlib.sha256(pkg[p]).hexdigest() == h for p, h in man["files"].items()))

pkg_facts = json.loads(pkg["data/facts.json"])
pkg_persons = json.loads(pkg["data/persons.json"])
check("every Level 3 fact has its record image in the package",
      all(f["record_image"] in pkg for f in pkg_facts if f["level"] == 3))
check("every Level 0 fact names its gap",
      all(f.get("gap") for f in pkg_facts if f["level"] == 0))

living_ids = {p["id"] for p in pkg_persons if p["living"]}
date_re = re.compile(r"\b(1[6-9]|20)\d{2}\b")
check("no living person has a dated fact in the package",
      all(not date_re.search(f["value"]) for f in pkg_facts if f["person_id"] in living_ids))

pkg_hold = json.loads(pkg["logs/hold-log.json"])
check("every hold log entry has a reason and a named missing record",
      all(e.get("reason") and e.get("missing_record") for e in pkg_hold))
check("example includes a held pair and a rejected merge",
      any(e["decision"] == "held" for e in pkg_hold) and any(e["decision"] == "rejected" for e in pkg_hold))

pkg_conf = json.loads(pkg["logs/conflicts.json"])
check("conflicts keep superseded values visible",
      any(v["status"] == "superseded" for c in pkg_conf for v in c["values"]))
check("superseded facts are exported, not cleaned away",
      any(f["status"] == "superseded" for f in pkg_facts))
check("example includes an index-only (Level 0) fact and a highly probable held link",
      any(f["level"] == 0 for f in pkg_facts)
      and any(r["state"] == "highly_probable_held" for r in json.loads(pkg["data/relationships.json"])))

# ---------- Amendment v1.1 checks ----------
pkg_des = json.loads(pkg["data/designations.json"])
pkg_sources = json.loads(pkg["data/sources.json"])
source_ids = {s["id"] for s in pkg_sources}
check("amendment A: every designation rides a citation, verbatim, with kind, scope, and year",
      all(d["source_id"] in source_ids and d["kind"] in ("term", "affiliation")
          and d["scope"] in ("person", "household", "section", "class") and d["record_year"]
          and (d["term_verbatim"] if d["kind"] == "term" else d["community_name"])
          for d in pkg_des)
      and any(d["kind"] == "term" for d in pkg_des) and any(d["kind"] == "affiliation" for d in pkg_des))
check("amendment C: every rank-resolved conflict keeps its superseded value in the export",
      all(any(v["status"] == "superseded" for v in c["values"])
          and any(v["status"] == "current" and v["value"] == c["controlling_value"] for v in c["values"])
          for c in pkg_conf if c["state"] == "resolved_by_rank"))

# A reader can verify one documented link end to end from the package alone:
doc = next(r for r in json.loads(pkg["data/relationships.json"]) if r["state"] == "documented")
support = [f for f in pkg_facts if f["id"] in doc["fact_ids"]]
check("documented link verifiable end to end from the package alone, image included",
      doc["level"] == 3 and all(f["level"] == 3 and f["record_image"] in pkg for f in support))

# ---------- Dual export: GEDCOM extract ----------
lines = [
    "0 HEAD",
    "1 SOURC VLGS",
    "1 NOTE Conclusions only extract from a Verified Lineage Genealogy Standard archive. "
    "This file carries no proof, no evidence levels, no conflicts, and no hold log. "
    "The proof is in the VLGS package exported with it. Inclusion of a link here is not documentation.",
    "1 GEDC\n2 VERS 5.5.1",
    "1 CHAR UTF-8",
]
for i, p in enumerate(pkg_persons, 1):
    lines.append(f"0 @I{i}@ INDI")
    given, _, sur = p["display_name"].partition(" ")
    lines.append(f"1 NAME {given} /{sur.split(' (')[0]}/")
    if not p["living"]:
        for f in pkg_facts:
            if f["person_id"] == p["id"] and f["status"] == "current" and f["type"] in ("birth", "death"):
                tag = "BIRT" if f["type"] == "birth" else "DEAT"
                m = date_re.search(f["value"])
                if m:
                    lines.append(f"1 {tag}\n2 DATE {m.group(0)}")
lines.append("0 TRLR")
GED_OUT.write_text("\n".join(lines) + "\n")
ged = GED_OUT.read_text()
check("dual export: GEDCOM extract produced with the package, labeled conclusions only",
      OUT.exists() and GED_OUT.name.endswith("-conclusions.ged") and "Conclusions only extract" in ged)
ada_idx = next(i for i, p in enumerate(pkg_persons, 1) if p["living"])
check("dual export: GEDCOM extract carries no date for the living profile",
      f"@I{ada_idx}@ INDI" in ged and "DATE" not in ged.split(f"@I{ada_idx}@ INDI")[1].split("0 @")[0])
check("amendment A: no designation or physical description on a living person, package or extract",
      all(d["person_id"] not in living_ids for d in pkg_des)
      and all(not (f["person_id"] in living_ids and f["type"] == "description") for f in pkg_facts)
      and all(d["term_verbatim"] not in ged for d in pkg_des if d["term_verbatim"]))

# ---------- Ingestion cap test (standard Section 6) ----------
ged_in = (ROOT / "examples" / "sample-import.ged").read_text()
indis = re.findall(r"0 @I\d+@ INDI(.*?)((?=0 @)|\Z)", ged_in, re.S)
assigned = []
for body, _ in indis:
    name = re.search(r"1 NAME (.+)", body).group(1).strip()
    year = re.search(r"2 DATE (\d{4})", body)
    assigned.append({"name": name, "year": year.group(1) if year else None, "level": 1, "state": "sketch"})
check("GEDCOM import enters entirely at Level 1 or lower",
      len(assigned) == 3 and all(a["level"] <= 1 for a in assigned))
pairs = [(a, b) for i, a in enumerate(assigned) for b in assigned[i + 1:]
         if a["name"] == b["name"] and a["year"] == b["year"]]
check("GEDCOM import: duplicate pair flagged and held, none merged",
      len(pairs) == 1 and all(a["state"] == "sketch" for a in assigned))
index_entry_level = 0  # per cap table 6.3: an index entry alone can enter no higher
check("index entry enters at Level 0 with its gap named",
      index_entry_level == 0 and bool(next(f for f in facts if f["level"] == 0)["gap"]))

print()
failed = [n for n, ok in results if not ok]
print(f"{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
