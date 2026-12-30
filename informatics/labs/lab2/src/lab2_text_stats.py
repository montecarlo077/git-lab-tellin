"""Лабораторная 2: статистика текстового файла."""

import string
import sys
from collections import Counter

DEMO = """Осень кружит листья по двору.
Двор пустеет, и только ветер листает страницы старых тетрадей.
Листья падают, тетради забыты, двор ждёт зимы."""


def stats(text):
    words = [w.strip(string.punctuation + "«»—…").lower() for w in text.split()]
    words = [w for w in words if w]
    lines = text.splitlines()
    counter = Counter(words)
    return {
        "строк": len(lines),
        "слов": len(words),
        "символов": len(text),
        "топ-5 слов": counter.most_common(5),
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
    else:
        text = DEMO
    for key, value in stats(text).items():
        print(f"{key}: {value}")
