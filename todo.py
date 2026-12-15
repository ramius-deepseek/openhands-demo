"""TODO CLI app using only the Python standard library."""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_FILE = Path("todos.json")


def load_todos(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_todos(path: Path, todos: list[dict]) -> None:
    path.write_text(json.dumps(todos, ensure_ascii=False, indent=2), encoding="utf-8")


def add_todo(todos: list[dict], title: str) -> dict:
    next_id = max((t["id"] for t in todos), default=0) + 1
    todo = {"id": next_id, "title": title, "done": False}
    todos.append(todo)
    return todo


def mark_done(todos: list[dict], todo_id: int) -> dict:
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            return todo
    raise KeyError(f"todo {todo_id} not found")


def remove_todo(todos: list[dict], todo_id: int) -> dict:
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            return todos.pop(i)
    raise KeyError(f"todo {todo_id} not found")


def format_todos(todos: list[dict]) -> str:
    if not todos:
        return "No todos."
    lines = []
    for t in todos:
        mark = "x" if t["done"] else " "
        lines.append(f"[{mark}] {t['id']}. {t['title']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Simple TODO CLI")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE)
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a todo")
    p_add.add_argument("title")
    sub.add_parser("list", help="List todos")
    p_done = sub.add_parser("done", help="Mark a todo as done")
    p_done.add_argument("id", type=int)
    p_rm = sub.add_parser("remove", help="Remove a todo")
    p_rm.add_argument("id", type=int)

    args = parser.parse_args(argv)
    todos = load_todos(args.file)

    try:
        if args.command == "add":
            todo = add_todo(todos, args.title)
            save_todos(args.file, todos)
            print(f"Added #{todo['id']}: {todo['title']}")
        elif args.command == "list":
            print(format_todos(todos))
        elif args.command == "done":
            todo = mark_done(todos, args.id)
            save_todos(args.file, todos)
            print(f"Done #{todo['id']}: {todo['title']}")
        elif args.command == "remove":
            todo = remove_todo(todos, args.id)
            save_todos(args.file, todos)
            print(f"Removed #{todo['id']}: {todo['title']}")
    except KeyError as e:
        print(f"Error: {e.args[0]}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())