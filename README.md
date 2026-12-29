# FormatGrove conversion test kit

Can a CSV importer keep `0012` intact, read a quoted comma and handle an embedded line break? Try eight small UTF-8 fixtures with expected JSON or CSV output. The checker runs locally using Python 3.9+ and its standard library.

## Validate a dataset

[Use the developer suite](quality/README.md) to run ten checks in JavaScript, Python or GitHub Actions. [Download the packages](https://formatgrove.com/developer-integrations) or try the included inventory rules and sample files.

## Practice without Python

[Try five spreadsheet exercises](practice/README.md) with the included CSV, JSON and Excel files. Compare two workbooks after the rows move, keep leading zeros and decide which duplicate to remove. [Download the printable worksheet and files](https://formatgrove.com/samples/spreadsheet-practice.zip) or [subscribe to the guide feed](https://formatgrove.com/guides.xml).

## Teach CSV in five minutes

[Open the CSV reading lab](https://formatgrove.com/csv-reading-lab?via=github) or [self-host the quiz](csv-lab/README.md). Four field observations cover quoted commas, multiline records, escaped quotes and empty counts. The folder includes a paper exercise and answer key.

## Run a check in under a minute

1. Open [the CSV input](fixtures/csv-to-json/input.csv) in raw view. Copy it into your converter or [CSV to JSON](https://formatgrove.com/csv-to-json).
2. Save the result as `actual.json` beside `check.py`.
3. Run the checker from this directory.

```sh
python3 check.py csv-to-json actual.json
```

A passing conversion prints `csv-to-json PASS`. Try replacing `"0012"` with `12` to see a mismatch. To try the checker without converting a file, run:

```sh
python3 check.py json-formatter fixtures/json-formatter/input.json
python3 -m unittest -v
```

## Choose a case

| Fixture | What to check |
|---|---|
| [CSV to JSON](fixtures/csv-to-json) | Quoted commas, leading zeros and Café |
| [Quoted newline](fixtures/quoted-newline) | A line break within one cell and escaped quotes |
| [Empty fields](fixtures/empty-fields) | Empty strings versus a quantity of zero |
| [JSON to CSV](fixtures/json-to-csv) | Nested field names and double quotes |
| [Formula-like text](fixtures/formula-text) | Leading apostrophes for text, negative numbers preserved |
| [XML to JSON](fixtures/xml-to-json) | Repeated siblings and attributes |
| [XML entities](fixtures/xml-entities) | Attribute plus text and an escaped ampersand |
| [JSON formatting](fixtures/json-formatter) | UTF-8, an empty array and null |

These examples describe FormatGrove's default conventions. Other converters may intentionally use different mappings. CSV inputs use a header row. JSON comparisons ignore key order and whitespace but distinguish types. CSV comparisons use parsed rows and preserve header order. Use `--exact` for byte-level checks, including formatting, newlines and the byte order mark. Exit codes are 0 for a match, 1 for a mismatch and 2 for unreadable or invalid output.

## Learn and integrate

- [Why one CSV record can occupy two lines](docs/csv-records.md)
- [How to keep XML attributes and repeated elements](docs/xml-mapping.md)
- [Add a converter to documentation](docs/embed.md)

All records are fictional. You may reuse these sample inputs and expected outputs in your tests. Please use invented data if reporting a problem. No data or credentials are needed to run the checker.
