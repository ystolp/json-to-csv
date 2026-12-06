import tempfile
import unittest
import json
from pathlib import Path

import pandas as pd

from json_to_csv.convertor import convert


class MyTestCase(unittest.TestCase):
    def test_convert_writes_expected_csv(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            input_json = tmp / "sample.json"
            output_csv = tmp / "sample.csv"

            # Sample JSON records
            input_json.write_text(
                '[{"name": "Alice", "age": 20}, {"name": "Bob", "age": 22}]',
                encoding="utf-8",
            )

            # Calling convert()
            convert(str(input_json), str(output_csv))

            # Verifying output file and CSV contents
            self.assertTrue(output_csv.exists())

            df = pd.read_csv(output_csv)
            self.assertIsInstance(df, pd.DataFrame)
            assert isinstance(df, pd.DataFrame)

            self.assertEqual(list(df.columns), ["name", "age"])
            self.assertEqual(len(df), 2)
            self.assertEqual(df.loc[0, "name"], "Alice")
            self.assertEqual(df.loc[1, "age"], 22)

    def test_convert_flattens_nested_json(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            input_json = tmp / "nested.json"
            output_csv = tmp / "nested.csv"

            # Sample nested JSON records
            input_json.write_text(
                json.dumps([
                    {"name": "Alice", "address": {"city": "Tel Aviv", "zip": "6997801"}},
                    {"name": "Bob", "address": {"city": "Netanya", "zip": "4226204"}},
                ]),
                encoding="utf-8",
            )

            # Calling convert()
            convert(str(input_json), str(output_csv))

            # Verifying output file and CSV contents
            df = pd.read_csv(output_csv, dtype=str)
            self.assertIsInstance(df, pd.DataFrame)
            assert isinstance(df, pd.DataFrame)

            self.assertEqual(list(df.columns), ["name", "address.city", "address.zip"])
            self.assertEqual(df.loc[0, "address.city"], "Tel Aviv")
            self.assertEqual(df.loc[1, "address.zip"], "4226204")


if __name__ == '__main__':
    unittest.main()
