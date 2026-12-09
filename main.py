"""Local vocabulary demonstration without Telegram credentials."""
import json
from pathlib import Path

def load_vocabulary():
    return json.loads(Path(__file__).with_name("vocabulary.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    for item in load_vocabulary():
        print(f"{item['word']} — {item['translation']}")
