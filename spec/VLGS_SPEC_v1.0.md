# Verified Lineage Genealogy Standard (VLGS)
## Spec v1.0, Frozen
Author: Jequan Davis, Written In The Genome
Date: December 1, 2026. Amended December 7, 2026 (GEDCOM compatibility, dual export, extension collision check). Renamed December 7, 2026: until v0.4 the standard was the Verified Lineage Standard (VLS), with working extension .vls. At the author's decision it is now the Verified Lineage Genealogy Standard (VLGS), and the export extension is settled as `.vlgs`. Earlier drafts under the old name remain in the repo history and are superseded by this version. Frozen as v1.0 on December 7, 2026.
Status: Frozen at v1.0 by the author on December 7, 2026, and published with this version. Changes after v1.0 require a new version of the standard, not a quiet edit.

---

## 1. What VLGS is

The Verified Lineage Genealogy Standard is a universal standard for building a family archive that can be checked by someone else.

It is for any family, any community, and any country. It is not tied to one family, one place, one collection, or one researcher.

An archive built under VLGS does not ask a reader to trust the tree. It shows the records behind every fact and every link, it labels what is not proven yet, and it keeps its conflicts in plain sight.

The end product is two things:

1. A public rulebook, published when v1.0 is frozen.
2. An app that lets a person run their own archive under these rules.

GEDCOM carries conclusions and leaves the proof behind. VLGS carries the case file.

## 2. Repo and publication plan

This is the plan adopted on December 1, 2026.

### 2.1 One separate repo

- Repo name: `Verified-Lineage-Genealogy-Standard`
- Owner: `witg-labs`
- Created private first, while the standard and the app were specced. Published at the v1.0 freeze, December 7, 2026.
- This repo is separate from the Tidewater Creole Family Archive repo. Nothing is copied over from that repo. No real family data, no real record images, and no living person's dates ever enter this repo, in any commit, at any stage. Test data is invented people only.

### 2.2 What goes public, and when

- The **spec** went public at the v1.0 freeze, December 7, 2026. A standard has to be readable and citable to be adopted, so the rulebook, the evidence levels, and the export format spec are published as one dated release.
- The **app code** is a separate decision, made after v1.0. It may stay private longer, with a public showcase page, the same pattern used for Genotype Scout.
- **Archive data** never goes public through this repo. A person's own archive is theirs.

### 2.3 Repo structure at creation

```text
Verified-Lineage-Genealogy-Standard/
  README.md                  What VLGS is, status, and what is not in this repo
  CHANGELOG.md               Dated entry for every verified change, from day one
  spec/
    STANDARD.md              The rulebook (Section 3 of this spec, expanded)
    EVIDENCE_LEVELS.md       Rankings and what each level requires
    EXPORT_FORMAT.md         The VLGS package format (Section 8)
    AI_BOUNDARIES.md         What AI may and may not do (Section 7)
  app/
    APP_SPEC.md              The app specification (Section 5)
  examples/
    example-archive/         Invented people only, fully worked example
  templates/
    HOLD_LOG_TEMPLATE.md     Held and rejected merge log
    CONFLICT_TEMPLATE.md     How a conflict is recorded
  .gitignore                 Blocks record images, exports, and real data files
```

## 3. The standard: eight rules

Plain language is part of the standard. If a rule cannot be stated plainly, it is not ready.

### Rule 1. Evidence has a rank, and rank decides

Contemporaneous primary records sit at the top: records made at or near the event by someone with a duty to record it.

Within that, a verified birth certificate overrides an obituary. An obituary overrides other secondary sources, such as compiled trees, unsourced profiles, and later recollections.

When two sources conflict, the higher ranked source controls the displayed value. The lower ranked value is not deleted. See Rule 8.

### Rule 2. Image over index, always

An index entry is a pointer to a record. It is not the record.

No fact and no link may rest on an index entry alone. The record image itself must be read first. Until then, the finding is labeled **Unproven, index only**, and the missing image is named as a gap.

This rule holds at full strength even when an image is hard to get. Difficulty does not lower the bar. The connection stays unproven and the gap is shown publicly.

### Rule 3. No merge without a record

Two profiles merge only when a documented, image verified record connects them.

File imports, GEDCOM uploads, tree hints, and duplicate suggestions never merge anything. They flag a candidate pair and hold it. A person makes the merge decision, with the connecting record open in front of them.

### Rule 4. Alignment is not proof

Name, parents, and children can all line up and the pair can still be two different people.

