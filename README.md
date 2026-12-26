# CSV Tidy Toolkit

A small Python CLI and library for checking CSV files, trimming whitespace, and optionally removing duplicate records. It uses the standard library at runtime.

## Install

From this directory, run `python -m pip install -e .` with Python 3.10 or newer.

## Usage

```text
csv-tidy check input.csv
csv-tidy clean input.csv cleaned.csv
csv-tidy clean input.csv unique.csv --deduplicate
```

The first record is treated as the header. Header names must be nonempty and unique after trimming. All records must have the same number of fields. Input must be UTF-8, with or without a BOM. Output is UTF-8. Existing output files are never overwritten. Files are loaded into memory, so this version is best suited to small and medium tables.

## Python API

```python
from csv_tidy import read_table, tidy_table

with open("input.csv", encoding="utf-8-sig", newline="") as stream:
    rows = read_table(stream)
cleaned = tidy_table(rows, deduplicate=True)
```

## Tests

After installing the package, run `python -m unittest discover -s tests`.

## Contributing

Bug reports and small improvements are welcome. Include a minimal CSV example when reporting a parsing problem, and run the tests before submitting a change.

## License

MIT. See `LICENSE`.
