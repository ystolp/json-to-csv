# json-to-csv

A lightweight Python CLI utility that converts flat or nested JSON files into clean CSV files using `pandas`.

## Features

- **CLI interface:** Convert JSON files directly from the command line via `argparse`.
- **Nested JSON support:** Automatically flattens nested JSON objects into dot-separated columns (`address.city`, `address.zip`) using `pandas.json_normalize`.
- **Input validation & error handling:** Returns clear error messages and non-zero exit codes for missing files, malformed JSON, or empty/non-tabular payloads.
- **Automated quality checks:** Includes `unittest` test suites, `ruff` linting, and a GitHub Actions CI workflow triggered on pushes to `main`.

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions pipeline (restore, ruff lint, unittest)
├── json_to_csv/
│   ├── __init__.py
│   └── convertor.py        # Core conversion logic and CLI entry point
├── test/
│   ├── __init__.py
│   ├── test_cli.py         # CLI argument, exit-code, and error-handling tests
│   └── test_convertor.py   # Conversion and nested JSON flattening tests
└── requirements.txt        # Project dependencies (pandas, ruff)