This happens most in endogamous populations and small communities anywhere in the world, where the same names repeat across cousins for generations. So a pair that lines up is marked **Highly probable** and held until a record is in hand. Highly probable is a research lead. It is not a connection.

### Rule 5. Documented links are the product

A link counts as a connection only when a record documents it.

Tree only links, imported links, and asserted links are shown as asserted, in a visibly different state, and they do not count in any count of documented connections an archive publishes about itself.

### Rule 6. Living people are protected

No dates are displayed on a living profile. Not in the app, not in a public view, and not in an export.

A living profile may show a name as the archive owner chooses, marked as living, with no birth date and no other date that identifies them.

### Rule 7. Credit every source, and credit sources separately

Every borrowed item carries its source credit with it: a record, a photo, a transcription, a compiled work, a contributor.

Distinct sources are credited distinctly. Credits are never blended into one general credit, and a borrowed item never loses its credit when it is copied, exported, or quoted inside the archive.

### Rule 8. Conflicts are shown, not smoothed

When sources disagree, the archive shows the disagreement.

The controlling value is displayed with its rank. Superseded values stay visible, marked superseded, with their sources. An unresolved conflict is stated plainly as unresolved. No conflict is hidden to make a profile look clean.

## 4. Evidence levels

Every fact carries one level. The level is computed from what backs the fact, never set by hand to a higher value.

| Level | Name | Requires |
|---|---|---|
| 3 | Verified | Record image read, cited to the fact, and ranked primary or verified certificate class |
| 2 | Documented | A real source cited, but secondary, or the image has not been read yet for a non index source |
| 1 | Asserted | Tree, import, memory, or unsourced claim. No record behind it yet |
| 0 | Unproven, index only | Rests on an index entry alone. A gap is named |

Rules that follow from the table:

- A link between two people takes the level of the weakest fact that supports it.
- An archive may publish counts by level. It may not publish a Level 1 or Level 0 link as a documented connection.
- AI output never raises a level. Only a human reading a record image does that. See Section 7.

## 5. The app

The app is how a person runs an archive under VLGS without keeping the rules in their head. The app enforces the rules in the workflow, not in a help page.

### 5.1 Core objects

- **Person.** A profile. Living status is a first class field, and it controls what can be displayed and exported.
- **Fact.** A dated or placed claim about a person, with a value, a level, a status (current, superseded, or contested), and at least one citation or an explicit gap note.
- **Source.** A credited origin, kept distinct from every other source.
- **Record image.** The image of a record, attached to the facts it proves. An archive entry without an image where Rule 2 applies is automatically Unproven.
- **Relationship.** A link between persons, with its own level, its supporting record, and its state: documented, asserted, highly probable (held), or rejected.
- **Merge candidate.** A flagged pair, with the reason it was flagged, the evidence for and against, and its state: held, merged by a person with a named record, or rejected with a reason.
- **Hold log entry.** See 5.3.
- **Conflict.** Two or more values for one fact, each with source and rank, and a state: resolved by rank, or unresolved.

### 5.2 Workflows the app must enforce

1. **Add a fact.** The user must attach a source, and an image where one exists for that record type. Without an image, the app saves the fact as Unproven and writes the gap note for them.
2. **Import a file.** GEDCOM and other imports enter a holding area. Nothing imports as documented. Every imported fact starts at Level 1, every imported link starts as asserted, and duplicate candidates are flagged for a person to decide.
3. **Merge.** The merge screen cannot be completed without selecting the connecting record image. If none exists, the only available actions are Hold or Reject, each with a reason.
4. **Resolve a conflict.** The user picks by rank, or marks the conflict unresolved. Superseded values move to the visible history of the fact. They are never deleted.
5. **Publish a public view.** Living profiles render with no dates. Index only facts render with their Unproven label. Asserted links render in their distinct asserted state.

### 5.3 The hold log is public

Every held or rejected merge gets a log entry, and the log is part of the archive's public face:

- The two profiles involved, by the names the archive displays.
- The date the pair was flagged and who or what flagged it (import, hint, AI, or a person).
- The reason it was held or rejected, in plain words.
- The exact record that would settle it, named as specifically as the research allows.

### 5.4 What the app does not have

Settled December 1, 2026. These were considered and rejected as too high a bar, and they are not built:

- No mandatory community review queue. A merge does not wait on a community vote.
- No versioned proof summaries. The hold log and the conflict history carry the audit trail instead.

## 6. Data ingestion

One rule governs everything in this section: nothing enters a VLGS archive as proven. Every item lands in a holding area first, gets stamped with where it came from, and only a person reading a record image can raise its level.

