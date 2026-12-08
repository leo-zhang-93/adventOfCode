import os
from math import isqrt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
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
    # length of the string after k steps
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
