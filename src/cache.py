import json
import hashlib
from pathlib import Path

CACHE_DIR = Path("results/cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def get_cache_path(question):
    key = hashlib.sha256(question.encode()).hexdigest()
    return CACHE_DIR / f"{key}.json"


def load_cache(question):
    path = get_cache_path(question)

    if path.exists():
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    return None


def save_cache(question, result):
    path = get_cache_path(question)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=2, ensure_ascii=False)