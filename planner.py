"""Фильтрация задач по статусу выполнения."""

import json
from pathlib import Path


def active_tasks(tasks):
    """Вернуть названия активных задач в исходном порядке."""
    return [task["title"] for task in tasks if not task["done"]]


if __name__ == "__main__":
    path = Path(__file__).with_name("tasks.json")
    tasks = json.loads(path.read_text(encoding="utf-8"))
    for title in active_tasks(tasks):
        print(title)
