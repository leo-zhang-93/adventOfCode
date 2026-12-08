# Advent of Code 2026 - Day 7 (2026-12-07)
# Date/time: 2026-12-08 22:31 MPST
# Assistance: Claude Haiku 5.5 (claude-haiku-5-5), via Claude Code
#
# Idea:
#   Each line is one of three rule types:
#     X is at x,y            -> absolute coordinates for X
#     Y is dx,dy from X      -> Y = X + (dx, dy)
#     Z is between X and Y   -> Z = (X + Y) / 2, i.e. 2Z = X + Y
#   Part 1 (SHOVEL): propagate values over the rules until nothing changes.
#     Each rule can fill in a missing node from its other nodes, in either direction.
#     This is fast, but only reaches nodes that a single rule can determine.
#   Part 2 (X): if propagation misses X, build the linear system over the
#     unresolved nodes (known values move to the right-hand side) and solve it
#     exactly with Gauss-Jordan elimination on Fractions. X is accepted only if
#     its row reduces to X alone, i.e. X is uniquely determined.

import os
import re
from fractions import Fraction

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # folder of this script, so input paths work from anywhere

RE_AT = re.compile(r'^(\w+) is at (-?\d+),(-?\d+)$')
RE_OFF = re.compile(r'^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$')
RE_BETWEEN = re.compile(r'^(\w+) is between (\w+) and (\w+)$')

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

def parseRules(path):
    # Split the rules by type. Each relative rule is (name, (dx, dy), reference).
    absolute, relative, between = {}, [], []
    for line in loadFile(path):
        if not line:
            continue
        m = RE_AT.match(line)
        if m:
            absolute[m.group(1)] = (int(m.group(2)), int(m.group(3)))
            continue
        m = RE_OFF.match(line)
        if m:
            relative.append((m.group(1), (int(m.group(2)), int(m.group(3))), m.group(4)))
            continue
        m = RE_BETWEEN.match(line)
        if m:
            between.append((m.group(1), m.group(2), m.group(3)))
            continue
        raise ValueError(f"Unrecognised line: {line}")
    return absolute, relative, between

def solve(path):
    # Propagation: start from the absolute rules and keep applying rules until a full pass changes nothing.
    coords, relative, between = parseRules(path)
    changed = True
    while changed:
        changed = False
        # A is B + d (works both ways)
        for a, (dx, dy), b in relative:
            if b in coords and a not in coords:
                coords[a] = (coords[b][0] + dx, coords[b][1] + dy)
                changed = True
            elif a in coords and b not in coords:
                coords[b] = (coords[a][0] - dx, coords[a][1] - dy)
                changed = True
        # C = midpoint of A and B, i.e. 2C = A + B (works for any one unknown)
        # Midpoints are exact in the puzzle input, so // gives the true value.
        for c, a, b in between:
            if c not in coords and a in coords and b in coords:
                coords[c] = ((coords[a][0] + coords[b][0]) // 2,
                             (coords[a][1] + coords[b][1]) // 2)
                changed = True
            elif c in coords and a in coords and b not in coords:
                coords[b] = (2 * coords[c][0] - coords[a][0], 2 * coords[c][1] - coords[a][1])
                changed = True
            elif c in coords and b in coords and a not in coords:
                coords[a] = (2 * coords[c][0] - coords[b][0], 2 * coords[c][1] - coords[b][1])
                changed = True
    return coords

def calc1(path):
    coords = solve(path)
    if 'SHOVEL' not in coords:
        return 'SHOVEL unresolved'
    x, y = coords['SHOVEL']
    return f"{x},{y}"

def linearSystem(path, coords):
    # Equations over the still-unknown nodes; known nodes are folded into the right-hand side.
    # Each equation: (coefficients, rhs_x, rhs_y) with sum(coef * node) = rhs.
    absolute, relative, between = parseRules(path)
    eqs = []
    for a, (dx, dy), b in relative:
        coef, rx, ry = {}, dx, dy          # a - b = d
        for node, w in ((a, 1), (b, -1)):
            if node in coords:
                rx -= w * coords[node][0]
                ry -= w * coords[node][1]
            else:
                coef[node] = coef.get(node, 0) + w
        if coef:
            eqs.append((coef, rx, ry))
    for c, a, b in between:            # 2c - a - b = 0
        coef, rx, ry = {}, 0, 0
        for node, w in ((c, 2), (a, -1), (b, -1)):
            if node in coords:
                rx -= w * coords[node][0]
                ry -= w * coords[node][1]
            else:
                coef[node] = coef.get(node, 0) + w
        if coef:
            eqs.append((coef, rx, ry))
    return eqs

def gaussJordan(eqs):
    # Sparse reduced row echelon form; returns pivot rows keyed by variable.
    # A pivot row with a single entry means that variable is uniquely determined.
    piv = {}
    for coef, rx, ry in eqs:
        row = {k: Fraction(v) for k, v in coef.items() if v}
        rhs = [Fraction(rx), Fraction(ry)]
        # Remove existing pivots from this row.
        for k in [k for k in row if k in piv]:
            if k not in row:
                continue
            f = row[k]
            prow, prhs = piv[k]
            for kk, vv in prow.items():
                row[kk] = row.get(kk, 0) - f * vv
                if row[kk] == 0:
                    del row[kk]
            rhs[0] -= f * prhs[0]
            rhs[1] -= f * prhs[1]
        if not row:
            # Redundant equation, or a contradiction if its right-hand side is non-zero.
            if rhs[0] != 0 or rhs[1] != 0:
                raise ValueError("inconsistent system")
            continue
        # New pivot: normalise, then clear this variable from the older pivot rows.
        p = min(row)
        f = row[p]
        row = {k: v / f for k, v in row.items()}
        rhs = [rhs[0] / f, rhs[1] / f]
        for k, (orow, orhs) in list(piv.items()):
            if p in orow:
                g = orow[p]
                for kk, vv in row.items():
                    orow[kk] = orow.get(kk, 0) - g * vv
                    if orow[kk] == 0:
                        del orow[kk]
                orhs[0] -= g * rhs[0]
                orhs[1] -= g * rhs[1]
        piv[p] = (row, rhs)
    return piv

def calc2(path):
    coords = solve(path)
    if 'X' in coords:                  # propagation already found X
        x, y = coords['X']
        return f"{x},{y}"
    piv = gaussJordan(linearSystem(path, coords))
    if 'X' not in piv or len(piv['X'][0]) != 1:   # X must be uniquely determined
        return 'X undetermined'
    _, (rx, ry) = piv['X']
    if rx.denominator != 1 or ry.denominator != 1:
        return 'X not an integer point'
    return f"{rx.numerator},{ry.numerator}"

if __name__ == "__main__":
    path1 = 'input20261207_Sample.txt'
    path2 = 'input20261207.txt'
    # Part 1:
    print(f"Part 1: {calc1(path1)}")
    # Part 2:
    print(f"Part 2: {calc2(path1)}")
