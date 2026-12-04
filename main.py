"""Track VPN licence use against purchased licences per group, from a CSV.

Usage: python3 main.py sample-licenses.csv
The CSV holds: group, licenses_purchased, licenses_used. Use is used /
purchased as a whole percent. A group is OVER when it uses more licences
than purchased, NEAR LIMIT at 90% or more, otherwise OK. Groups are
listed highest use first. Groups with zero purchased licences are
reported and skipped.
"""
import argparse
import csv
import sys

NEAR_LIMIT_PERCENT = 90


def load_groups(path):
    groups = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                purchased = int(row["licenses_purchased"])
                used = int(row["licenses_used"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            if purchased <= 0:
                skipped += 1
                continue
            groups.append({
                "group": row["group"], "purchased": purchased, "used": used,
                "percent": round(100 * used / purchased),
            })
    return groups, skipped


def status(percent):
    if percent > 100:
        return "OVER"
    if percent >= NEAR_LIMIT_PERCENT:
        return "NEAR LIMIT"
    return "OK"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="licences CSV file")
    args = parser.parse_args(argv)
    groups, skipped = load_groups(args.path)
    print(f"VPN licence use: {len(groups)} groups")
    for group in sorted(groups, key=lambda g: (-g["percent"], g["group"])):
        print(f"{group['group']}: {group['used']} of {group['purchased']} licences used "
              f"({group['percent']}%) - {status(group['percent'])}")
    counts = {v: sum(1 for g in groups if status(g["percent"]) == v)
              for v in ("OVER", "NEAR LIMIT", "OK")}
    print(f"{counts['OVER']} over, {counts['NEAR LIMIT']} near limit, "
          f"{counts['OK']} OK.")
    if skipped:
        print(f"Skipped {skipped} row(s) with unreadable or zero licence counts.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
