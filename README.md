# Fragmentarium Research: Ghent University Library `HS.2583` Paper Fragments

Textual identifications, witness collations, and *membra disiecta* sweeps for 15th-century Latin paper fragments in Ghent University Library `HS.2583` digitized on [Fragmentarium](https://fragmentarium.ms/), centered on **`HS.2583/181` (`F-lwy7`)** and its neighboring theological fragments.

## Core Findings

- **`HS.2583/181` (`F-lwy7`)**: Identified as a reworked manuscript witness of **Peregrinus de Oppeln, *Sermones de tempore*** (*Dominica III in Adventu*, Schneyer IV p. 549 no. 5; and *In Vigilia Nativitatis Domini*, Schneyer IV p. 549 no. 8), with Fragmentarium's folio numbering reversed relative to textual and liturgical order (`fol. [2]r-v` = true Leaf 1; `fol. [1]r-v` = true Leaf 2; one missing inner bifolium between them).
- **13-Witness Peregrinus Collation**: Collating `HS.2583/181` against 7 manuscripts (1330–1495) and 5 incunabula (Strasbourg, Ulm, Cologne) establishes a strict manuscript-vs.-print recensional split (7/7 MSS vs. 5/5 prints), traces Ghent's garbled demoniac clause to the *flentem*-group manuscript branch, and shows that Ghent's pastoral reworkings (*Duplex est contritio*, *sine clavibus ecclesie*, *omni rubore postposito plenarie denudat*) are unattested across all 12 comparator witnesses.
- **Low Countries *Membra Disiecta* Sweep**: Exhaustive screening of Ghent UB `HS.2583`/`HS.2582` (103 Latin paper items) plus all digitized Belgian and Dutch 15th-century Latin paper holdings on Fragmentarium found no sister leaves of the `F-lwy7` codex online.
- **Neighboring `HS.2583` Batch Identifications**:
  - **`HS.2583/228` (`F-0qke`, 17 trimmed leaves)**: Post-1264 alphabetical *distinctiones* handbook abridging **Guillelmus Peraldus, *Sermones de tempore*** (*Dominica IX post Trinitatem*) verbatim and quoting Thomas Aquinas's *Lauda Sion*.
  - **`HS.2583/162` (`F-orcw`, 7 leaves + 13 strips)**: 14th-century scholastic canon-law commentary *De matrimonio* on a metrical treatise (citing Hostiensis), aligned with the *Summula de Summa Raymundi* commentary tradition.
  - **`HS.2583/182` (`F-516x`, immediate neighbor of `181`)**: Scholastic *Postilla* on John 10:8–16 citing Augustine; Aquinas, Hugh of St. Cher, Bonaventure, Albertus Magnus, Nicholas of Gorran, and Nicholas of Lyra are ruled out by direct collation.
  - **`HS.2583/084` (`F-vui8`)**: Preserves the complete Eucharistic hymn ***Ave verum corpus*** verbatim in long lines.

## Repository Contents

### Reports (`reports/`)
- [`reports/f-lwy7-final-findings.md`](reports/f-lwy7-final-findings.md) — Executive summary, identification, physical structure, and authorship notes for `F-lwy7`
- [`reports/f-lwy7-transcription.md`](reports/f-lwy7-transcription.md) — Diplomatic and expanded transcription of all four pages of `HS.2583/181`
- [`reports/f-lwy7-witness-alignment.md`](reports/f-lwy7-witness-alignment.md) — Clause-by-clause alignment of `F-lwy7` against BSB Clm 2948, Reyser (ca. 1474/77), and Prüss (1493)
- [`reports/f-lwy7-peregrinus-collation.md`](reports/f-lwy7-peregrinus-collation.md) — Extended 13-witness collation (7 MSS dated 1330–1495 + 5 incunabula)
- [`reports/f-lwy7-low-countries-disiecta.md`](reports/f-lwy7-low-countries-disiecta.md) — Low Countries *membra disiecta* sweep on Fragmentarium
- [`reports/f-lwy7-source-log.md`](reports/f-lwy7-source-log.md) — Complete source, search, and Ghent `HS.2583`/`HS.2582` negative-check log
- [`reports/hs2583-batch-identifications.md`](reports/hs2583-batch-identifications.md) — Batch textual identifications for neighboring `HS.2583` paper fragments (`070`, `073`, `074`, `078`, `084`, `162`, `182`, `228`)

### Scripts (`work/`)
- Utility scripts used to fetch IIIF manifests/scans, generate column crops, and run public repository searches.
