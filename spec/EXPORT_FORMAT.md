# VLGS Export Format
## Verified Lineage Genealogy Standard, Package Format v1.0
Frozen December 7, 2026. Companion to VLGS_SPEC_v1.0.md, Section 8.

This document defines the .vlgs package exactly, so any tool can write one, read one, and check one without the VLGS app.

## 1. Container

- A .vlgs file is a single ZIP archive (deflate) with the file extension `.vlgs`.
- It is identified by its manifest, not by the extension alone. A reader must open the archive, find `manifest.json` at the root, and confirm `format` is `VLGS` before treating the file as a VLGS package.
- All text files inside the package are UTF-8 JSON, except record images and photos, which keep their original file types.
- Paths inside the package use forward slashes. No file may be stored outside the folders defined in Section 2. A reader rejects a package with files in unexpected places, and says why.

## 2. Layout

```text
package.vlgs
  manifest.json
  data/
    persons.json
    facts.json
    relationships.json
    sources.json
    designations.json   (added by Amendment v1.1)
  records/
    <record-id>.<ext>     One file per record image
  photos/
    <photo-id>.<ext>      One file per photo
  logs/
    hold-log.json
    conflicts.json
```

## 3. manifest.json

Required fields:

| Field | Meaning |
|---|---|
| `format` | Always the string `VLGS` |
| `format_version` | Format version, `1.0` for this document |
| `standard_version` | Version of the standard the archive was exported under, for example `1.0` |
| `archive_name` | Display name of the archive |
| `exported_at` | ISO 8601 date and time of the export |
| `exported_by` | Name or handle of the person who exported it |
| `counts` | Object with `persons`, `facts`, `relationships`, `sources`, `records`, `photos` totals, plus `designations` when the archive carries recorded designations (Amendment v1.1) |
| `counts_by_level` | Object with counts of facts and relationships at each evidence level, keys `0`, `1`, `2`, `3` |
| `files` | Object mapping every other path in the package to its SHA-256 hash, so a reader can confirm nothing was changed after export |

Rules:

- The counts in the manifest must match the data files. A reader that finds a mismatch reports the package as damaged and names the count that is off.
- The hash list is how the image over index rule survives outside the app: the image a fact points to is the image that was exported, and the hash proves it.

## 4. data/persons.json

An array of person objects:

| Field | Meaning |
|---|---|
| `id` | Stable id, unique in the archive, never reused |
| `display_name` | Name as the archive displays it |
| `living` | Boolean. True means Rule 6 applies to this person in full |
| `notes` | Optional plain text |

No date fields exist on a person. Dates live on facts, so the living rule can be enforced fact by fact. A living person may not have any fact in the package that carries a date value. See Section 8.

## 5. data/facts.json

An array of fact objects:

| Field | Meaning |
|---|---|
| `id` | Stable id |
| `person_id` | The person this fact is about |
| `type` | For example `birth`, `death`, `marriage`, `residence`, `burial` |
| `value` | The fact as displayed, for example `1843-05-11` or `Millbrook` |
| `level` | Evidence level, 0 to 3, per the standard's evidence table |
| `status` | `current`, `superseded`, or `contested` |
| `source_ids` | One or more sources credited for this fact, never blended |
| `record_image` | Path inside the package under `records/`, or null |
| `gap` | When the fact is not verified, a plain statement of what is missing, or null |

Rules:

- A fact at Level 3 must have a `record_image` that is present in the package.
- A fact at Level 0 must have a `gap` naming the missing record image.
- Superseded facts are exported with `status` set to `superseded`. They are never dropped from the export.

## 6. data/relationships.json

An array of relationship objects:

| Field | Meaning |
|---|---|
| `id` | Stable id |
| `person_a`, `person_b` | The two people linked |
| `type` | For example `parent_child`, `spouse`, `sibling` |
| `state` | `documented`, `asserted`, `highly_probable_held`, or `rejected` |
| `level` | The level of the weakest fact that supports the link |
| `fact_ids` | The facts that support the link, when any |

A link may be exported as `documented` only when at least one supporting fact is Level 3, or the link itself rests on a record image cited in one of its facts.

## 7. data/sources.json

An array of source objects: `id`, `title`, `credit` (who or what is credited, in the words the archive uses), `kind` (for example `record_image`, `obituary`, `compiled_tree`, `index`, `contributor`), and optional `note`.

Every borrowed item in the package points to at least one source here. Credits are per source and are never merged into one general credit.

## 8. Living people, enforced by the format

- If `living` is true, no fact for that person in `facts.json` may carry a date in its `value`.
- The GEDCOM extract rule is the same. See Section 10.
- A validator must fail a package that breaks this section. It is a format error, not a style choice.

## 9. logs/

`hold-log.json` is an array of entries with `id`, `pair` (the two person ids), `flagged_by` (`import`, `hint`, `ai`, or `person`), `date`, `decision` (`held` or `rejected`), `reason` in plain words, and `missing_record`, the record that would settle the pair, named as specifically as the research allows. Both `reason` and `missing_record` are required. An entry without them is a format error.

`conflicts.json` is an array of entries with `id`, `person_id`, `fact_type`, `values` (each value with its source ids and rank), `controlling_value`, and `state` (`resolved_by_rank` or `unresolved`). Superseded values appear inside `values`, marked as superseded. They are never removed.

## 10. The GEDCOM extract

Produced together with the .vlgs package, never alone as a VLGS export.

- File name: the archive name followed by `-conclusions.ged`.
- Form: GEDCOM 5.5.1 or 7.0, current controlling values only.
- The header carries a NOTE stating, in plain words, that the file is a conclusions only extract from a Verified Lineage Genealogy Standard archive, that it carries no proof, evidence levels, conflicts, or hold log, and that the proof is in the .vlgs package exported with it.
- No dates for living people, with no exceptions.

## 11. Versioning

- `format_version` changes only when this layout or these field rules change.
- A reader written for format 1.0 must refuse a higher major version plainly, not guess at it.
- The standard's version and the format's version are separate numbers and both travel in the manifest.

## 12. Validation summary

A package is a valid VLGS 1.0 package when all of these hold:

1. `manifest.json` is present, names format `VLGS`, and its counts match the data.
2. Every hash in `files` matches the file in the package.
3. Every Level 3 fact points to a record image that is in the package.
4. Every Level 0 fact names its gap.
5. No living person has a dated fact.
6. Every hold log entry has a reason and a named missing record.
7. Superseded facts and superseded conflict values are present, not cleaned away.
8. No file sits outside the layout in Section 2.

The example validator in `tools/validate_vlgs.py` checks exactly this list against the example archive.
