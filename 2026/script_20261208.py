# Advent of Code 2026 - Day 8 (2026-12-08)
# Date/time: 2026-12-08 22:31 MPST
# Assistance: Claude Haiku 5.5 (claude-haiku-5-5), via Claude Code
#
# Idea:
#   The string starts as the seed. At step n (from 1), take the nth letter and the
#   n letters from it (inclusive), reverse them and append. Repeat until the string
#   covers the password, which is the l letters starting at position s.
#   Part 1: build the string directly (fine at this size).
#   Part 2: the start is about 10^14, so the string can't be built. Each appended
#     block is a reversed copy of an earlier slice, so trace the position back:
#     find the step whose block contains it, map it to its source position, and repeat
#     until it lands in the seed. Sources shrink fast, so this takes only a few steps per letter.

import os
from math import isqrt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # folder of this script, so input paths work from anywhere
OFFSET = 10**14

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

def loadInfo(path):
    # Lines look like "Seed: abcde", "Password start: 60", "Password length: 8".
    info = {}
    for line in loadFile(path):
        key, _, val = line.partition(': ')
        info[key] = val
    return info['Seed'], int(info['Password start']), int(info['Password length'])

def calc1(path):
    seed, s, l = loadInfo(path)
    text = seed
    need = s + l - 1  # 1-indexed position of the last password letter
    n = 1
    while len(text) < need:
        # nth letter (1-indexed) plus the n letters from it, inclusive
        sub = text[n - 1 : 2 * n - 1]
        text += sub[::-1]
        n += 1
    return text[s - 1 : s - 1 + l]

def lengthAfter(k, L0):
    # length of the string after k steps: L0 + 1 + 2 + ... + k
    return L0 + k * (k + 1) // 2

def findStep(p, L0):
    # smallest step k whose appended block contains 1-indexed position p (p > L0)
    m = p - L0
    k = (isqrt(8 * m + 1) - 1) // 2  # largest k with k(k+1)/2 <= m
    if k * (k + 1) // 2 < m:
        k += 1
    return k

def charAt(seed, p):
    # trace the 1-indexed position p back to a position in the seed
    L0 = len(seed)
    while p > L0:
        k = findStep(p, L0)
        if lengthAfter(k - 1, L0) < 2 * k - 1:
            raise ValueError("seed too short for the block slice at step %d" % k)
        j = p - lengthAfter(k - 1, L0) - 1   # offset inside the reversed block
        p = 2 * k - 1 - j                    # mirrored source position
    return seed[p - 1]

def calc2(path):
    seed, s, l = loadInfo(path)
    start = s + OFFSET
    return ''.join(charAt(seed, p) for p in range(start, start + l))

if __name__ == "__main__":
    path1 = 'input20261208_Sample.txt'
    path2 = 'input20261208.txt'
    # Part 1:
    print(f"Part 1: {calc1(path1)}")
    # Part 2:
    print(f"Part 2: {calc2(path1)}")
