"""Compare local converter output with the bundled fixtures. Python 3.9+."""
import argparse
import csv
import io
import json
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent / 'fixtures'


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def invalid_number(_):
    raise ValueError('invalid JSON number')


def normalized(raw, fmt):
    text = raw.decode('utf-8-sig')
    if fmt == '.json':
        obj = json.loads(text, object_pairs_hook=unique, parse_constant=invalid_number)
        return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False)
    return list(csv.reader(io.StringIO(text, newline=''), strict=True))


def compare(expected, actual, exact=False):
    left = normalized(expected.read_bytes(), expected.suffix)
    right = normalized(actual.read_bytes(), expected.suffix)
    if exact:
        return expected.read_bytes() == actual.read_bytes()
    return left == right


def main():
    cases = {p.name: next(p.glob('expected.*')) for p in sorted(FIXTURES.iterdir()) if p.is_dir()}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', nargs='?', choices=cases)
    parser.add_argument('output', nargs='?', type=Path)
    parser.add_argument('--exact', action='store_true', help='require identical bytes')
    args = parser.parse_args()
    if not args.case:
        for name, expected in cases.items():
            print(name, '→', expected.suffix[1:].upper())
        return 0
    if args.output is None:
        parser.error('provide an output file')
    try:
        match = compare(cases[args.case], args.output, args.exact)
    except (OSError, ValueError, csv.Error, RecursionError) as error:
        print('Cannot read or parse output:', type(error).__name__)
        return 2
    print(args.case, 'PASS' if match else 'MISMATCH')
    return 0 if match else 1


if __name__ == '__main__':
    raise SystemExit(main())
