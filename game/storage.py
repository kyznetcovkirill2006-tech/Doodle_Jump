"""Сохранение результатов игровых сессий в JSON."""

import json
from datetime import datetime
from pathlib import Path


RESULTS_FILE = Path("results/results.json")


def save_result(player, difficulty, score, level, won, lives_left):
    """Добавляет результат текущей игры в JSON-файл."""
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    if RESULTS_FILE.exists():
        try:
            with RESULTS_FILE.open("r", encoding="utf-8") as file:
                results = json.load(file)
        except (json.JSONDecodeError, OSError):
            results = []
    else:
        results = []

    results.append({
        "player": player,
        "date": datetime.now().isoformat(timespec="seconds"),
        "difficulty": difficulty,
        "score": score,
        "level_reached": level,
        "won": won,
        "lives_left": lives_left,
    })

    with RESULTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)
