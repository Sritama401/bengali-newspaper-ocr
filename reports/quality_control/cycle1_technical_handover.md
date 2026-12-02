# Bengali Historical Newspaper OCR
# Cycle 1 Dataset — Technical Handover and Reproducibility Guide

**Project:** Bengali Historical Newspaper OCR  
**Dataset stage:** Cycle 1  
**Prepared:** 2 December 2026  
**Repository:** https://github.com/Sritama401/bengali-newspaper-ocr  
**Branch:** `main`  
**QA commit:** `3ced8b3`

---

## 1. Purpose

This guide explains how to obtain the project repository and Cycle 1 dataset, configure the required software environment, run the dataset validation script, and interpret its results.

It is intended for supervisors, researchers, and project members who want to reproduce the structural and file-integrity checks independently.

It covers:

1. Repository access.
2. Dataset access and extraction.
3. Software and dependency requirements.
4. Environment setup.
5. Dataset directory verification.
6. Running the validation script.
7. Understanding the expected results.
8. Troubleshooting common problems.
9. Known limitations and remaining research tasks.

## 2. Project Repository and Dataset

### 2.1 GitHub repository

The project source code and documentation are available at:

https://github.com/Sritama401/bengali-newspaper-ocr

The validation-related files are:

```text
scripts/
    validate_dataset.py

reports/
    quality_control/
        dataset_validation_report.md
        normalization_report.md
```

The validation script and report were added in commit:

```text
3ced8b3 Add Cycle 1 dataset validation and QA report
```

### 2.2 Cycle 1 dataset

The extracted dataset should contain two collections:

```text
Bengali_OCR_Dataset_Cycle1/
│
├── manual_reference/
│   ├── dataset.jsonl
│   ├── rejected.jsonl
│   ├── conflicts.jsonl
│   └── crops/
│
└── model_assisted/
    ├── dataset.jsonl
    ├── rejected.jsonl
    ├── conflicts.jsonl
    └── crops/
```

Each collection contains:

- `dataset.jsonl`: accepted image–text records.
- `rejected.jsonl`: records rejected during dataset preparation.
- `conflicts.jsonl`: recorded annotation conflicts.
- `crops/`: corresponding cropped image files.

The Cycle 1 dataset contains 8,065 accepted image–text records:

| Collection | Records |
|---|---:|
| Manual-reference | 2,083 |
| Model-assisted | 5,982 |
| **Total** | **8,065** |

The dataset archive is distributed separately from the GitHub repository because of its size. Obtain the Cycle 1 archive from the project owner or the designated shared storage folder.

**Important:** Cloning the GitHub repository does not automatically download the dataset images.

## 3. Software Requirements

### 3.1 Required software

| Requirement | Purpose |
|---|---|
| Python 3.9 or newer | Run the validation script |
| Pillow | Verify and load image files |
| Git | Clone the project repository |
| unzip | Extract the dataset archive on Linux/WSL |
| Ubuntu, Linux, or WSL | Environment used for the documented commands |

Python 3.9 or newer is required because the validator uses `Path.is_relative_to()`.

### 3.2 Python dependencies

The validator uses Python standard-library modules for JSONL parsing, file handling, argument parsing, and reporting.

The only external Python package required is:

```text
Pillow
```

Pillow is used to verify and load the image files.

No OCR engine, GPU, deep-learning framework, or model checkpoint is required to run this structural validation script.

## 4. Environment Setup

The following instructions use Ubuntu or Ubuntu under Windows Subsystem for Linux (WSL).

### Step 1: Install system packages

Open the Ubuntu terminal and run:

```bash
sudo apt update
sudo apt install -y git python3 python3-venv unzip
```

These packages provide Git, Python, virtual-environment support, and archive extraction.

### Step 2: Clone the repository

```bash
git clone https://github.com/Sritama401/bengali-newspaper-ocr.git
```

Enter the project directory:

```bash
cd bengali-newspaper-ocr
```

Switch to the main branch:

```bash
git checkout main
```

### Step 3: Verify Python

```bash
python3 --version
```

The version should be Python 3.9 or newer.

### Step 4: Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

A virtual environment keeps the project's Python dependency separate from the system Python installation.

### Step 5: Install Pillow

```bash
python -m pip install --upgrade pip
python -m pip install Pillow
```

### Step 6: Verify Pillow

```bash
python -c "import PIL; print('Pillow version:', PIL.__version__)"
```

A successful installation displays the installed Pillow version.

## 5. Obtain and Extract the Dataset

### Step 1: Obtain the archive

Obtain the Cycle 1 dataset ZIP archive from the project owner or the designated shared storage location.

The archive is separate from the GitHub repository.

