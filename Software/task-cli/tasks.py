"""JSON-backed task CLI. Local demo, no external dependencies."""
import argparse
import json
from pathlib import Path


def load(path):
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Task file must contain a JSON list")
    return data


def save(path, tasks):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def add(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")
    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {"id": next_id, "title": title, "done": False}
    tasks.append(task)
    return task


def complete(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    raise ValueError(f"No task with id {task_id}")


def main():
    parser = argparse.ArgumentParser(description="Local JSON task manager")
    parser.add_argument("--file", type=Path, default=Path("tasks.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    commands.add_parser("add").add_argument("title")
    commands.add_parser("done").add_argument("id", type=int)
    args = parser.parse_args()
    tasks = load(args.file)
    if args.command == "add":
        print(add(tasks, args.title))
        save(args.file, tasks)
    elif args.command == "done":
        print(complete(tasks, args.id))
        save(args.file, tasks)
    else:
        for task in tasks:
            print(f"[{'x' if task['done'] else ' '}] {task['id']}: {task['title']}")


if __name__ == "__main__":
    main()