Ingestion is a downgrade process on purpose. Data arrives claiming whatever it claims. VLGS stamps it at the level its evidence actually earns.

### 6.1 The four doors in

1. **Manual entry.** A person types a fact and attaches its source.
2. **File import.** GEDCOM, CSV, and other tree or spreadsheet files.
3. **Record images.** Single or bulk upload of record images and photos, each with its credit.
4. **Index and transcription data.** Index entries, transcriptions, and research site exports, pasted in or imported.

No door writes straight to the archive. Every door opens into the same holding area, and every batch follows the same seven stages below.

### 6.2 The seven stages

**Stage 1. Intake.** The batch is registered with an intake receipt: what came in, when, from what source, and how many persons, facts, links, and images it claims to contain. The source named here becomes the credit carried by every item in the batch, kept distinct from every other source under Rule 7.

**Stage 2. Parse and normalize.** Names, dates, and places are cleaned into the archive's formats. The original value is kept beside the cleaned value, always. An item that cannot be read or parsed does not fail the batch. It is parked in holding with the reason stated, where the owner can see it and act on it.

**Stage 3. Provenance stamp and level cap.** Each item is stamped with its source and capped at the highest level its arriving evidence can support, per the table in 6.3. A cap is a ceiling, not a floor. An item may enter lower, never higher.

**Stage 4. Match scan.** The batch is scanned against the existing archive for likely duplicate persons and likely relatives. The scan produces candidate pairs with the matching points listed for each pair. The scan never merges a pair and never creates a link. Every candidate pair goes to Hold under Rule 4.

**Stage 5. Conflict and living checks.** Each new fact is compared with facts the archive already holds for that person. A disagreement creates a conflict entry under Rule 8. It never replaces the existing value at intake. Each new person is checked for living status: a person with no death information who could be living is marked living, and Rule 6 applies to them from that moment, in every view and every export, until a person changes the status on evidence.

**Stage 6. Owner review.** The archive owner works one review queue of their own. This is not a community review queue, which the standard rejects. In this queue the owner can accept an item at its capped level, attach a missing record image, decide a held pair, or resolve or park a conflict. AI may draft and flag at this stage under Section 7. AI cannot accept anything.

**Stage 7. Commit and gap report.** Accepted items enter the archive at the level they earned. Items that are not accepted stay in holding. They are not deleted. The batch closes with a gap report for the owner: how many items came in, how many were verified, how many remain asserted or unproven, which pairs are held, and which record images are still missing, each missing image named as specifically as the research allows. The gap report is an intake record for the owner. It is not a versioned proof summary, which the standard rejects.

### 6.3 Level caps by what arrived

| What arrived | Highest level it can enter at | Notes |
|---|---|---|
| Index entry alone | Level 0, Unproven | The missing record image is named as a gap under Rule 2 |
| GEDCOM or other tree file | Level 1, Asserted | Facts and links alike. A tree file carries no proof, so nothing in it starts higher |
| Transcription, no image | Level 1, Asserted | A reading of a record is a claim until the image is checked |
| Compiled or secondary source, cited | Level 2, Documented | Ranked below primary records under Rule 1 |
| Record image, unchecked | Draft only, no level | A transcription is drafted, by a person or by AI, and waits for checking |
| Record image, checked by a person against the image | Level 3, Verified | The only route to Verified at intake, and the only route at any time |
| VLGS package import | Levels travel, then are rechecked | See 6.4 |

### 6.4 VLGS package imports are rechecked, not trusted

A VLGS package is the one import that arrives with levels, images, and credits already in it. The receiving app still verifies the package against its own manifest before anything is committed:

- Any fact claiming Verified whose record image is not actually present in the package is dropped to Level 0, flagged, and listed in the gap report with the image named as missing.
- Any conflict or hold log entry in the package is imported as it stands. Superseded values stay superseded and visible. Holds stay held.
- Living profiles are imported under Rule 6, with no dates, regardless of what the sending archive displayed.
- After rechecking, the package follows the same stages as any other batch: match scan, owner review, commit.

Trust in VLGS travels with the proof, and the proof is checked on arrival. A package that cannot show its images does not keep its levels.

### 6.5 Duplicate and orphan media at intake

- An uploaded image that is an exact duplicate of an image already in the archive is attached as a second reference to the same record, not stored as a new record.
- An image with no fact, person, or credit attached is parked in holding as an orphan. It is never attached by guesswork. AI may suggest what it shows, as a draft, and a person decides.
- A fact claiming an image that is not in the batch and not in the archive is saved at Level 0, with that image named as its gap.


### 6.6 GEDCOM is the on-ramp, never the standard

