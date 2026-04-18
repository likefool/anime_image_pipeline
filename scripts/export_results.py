"""Export pipeline results to a JSON summary file.

Usage::

    python scripts/export_results.py --runs-dir data/runs --output results.json
"""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Export pipeline run results.")
    parser.add_argument("--runs-dir", default="data/runs", help="Directory containing run metadata JSON files.")
    parser.add_argument("--output", default="results.json", help="Path to the output JSON summary.")
    args = parser.parse_args()

    runs_dir = Path(args.runs_dir)
    records = []
    for run_file in sorted(runs_dir.glob("*.json")):
        records.append(json.loads(run_file.read_text(encoding="utf-8")))

    output_path = Path(args.output)
    output_path.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Exported {len(records)} records to {output_path}")


if __name__ == "__main__":
    main()
