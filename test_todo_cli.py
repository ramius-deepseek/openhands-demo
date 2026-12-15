"""End-to-end CLI tests for todo.py (issue #3).

Each command runs as a separate main() invocation against the same JSON
file, mirroring how a user would run the CLI in separate processes.
"""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import todo


class CliOutputTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "todos.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = todo.main(["--file", str(self.path), *args])
        return code, out.getvalue(), err.getvalue()

    def test_add_prints_id_and_title(self):
        code, out, err = self.run_cli("add", "buy milk")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "Added #1: buy milk")
        self.assertEqual(err, "")

    def test_done_prints_confirmation(self):
        self.run_cli("add", "task")
        code, out, _ = self.run_cli("done", "1")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "Done #1: task")

    def test_remove_prints_confirmation(self):
        self.run_cli("add", "task")
        code, out, _ = self.run_cli("remove", "1")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "Removed #1: task")

    def test_list_empty_message(self):
        code, out, _ = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "No todos.")

    def test_error_message_goes_to_stderr(self):
        code, out, err = self.run_cli("done", "42")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertIn("todo 42 not found", err)


class StateAcrossInvocationsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "todos.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = todo.main(["--file", str(self.path), *args])
        return code, out.getvalue()

    def test_state_survives_separate_invocations(self):
        self.run_cli("add", "first")
        self.run_cli("add", "second")
        self.run_cli("done", "1")
        code, out = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("[x] 1. first", out)
        self.assertIn("[ ] 2. second", out)

    def test_unicode_title_roundtrip(self):
        self.run_cli("add", "장보기: 우유 사기")
        code, out = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("[ ] 1. 장보기: 우유 사기", out)

    def test_new_id_is_max_remaining_plus_one(self):
        self.run_cli("add", "a")
        self.run_cli("add", "b")
        self.run_cli("remove", "2")
        self.run_cli("add", "c")
        todos = todo.load_todos(self.path)
        self.assertEqual([t["id"] for t in todos], [1, 2])
        self.assertEqual(todos[-1]["title"], "c")


class ArgparseValidationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "todos.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_non_integer_id_exits_with_code_2(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                todo.main(["--file", str(self.path), "done", "abc"])
        self.assertEqual(ctx.exception.code, 2)

    def test_missing_command_exits_with_code_2(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                todo.main(["--file", str(self.path)])
        self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()