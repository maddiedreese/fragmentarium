# Source and Query Log — Ghent HS.2583/181 (Fragmentarium F-lwy7)

## 1. Primary Fragment Materials Inspected

| Source | Stable URL / Identifier | Coverage & Pages Inspected | Outcome |
| --- | --- | --- | --- |
| Fragmentarium F-lwy7 IIIF manifest | `https://fragmentarium.ms/metadata/iiif/F-lwy7/manifest.json` | Full manifest metadata; two canvases: `fol. [2]v–[1]r` (`DS.2`, 7890×6365) and `fol. [1]v–[2]r` (`DS.5`, 7839×6347) | Downloaded full-resolution images via ExLibris IIIF service (`adore.ugent.be` direct link returned 10-byte error); cropped all 4 pages into high-res bands and enhanced zooms. |
| Prior reading notes (image-only & assisted) | `https://raw.githubusercontent.com/aaymeloglu/fragmentarium/main/fragments/F-lwy7/readings/batch-2026-10-11-native-retry-image-only.json` and `batch-2026-10-11-assisted.json` | Consulted only **after** completing independent image-only reading of `fol. [2]r`, `fol. [2]v`, `fol. [1]r`, `fol. [1]v` | Confirmed prior readings had not established the reverse reading order or identified the containing collection. |

| Ghent `HS.2583/181` (`F-lwy7`, `fol. [1]v–[2]r`) | Ghent `HS.2583/181` (`F-lwy7`, `fol. [2]v–[1]r`) |
| --- | --- |
| ![Ghent HS.2583/181 fol. 1v-2r](../images/f-lwy7/ghent_hs2583_181_fol_1v_2r.jpg) | ![Ghent HS.2583/181 fol. 2v-1r](../images/f-lwy7/ghent_hs2583_181_fol_2v_1r.jpg) |

---

## 2. Database and Full-Text Search Log

