#!/usr/bin/env python3
"""Read-only structural validation for Bengali OCR Cycle 1."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from PIL import Image

COLLECTIONS = ("manual_reference", "model_assisted")
ALLOWED_LABELS = {"BodyText", "Headline", "Subtitle", "Caption"}

REQUIRED_FIELDS = {
    "image", "text", "page", "region_id", "label", "labels",
    "label_conflict", "annotation_ids", "bbox",
    "text_origin", "verification_status",
}


def read_jsonl(path):
    records = []
    errors = []

    if not path.exists():
        return records, [f"Missing file: {path}"]

    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as error:
                errors.append(f"{path.name}, line {line_number}: {error}")

    return records, errors


def validate_collection(root, name):
    folder = root / name
    dataset_path = folder / "dataset.jsonl"
    rejected_path = folder / "rejected.jsonl"
    conflicts_path = folder / "conflicts.jsonl"

    records, json_errors = read_jsonl(dataset_path)
    rejected, rejected_errors = read_jsonl(rejected_path)
    conflicts, conflict_errors = read_jsonl(conflicts_path)

    errors = json_errors + rejected_errors + conflict_errors
    warnings = []

    missing_images = []
    unreadable_images = []
    invalid_schema = []
    empty_text = []
    invalid_labels = []
    invalid_boxes = []
    duplicate_paths = []
    duplicate_regions = []

    seen_paths = set()
    seen_regions = set()
    region_pairs = set()
    origins = Counter()
    statuses = Counter()
    labels_count = Counter()
    dimensions = Counter()
    conflict_flags = 0

    for index, record in enumerate(records, 1):
        if not isinstance(record, dict):
            invalid_schema.append(f"Record {index}: not a JSON object")
            continue

        missing_fields = REQUIRED_FIELDS - record.keys()
        if missing_fields:
            invalid_schema.append(
                f"Record {index}: missing fields {sorted(missing_fields)}"
            )

        expected_types = {
            "image": str, "text": str, "page": str,
            "region_id": str, "label": str, "labels": list,
            "label_conflict": bool, "annotation_ids": list,
            "bbox": dict, "text_origin": str,
            "verification_status": str,
        }

        for field, expected in expected_types.items():
            if field in record and not isinstance(record[field], expected):
                invalid_schema.append(
                    f"Record {index}: {field} should be {expected.__name__}"
                )

        text = record.get("text")
        if isinstance(text, str) and not text.strip():
            empty_text.append(index)

        label = record.get("label")
        record_labels = record.get("labels")

        if isinstance(label, str):
            labels_count[label] += 1
            if label not in ALLOWED_LABELS:
                invalid_labels.append(f"Record {index}: {label}")

        if isinstance(record_labels, list):
            if not record_labels or not set(record_labels).issubset(ALLOWED_LABELS):
                invalid_labels.append(
                    f"Record {index}: invalid labels {record_labels}"
                )

        if record.get("label_conflict") is True:
            conflict_flags += 1

        if isinstance(record.get("text_origin"), str):
            origins[record["text_origin"]] += 1

        if isinstance(record.get("verification_status"), str):
            statuses[record["verification_status"]] += 1

        bbox = record.get("bbox")
        if isinstance(bbox, dict):
            keys = ("x", "y", "width", "height")
            try:
                values = [float(bbox[key]) for key in keys]
                x, y, width, height = values

                if (
                    x < 0 or y < 0 or width <= 0 or height <= 0
                    or x + width > 100 or y + height > 100
                ):
                    invalid_boxes.append(index)
            except (KeyError, TypeError, ValueError):
                invalid_boxes.append(index)

        image_path = record.get("image")
        if isinstance(image_path, str):
            if image_path in seen_paths:
                duplicate_paths.append(image_path)
            seen_paths.add(image_path)

            resolved = (folder / image_path).resolve()
            if not resolved.is_relative_to(folder.resolve()):
                missing_images.append(image_path)
            elif not resolved.is_file():
                missing_images.append(image_path)
            else:
                try:
                    with Image.open(resolved) as image:
                        image.verify()
                    with Image.open(resolved) as image:
                        image.load()
                        dimensions[image.size] += 1
                except Exception as error:
                    unreadable_images.append(
                        f"{image_path}: {error}"
                    )

        page = record.get("page")
        region_id = record.get("region_id")
        if isinstance(page, str) and isinstance(region_id, str):
            pair = (page, region_id)
            region_pairs.add(pair)
            if pair in seen_regions:
                duplicate_regions.append(pair)
            seen_regions.add(pair)

    print(f"\n{'=' * 65}")
    print(f"COLLECTION: {name}")
    print(f"{'=' * 65}")
    print("Dataset records:", len(records))
    print("Rejected records:", len(rejected))
    print("Conflict file entries:", len(conflicts))
    print("Label-conflict flags:", conflict_flags)
    print("Label counts:", dict(labels_count))
    print("Text origins:", dict(origins))
    print("Verification statuses:", dict(statuses))
    print("Distinct image dimensions:", len(dimensions))
    print("Images checked:", sum(dimensions.values()))

    checks = {
        "JSONL parsing errors": json_errors,
        "Rejected/conflict JSONL errors": rejected_errors + conflict_errors,
        "Schema/type problems": invalid_schema,
        "Empty text": empty_text,
        "Invalid labels": invalid_labels,
        "Missing images": missing_images,
        "Unreadable images": unreadable_images,
        "Invalid bounding boxes": invalid_boxes,
        "Duplicate image paths": duplicate_paths,
        "Duplicate page-region pairs": duplicate_regions,
    }

    failed = False
    for description, problems in checks.items():
        status = "PASS" if not problems else "FAIL"
        print(f"{status}: {description} ({len(problems)})")
        if problems:
            failed = True
            for problem in problems[:5]:
                print("  ", problem)

    if conflict_flags != len(conflicts):
        warnings.append(
            "Conflict flags in dataset do not equal conflict-file entries"
        )

    for warning in warnings:
        print("WARNING:", warning)

    return failed, region_pairs


def main():
    parser = argparse.ArgumentParser(
        description="Read-only QA for Bengali OCR Cycle 1 dataset"
    )
    parser.add_argument(
        "--dataset-root",
        default="deliverables/Bengali_OCR_Dataset_Cycle1",
        help="Path to the extracted Cycle 1 dataset folder",
    )
    args = parser.parse_args()

    root = Path(args.dataset_root).resolve()
    if not root.is_dir():
        print("ERROR: Dataset directory not found:", root)
        return 2

    all_failed = False
    collection_regions = {}

    for name in COLLECTIONS:
        if not (root / name).is_dir():
            print(f"ERROR: Missing collection directory: {name}")
            all_failed = True
            continue

        failed, pairs = validate_collection(root, name)
        all_failed = all_failed or failed
        collection_regions[name] = pairs

    if len(collection_regions) == 2:
        overlap = (
            collection_regions["manual_reference"]
            & collection_regions["model_assisted"]
        )
        print("\nCROSS-COLLECTION CHECK")
        print("Page-region pairs in both collections:", len(overlap))
        print("PASS" if not overlap else "FAIL: overlapping regions found")
        if overlap:
            all_failed = True
            for pair in sorted(overlap)[:5]:
                print("  ", pair)

    print("\nFINAL RESULT:", "FAIL" if all_failed else "PASS")
    return 1 if all_failed else 0


if __name__ == "__main__":
    sys.exit(main())
