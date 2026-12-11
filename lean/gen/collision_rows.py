#!/usr/bin/env python3
"""The two highest velocity degrees of the 24 charged rows, from the frozen tables.

Exponents are signed on the three position variables. The derivation fixes all
profile parameters and delta = 1. Excluding lower terms commutes with the next
derivative because the frozen field raises velocity degree by at most one.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
import re

from tstar4_source import ROOT, read_source

UPPER = ROOT / "lean/QS/Data/TStarUpperCoefficients.lean"
UPPER_HASH = "41720d34fc71e8a0cc660c409a0b004b91f4ff628204167775b06b15f4e5053f"
assert sha256(UPPER.read_bytes()).hexdigest() == UPPER_HASH
FIELD = ["D_" + s for s in "tcdauve"]
LOWER = ["R0_Xi", "R1_W12", "R2_W21", "R3_H04"]
V = [4,5,5,6,6,6,6,6]
NU = [2,1,0,3,2,1,0,-1]
CHARGE = [0,1,-1,4,2,0,-2,-4]
W = [0,0,0,1,1,1,2]
SIZE = 20
ZERO = (0,) * SIZE

def letter(j):
    m = list(ZERO)
    m[j] = 1
    return tuple(m)

@lru_cache(None)
def word(code):
    m = list(ZERO)
    while code:
        code, j = divmod(code - 1, 24)
        if 7 <= j < 10:
            m[j - 7] -= 1
        elif j != 10:
            m[j if j < 7 else j - 4] += 1
    return tuple(m)

def tables(src):
    result = {}
    for name, a, b in re.findall(r"def (\w+) : TermTable where\s+scale := (-?\d+) / (\d+)", src):
        scale = Fraction(int(a), int(b))
        p = defaultdict(Fraction)
        for block in re.findall(r"def " + name + r"_terms\d+ : List .*?:=\s*\[(.*?)\]", src, re.S):
            for co, m in re.findall(r"\((-?\d+), (\d+)\)", block):
                p[word(int(m))] += int(co) * scale
        result[name] = {m:c for m,c in p.items() if c}
    return result

def weight(m):
    return sum(m[3:6]) + 2*m[6]

def band(p, n):
    assert all(weight(m) <= n for m in p)
    return {m:c for m,c in p.items() if weight(m) >= n-1 and c}

def product(p, q, n):
    r = defaultdict(Fraction)
    for m,c in p.items():
        w = weight(m)
        for k,a in q.items():
            if w + weight(k) >= n-1:
                r[tuple(x+y for x,y in zip(m,k))] += c*a
    return r

def add_into(p, q):
    for k,a in q.items():
        p[k] += a

def export():
    raw = tables(read_source())
    upper = tables(UPPER.read_text())
    fields = [band(raw[name], w+1) for name,w in zip(FIELD,W)]
    def step(p, v, charge=0):
        r = defaultdict(Fraction)
        for j,F in enumerate(fields):
            d = {}
            for m,c in p.items():
                if m[j]:
                    k = list(m)
                    k[j] -= 1
                    d[tuple(k)] = m[j] * c
            add_into(r, product(d,F,v+1))
        if charge:
            add_into(r, product(p,{letter(3):charge,letter(1):-2*charge},v+1))
        return band(r,v+1)
    seeds = [band(raw[name], V[j]) for j,name in enumerate(LOWER)]
    basis = seeds + [step(seeds[j],V[j]) for j in (1,2)]
    for j in range(4):
        p = defaultdict(Fraction)
        for l,b in enumerate(basis):
            add_into(p, product(upper.get(f"coef{j+1}_{l}",{}), b, 6))
        seeds.append(band(p,6))
    rows=[]
    for n,c,seed in zip(V,CHARGE,seeds):
        first = step(seed,n,c)
        rows.extend((seed,first,step(first,n+1,c)))
    return rows

if __name__ == "__main__":
    for i,row in enumerate(export()):
        print(i,len(row),max(abs(c.numerator) for c in row.values()))
