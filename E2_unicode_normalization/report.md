# Bengali Unicode Normalization: Experimental Report

## 1. Objective

The objective was to investigate how standard Unicode normalization affects Bengali text extracted from historical newspaper pages, compare the effects across two text collections, and identify Bengali-specific character mappings.

## 2. Dataset

| Collection | Number of records |
|---|---:|
| Manual-reference | 2,083 |
| Model-assisted | 5,982 |
| **Total** | **8,065** |

Environment: Python 3.13.18; Unicode database 15.1.0.

## 3. Four normalization forms

NFC, NFD, NFKC and NFKD were applied to every record. Original records were preserved.

| Collection | Form | Changed records | Changed % | Idempotence failures |
|---|---|---:|---:|---:|
| Manual-reference | NFC | 1,089 | 52.28% | 0 |
| Manual-reference | NFD | 1,473 | 70.72% | 0 |
| Manual-reference | NFKC | 1,089 | 52.28% | 0 |
| Manual-reference | NFKD | 1,473 | 70.72% | 0 |
| Model-assisted | NFC | 1,348 | 22.53% | 0 |
| Model-assisted | NFD | 2,862 | 47.84% | 0 |
| Model-assisted | NFKC | 1,348 | 22.53% | 0 |
| Model-assisted | NFKD | 2,862 | 47.84% | 0 |

NFD and NFKD changed more records than NFC and NFKC in both collections. This is consistent with canonical decomposition expanding some Bengali characters into multiple code points.

## 4. Canonical versus compatibility comparison

A record-by-record exact string comparison was performed.

| Collection | Records | NFC = NFKC | NFD = NFKD |
|---|---:|---:|---:|
| Manual-reference | 2,083 | 2,083 | 2,083 |
| Model-assisted | 5,982 | 5,982 | 5,982 |
| **Total** | **8,065** | **8,065** | **8,065** |

No record-level differences were found between NFC and NFKC or between NFD and NFKD. Thus, compatibility normalization introduced no additional output differences in this dataset. This result should not be generalized to all Bengali text.

## 5. Bengali-specific character mappings

The character-level analysis identified five canonical mappings.

| Original | Normalized sequence | Original code point | Normalized code points |
|---|---|---|---|
| য় | য + nukta | U+09DF | U+09AF U+09BC |
| ড় | ড + nukta | U+09DC | U+09A1 U+09BC |
| ঢ় | ঢ + nukta | U+09DD | U+09A2 U+09BC |
| ো | ে + া | U+09CB | U+09C7 U+09BE |
| ৌ | ে + ৗ | U+09CC | U+09C7 U+09D7 |

The first three mappings occur under NFC and NFD. The vowel-sign mappings occur under NFD.

### Record coverage by collection

The following counts show how many records contained each character mapping at least once. Percentages use the size of the corresponding collection as denominator.

| Mapping | Manual-reference records | Manual % | Model-assisted records | Model % |
|---|---:|---:|---:|---:|
| য় | 1,055 | 50.65% | 1,046 | 17.49% |
| ড় | 373 | 17.91% | 417 | 6.97% |
| ঢ় | 17 | 0.82% | 1 | 0.02% |
| ো | 1,229 | 59.00% | 1,968 | 32.90% |
| ৌ | 294 | 14.11% | 813 | 13.59% |

These are per-mapping record counts. A record may contain more than one mapping, so the rows must not be added to estimate unique records.

### Character occurrence counts

| Mapping | Manual-reference occurrences | Model-assisted occurrences |
|---|---:|---:|
| য় | 9,756 | 1,349 |
| ড় | 810 | 458 |
| ঢ় | 20 | 1 |
| ো | 6,010 | 3,461 |
| ৌ | 493 | 1,025 |

The occurrence counts describe the number of appearances of each character in the text, while record coverage describes how many records contain it.

## 6. Relevance to OCR

Canonically equivalent Bengali text can have different underlying code-point sequences. If an OCR prediction and reference transcription use different canonical representations, direct string comparison may count a representation difference as a character mismatch.

For OCR evaluation, applying the same normalization form to both prediction and reference can reduce such representation-related mismatches.

Normalization does not repair recognition errors, spelling mistakes, omissions, or incorrect words. The present experiment did not measure whether normalization improves OCR accuracy.

## 7. Interpretation and limitations

1. The manual-reference collection had higher changed-record percentages than the model-assisted collection. This indicates different Unicode representation patterns, not a difference in OCR accuracy.
2. NFC and NFKC, and NFD and NFKD, matched exactly for all records in this dataset.
3. The character-level analysis counts individual-character mappings. It is not a complete analysis of grapheme clusters, aksharas, or multi-character sequence behavior.
4. Character occurrence counts and distinct-record counts answer different questions and should not be confused.
5. The character-level analysis used individual-character normalization. Whole-string normalization can involve interactions between adjacent code points; therefore, character-level totals need not equal whole-string code-point changes.
6. The conclusions are limited to these 8,065 records and Unicode database version 15.1.0.

## 8. Overall conclusion

The experiment demonstrates that Unicode normalization materially changes the internal representation of Bengali newspaper text. Canonical decomposition affects more records than canonical composition, and five recurring Bengali character mappings were identified. Compatibility normalization added no further output changes in the tested dataset.

These findings make Unicode normalization an important consideration for Bengali OCR dataset preparation, text matching, and fair CER evaluation. They do not establish an improvement in OCR recognition accuracy.
