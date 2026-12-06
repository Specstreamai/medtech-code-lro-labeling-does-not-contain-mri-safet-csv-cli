#!/usr/bin/env python3
"""Zero dependency CLI to inspect the FDA LRO Labeling does not contain MRI Safety Information Products 50 row sample CSV."""
import argparse
import csv
import json
import pathlib

DATA = pathlib.Path(__file__).resolve().parent / "sample_50.csv"
FULL_DATASET_URL = "https://specstream.ai/data/medical-device-lists/code-lro-labeling-does-not-contain-mri-safety-gudid-devices"


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect FDA LRO Labeling does not contain MRI Safety Information Products sample rows.")
    parser.add_argument("--search", default="", help="Case insensitive substring filter")
    parser.add_argument("--limit", type=int, default=10, help="Max rows to print")
    parser.add_argument("--json", action="store_true", help="Output JSON array")
    args = parser.parse_args()

    q = args.search.strip().lower()
    rows = []
    with DATA.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if not q or any(q in (v or "").lower() for v in row.values()):
                rows.append(row)
            if len(rows) >= args.limit:
                break

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        for r in rows:
            print(" | ".join(f"{k}: {v}" for k, v in list(r.items())[:4]))
        print(f"\nShowing {len(rows)} sample rows. Full 183,855 row CSV: {FULL_DATASET_URL}")


if __name__ == "__main__":
    main()
