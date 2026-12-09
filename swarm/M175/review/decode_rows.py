"""M175 referee: decode the stored jet rows of `lean/QS/Data/JetRows*.lean` (or of the blind packet) independently of
the generator, and test their conjugation symmetry.

Run from the checkout root:
  swarm/sw run M175 swarm/M175/review/decode_rows.py swarm/M175/review/blind/QS/Data/JetRowsL34.lean \
      swarm/M175/review/blind/QS/Data/JetRowsW5.lean swarm/M175/review/blind/QS/Data/JetRowsH22.lean

Reads the Lean text only (regex on `(Int.ofNat|negSucc (nat_lit c), nat_lit m)`), decodes each code m in base 256
as in `QS.Cert.mono` with the valuation `QS.jetVal` (0 i, 1 K, 2 Kb, 3 1/K, 4 1/Kb, 5 g, 6 gb, 7..19 the
constants, 20 + 2j Q_j, 21 + 2j Qb_j), and prints: per row the variables used; the small rows w0, sextupole, C3;
and whether conj(row) = row (real-valued rows) or conj(A) = B, where conj swaps barred and unbarred symbols and
i -> -i, the constants being real.
"""
import re
import sys

import sympy as sp

NAMES = ['I', 'K', 'Kb', 'Ki', 'Kbi', 'g', 'gb', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG',
         'mFFF', 'mFFG', 'mFGG', 'mGGG']


def var(i):
    if i < 20:
        return sp.Symbol(NAMES[i])
    n = i - 20
    return sp.Symbol(('Q%d' if n % 2 == 0 else 'Qb%d') % (n // 2))


def digits(m):
    out, i = {}, 0
    while m:
        if m % 256:
            out[i] = m % 256
        m //= 256
        i += 1
    return out


def parse_file(path):
    txt = open(path).read()
    defs = {}
    for m in re.finditer(r"def (\w+) : CPoly :=\s*\[(.*?)\]\n", txt, re.S):
        terms = []
        for t in re.finditer(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", m.group(2)):
            c = int(t.group(2))
            terms.append((-(c + 1) if t.group(1) == 'negSucc' else c, int(t.group(3))))
        defs[m.group(1)] = terms
    for m in re.finditer(r"def (\w+) : CPoly := List\.flatten \[(.*?)\]", txt):
        defs[m.group(1)] = sum((defs[p.strip()] for p in m.group(2).split(',')), [])
    dens = {m.group(1): int(m.group(2)) for m in re.finditer(r"def (\w+)_den : ℕ := (\d+)", txt)}
    return {k: (defs[k], d) for k, d in dens.items()}


def expr(terms, den):
    e = 0
    for c, m in terms:
        mono = 1
        for i, d in digits(m).items():
            mono *= var(i) ** d
        e += c * mono
    return sp.expand(e.subs(sp.Symbol('I'), sp.I)) / den


def swap(s):
    n = str(s)
    pairs = {'K': 'Kb', 'Kb': 'K', 'Ki': 'Kbi', 'Kbi': 'Ki', 'g': 'gb', 'gb': 'g'}
    if n in pairs:
        return sp.Symbol(pairs[n])
    if n.startswith('Qb'):
        return sp.Symbol('Q' + n[2:])
    if n.startswith('Q'):
        return sp.Symbol('Qb' + n[1:])
    return s


def conj(e):
    return sp.expand(e.xreplace({s: swap(s) for s in e.free_symbols}).subs(sp.I, -sp.I))


def main():
    rows = {}
    for f in sys.argv[1:]:
        rows.update(parse_file(f))
    E = {k: expr(t, d) for k, (t, d) in rows.items()}
    for k, (t, d) in rows.items():
        used = sorted({str(var(i)) for _, m in t for i in digits(m)})
        print(f"{k}: den {d}, {len(t)} terms, symbols {used}")
    K, Kb, Ki, Kbi = sp.symbols('K Kb Ki Kbi')
    for k in ('w0', 'sextupole', 'C3'):
        if k in E:
            print(f"{k} =", sp.expand(E[k].subs({Ki: 1 / K, Kbi: 1 / Kb})))
    for k in ('w0', 'C3', 'W11', 'H22'):
        if k in E:
            print(f"{k} real (conj = itself):", sp.expand(conj(E[k]) - E[k]) == 0)
    for a, b in (('W12', 'W21'), ('H03', 'H30'), ('H12', 'H21'), ('H04', 'H40'), ('H13', 'H31')):
        if a in E and b in E:
            print(f"conj({a}) = {b}:", sp.expand(conj(E[a]) - E[b]) == 0)


if __name__ == '__main__':
    main()
