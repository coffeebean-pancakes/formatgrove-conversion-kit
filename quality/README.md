# FormatGrove developer suite

Run the same version 1 checks with JavaScript, Python or GitHub Actions. Data stays on the computer or CI runner that runs the check. No FormatGrove API token, tracking or network request is needed by the validator.

## Run the examples

Start in this quality folder. Node 18+ runs the bundled CLI directly. For Python 3.9+, install the wheel from [the downloads page](https://formatgrove.com/developer-integrations) or install the source with `python -m pip install ./python` inside a virtual environment.

```sh
node js/cli.cjs examples/inventory.csv examples/inventory.json
python -m formatgrove_quality examples/issues.csv examples/inventory.json
```

The first returns Passed. The second deliberately exits 1. Two records fail three checks. Row 3 repeats the SKU and has a negative quantity. Row 4 is missing its quantity. Run `python tests/check.py` with both runtimes installed to compare reports.

[JavaScript API](js/README.md) · [Python API](python/README.md) · [Export your own rules](https://formatgrove.com/data-quality-toolkit)

## GitHub Actions

Copy the contents of [examples/check.yml](examples/check.yml) into .github/workflows/check.yml in your project. Commit inventory.csv and inventory.json at the repository root or change the two paths. The example uses a release tag. For reproducible runs pin the Action to its reviewed commit SHA. Run checks only on files you are comfortable placing on the runner.

The action accepts workspace-relative data and rules paths. It exposes status, records and flagged as step outputs. It emits counts only. Set fail-on-issues to the quoted string 'false' to report row errors without stopping the job. Missing or ambiguous columns, invalid input and invalid settings still fail the step. The action neither installs packages nor uploads a report.

## Reading reports

Both CLIs emit JSON to stdout. Exit 0 means Passed, 1 means Failed, 2 means Blocked or invalid input. Invalid input produces a diagnostic on stderr. Each details pair is [rule number, row number], starting at 1 with the header as row 1. Counts refer to logical records even when a quoted field spans lines. Keep the rules with the report. Reports omit cell values, column names and file paths.

## Rule reference

Use a version 1 JSON object with a name and 1–30 rules. Each rule has column, type and optional arg strings. Column names match exactly. A missing or repeated target column blocks a pass. Blank cells skip value checks except required and trim. Values are trimmed for comparison. Checks are case sensitive.

| Type | Behavior |
|---|---|
| required | Reject blank values |
| unique | Flag occurrences after the first |
| integer | Signed or unsigned decimal digits |
| number | Decimal notation without exponents |
| range | Inclusive numeric bounds such as "0,100" |
| length | Inclusive Unicode code point counts such as "1,12" |
| date | Calendar date in YYYY-MM-DD format |
| email | Basic address shape only |
| oneOf | Comma-separated choices such as "paid,pending" |
| trim | Flag surrounding whitespace |

Use UTF-8 comma CSV or tab TSV with a header and rectangular records. The CLI selects tabs for .tsv. Limits are 5 MB per data file, 128 KB per rules file, 100 columns, 10,000 data rows and 100,000 data cells. Python also honors its csv module field length limit. Avoid malformed quoting and mixed line endings because the parsers may interpret them differently. Range bounds use floating point. Keep long IDs as strings. Row APIs expect strings including headers. Both CLI packages install an executable named formatgrove-quality. Use a Python virtual environment or explicit runtime commands when using both.

## License

[MIT](LICENSE) covers the FormatGrove developer suite in this directory, including both packages, the Action and examples. The bundled Papa Parse code retains its own [MIT notice](js/NOTICE). This license does not extend to the rest of the repository or website.
