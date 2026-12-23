# JSON task manager CLI

Learn argument parsing, persistence, error handling, and unit tests through a small command-line program.

```bash
python tasks.py add "Ship my project"
python tasks.py list
python tasks.py done 1
python -m unittest discover -s . -p 'test_*.py' -v
```

The commands store tasks in a `tasks.json` file in the current directory. Use `--file /path/to/tasks.json` to change it. Intended for single-user local learning, not concurrent updates.