### Step 2: Inspect the archive

Replace the example path with the actual location of the downloaded ZIP file:

```bash
unzip -l /path/to/Bengali_OCR_Dataset_Cycle1.zip | head -30
```

This displays the beginning of the archive listing so that its directory structure can be checked before extraction.

### Step 3: Extract the archive

For example:

```bash
mkdir -p ~/ocr_data
unzip /path/to/Bengali_OCR_Dataset_Cycle1.zip -d ~/ocr_data
```

The extracted directory may be nested depending on the archive structure.

Locate the collection directories:

```bash
find ~/ocr_data -maxdepth 4 -type d \
  \( -name manual_reference -o -name model_assisted \)
```

Identify the parent directory that directly contains both `manual_reference` and `model_assisted`.

That parent directory is the dataset root.

### Step 4: Check the metadata files

Replace the example dataset path with the actual dataset root:

```bash
find /path/to/Bengali_OCR_Dataset_Cycle1 -maxdepth 2 -type f \
  \( -name 'dataset.jsonl' -o -name 'rejected.jsonl' \
  -o -name 'conflicts.jsonl' \) -print
```

Both collections should contain all three JSONL files. Their `crops/` directories should also be present.

## 6. Run the Dataset Validator

The validation script is located at:

```text
scripts/validate_dataset.py
```

It supports two execution modes.

### Mode A: Default dataset location

If the extracted dataset is placed at:

```text
deliverables/Bengali_OCR_Dataset_Cycle1/
```

inside the repository, run:

```bash
python3 scripts/validate_dataset.py
```

The script uses this location by default.

### Mode B: Custom dataset location

If the dataset is stored elsewhere, supply its path using `--dataset-root`:

```bash
python3 scripts/validate_dataset.py \
  --dataset-root /path/to/Bengali_OCR_Dataset_Cycle1
```

Replace the example path with the actual location on the computer running the validation.

### Check available options

```bash
python3 scripts/validate_dataset.py --help
```

The available option is:

```text
--dataset-root DATASET_ROOT
    Path to the extracted Cycle 1 dataset folder
```

## 7. What the Validator Checks

| Check | What it verifies |
|---|---|
| JSONL parsing | Dataset, rejected, and conflict files can be parsed as JSONL |
| Required fields | Expected record fields are present |
| Data types | Fields have the expected basic Python data types |
| Empty text | Text fields are not empty or whitespace-only |
| Labels | Labels belong to the permitted set |
| Image existence | Referenced crop files exist inside the collection directory |
| Image readability | Pillow can verify and load image files |
| Bounding boxes | Coordinates are numeric and within the expected percentage range |
| Duplicate image paths | No repeated image paths within a collection |
| Duplicate page–region pairs | No repeated page and region identifiers within a collection |
| Provenance | Text-origin counts are reported |
| Verification status | Verification-status counts are reported |
| Label conflicts | Conflict flags and conflict-file entry counts are reported |
| Cross-collection overlap | Page–region pairs are compared between collections |

### Bounding-box convention

The dataset stores bounding-box coordinates as percentages of the original page dimensions.

The expected fields are:

```text
x
y
width
height
```

The validator checks that:

- `x` and `y` are not negative.
- `width` and `height` are positive.
- `x + width` does not exceed 100.
- `y + height` does not exceed 100.

These are numerical range checks. They do not confirm that a crop visually aligns with the intended text region.

## 8. Reference Results from 2 December 2026

The following results were obtained by running the committed validation script against the extracted Cycle 1 dataset.

### 8.1 Manual-reference collection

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

All 2,083 records have the verification status:

```text
not_independently_verified
```

The image check covered 2,083 files, with 1,915 distinct image dimensions.

### 8.2 Model-assisted collection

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

All 5,982 records have the verification status:

```text
not_independently_verified
```

The image check covered 5,982 files, with 4,083 distinct image dimensions.

### 8.3 Cross-collection check

| Metric | Result |
|---|---:|
| Manual-reference page–region pairs | 2,083 |
| Model-assisted page–region pairs | 5,982 |
| Pairs present in both collections | 0 |

No overlap was detected by the implemented comparison.

### 8.4 Overall result

The validator produced:

```text
FINAL RESULT: PASS
```

This means that all implemented structural and file-integrity checks passed.

## 9. Outstanding Conflict Requiring Human Review

One label conflict remains in the model-assisted collection.

| Field | Value |
|---|---|
| Page | `1946-04-17_page_002.jpg` |
| Region ID | `p1_r98` |
| Competing labels | `BodyText`, `Headline` |
| Stored primary label | `BodyText` |
| Conflict flag | `true` |

The conflict is recorded in:

