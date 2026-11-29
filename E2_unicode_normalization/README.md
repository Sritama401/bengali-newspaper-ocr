## Bengali Unicode Normalization Analysis

### Why this analysis was performed

Bengali OCR text can contain canonically equivalent Unicode representations. Two strings may look the same to a reader but contain different code-point sequences. This can affect exact string matching, dataset consistency, and character error rate (CER) calculations.

This experiment examined Unicode normalization in two Bengali newspaper text collections:

- **Manual-reference:** 2,083 records
- **Model-assisted:** 5,982 records
- **Total:** 8,065 records

The analysis used Python 3.13.18 and Unicode database version 15.1.0.

### What was tested

All four standard Unicode normalization forms were applied:

- **NFC:** Canonical Composition
- **NFD:** Canonical Decomposition
- **NFKC:** Compatibility Composition
- **NFKD:** Compatibility Decomposition

Original records were not overwritten. Normalized strings were generated for analysis.

### Main results

| Collection | NFC changed | NFD changed |
|---|---:|---:|
| Manual-reference (2,083 records) | 1,089 (52.28%) | 1,473 (70.72%) |
| Model-assisted (5,982 records) | 1,348 (22.53%) | 2,862 (47.84%) |

NFD changed a larger proportion of records than NFC in both collections. This is consistent with canonical decomposition exposing multi-code-point representations.

A record-level comparison found:

- NFC and NFKC produced identical output strings for all 8,065 records.
- NFD and NFKD produced identical output strings for all 8,065 records.
- All normalized outputs passed the idempotence check (zero failures).

Therefore, compatibility normalization introduced no additional output differences in this particular dataset. This is a dataset-specific result, not a claim about all Bengali text.

### Bengali character mappings observed

The character-level analysis identified these canonical mappings:

| Original character | Normalized sequence | Unicode mapping |
|---|---|---|
| য় | য + nukta | U+09DF → U+09AF U+09BC |
| ড় | ড + nukta | U+09DC → U+09A1 U+09BC |
| ঢ় | ঢ + nukta | U+09DD → U+09A2 U+09BC |
| ো | ে + া | U+09CB → U+09C7 U+09BE |
| ৌ | ে + ৗ | U+09CC → U+09C7 U+09D7 |

The first three mappings were observed under NFC and NFD. The vowel-sign decompositions were observed under NFD.

### Why this matters for Bengali OCR

If an OCR prediction and its reference transcription use canonically equivalent but different Unicode representations, direct string comparison can count a representation difference as a character mismatch.

Applying the same normalization form to both prediction and reference before text comparison or CER calculation can reduce these representation-related mismatches.

Normalization does **not** correct OCR recognition errors, spelling errors, missing text, or incorrect words. This experiment measured Unicode representation changes, not OCR accuracy improvement.

### Interpretation and limitations

- The manual-reference collection had higher changed-record percentages than the model-assisted collection. This describes different Unicode representation patterns; it does not establish that one collection is more accurate.
- The character-level CSV counts occurrences of individual characters and the number of records containing each mapping. These are not the same as whole-string normalization counts.
- The character-level analysis focuses on individual code-point mappings, not complete Bengali grapheme clusters or aksharas.
- The character-level CSV should not be used to infer OCR error rates.
- The finding that NFC/NFKC and NFD/NFKD match is limited to the 8,065 records and Unicode database version used in this experiment.

### Reproducibility

The detailed character-level results are provided in:

`verified_bengali_character_transformations.csv`

The experiment preserves the original dataset and writes its analysis output separately.
---

### Detailed Research Report

For the complete experimental results, character-level transformation analysis, and interpretation, see:

[Read the full Unicode Normalization Report](report.md)