Adopted December 6, 2026.

Most researchers arrive with a GEDCOM. VLGS meets them there, without letting the GEDCOM set the terms.

- A GEDCOM upload lands as a **sketch**: a working outline of the researcher's tree, shown in the app in a distinct sketch state that no reader can mistake for the archive itself.
- Everything in the sketch is capped at Level 1, Asserted, under 6.3. Persons, facts, and links alike. Citations carried inside the GEDCOM are preserved as claims about sources, credited to the file, and they do not raise any level by themselves.
- Nothing merges from a sketch. Ever. Sketch persons are matched against archive persons only through the Stage 4 match scan, and every pair goes to Hold for the owner.
- The only way a sketch fact rises is the ordinary way: a record image is attached and a person checks the fact against that image. An image check can raise a fact to the level the record earns, up to Level 3, Verified. There is no bulk promotion, no trust transfer from the file, and no exception for a well made GEDCOM.
- A sketch that is never worked stays a sketch. It does not age into the archive, and it is not counted in any documented connection count under Rule 5.

Compatibility is a door, not a downgrade. The sketch gives a new archive a starting outline on day one, and the standard decides what any of it is worth.

## 7. AI in the app: AI proposes, humans dispose

This is the working principle, and every AI feature is tested against it. Any AI role that would lower the proof bar is out, by definition.

### 7.1 AI may

- Read a record image and draft a transcription, for a person to check.
- Extract candidate facts from a transcription, each one marked as a draft.
- Flag candidate duplicate pairs, with the matching points listed.
- Compare an index entry against the record image and flag where they differ.
- Detect conflicts between facts and sources already in the archive.
- Draft a summary of a profile or a record, labeled as a draft.

### 7.2 AI may never

- Merge two profiles.
- Assert, create, or upgrade a link between people.
- Raise an evidence level.
- Override the evidence hierarchy, for any reason.
- Mark an index only finding as proven.
- Resolve a conflict by deleting or hiding a superseded value.
- Publish anything to a public view on its own.

Every AI output enters the archive as a draft or a flag, in a state a reader can tell apart from human verified work, until a person acts on it.

## 8. The VLGS export format

### 8.1 Decision: dual export, with the VLGS package as the export of record

Amended December 6, 2026.

An archive export produces two files together:

1. The **VLGS package**, the export of record, described in 8.2. This is the only file that carries the standard.
2. A **GEDCOM extract**, produced alongside it for tools that only read GEDCOM, under the limits in 8.4.

The GEDCOM extract is never offered on its own as a VLGS export, and it is never described as one.

Extension: `.vlgs`, settled December 7, 2026. See 8.5 for the collision check behind the decision.

### 8.2 What one package contains

```text
package.vlgs
  manifest.json        Format name, format version, standard version, export date,
                       archive name, and counts by evidence level
  data/
    persons.json
    facts.json
    relationships.json
    sources.json
  records/
    ...                The actual record images, one file per record, named by id
  photos/
    ...                Photos, each with its credit carried in sources.json
  logs/
    hold-log.json      Every held and rejected merge, with reason and missing record
    conflicts.json     Every conflict, with superseded values visible
```

- Every image in `records/` is referenced by the fact or facts it proves. No orphan proof, and no fact claiming an image that is not in the package.
- Source credits and evidence rankings travel in the data files, not in a separate readme a reader might lose.
- Living people are exported under Rule 6: no dates for living profiles, enforced by the exporter, not left to the user.
- Superseded values are exported as superseded. An export never quietly cleans up a conflict.

### 8.3 Why a package, in one paragraph

A GEDCOM export can be opened in another program and every conclusion arrives as if it were settled, because the proof stayed behind. A VLGS package opens with its proof attached, its levels intact, its holds and conflicts visible, and its living people still protected. The standard travels with the data. That is the whole point of a separate format.

### 8.4 The GEDCOM extract: conclusions only, labeled as such

- The extract carries current controlling values only: persons, their current facts, and their relationships, in standard GEDCOM form that existing tools can open.
- It carries no proof. No record images, no evidence levels, no superseded values, no conflicts, and no hold log travel in the extract. That is a limit of GEDCOM, and it is exactly why the VLGS package exists.
- The extract is labeled in three places: its file name (the archive name followed by `-conclusions.ged`), a header note inside the file stating that it is a conclusions only extract from a Verified Lineage Genealogy Standard archive and that the proof is in the VLGS package, and the export screen itself, before the user downloads anything.
- Rule 6 holds in the extract with no exceptions: no dates for living profiles.
- Asserted and sketch links are included only as relationships in the tree sense, and the header note states that inclusion is not documentation. An archive that wants a stricter extract may exclude Level 1 links, and the app offers that as an export option, off by default in favor of a complete tree shape for the receiving tool.

