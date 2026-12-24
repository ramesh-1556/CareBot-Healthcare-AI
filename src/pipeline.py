import json
from pathlib import Path

from src.extraction import extract
from src.preprocessing import split_sentences
from src.summarizer import summarise
from src.validation import validate


def run(text):
    record = extract(split_sentences(text))
    record["summary"] = summarise(record)
    return validate(record)


if __name__ == "__main__":
    for path in sorted(Path("data/test").glob("*.txt")):
        print(path.name)
        print(json.dumps(run(path.read_text(encoding="utf-8")), indent=2))
