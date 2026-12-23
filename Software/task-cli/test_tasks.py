import tempfile
import unittest
from pathlib import Path

from tasks import add, complete, load, save


class TaskTests(unittest.TestCase):
    def test_add_and_complete(self):
        tasks = []
        self.assertEqual(add(tasks, "write tests")["id"], 1)
        self.assertTrue(complete(tasks, 1)["done"])

    def test_unknown_task(self):
        with self.assertRaises(ValueError):
            complete([], 3)

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as dirname:
            path = Path(dirname) / "tasks.json"
            save(path, [{"id": 1, "title": "demo", "done": False}])
            self.assertEqual(load(path)[0]["title"], "demo")


if __name__ == "__main__":
    unittest.main()