### 8.5 Extension: `.vlgs`, settled December 7, 2026

The original working extension, `.vls`, was checked against established file extension registries and failed the check: it is already in established use in unrelated developer tooling, as Visual Localize Script files (AIT Visual Localize) and in CA Ideal library files. No genealogy or archive format used it, but the operating system file association confusion was real.

The replacement, `.vlgs`, was checked the same way on December 7, 2026. No established use was found. Searches return only different extensions (.vgs, .lgs, .wgsl), never .vlgs.

At the author's decision on December 7, 2026, the extension is settled as `.vlgs`, matching the renamed standard. This item is closed and is not reopened at the v1.0 freeze.

## 9. Acceptance checks for v1.0

All checks passed on December 7, 2026, and the spec was frozen as v1.0:

- [x] Each of the eight rules can be tested against the example archive, and the example passes. Evidence: `tools/validate_vlgs.py`, 17 of 17 checks passed, December 7, 2026, run against `examples/example-archive`.
- [x] The example archive contains at least one case for each hard rule: an index only finding held as Unproven (Clara Thorn, Level 0), an obvious alignment held as Highly probable (the two Samuel Thorn profiles), a merge rejected with the missing record named in the hold log (entry h002), and a conflict with a superseded value still visible (Miriam Vale, 1843 controlling, 1845 superseded).
- [x] An export of the example archive opens outside the app and a reader can verify one documented link end to end from the package alone, image included. Evidence: validator check on the Thorn and Vale marriage link, Level 3, record image present in the built package.
- [x] The same export contains no date for any living profile. Evidence: validator check on Ada Thorn, living, across the package and the GEDCOM extract.
- [x] A dual export produces both files together, and the GEDCOM extract is labeled conclusions only in its file name and its header note, and contains no date for any living profile. Evidence: `examples/example-archive.vlgs` built beside `examples/example-archive-conclusions.ged`, both validator checked. The third label, the export screen, is an app requirement carried in Section 8.4 and is tested when the app is built.
- [x] Every AI feature in the app spec is listed in 7.1, and none does anything listed in 7.2. Settled feature by feature in Appendix A.
- [x] The final file extension is checked and settled: `.vlgs`, December 7, 2026 (see 8.5).
- [x] A test GEDCOM import enters entirely at Level 1 or lower, with every duplicate pair held and none merged, and a test index entry enters at Level 0 with its missing image named. Evidence: validator ingestion test on `examples/sample-import.ged`, 3 persons in as a sketch at Level 1, 1 duplicate pair held, 0 merged.
- [x] No real person's data, record image, or dates appear anywhere in the repo or the example archive. Every example person is invented, and every example record image is a labeled placeholder that says so on its face.

## 10. Settled at the freeze, and what remains

Settled December 7, 2026:

1. AI scope, settled feature by feature against Section 7. See Appendix A.
2. Wording frozen at v1.0 with this document.
3. The public facing release is this repo, published at the freeze.

What remains, outside the standard itself:

- The app build, and the app code visibility decision, are separate later decisions. The standard does not wait on the app, and the app does not change the standard.
- Changes to the standard after v1.0 are made as a new version, in the open, with the change and the reason recorded in CHANGELOG.md.

## Appendix A. AI scope, feature by feature

Settled December 7, 2026 against Section 7. AI proposes, humans dispose.

| App feature | AI role | Human role |
|---|---|---|
| Record image transcription | Drafts the transcription | Checks it against the image, accepts or corrects it |
| Fact extraction from a transcription | Proposes candidate facts, each marked draft | Accepts, edits, or discards each fact |
| Duplicate detection | Flags candidate pairs with matching points listed | Holds, merges with a record, or rejects each pair |
| Index against image comparison | Flags where the index and the image differ | Decides which reading stands, by rank |
| Conflict detection | Flags disagreements between facts and sources | Resolves by rank or marks the conflict unresolved |
| Profile and record summaries | Drafts summaries, labeled as drafts | Edits and publishes, or discards |
| Evidence levels | None. AI never sets or raises a level | Sets levels, on records read |
| Merges and links | None. AI never merges and never asserts a link | Merges and links, with the connecting record in hand |
| Public views | None. AI publishes nothing | Publishes |

---

*Verified Lineage Genealogy Standard v1.0. Frozen and published December 7, 2026, by Jequan Davis, Written In The Genome.*
