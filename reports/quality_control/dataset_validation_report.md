# Bengali Historical Newspaper OCR
## Cycle 1 Dataset Validation Report

**Validation date:** 2 December 2026  
**Dataset:** Bengali OCR Dataset – Cycle 1  
**Validation script:** `scripts/validate_dataset.py`

---

## 1. Purpose

This report documents the structural and file-integrity validation of the two collections in the Bengali Historical Newspaper OCR Cycle 1 dataset.

The validation was performed using a Python script that checks the dataset's JSONL records, required fields, image files, bounding boxes, labels, and region identifiers.

The script is read-only. It examines the dataset without modifying its records or image files.

## 2. Dataset Overview

The Cycle 1 dataset contains two collections:

| Collection | Dataset records | Rejected records |
|---|---:|---:|
| Manual-reference | 2,083 | 1,363 |
| Model-assisted | 5,982 | 4 |
| **Total** | **8,065** | **1,367** |

The 8,065 dataset records represent image–text pairs. Rejected records are reported separately and are not included in this total.

## 3. Validation Method

The script `scripts/validate_dataset.py` performs the following checks:

1. **JSONL parsing:** Checks whether dataset, rejected, and conflict files contain valid JSON records.
2. **Schema and data types:** Checks the presence of required fields and their expected data types.
3. **Text and labels:** Checks for empty text and labels outside the permitted set: `BodyText`, `Headline`, `Subtitle`, and `Caption`.
4. **Image paths:** Checks whether referenced crop images exist within their respective collection directories.
5. **Image readability:** Uses Pillow to verify and load each image.
6. **Bounding boxes:** Checks that bounding-box coordinates are numeric and fall within the expected 0–100 percentage range, with positive width and height.
7. **Duplicate records:** Checks for repeated image paths and repeated page–region pairs within each collection.
8. **Provenance and verification status:** Reports the distributions of text origins and verification statuses.
9. **Label conflicts:** Counts records marked with label conflicts.
10. **Cross-collection overlap:** Checks whether the same page–region pair occurs in both collections.

### Reproducing the validation

Run the following command from the repository root:

```bash
python3 scripts/validate_dataset.py
```

To validate an extracted dataset at another location:

```bash
python3 scripts/validate_dataset.py --dataset-root /path/to/Bengali_OCR_Dataset_Cycle1
```

The default dataset path is:

`deliverables/Bengali_OCR_Dataset_Cycle1`

## 4. Validation Results

### 4.1 Manual-reference collection

**Records checked:** 2,083  
**Rejected records:** 1,363

| Check | Result |
|---|---:|
| JSONL parsing errors | 0 |
| Schema/type problems | 0 |
| Empty text records | 0 |
| Invalid labels | 0 |
| Missing images | 0 |
| Unreadable images | 0 |
| Invalid bounding boxes | 0 |
| Duplicate image paths | 0 |
| Duplicate page–region pairs | 0 |

**Label distribution**

| Label | Records |
|---|---:|
| BodyText | 996 |
| Headline | 381 |
| Subtitle | 698 |
| Caption | 8 |
| **Total** | **2,083** |

**Text-origin distribution**

| Text origin | Records |
|---|---:|
| manual | 288 |
| unknown | 1,795 |
| **Total** | **2,083** |

All 2,083 records have the verification status `not_independently_verified`.

The image check covered 2,083 files, with 1,915 distinct image dimensions.

### 4.2 Model-assisted collection

**Records checked:** 5,982  
**Rejected records:** 4

| Check | Result |
|---|---:|
| JSONL parsing errors | 0 |
| Schema/type problems | 0 |
| Empty text records | 0 |
| Invalid labels | 0 |
| Missing images | 0 |
| Unreadable images | 0 |
| Invalid bounding boxes | 0 |
| Duplicate image paths | 0 |
| Duplicate page–region pairs | 0 |

**Label distribution**

| Label | Records |
|---|---:|
| BodyText | 3,902 |
| Headline | 1,070 |
| Subtitle | 964 |
| Caption | 46 |
| **Total** | **5,982** |

**Text-origin distribution**

| Text origin | Records |
|---|---:|
| prediction | 5,812 |
| prediction-changed | 170 |
| **Total** | **5,982** |

All 5,982 records have the verification status `not_independently_verified`.

The image check covered 5,982 files, with 4,083 distinct image dimensions.

### 4.3 Cross-collection validation

| Check | Result |
|---|---:|
| Manual-reference page–region pairs | 2,083 |
| Model-assisted page–region pairs | 5,982 |
| Page–region pairs present in both collections | 0 |

No page–region overlap was detected between the two collections.

## 5. Outstanding Label Conflict

The model-assisted collection contains one record with a label conflict.

| Field | Recorded value |
|---|---|
| Page | `1946-04-17_page_002.jpg` |
| Region ID | `p1_r98` |
| Competing labels | `BodyText` and `Headline` |
| Stored primary label | `BodyText` |
| Conflict flag | `true` |

The conflict is also recorded in `model_assisted/conflicts.jsonl`.

The record has been retained with its conflict flag rather than silently treated as resolved. Human review is required to determine the appropriate label.

The manual-reference collection contains no label-conflict flags or conflict-file entries.

## 6. Overall Result

**Validator output: `FINAL RESULT: PASS`**

The validation script completed successfully for both collections.

The results confirm that, at the time of this validation:

- All 8,065 dataset records could be parsed.
- All referenced crop images existed and were readable.
- No schema/type problems or empty text records were detected.
- No invalid bounding boxes were detected by the implemented range checks.
- No duplicate image paths or page–region pairs were detected within either collection.
- No page–region overlap was detected between the two collections.

## 7. Limitations and Remaining Work

These checks establish structural and file integrity only. They do not establish the correctness of the Bengali transcriptions or the semantic accuracy of the annotations.

In particular, the validation does not establish:

- Whether the Bengali text in each record accurately matches the original newspaper.
- Whether every crop visually corresponds to the intended text region.
- Whether the assigned labels are semantically correct.
- Whether all records are suitable as verified OCR ground truth.

All 8,065 records remain marked `not_independently_verified`. The outstanding model-assisted label conflict also requires human review.

Independent transcription verification and final OCR model training and evaluation remain pending.

## 8. Conclusion

The first cycle of dataset preparation has produced 8,065 image–text records across the manual-reference and model-assisted collections.

The structural and file-integrity validation completed with a PASS result. No missing or unreadable crop images, invalid bounding boxes, schema/type problems, or duplicate regions were detected by the implemented checks.

The dataset has therefore passed the structural validation performed in this cycle. This result should not be interpreted as independent verification of transcription accuracy or final OCR model readiness.

The validation can be repeated using `scripts/validate_dataset.py` against the extracted Cycle 1 dataset.
