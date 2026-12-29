"""Command line entry point."""
import json
import sys
from pathlib import Path
from . import validate_csv


def read(path, limit):
    if not path.is_file() or path.stat().st_size > limit:
        raise ValueError("Check file size")
    return path.read_bytes().decode("utf-8-sig")


def main():
    try:
        data, rules = map(Path, sys.argv[1:])
        report = validate_csv(read(data, 5000000), json.loads(read(rules, 128000)),
                              "\t" if data.suffix.lower() == ".tsv" else ",")
    except (OSError, ValueError, RecursionError):
        print("Usage: formatgrove-quality DATA.csv RULES.json. Check file sizes, encoding, headers and rules.", file=sys.stderr)
        return 2
    print(json.dumps(report))
    return {"Passed": 0, "Failed": 1, "Blocked": 2}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
