# Changelog

## Amendment v1.1, December 18, 2026 (adopted, additive)

- Added `spec/VLGS_AMENDMENT_v1.1.md`: three additive sections to the frozen v1.0 standard. Amendment A, recorded designations (new Section 3.9): race and ethnicity recorded as evidence, never asserted as identity; terms verbatim on their citations, affiliations kept distinct, no carrying, nothing on living profiles, a designation never moves an evidence level. Amendment B, profile detail fields (new Section 5.5): occupation, cause of death, residence, physical description quoted from the record that states it, haplogroups under the carry rule, all cited and leveled like any fact. Amendment C, conflicts display (new Section 3.10): the display floor for Rule 8, standing on the profile, both values with sources and rank, level consequence stated.
- `spec/EXPORT_FORMAT.md`: package layout gains `data/designations.json`; manifest carries a designations count.
- Example archive gains an invented person (Josiah Thorn) carrying two conflicting census terms and one affiliation, with three labeled placeholder record images.
- `tools/validate_vlgs.py` gains three checks, 20 of 20 passing. The v1.0 spec file is unchanged.


## v1.0, December 7, 2026 (frozen, published)

- Spec frozen as v1.0 and the repo published, per the plan set at v0.1.
- Added `spec/EXPORT_FORMAT.md`: the full .vlgs package format, container, layout, manifest, field rules, living person enforcement, hold log and conflict requirements, GEDCOM extract rules, validation list.
- Added the example archive (invented people only) covering every hard rule case, a sample GEDCOM import file, and `tools/validate_vlgs.py`. 17 of 17 acceptance checks passed, including an end to end documented link verified from the package alone and no dates for the living profile in either export file.
- AI scope settled feature by feature in Appendix A: AI proposes, humans dispose.

## v0.4, December 7, 2026

- Standard renamed throughout to Verified Lineage Genealogy Standard (VLGS) at the author's decision. Export extension settled as `.vlgs`. Repo renamed to witg-labs/Verified-Lineage-Genealogy-Standard.

## v0.3, December 7, 2026

- Section 6.6 added: GEDCOM is the on-ramp, never the standard. Dual export rules added in Section 8. Extension collision check recorded in Section 8.5: `.vls` found in established use elsewhere.

## v0.2, December 1, 2026

- Section 6 added: Data Ingestion, with the four doors in, the seven stages, the level caps, and import rules. AI renumbered to Section 7, Export to Section 8.

## v0.1, December 1, 2026

- First working draft under the original name, Verified Lineage Standard (VLS): the eight rules, the evidence levels, the app spec, the AI boundaries, the export decision, and the v1.0 acceptance checks.
