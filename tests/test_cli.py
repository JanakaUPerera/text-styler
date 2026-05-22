import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

from main import main


class CliTests(unittest.TestCase):
    def test_md_file_auto_saves_as_txt(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "post.md"
            output_path = Path(temp_dir) / "post.txt"
            input_path.write_text("**Hello**", encoding="utf-8")

            stdout = StringIO()
            stderr = StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                exit_code = main(["--file", str(input_path)])

            self.assertEqual(exit_code, 0)
            self.assertEqual(output_path.read_text(encoding="utf-8"), "\U0001d5db\U0001d5f2\U0001d5f9\U0001d5f9\U0001d5fc")
            self.assertIn(f"saved: {output_path}", stderr.getvalue())

    def test_txt_file_auto_saves_without_overwriting_source(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "post.txt"
            output_path = Path(temp_dir) / "post.converted.txt"
            input_path.write_text("**Hello**", encoding="utf-8")

            with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                exit_code = main(["--file", str(input_path)])

            self.assertEqual(exit_code, 0)
            self.assertEqual(input_path.read_text(encoding="utf-8"), "**Hello**")
            self.assertEqual(output_path.read_text(encoding="utf-8"), "\U0001d5db\U0001d5f2\U0001d5f9\U0001d5f9\U0001d5fc")

    def test_reads_txt_file_and_saves_txt_output(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.txt"
            output_path = Path(temp_dir) / "converted.txt"
            input_path.write_text("**Hello**", encoding="utf-8")

            stdout = StringIO()
            with redirect_stdout(stdout), redirect_stderr(StringIO()):
                exit_code = main(["--file", str(input_path), "--output", str(output_path)])

            self.assertEqual(exit_code, 0)
            self.assertEqual(stdout.getvalue().strip(), "\U0001d5db\U0001d5f2\U0001d5f9\U0001d5f9\U0001d5fc")
            self.assertEqual(output_path.read_text(encoding="utf-8"), "\U0001d5db\U0001d5f2\U0001d5f9\U0001d5f9\U0001d5fc")

    def test_output_missing_directory_returns_error(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            missing_output = Path(temp_dir) / "missing" / "converted.txt"

            stderr = StringIO()
            with redirect_stderr(stderr):
                exit_code = main(["**Hello**", "--output", str(missing_output)])

            self.assertEqual(exit_code, 2)
            self.assertIn("Output directory does not exist", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