```text
model_assisted/conflicts.jsonl
```

The record has been retained and flagged. The validator reports the conflict; it does not decide which label is correct.

A human reviewer should inspect the original page, crop, and annotation evidence before resolving it.

## 10. Troubleshooting

### Problem 1: Python cannot find the script

Example:

```text
python3: can't open file 'scripts/validate_dataset.py'
```

Possible causes:
- The terminal is not in the repository root.
- The repository has not been cloned correctly.

Solution:

```bash
cd ~/bengali-newspaper-ocr
ls scripts/validate_dataset.py
```

Then run the validator again.

### Problem 2: Pillow is missing

Example:

```text
ModuleNotFoundError: No module named 'PIL'
```

Solution:

```bash
source .venv/bin/activate
python -m pip install Pillow
```

### Problem 3: Dataset directory not found

Example:

```text
ERROR: Dataset directory not found
```

Possible causes:
- The ZIP archive was not extracted.
- The supplied path is incorrect.
- The dataset root is one directory deeper than expected.

Solution:

```bash
find ~/ocr_data -maxdepth 4 -type d \
  \( -name manual_reference -o -name model_assisted \)
```

Then supply the parent directory containing both collections:

```bash
python3 scripts/validate_dataset.py \
  --dataset-root /correct/path/to/Bengali_OCR_Dataset_Cycle1
```

### Problem 4: Missing image files

Possible causes:
- The archive was extracted incompletely.
- The crop directory was moved or renamed.
- The dataset path does not match the JSONL image paths.

Solution:
- Check that both `crops/` directories exist.
- Check that the referenced crop files are present.
- Re-extract the original archive if necessary.

### Problem 5: Permission errors

Check the permissions of the repository and extracted dataset.

The validator needs permission to read the JSONL files and image files. It does not need write access to the dataset.

## 11. Important Limitations

The validation script is a structural and file-integrity checker, not a transcription-quality evaluation system.

A successful result does not establish:

1. That the Bengali text is correctly transcribed.
2. That the text matches the original newspaper image.
3. That the crop visually aligns with the intended region.
4. That the semantic labels are correct.
5. That the records have been independently verified by human reviewers.
6. That a final OCR model has been trained or evaluated.

The validator does not perform OCR, language-model inference, or automatic correction of Bengali text.

The outstanding label conflict requires human review.

## 12. Current Project Status and Remaining Work

| Project activity | Status |
|---|---|
| Initial dataset inspection | Completed |
| OCR engine experiments | Completed as experiments |
| Cycle 1 dataset preparation | Completed |
| Unicode normalization analysis | Completed |
| Structural and file-integrity QA | Passed |
| Independent transcription verification | Pending |
| Human review of outstanding label conflict | Pending |
| Final OCR model training | Not started |
| Final OCR model evaluation | Not started |

The current dataset should therefore be described as a prepared dataset that has passed the implemented structural checks, not as a fully verified OCR ground-truth dataset.

## 13. Reproducibility Checklist

A reviewer should be able to complete the following steps:

- [ ] Clone the GitHub repository.
- [ ] Check out the `main` branch.
- [ ] Confirm Python 3.9 or newer.
- [ ] Create and activate a virtual environment.
- [ ] Install Pillow.
- [ ] Obtain the Cycle 1 dataset archive separately.
- [ ] Extract the archive.
- [ ] Confirm both collection directories and their metadata files exist.
- [ ] Run `scripts/validate_dataset.py`.
- [ ] Check that the final result is `PASS`.
- [ ] Review the outstanding model-assisted label conflict.
- [ ] Read the dataset validation report and its limitations.

## 14. Related Documentation

The following project documents provide additional details:

- `README.md` — project overview and research documentation.
- `E0_data_summary/summary.md` — initial dataset inspection.
- `E1_ocr_engines/summary.md` — OCR engine experiment.
- `E1b_gemini_scale/summary.md` — Gemini feasibility experiment.
- `E2_unicode_normalization/README.md` — Unicode normalization experiment.
- `E2_unicode_normalization/report.md` — normalization results.
- `reports/quality_control/normalization_report.md` — normalization quality-control report.
- `reports/quality_control/dataset_validation_report.md` — Cycle 1 structural validation results.
- `scripts/validate_dataset.py` — reproducible validation implementation.

---

## Final Handover Statement

The Bengali Historical Newspaper OCR project has completed its first dataset-preparation cycle, producing 8,065 image–text records across two collections.

The extracted dataset passed the structural and file-integrity checks implemented in the committed validation script. The validation process is reproducible using the commands and requirements documented in this guide.

Independent transcription verification, human resolution of the outstanding label conflict, and final OCR model training and evaluation remain future project activities.




