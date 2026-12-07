# Verified-Lineage-Genealogy-Standard

The Verified Lineage Genealogy Standard (VLGS), by Jequan Davis, Written In The Genome.

**v1.0, frozen and published December 7, 2026.**

VLGS is a standard for running a genealogy archive on proof: primary records over secondary ones, record images over index entries, no merge without a connecting record, and conflicts shown instead of smoothed away. It is a universal standard, for any family, community, or country.

## Read it

- `spec/VLGS_SPEC_v1.0.md`: the standard itself, frozen at v1.0.
- `spec/EXPORT_FORMAT.md`: the .vlgs package format in full, so any tool can write, read, and check a package.
- `examples/example-archive/`: an example archive of invented people covering every hard rule case, with a validator in `tools/validate_vlgs.py` (17 of 17 checks passed at the freeze).
- `CHANGELOG.md`: what changed in each version.

Earlier drafts (v0.1 to v0.4, including the drafts under the former name, Verified Lineage Standard) stay in this repo's history. They are superseded by v1.0.

## The export

An archive under this standard exports as a `.vlgs` package: the data, the record images behind the facts, the source credits, the evidence levels, the hold log, and the conflicts, all in one file, with living people protected. A GEDCOM extract is produced alongside it, labeled conclusions only. GEDCOM carries the conclusions. The .vlgs package carries the proof.

## The app

An app that runs an archive under this standard is planned as a separate project. Its code visibility is a separate decision. The standard stands on its own, with or without the app.
