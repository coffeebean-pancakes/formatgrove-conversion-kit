# One row, two lines

A shipping note can contain a line break. Counting lines in a file will then give you the wrong number of records. Try the [quoted newline fixture](../fixtures/quoted-newline/input.csv).

```csv
id,notes
007,"First line
Second line"
008,"Say ""hello"""
```

There are four physical lines, including the header, and two data records. Splitting on newline would split the first note in half. Splitting on commas would also break a value such as `"Tote, blue"`.

Use a CSV reader and keep identifiers as text. This example normalizes embedded line breaks to LF for comparison with a browser text area.

```python
import csv
import json
from pathlib import Path

source = Path("fixtures/quoted-newline/input.csv")
with source.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 2
assert rows[0]["id"] == "007"
rows[0]["notes"] = rows[0]["notes"].replace("\r\n", "\n")
assert rows[1]["notes"] == 'Say "hello"'
Path("actual.json").write_text(json.dumps(rows), encoding="utf-8")
```

Run `python3 check.py quoted-newline actual.json`. Then test the [empty fields sample](../fixtures/empty-fields) with the same reader. The quantity `"0"` and the empty string have different meanings. Decide how your application handles missing values before converting quantities to numbers.
