import json
import tempfile
import unittest
from pathlib import Path

from check_consumer_compile import check_compile_commands


class CheckConsumerCompileTest(unittest.TestCase):
    def test_reads_command_and_arguments_entries(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "compile_commands.json"
            path.write_text(json.dumps([
                {"command": "clang++ -I/prefix/include main.cpp"},
                {"arguments": ["clang++", "-fsanitize=address", "main.cpp"]},
            ]))
            self.assertEqual(
                check_compile_commands(str(path), ("-fsanitize",)),
                ["clang++ -fsanitize=address main.cpp"],
            )

    def test_returns_no_violations_for_clean_consumer(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "compile_commands.json"
            path.write_text(json.dumps([
                {"command": "clang++ -I/prefix/include main.cpp"},
            ]))
            self.assertEqual(check_compile_commands(str(path), ("-fsanitize",)), [])


if __name__ == "__main__":
    unittest.main()
