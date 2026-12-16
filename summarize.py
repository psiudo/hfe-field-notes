"""Count complete runs and conditions with three wrong outcomes."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
import re

DATA = Path(__file__).with_name("runs.csv")
HEADER = ["run_id", "condition_id", "model", "status"]
MODELS = {"A", "B", "C"}
STATUSES = {"correct", "wrong", "excluded"}
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}")


def summarize(stream):
    """Validate the long table, then count runs and distinct conditions."""
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != HEADER:
        raise ValueError("Expected the header " + ",".join(HEADER))

    conditions = {}
    outcomes = defaultdict(dict)
    for row in rows:
        if len(row) != 4:
            raise ValueError(f"Line {rows.line_num} needs four fields")
        run, condition, model, status = row
        if not (ID.fullmatch(run) and ID.fullmatch(condition)):
            raise ValueError(f"Invalid identifier on line {rows.line_num}")
        if model not in MODELS or status not in STATUSES:
            raise ValueError(f"Invalid model or status on line {rows.line_num}")
        if conditions.setdefault(run, condition) != condition:
            raise ValueError(f"Conflicting condition on line {rows.line_num}")
        if model in outcomes[run]:
            raise ValueError(f"Duplicate model in a run on line {rows.line_num}")
        outcomes[run][model] = status

    if not outcomes:
        raise ValueError("No runs found")
    complete = Counter()
    all_wrong = Counter()
    totals = Counter()
    for run, states in outcomes.items():
        if set(states) != MODELS:
            raise ValueError("Each run needs one row each for A, B and C")
        totals.update(states.values())
        if "excluded" in states.values():
            continue
        condition = conditions[run]
        complete[condition] += 1
        if all(status == "wrong" for status in states.values()):
            all_wrong[condition] += 1

    return {
        "runs": len(outcomes),
        "conditions": len(set(conditions.values())),
        "correct": totals["correct"],
        "wrong": totals["wrong"],
        "excluded": totals["excluded"],
        "complete_runs": sum(complete.values()),
        "complete_conditions": len(complete),
        "repeated_complete_conditions": sum(n >= 2 for n in complete.values()),
        "all_wrong_runs": sum(all_wrong.values()),
        "all_wrong_conditions": len(all_wrong),
        "all_wrong_counts": sorted(all_wrong.values(), reverse=True),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, nargs="?", default=DATA)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            result = summarize(stream)
    except (ValueError, csv.Error, OSError) as exc:
        parser.error(str(exc))
    for label, value in result.items():
        print(f"{label.replace('_', ' ').capitalize():32} {value}")


if __name__ == "__main__":
    main()
