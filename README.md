# Verified Lineage Genealogy Standard (VLGS)

By Jequan Davis, Written In The Genome.

**Version 1.0, frozen and published December 7, 2026. Amendment v1.1 adopted December 18, 2026.**

VLGS is a standard for running a genealogy archive on proof. It is universal: it is written for any family, any community, and any country, not for one archive or one research tradition. Any archive, tool, or researcher can adopt it.

## The problem it answers

Most genealogy data travels as conclusions. A tree file moves from program to program, and every fact in it arrives looking equally settled, whether it came from a birth certificate someone read or from a stranger's unsourced tree. Index entries get treated as records. Two profiles with the same name get merged because everything lines up. Conflicts get quietly cleaned up, and the losing value disappears. Living people's dates get published because nothing stopped it.

VLGS exists so that an archive can show its work: what each fact rests on, what was checked against a record image and what was not, which connections are documented and which are only asserted, and where the gaps are, named in the open.

## The eight rules

Plain language is part of the standard. If a rule cannot be stated plainly, it is not ready.

1. **Evidence has a rank, and rank decides.** Contemporaneous primary records sit at the top: records made at or near the event by someone with a duty to record it. A verified birth certificate overrides an obituary. An obituary overrides other secondary sources, such as compiled trees and later recollections. When sources conflict, the higher ranked source controls the displayed value, and the lower ranked value is kept, not deleted (Rule 8).
2. **Image over index, always.** An index entry is a pointer to a record. It is not the record. No fact and no link may rest on an index entry alone. Until the record image itself is read, the finding is labeled **Unproven, index only**, and the missing image is named as a gap. Difficulty getting an image does not lower the bar.
3. **No merge without a record.** Two profiles merge only when a documented, image verified record connects them. Imports, tree hints, and duplicate suggestions never merge anything. They flag a candidate pair and hold it, and a person makes the decision with the connecting record in front of them.
4. **Alignment is not proof.** Name, parents, and children can all line up and the pair can still be two different people. This happens most in endogamous populations and small communities, where the same names repeat across cousins for generations. A pair that lines up is marked **Highly probable** and held until a record is in hand. Highly probable is a research lead. It is not a connection.
5. **Documented links are the product.** A link counts as a connection only when a record documents it. Tree only, imported, and asserted links are shown as asserted, in a visibly different state, and they do not count in any count of documented connections an archive publishes about itself.
6. **Living people are protected.** No dates are displayed on a living profile. Not in an app, not in a public view, and not in an export. The protection is enforced by the software, not left to the user's care.
7. **Credit every source, and credit sources separately.** Every borrowed item carries its source credit with it: a record, a photo, a transcription, a compiled work, a contributor. Distinct sources are credited distinctly. Credits are never blended into one general credit, and a borrowed item never loses its credit when it is copied, exported, or quoted.
8. **Conflicts are shown, not smoothed.** When sources disagree, the archive shows the disagreement. The controlling value is displayed with its rank. Superseded values stay visible, marked superseded, with their sources. An unresolved conflict is stated plainly as unresolved. No conflict is hidden to make a profile look clean.

The full text of the rules, with the reasoning behind each one, is Section 3 of the spec.

## Evidence levels

Every fact carries one level. The level is computed from what backs the fact, never set by hand to a higher value.

| Level | Name | Requires |
|---|---|---|
| 3 | Verified | Record image read, cited to the fact, and ranked primary or verified certificate class |
| 2 | Documented | A real source cited, but secondary, or the image has not been read yet for a non index source |
| 1 | Asserted | Tree, import, memory, or unsourced claim. No record behind it yet |
| 0 | Unproven, index only | Rests on an index entry alone. A gap is named |

Three consequences follow. A link between two people takes the level of the weakest fact that supports it. An archive may publish counts by level, but it may not publish a Level 1 or Level 0 link as a documented connection. And AI output never raises a level: only a person reading a record image does that.

## How material comes in

Nothing enters a VLGS archive as proven. Every item lands in a holding area first, stamped with where it came from, and ingestion is a downgrade process on purpose: data arrives claiming whatever it claims, and VLGS stamps it at the level its evidence actually earns.

There are four doors in (manual entry, file import, record images, and index or transcription data) and one seven stage path behind all of them: intake, parse and normalize, provenance stamp and level cap, match scan, conflict and living checks, owner review, and commit with a gap report that names what is still missing.

Level caps at the door:

| What arrived | Highest level it can enter at |
|---|---|
| Index entry alone | Level 0, Unproven |
| GEDCOM or other tree file | Level 1, Asserted |
| Transcription, no image | Level 1, Asserted |
| Compiled or secondary source, cited | Level 2, Documented |
| Record image, unchecked | Draft only, no level |
| Record image, checked by a person against the image | Level 3, Verified |

