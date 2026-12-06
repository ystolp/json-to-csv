import argparse
import sys
import json
from pathlib import Path

import pandas as pd


def convert(input_path: str, output_path: str) -> None:
    src = Path(input_path)
    dst = Path(output_path)
    raw_data = json.loads(src.read_text(encoding="utf-8"))
    df = pd.json_normalize(raw_data)
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Expected JSON to parse into a pandas DataFrame")
    df.to_csv(dst, index=False)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="json-to-csv",
        description="Convert a JSON file into a CSV file.",
    )
    parser.add_argument("input_path", help="Path to the input JSON file")
    parser.add_argument("output_path", help="Path to the output CSV file")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not Path(args.input_path).is_file():
        print(f"Error: input file not found: {args.input_path}", file=sys.stderr)
        return 1

    try:
        convert(args.input_path, args.output_path)
    except (ValueError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Converted {args.input_path} -> {args.output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
