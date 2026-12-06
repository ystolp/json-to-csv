from pathlib import Path

import pandas as pd


def convert(input_path: str, output_path: str) -> None:
    src = Path(input_path)
    dst = Path(output_path)
    df = pd.read_json(src)
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Expected JSON to parse into a pandas DataFrame")
    df.to_csv(dst, index=False)