**GEDCOM is the on-ramp, never the standard.** A GEDCOM upload lands as a sketch, capped at Level 1, shown in a state no reader can mistake for the archive itself. Nothing merges from a sketch, ever. The only way a sketch fact rises is the ordinary way: a record image is attached and a person checks the fact against that image.

## The hold log

Every held or rejected merge is recorded in a public log, with the reason and the missing record named. The hold log is part of the standard, not an internal note: a reader can see what the archive refused to connect, and why, and what record would change the answer.

## AI: proposes, humans dispose

AI may read a record image and draft a transcription, extract candidate facts marked as drafts, flag candidate duplicate pairs, compare an index entry against the record image, detect conflicts, and draft summaries labeled as drafts.

AI may never merge two profiles, assert or upgrade a link, raise an evidence level, override the evidence hierarchy, mark an index only finding as proven, resolve a conflict by hiding a superseded value, or publish anything on its own. Every AI output enters as a draft or a flag until a person acts on it. The feature by feature settlement is Appendix A of the spec.

## The export: the .vlgs package

An archive under this standard exports two files together:

1. **The VLGS package** (extension `.vlgs`), the export of record. One self-contained package carrying the data (persons, facts, relationships, sources), the actual record images behind the facts, the photos with their credits, the source credits and evidence levels, the hold log, and the conflicts with superseded values visible. Living people are exported with no dates, enforced by the exporter.
2. **A GEDCOM extract**, produced alongside it for tools that only read GEDCOM, labeled conclusions only in its file name, in a header note inside the file, and on the export screen. It is never offered on its own as a VLGS export.

GEDCOM carries the conclusions. The .vlgs package carries the proof. The full format is specified in `spec/EXPORT_FORMAT.md`, so any tool can write, read, and check a package. A package imported into another VLGS archive is rechecked, not trusted: a fact claiming Verified whose record image is not actually in the package drops to Level 0, flagged, with the image named as missing.

## Read it

- `spec/VLGS_SPEC_v1.0.md`: the standard itself, frozen at v1.0.
- `spec/VLGS_AMENDMENT_v1.1.md`: Amendment v1.1, adopted December 18, 2026: recorded designations, profile detail fields, and the conflicts display floor. Additive; v1.0 is unchanged.
- `spec/EXPORT_FORMAT.md`: the .vlgs package format in full.
- `examples/example-archive/`: an example archive of invented people covering every hard rule case, including an index only finding held as Unproven, an obvious alignment held as Highly probable, a merge rejected with the missing record named in the hold log, and a conflict with a superseded value still visible.
- `examples/sample-import.ged`: the test GEDCOM used by the validator's ingestion checks.
- `tools/validate_vlgs.py`: the validator. It passed 17 of 17 acceptance checks against the example archive at the freeze, including an end to end documented link verified from the package alone, image included, and no dates for the living profile in either export file.
- `CHANGELOG.md`: what changed in each version, and why.

Earlier drafts (v0.1 to v0.4, including the drafts under the former name, Verified Lineage Standard) stay in this repo's history. They are superseded by v1.0.

## Status and what comes next

- **v1.0 is frozen.** Changes to the standard after v1.0 are made as a new version, in the open, with the change and the reason recorded in `CHANGELOG.md`.
- **Amendment v1.1, adopted December 18, 2026:** an additive amendment covering recorded designations (the words a record itself uses for a person, stored verbatim and attached to that record, never as a profile level label), standard profile detail fields (occupation, residence, cause of death, haplogroups under a strict carry rule, and physical description quoted from the record that states it), and a standing conflicts display on every profile. v1.0 stays frozen; the amendment is in force alongside it.
- **The app** that runs an archive under this standard is a separate project, and its code visibility is a separate decision. The standard stands on its own, with or without the app.
- **First archive:** the Tidewater Creole Family Archive is run under VLGS by its author, and the standard's rules were settled against its records. No real person's data, record image, or dates appear anywhere in this repo; every example person is invented, and every example record image is a labeled placeholder that says so on its face.

## Who this is for

Family historians who want their conclusions to survive scrutiny. Community archives working in endogamous or small populations, where same name traps are the norm. Tool builders who want an export format that carries proof instead of dropping it. And any researcher who has ever inherited a tree full of facts with no way to tell which ones were ever checked.


## Citation

Verified Lineage Genealogy Standard (VLGS), by Jequan Davis, Written In The Genome. Archived on Zenodo. Cite all versions (concept DOI, always resolves to the latest): https://doi.org/10.5281/zenodo.24959992. The version 1.0 deposit: https://doi.org/10.5281/zenodo.24959993.
