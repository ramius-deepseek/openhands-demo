"""Unit tests for todo.py using unittest (standard library)."""
import json
import tempfile
import unittest
from pathlib import Path

import todo


class TodoOperationsTest(unittest.TestCase):
    def test_add_assigns_incrementing_ids(self):
        todos = []
        first = todo.add_todo(todos, "first")
        second = todo.add_todo(todos, "second")
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)
        self.assertFalse(second["done"])

    def test_mark_done(self):
        todos = [todo.add_todo([], "task")]
        updated = todo.mark_done(todos, 1)
        self.assertTrue(updated["done"])

    def test_mark_done_missing_raises(self):
        with self.assertRaises(KeyError):
            todo.mark_done([], 99)

    def test_remove(self):
        todos = [todo.add_todo([], "task")]
        removed = todo.remove_todo(todos, 1)
        self.assertEqual(removed["title"], "task")
        self.assertEqual(todos, [])

    def test_remove_missing_raises(self):
        with self.assertRaises(KeyError):
            todo.remove_todo([], 99)

    def test_format_empty(self):
        self.assertEqual(todo.format_todos([]), "No todos.")

    def test_format_marks(self):
        todos = [{"id": 1, "title": "a", "done": False},
                 {"id": 2, "title": "b", "done": True}]
        text = todo.format_todos(todos)
        self.assertIn("[ ] 1. a", text)
        self.assertIn("[x] 2. b", text)


class PersistenceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "todos.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_load_missing_file_returns_empty(self):
        self.assertEqual(todo.load_todos(self.path), [])

    def test_save_and_load_roundtrip_korean(self):
        todos = [{"id": 1, "title": "한글 할 일", "done": False}]
        todo.save_todos(self.path, todos)
        self.assertEqual(todo.load_todos(self.path), todos)
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        self.assertEqual(raw[0]["title"], "한글 할 일")


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "todos.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        return todo.main(["--file", str(self.path), *args])

    def test_full_workflow(self):
        self.assertEqual(self.run_cli("add", "buy milk"), 0)
        self.assertEqual(self.run_cli("add", "write tests"), 0)
        self.assertEqual(self.run_cli("done", "1"), 0)
        self.assertEqual(self.run_cli("list"), 0)
        self.assertEqual(self.run_cli("remove", "2"), 0)
        todos = todo.load_todos(self.path)
        self.assertEqual(len(todos), 1)
        self.assertTrue(todos[0]["done"])

    def test_done_unknown_id_returns_error(self):
        self.assertEqual(self.run_cli("done", "42"), 1)

    def test_remove_unknown_id_returns_error(self):
        self.assertEqual(self.run_cli("remove", "42"), 1)


if __name__ == "__main__":
    unittest.main()