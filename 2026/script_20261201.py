# Advent of Code 2026 - Day 1 (2026-12-01)
# Date/time: 2026-12-08 21:59 (MPST)
# Assistance: Claude Haiku 5.5 (claude-haiku-5-5), via Claude Code

import os
from collections import Counter
from math import prod

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def loadFile(path):
    ls = []
    try:
        with open(os.path.join(BASE_DIR, path), 'r') as f:
            for line in f:
                ls.append(line.strip())
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []
    return ls

def calc1(path):
    ls = loadFile(path)
    counter = Counter(int(x) for x in ls if x)
    top3 = counter.most_common(3)
    print(f"Top 3 (value, count): {top3}")
    return prod(value for value, _ in top3)

def calc2(path):
    ls = loadFile(path)
    counter = Counter(int(x) for x in ls if x)
    bottom3 = sorted(counter.items(), key=lambda kv: kv[1])[:3]
    print(f"Bottom 3 (value, count): {bottom3}")
    return prod(value for value, _ in bottom3)

if __name__ == "__main__":
    path1 = 'input20261201_Sample.txt'
    # Part 1:
    print(f"Part 1: {calc1(path1)}")
    # Part 2:
    print(f"Part 2: {calc2(path1)}")
