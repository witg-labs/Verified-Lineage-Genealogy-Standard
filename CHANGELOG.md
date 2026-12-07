# Changelog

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
