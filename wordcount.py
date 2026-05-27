"""Tiny word-count utility."""
from __future__ import annotations

import sys
from pathlib import Path


def count_words(text: str) -> int:
    return len(text.split())


def count_words_in_file(path: str | Path) -> int:
    return count_words(Path(path).read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python wordcount.py <file>", file=sys.stderr)
        return 1
    print(count_words_in_file(argv[1]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
