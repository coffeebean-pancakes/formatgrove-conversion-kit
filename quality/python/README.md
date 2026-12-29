# FormatGrove Quality for Python

Install the downloaded wheel with `python -m pip install ./formatgrove_quality-1.0.0-py3-none-any.whl`. Requires Python 3.9+ and has no third-party runtime dependencies.

```python
from formatgrove_quality import validate_csv, validate_rows
profile = {"version": 1, "name": "Codes", "rules": [{"column": "sku", "type": "unique"}]}
print(validate_csv("sku\n001\n001", profile)["details"])  # [[1, 3]]
print(validate_rows([["sku"], ["001"]], profile)["status"])  # Passed
```

Use a tab delimiter for TSV. The CLI takes a data path followed by a rules path. [Full guide](https://formatgrove.com/developer-integrations).
