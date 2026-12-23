import csv
import json
import unittest
from pathlib import Path

from planner import active_tasks


class FilterTests(unittest.TestCase):
    def test_examples(self):
        folder = Path(__file__).parent
        tasks = json.loads((folder / "tasks.json").read_text(encoding="utf-8"))
        by_id = {str(t["id"]): t for t in tasks}
        with (folder / "cases.csv").open(encoding="utf-8", newline="") as file:
            for case in csv.DictReader(file):
                with self.subTest(case=case["case"]):
                    items = [by_id[i] for i in case["input_ids"].split()]
                    expected = [by_id[i]["title"] for i in case["active_ids"].split()]
                    self.assertEqual(active_tasks(items), expected)


if __name__ == "__main__":
    unittest.main()
