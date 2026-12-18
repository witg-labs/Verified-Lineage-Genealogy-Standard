# Verified Lineage Genealogy Standard (VLGS)
## Amendment v1.1

Status: ADOPTED December 18, 2026, by Jequan Davis. In force. This amendment is additive: the v1.0 spec stays frozen and unchanged, and this amendment adds three sections to it. Nothing in this amendment lowers any bar set by v1.0, changes any of the eight rules, or alters any evidence level definition.

Source rulings behind this amendment, all settled December 7, 2026: the Recorded Designation Standard, the profile detail fields standard, and the standing conflicts display rule. Worked examples in this repo use invented people only; no real family data appears here.

---


## Amendment A. Recorded designations (new Section 3.9, after Rule 8)

### A.1 The clause

Race and ethnicity are recorded as evidence, never asserted as identity. Where a source states a racial or ethnic term for a person, the archive records that term verbatim, attached to that source, with its date and scope. Where a source ties a named person to a named community, the archive records an affiliation, kept distinct from any term. No designation is normalized into a modern category, carried from one person to another, or derived for a profile as a whole. Conflicting designations are displayed together, unresolved. Community-level designations apply to individuals only when the source names the individual. Living people carry no designations. A recorded designation is evidence of what the record's writer said; it is not, by itself, proof or disproof of a person's ancestry or identity.

### A.2 The rules under the clause

1. **Designations attach to records, not to people.** There is no profile-level race or ethnicity label, and no summary label derived from the entries. A designation exists only where a record states one, and it rides the citation of that record.
2. **Two kinds of entry, kept distinct.** A *term* is a race or ethnicity word a record applies to the person, stored verbatim. An *affiliation* is a record tying a named person to a named community (a statute naming the person, a certificate of descent, an enrollment or community record). An affiliation is never rewritten as a term, and a term is never upgraded into an affiliation.
3. **Verbatim, always.** The term is stored and displayed exactly as the record writes it. No modernization, no normalization, no translation into a modern category. Where a record's label attaches to a household, a section of a register, or a class of people rather than to the person's own line, the entry records that scope (person, household, section, or class).
4. **No carrying.** A designation is never copied from one person to another: not parent to child, not spouse to spouse, not from a community record to a person the record does not name. Records routinely label the same family differently across years. The archive shows that; it does not repair it.
5. **Conflicts shown, not smoothed.** A profile's designations display as a trail in date order, each entry with its record and year. Contradictions between entries are the finding, not a problem to resolve. This is Rule 8 applied to designations.
6. **Community-level labels stay community-level.** A statute or record designating a class of people is recorded on the community. It lands on an individual only when that source names the individual, and then as an affiliation entry quoting the source, not as a term.
7. **Self-identification is recorded as a claim.** Where a record states the person's own assertion of identity (a courtroom assertion, a published statement), the entry records it as the person's claim in that record, with the outcome if the record gives one. Both halves show.
8. **Living people carry no designations.** The Rule 6 protection extends to designations in full: a living profile shows no designation entries, even when a record states one, and exports carry none.
9. **A designation never moves a level.** A recorded designation is evidence of what the record's writer said. It does not prove or disprove ancestry or identity, and it never raises or lowers any fact's or link's evidence level.
10. **Image rule applies.** An index-only finding carries its term only after the record image is read, per Rule 2.

### A.3 Export

In a `.vlgs` package, designations travel inside the person's data under the citations they came from, with kind, verbatim term or community name, scope, and record year. A package that carries a designation for a living person is invalid, the same class of format error as a dated fact on a living person.

---

## Amendment B. Profile detail fields (new Section 5.5)

A VLGS profile is more than names, dates, and links. The following detail fields are part of the standard profile, each one a fact like any other: cited to a record, carrying an evidence level, and displayed with its source.

