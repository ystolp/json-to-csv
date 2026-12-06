import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from json_to_csv.convertor import main


class TestCli(unittest.TestCase):
    def test_main_converts_valid_json_file(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            input_json = tmp / "sample.json"
            output_csv = tmp / "sample.csv"
            input_json.write_text(
                json.dumps([{"name": "Alice", "age": 20}, {"name": "Bob", "age": 22}]),
                encoding="utf-8",
            )

            stdout = io.StringIO()
            with patch("sys.stdout", stdout):
                exit_code = main([str(input_json), str(output_csv)])

            self.assertEqual(exit_code, 0)
            self.assertTrue(output_csv.exists())
            self.assertIn("Alice,20", output_csv.read_text(encoding="utf-8"))

    def test_main_returns_error_when_input_missing(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            missing_json = tmp / "missing.json"
            output_csv = tmp / "sample.csv"

            stderr = io.StringIO()
            with patch("sys.stderr", stderr):
                exit_code = main([str(missing_json), str(output_csv)])

            self.assertEqual(exit_code, 1)
            self.assertFalse(output_csv.exists())
            self.assertIn("input file not found", stderr.getvalue())

    def test_main_returns_error_on_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp = Path(tmp_dir)
            bad_json = tmp / "bad.json"
            output_csv = tmp / "sample.csv"
            bad_json.write_text("{invalid", encoding="utf-8")

            stderr = io.StringIO()
            with patch("sys.stderr", stderr):
                exit_code = main([str(bad_json), str(output_csv)])

            self.assertEqual(exit_code, 1)
            self.assertFalse(output_csv.exists())


if __name__ == "__main__":
    unittest.main()