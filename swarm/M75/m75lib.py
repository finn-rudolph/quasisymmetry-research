# Last updated 2026-11-23 02:14 by M75 (Claude Fable 5.2)
"""M75 helpers. The (ii)-half of J11 along L on X41's chart D != 0: the residual rows of X41's guarded reduction
(swarm/X41/runs/reduced_L11.json.gz; a-free pivots for the 18 high normals), columns u = (s1v, nr2, nr3), s0 column
dropped (or kept, for route 2). Scaled chart of swarm/X41/scaled_chart.md: r = g/h, z = 1/h^2, A_n = a_n/h^(2n-1),
U = (s1v/h^2, nr2/h, nr3/h^3): every row is h^W * (scaled row in r, z, A_n, U)."""
import gzip, json, re
from fractions import Fraction
from flint import fmpq_mpoly_ctx, Ordering, fmpq

SRC = 'swarm/X41/runs/reduced_L11.json.gz'
UCOLS = ['s1v', 'nr2', 'nr3']
WT = {'h0': 1, 'g0': 1, 'a2v': 3, 'a3v': 5, 'a4v': 7, 'a5v': 9, 'a6v': 11, 'a7v': 13, 'a8v': 15}
UWT = {'s0': 0, 's1v': 2, 'nr2': 1, 'nr3': 3}
TERM = re.compile(r'([+-]?)\s*([^+-]+)')

def parse(s, par):
    out = {}
    s = s.replace(' ', '')
    for sign, body in TERM.findall(s):
        co = Fraction(-1 if sign == '-' else 1); mon = [0] * len(par)
        for fac in body.split('*'):
            if '^' in fac: nm, pw = fac.split('^'); pw = int(pw)
            else: nm, pw = fac, 1
            if nm in par: mon[par.index(nm)] += pw
            else: co *= Fraction(nm)
        out[tuple(mon)] = out.get(tuple(mon), 0) + co
    return {k: v for k, v in out.items() if v}

def load(Lmax=11, cols=UCOLS):
    """rows: list of (stage, label, {col: {exponent tuple over par: Fraction}})"""
    d = json.loads(gzip.open(SRC).read())
    par = d['par']
    rows = [(r['st'], r['lab'], {c: parse(r['r'][c], par) for c in cols if c in r['r']}) for r in d['residual'] if r['st'] <= Lmax]
    return par, rows

SNAMES = ['r', 'z', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8']

def scale_row(par, row):
    """{col: dict over par} -> {col: dict over SNAMES} with f = h^W * f_scaled; checks parity and z-degree >= 0."""
    wts = []
    for c, f in row.items():
        for mon in f:
            wts.append(sum(WT[par[i]] * k for i, k in enumerate(mon)) + UWT[c])
    W = max(wts)
    out = {}
    for c, f in row.items():
        g = {}
        for mon, co in f.items():
            w = sum(WT[par[i]] * k for i, k in enumerate(mon)) + UWT[c]
            assert (W - w) % 2 == 0 and W >= w, (c, mon, W, w)
            ex = (mon[1], (W - w) // 2) + tuple(mon[2:])
            assert ex not in g
            g[ex] = co
        out[c] = g
    return W, out

def to_flint(ctx, f):
    return ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in f.items()})

def scaled_matrix(Lmax=11, cols=UCOLS, names=SNAMES):
    """distinct scaled rows as flint polynomials in Q[names] (lex); returns ctx, list of (stage, label, [entries])"""
    par, rows = load(Lmax, cols)
    ctx = fmpq_mpoly_ctx.get(names, ordering=Ordering.degrevlex)
    idx = [SNAMES.index(n) for n in names]
    out = []; seen = set()
    for st, lab, row in rows:
        W, srow = scale_row(par, row)
        ents = []
        for c in cols:
            f = srow.get(c, {})
            for mon in f:
                assert all(mon[i] == 0 for i in range(len(SNAMES)) if i not in idx), ('variable outside names', lab, c)
            ents.append(to_flint(ctx, {tuple(mon[i] for i in idx): co for mon, co in f.items()}))
        # primitive normalisation: divide the row by the leading coefficient of its first nonzero entry
        lead = next(e for e in ents if not e.is_zero()).leading_coefficient()
        ents = [e / lead for e in ents]
        key = tuple(str(e) for e in ents)
        if key in seen: continue
        seen.add(key); out.append((st, lab, ents))
    return ctx, out