1. **Occupation.** As a record states it, cited to that record. Different records may state different occupations across a life; each stands as its own cited fact, none overwrites another.
2. **Cause of death.** When a death record gives one, recorded as the record states it. An obituary's statement of cause is a secondary source and is outranked by the certificate, per Rule 1.
3. **Residence.** The address or place a record places the person, between and beyond census years as well as in them, each placement cited to its record.
4. **Physical description.** Height and build, eye color, hair color, complexion in the record's own words, and distinguishing marks, whenever a record states them (draft cards, enlistment papers, seaman's protection papers, passport applications, and records of the same kind). The description is quoted verbatim from the record, with the record's date attached. It is never read off a photograph, never normalized into modern terms, and complexion wording is quoted with the same discipline as a recorded designation under Amendment A.
5. **Haplogroups.** Y-DNA and mtDNA values enter a profile only under the haplogroup carry rule: from an actual test by a testing company, recorded with tester, company, test type, and resolution; carried to descendants only along an unbroken documented chain of genetic parent-child links, labeled by-descent from the anchor tester, never as the descendant's own test; stated only at the anchor test's resolution. Predicted haplogroups from autosomal uploads never anchor a line.
6. **Living protection.** No detail field of any kind is displayed on a living profile beyond what Rule 6 permits, and physical description and designations are never shown for a living person.
7. **Population discipline.** Detail fields are populated record by record, as records are read, from the record's own fields. They are never bulk-derived from citation text that has not itself been read and verified.
8. **Obituaries as a detail source.** Obituaries and funeral programs already on file are a standing source for occupation, employer, residence, affiliations, and cause of death where stated. Each detail is cited to the obituary as a secondary source. Kin named in an obituary who line up with records get profiles with documented links; kin who cannot be corroborated stay held as leads, never linked on the obituary alone.

---

## Amendment C. Conflicts display (new Section 3.10, after Rule 8 and Amendment A)

Rule 8 already requires that conflicts be shown, not smoothed, and that superseded values stay visible as superseded. This amendment sets the display floor that "shown" means, so two archives cannot both claim the standard while one buries its conflicts.

1. **Standing display.** A profile carrying a material conflict shows that conflict on the profile itself, in place, not behind a separate report or an editor-only view. A visitor reading the profile sees that a conflict exists and what it is.
2. **Both values, with rank.** The display shows each conflicting value, the source behind it, and which value controls under the evidence hierarchy and why. The superseded value stays visible, marked superseded, never deleted and never silently replaced.
3. **Level consequence shown.** Where a material conflict holds a profile or a link at a lower evidence level, the display says so: the level shown is the held level, and the conflict is named as the reason.
4. **Unresolved means unresolved.** A conflict no record yet settles is displayed as unresolved, in plain words. Software may flag and group conflicts (Appendix A of v1.0); only a person reading a record resolves one, and the resolution itself becomes a cited fact.
5. **Export.** Conflicts travel in the `.vlgs` package with both values, their sources, their rank, and their status, as v1.0 Section 8 already requires. An export that drops a superseded value is not a VLGS export.

---

## Amendment mechanics and adoption

- **Additive only.** This amendment adds Sections 3.9, 3.10, and 5.5 to the v1.0 spec. It edits no v1.0 sentence. The v1.0 file in the repo stays byte-identical; this amendment publishes as its own file, `spec/VLGS_AMENDMENT_v1.1.md`, with a CHANGELOG entry and a README status update recorded the same day.
- **Validator.** Three checks join the original 17, and the validator passes 20 of 20: (18) a designation attached to a citation, verbatim, with kind and scope present; (19) no designation and no physical description on a living person, in the package or the GEDCOM extract; (20) a superseded value present in the export for every conflict marked resolved-by-rank. The example archive carries one invented person, Josiah Thorn, with two conflicting census terms and one parish affiliation, so the checks run against a worked case.
- **App consequence.** Verified Lineage Archive already carries designations and detail fields in its object model, ready for this amendment; adoption changes no app plan, it removes the "ready for v1.1" hedge from its spec.
- **Not in this amendment.** The December 7, 2026 evidence-level calibration rulings (anchor records, era equivalence for pre-registration ancestors, NUMIDENT equivalence) are archive practice today and are candidates for a v1.2 amendment. They were deliberately left out of v1.1 so this amendment stays the three pieces the README announced.