| Route / Platform | Query / Action | Coverage | Outcome |
| --- | --- | --- | --- |
| Web search (general) | `"Duplex est contritio" "mortem eternam" OR "mortem aeternam" "vitam eternam" OR "vitam aeternam"` | Public web Latin texts | No match (generic scholastic/patristic hits). |
| Web search (general) | `"contritionem veram et confessionem puram" "Herode" OR "Iohannes" OR "Johannes" "nuncios" OR "nuntios"` | Public web Latin texts | No match. |
| Web search (general) | `"filius est qui pater erat" "pastor" "radix de ramo" "Sanctificamini" OR "cras faciet"` | Public web Latin texts | No match. |
| Web search (general) | `"quedam femina" OR "quaedam femina" "demoniacum" OR "daemoniacum" "ante altare" "contritionem"` | Public web Latin texts | No match. |
| Web search (general) | `"ego docebo te qualiter" "contritionem" OR "contricionem"`, `"sine clavibus" "contritionem" "demoniacus"`, `"omni rubore postposito" "contritio"` | Public web Latin texts | No match. |
| **Corpus Corporum** (`mlat.uzh.ch`) | Direct URL fetches (`advsuchergebnis.php`) + browser session (`https://mlat.uzh.ch/browser`) + `site:mlat.uzh.ch` | Patrologia Latina, ALIM, dMGH, Mirabile, etc. | Static fetch returned SPA shell (3148 B); `site:mlat.uzh.ch` returned no match for `duos nuncios` + `contritionem` (late medieval *sermones de tempore* such as Peregrinus are largely outside PL/Corpus Corporum). |
| **ThEMA** (`thema.huma-num.fr`) | Interactive browser searches: `possédé* autel` (0 hits), `possédé* contrition*` (4 hits: Cavalca, Passavanti, Gobii, Étienne de Bourbon — none matching), `possédé* rit` (0 hits), `possédé* femme* confession*` (1 hit: Jacques de Vitry no. 261 — different story); keyword search `KW0294 + KW0016` (server timeout error) | 15,782 medieval *exempla* | No matching *exemplum* indexed in ThEMA (consistent with Peregrinus's own *Sermones de tempore* not being one of ThEMA's indexed collections). |
| **Gallica SRU** (`gallica.bnf.fr/SRU`) | 8 CQL full-text queries (`duos nuncios`, `duplex est contritio`, `radix de ramo`, `fons olei`, etc.) | BnF Gallica | Access limit: HTTP 403 Forbidden for automated SRU client. |
| **Internet Archive** Full Text Contents (`archive.org/search?...&tab=fulltext`) | `"duplex est contritio"` (33 hits), `"duplex est contritio" mortem` (0), `"duos nuncios" contritionem` (75), `"duos nuncios" contritionem confessionem` (34), `"duos nuntios" contritionem confessionem` (64), `"radix de ramo" pastor` (0), `"omni rubore postposito"` (0), `"contritionem veram" "confessionem puram"` (0), `"ab herode" diabolo contritionem confessionem` (0), `"gaudeat esuriens" manna` (0), `"filius est qui pater"` (20 — Augustine *De Trinitate* hits), `"cras faciet" "fons olei" sanctificamini` (7 hits — surfaced **Schneyer's *Repertorium*** vols. 2 & 5, Bonaventure, Bromyard) | Digitized books OCR | Confirmed incunabular OCR limits for exact multi-word Latin phrases; surfaced Schneyer's *Repertorium* indexing of `Sanctificamini, cras faciet Dominus` (T5). |
| **Sermones.net** (`site:sermones.net`) | `"Sanctificamini" OR "duos" "contritionem" OR "Cum audisset"` | Jacobus de Voragine *Sermones* | No match (Voragine's sermons are different). |
| **Major *sermones de tempore* collections** (targeted web search) | Peregrinus de Oppeln, Sermones Parati, Sermones Sensati, Dormi secure, Thesaurus Novus, Herolt (Discipulus), Soccus | Catalogues & incunable descriptions | **Key lead:** Klagenfurt UB, MS PE 17 (`https://virtbibmillstatt.aau.at/index.php/KlagUB_PE_17`) listed **Peregrinus de Oppeln** with **T3** `Cum audisset Johannes in vinculis` (Schneyer IV, p. 549, no. 5) followed by **T4** `Dirigite viam Domini` and **T5** `Sanctificamini: Cras enim faciet dominus` (Schneyer IV, p. 549, no. 8). |

---

## 3. Direct Inspection of Candidate Witnesses (MDZ / BSB Munich)

| Witness | Shelfmark / Edition | Stable MDZ Link & IIIF Manifest | Pages Inspected | Result |
| --- | --- | --- | --- | --- |
| **Peregrinus de Oppeln, *Sermones peregrini de tempore & de sanctis*** | [Strasbourg: Johann Prüss], 1493; Hain 12585 / Goff P-268 / ISTC `ip00268000` / BSB-Ink P-186; BSB `4 Inc.c.a. 1029 a` | `https://www.digitale-sammlungen.de/en/view/bsb00038298` (`https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00038298/manifest`) | Tabula (scans 12, 15, 18, 21); Dominica III–IV Adventus & Vigilia Nativitatis (scans 28–38) | **Confirmed witness for Dominica III Adventus** (scan 30, section K; Tabula p. 15: *Peccati vinculo ligatus mittit duos nuncios ad Christum sicut Iohannes*). Uses different Christmas Vigil sermon (`Cras egrediemini`). |
| **Peregrinus de Oppeln, *Sermones de tempore et de sanctis*** | [Strasbourg: Printer of Henricus Ariminensis (Georg Reyser), ca. 1474/77]; Hain 12580 / Goff P-263 / ISTC `ip00263000` | `https://www.digitale-sammlungen.de/en/view/bsb00076941` (`https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00076941/manifest`) | Dominica III–IV Adventus & Vigilia Nativitatis (scans 10–16) | **Confirmed witness for Dominica III Adventus** (scans 11–12; same printed vulgate recension as 1493 Prüss). Uses `Cras egrediemini` for Christmas Vigil. |
| **Munich, BSB, Clm 2948** (*Peregrini sermones de tempore*, 14th c., East Bavaria / Austria) | BSB Clm 2948, fols. 1r–95v | `https://www.digitale-sammlungen.de/en/view/bsb00036228` (`https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00036228/manifest`) | Fols. 3r–9r (scans 8–20); collated in full: **fol. 4r–4v** (scans 10–11) and **fol. 5v–6v** (scans 13–15) | **Confirmed primary manuscript witness for BOTH sermons on ALL FOUR pages** of Ghent HS.2583/181 (Dominica III Adventus T3 + In Vigilia Nativitatis Domini T5), preserving the exact manuscript-branch markers absent from the prints. |

---

## 4. *Membra disiecta* Survey in Ghent `HS.2583` and `HS.2582` (Fragmentarium)

To test whether the missing inner bifolium (*Dominica IV in Adventu*, *Dirigite viam Domini*) or other leaves from the same Peregrinus codex (paper, 15th c., ~201 × 142 mm, Latin *Cursiva*, single column, ~28 lines/page, red underlining) survive in Ghent University Library, all **73 Latin paper fragments in `HS.2583`** and all **30 Latin paper fragments in `HS.2582`** (plus all 35 Ghent Latin paper fragments tagged `Decoration: Red`, including `HS.2749/16–17` and `HS.3799.22`) were screened on Fragmentarium, and every physically or thematically plausible candidate was inspected visually via IIIF:

| Shelfmark | Fragmentarium ID | Catalogue Title | Physical Specs | Visual Inspection Result |
| --- | --- | --- | --- | --- |
| `HS.2583/180` | `F-qn0g` | Legendary | Paper, 3 bifolia, 1401–1450, 202×141 mm, Cursiva | **Ruled out:** ~42 lines/page, red lombard initial, different crowded hand. |
| `HS.2583/182` | `F-516x` | Unidentified theological treatise | Paper, 1 bifolium, 1401–1450, 203×141 mm, Cursiva | **Ruled out:** 2 columns (~45 lines/col), no red underlining, different hand. |
| `HS.2583/178` | `F-ar4w` | Sermons on the Virgin Mary (Lat./Middle Dutch) | Paper, 1 leaf, 1501–1600, 166×149 mm, Cursiva | **Ruled out:** Middle Dutch/Latin Marian sermon, 16th-c. hand. |
| `HS.2583/070` | `F-67w1` | Unidentified theological text | Paper, 2 leaves, 1401–1450, 202×140 mm, Cursiva | **Ruled out:** 2 columns, different hand. |
| `HS.2583/074` *(+ `073, 078, 084`)* | `F-8epz` *(+ `F-01ku, F-jnvq, F-vui8`)* | Unidentified theological text | Paper, 1 bifolium, 1401–1450, 200×142 mm, Cursiva, Red | **Ruled out:** 2 columns (~36+ lines/col), different tiny hand. |
| `HS.2583/162` | `F-orcw` | Unidentified theological treatise | Paper, 7 leaves + 13 strips, 1351–1400, 160×201 mm, Cursiva, Red | **Ruled out:** 2 columns, different hand. |
| `HS.2583/228` | `F-0qke` | Theological treatise | Paper, 17 leaves, 1451–1500, 113×173 mm, Cursiva, Red | **Ruled out:** 2 columns, different hand. |
| `HS.2582/084` | `F-bi0n` | Latin homilies | Paper, 11 leaves, 1401–1500, 200×135 mm, Cursiva, Initial | **Ruled out:** Patristic homiliary (Ambrose, Augustine, Bede, Jerome), ~34 lines/page, red running title & large initial, different hand. |
| `HS.2582/292` | `F-sd0y` | Theological treatise | Paper, 3 bifolia, 1351–1400, 209×148 mm, Cursiva | **Ruled out:** ~45 lines/page, dense scholastic hand, no red underlining. |
| `HS.2582/307` | `F-8k7u` | Theological treatise | Paper, 1 leaf, 1451–1500, 180×119 mm, Cursiva | **Ruled out:** Pastoral treatise citing Gregory's *Pastoralis*, different hand. |

**Result:** No *membra disiecta* from the `HS.2583/181` Peregrinus codex were found among the 103 digitized Latin paper fragments of `HS.2583` and `HS.2582` on Fragmentarium. Remaining scope limit: three neighboring numbers (`HS.2583/176`, `184`, `186`) are absent from the Latin-paper Fragmentarium set (either parchment, vernacular, or not yet uploaded to Fragmentarium) and would require an in-house check by Ghent University Library.
