"""Iced matcha latte recipe in grams: print it, save it, whisk it."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 500


def run() -> None:
    recipe = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert recipe and "\n" not in recipe
    assert len(recipe) <= MAX_CHARS, f"recipe over {MAX_CHARS} chars"
    for ingredient in ("matcha", "water", "milk", "honey"):
        assert ingredient in recipe, f"recipe missing {ingredient}"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(recipe + "\n", encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    run()
