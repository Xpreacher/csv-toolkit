import io
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout

from csv_tidy import read_table, tidy_table
from csv_tidy.cli import main


class TableTests(unittest.TestCase):
    def test_quoted_fields_and_deduplication(self):
        rows = read_table(io.StringIO(' name ,city\n Ada ,"New York, NY"\nAda,"New York, NY"\n'))
        self.assertEqual(tidy_table(rows, deduplicate=True), [["name", "city"], ["Ada", "New York, NY"]])

    def test_invalid_tables(self):
        for data in ("", "a, a\n1,2\n", "a,b\n1\n", ",b\n1,2\n"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                read_table(io.StringIO(data))

    def test_cli_preserves_existing_output(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.csv"
            output = Path(folder) / "output.csv"
            source.write_text("a,b\n1,2\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(main(["clean", str(source), str(output)]), 0)
                before = output.read_bytes()
                self.assertEqual(main(["clean", str(source), str(output)]), 1)
            self.assertEqual(output.read_bytes(), before)
