"""Validate UTF-8 CSV text or rectangular rows against FormatGrove v1 profiles."""
import calendar
import csv
import io
import math
import re

_LABELS = dict(required="Required", unique="Unique", integer="Whole number",
               number="Number", range="Number in range", date="ISO date",
               email="Email format", oneOf="Allowed values", length="Text length",
               trim="No edge spaces")
_SPACE = "\t\n\v\f\r \xa0\u1680\u2028\u2029\u202f\u205f\u3000\ufeff" + "".join(map(chr, range(8192, 8203)))
_NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)")
_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s.]+")


def _units(value):
    return len(value.encode("utf-16-le")) // 2


def _numeric(value):
    return bool(_NUMBER.fullmatch(value)) and math.isfinite(float(value))


def _date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return False
    y, m, d = map(int, value.split("-"))
    return 1 <= m <= 12 and 1 <= d <= calendar.monthrange(y, m)[1]


def _rules(profile):
    if not isinstance(profile, dict) or profile.get("version") != 1 or isinstance(profile["version"], bool):
        raise ValueError("Expected version 1 rules")
    name, rules = profile.get("name"), profile.get("rules")
    if not isinstance(name, str) or not name.strip(_SPACE) or _units(name) > 64:
        raise ValueError("Invalid rule set name")
    if not isinstance(rules, list) or not 1 <= len(rules) <= 30:
        raise ValueError("Expected 1 to 30 rules")
    for rule in rules:
        if not isinstance(rule, dict):
            raise ValueError("Invalid rule")
        column, kind, arg = rule.get("column"), rule.get("type"), rule.get("arg", "")
        if not isinstance(column, str) or not column.strip(_SPACE) or _units(column) > 160:
            raise ValueError("Invalid column")
        if not isinstance(kind, str) or kind not in _LABELS or not isinstance(arg, str) or _units(arg) > 500:
            raise ValueError("Invalid rule type or argument")
        choices = [s.strip(_SPACE) for s in arg.split(",")]
        if kind in ("length", "range"):
            if len(choices) != 2 or not all(map(_numeric, choices)):
                raise ValueError("Expected two bounds")
            low, high = map(float, choices)
            if low > high or (kind == "length" and
                              (low < 0 or high > 2**53-1 or not low.is_integer() or not high.is_integer())):
                raise ValueError("Invalid bounds")
            choices = (low, high)
        elif kind == "oneOf":
            if not all(choices):
                raise ValueError("Expected nonempty choices")
            choices = set(choices)
        elif arg:
            raise ValueError("Unexpected rule argument")
        yield column, kind, choices


def _matches(raw, kind, options, seen):
    v = raw.strip(_SPACE)
    if kind == "trim":
        return raw == v
    if not v:
        return kind != "required"
    if kind == "unique":
        if v in seen:
            return False
        seen.add(v)
    if kind == "integer":
        return bool(re.fullmatch(r"[+-]?[0-9]+", v))
    if kind == "number":
        return _numeric(v)
    if kind == "range":
        return _numeric(v) and options[0] <= float(v) <= options[1]
    if kind == "length":
        return options[0] <= len(v) <= options[1]
    if kind == "date":
        return _date(v)
    if kind == "email":
        return _units(v) <= 254 and bool(_EMAIL.fullmatch(v)) and not any(c in _SPACE for c in v)
    if kind == "oneOf":
        return v in options
    return True


def validate_rows(rows, profile):
    """Return counts and one-based [rule, row] locations. Include the header."""
    if not isinstance(rows, (list, tuple)) or not 2 <= len(rows) <= 10001:
        raise ValueError("Expected a header and 1 to 10000 records")
    head = rows[0]
    if not isinstance(head, (list, tuple)) or not 1 <= len(head) <= 100 or (len(rows)-1)*len(head) > 100000:
        raise ValueError("Invalid table dimensions")
    for row in rows:
        if not isinstance(row, (list, tuple)) or len(row) != len(head) or not all(isinstance(c, str) for c in row):
            raise ValueError("Expected rectangular string rows")
    summary, details, flagged = [], [], set()
    for n, (column, kind, options) in enumerate(_rules(profile), 1):
        issue, failures = "", 0
        if head.count(column) != 1:
            issue = "Ambiguous column" if column in head else "Missing column"
        else:
            index, seen = head.index(column), set()
            for pos, row in enumerate(rows[1:], 2):
                if not _matches(row[index], kind, options, seen):
                    failures += 1
                    details.append([n, pos])
                    flagged.add(pos)
        summary.append(dict(rule=n, check=_LABELS[kind], issue=issue, failures=failures))
    status = "Blocked" if any(r["issue"] for r in summary) else "Failed" if flagged else "Passed"
    return dict(status=status, records=len(rows)-1, flagged=len(flagged), summary=summary, details=details)


def validate_csv(text, profile, delimiter=","):
    """Read comma-separated text, or pass a tab for TSV."""
    if delimiter not in (",", "\t") or not isinstance(text, str) or len(text.encode()) > 5000000:
        raise ValueError("Check delimiter and 5 MB limit")
    rows = []
    try:
        for row in csv.reader(io.StringIO(text.removeprefix("\ufeff"), newline=""), delimiter=delimiter, strict=True):
            if len(rows) > 10000 or len(row) > 100:
                raise ValueError("Table exceeds limits")
            if row in ([], [""]):
                row = [""] * (len(rows[0]) if rows else 1)
            rows.append(row)
    except csv.Error as exc:
        raise ValueError("Malformed or oversized CSV field") from exc
    return validate_rows(rows, profile)
