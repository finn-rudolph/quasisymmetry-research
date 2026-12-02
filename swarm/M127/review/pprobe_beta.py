"""M127 REFEREE COPY of swarm/M127/pprobe.py with one change: --beta B gives the reading P_beta (weights r_k 2k-2B,
b_k 2k+1-2B, i_k 2k-1+2B, t_k1 2k-3+4B; B = 0 is pprobe.py). Used for --sizes only.

M127 step 2: M120's pure-degree probe (lane/luprobe.py) in the parabolic weights, mod p (CLAIM level).

The ideal: the generators of an M112 export (default swarm/M120/lane/raw_m7.json, stage 17, a = 0), homogenised
  --grading P (default): parabolic weights transported to M112's unknowns (swarm/M127/compare.py): r_k 2k,
      i_k 2k-1, b_k 2k+1, t_k1 2k-3, the parameters 1, the homogeniser eps (written k) 2; every defect is even
      (checked), so eps = kappa^2;
  --grading D: M120's weights (k, b, g, s: 1; index j: j); this reproduces luprobe.py's matrices (calibration).
WHICH: "univ" (b, g free: the universal (ii-a)(b) problem) or a line through the origin "B1:B0" ((b, g) = s (B1, B0)).
For a degree N: rows m * F_j of degree N, columns all monomials of degree N with the parity of the target, target
columns last = phi * MULT for the monomials phi in the parameters (eps, b, g or eps, s). M120's lane/dixon_abcd.c
in probe mode (32-bit storage) eliminates mod p with column skipping and reports
  dim I_N and K_N = { phi : phi * MULT in I_N } (its dimension and the monomials in it).
In P every monomial of degree N has z-parity N mod 2, so there is one piece per degree.
--sizes prints the sizes (rows, columns, triangular pivots, dense block) without eliminating.

Usage (repository root): SW_CORES=16-19 SW_MEM_GB=4 swarm/sw run M127 swarm/M127/pprobe.py WHICH N
       [--grading P|D] [--raw FILE] [--mult r2|1] [--parity 0|1|both] [--threads 4] [--sizes] [--work DIR]
"""
import argparse
import array
import hashlib
import json
import os
import subprocess
import sys
import time
from fractions import Fraction
from math import lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm/M120/lane'))
import maccert  # noqa: E402  (parse, pack/unpack, monomials, rows_of, lead_key)

maccert.BITS = 6                                   # exponents up to 63 (b, g of weight 1 at degrees > 31)

ap = argparse.ArgumentParser()
ap.add_argument('which'); ap.add_argument('N', type=int)
ap.add_argument('--grading', default='P', choices=('P', 'D'))
ap.add_argument('--raw', default=str(ROOT / 'swarm/M120/lane/raw_m7.json'))
ap.add_argument('--mult', default='r2')
ap.add_argument('--parity', default='both')
ap.add_argument('--prime', type=int, default=2147483647)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--sizes', action='store_true')
ap.add_argument('--work', default=None)
ap.add_argument('--zero', default='', help='unknowns set to 0 (a model: the ideal plus these variables)')
ap.add_argument('--beta', type=int, default=0)
args = ap.parse_args()
T0 = time.time()


def say(msg):
    print(f'[{time.time() - T0:7.0f} s] {msg}', flush=True)


def wP(n):
    if n in ('a', 'b', 'g', 's'):
        return 1
    if n == 'k':
        return 2
    k = int(n[1])
    B = args.beta
    return {'r': 2 * k - 2 * B, 'i': 2 * k - 1 + 2 * B, 'b': 2 * k + 1 - 2 * B, 't': 2 * k - 3 + 4 * B}[n[0]]


def wD(n):
    return maccert.weight(n)


W = wP if args.grading == 'P' else wD
HW = W('k')                                       # weight of the homogeniser
raw = Path(args.raw).read_bytes()
d = json.loads(raw)
names0 = d['names']
univ = args.which == 'univ'
pars0 = [n for n in ('a', 'b', 'g') if n in names0]
comps = None if univ else [Fraction(x) for x in args.which.split(':')]
assert univ or len(comps) == len(pars0)
coef = None if univ else dict(zip(pars0, comps))
zero = tuple(v for v in args.zero.split(',') if v)
unk = [n for n in names0 if n not in pars0 and n not in zero]
names = [n for n in unk if n != 'r2'] + ['r2'] + (pars0 + ['k'] if univ else ['s', 'k'])
n = len(names)
pos = {v: i for i, v in enumerate(names)}
w = [W(v) for v in names]
odd = [int(maccert.is_odd(v)) for v in names]
gens = []
for grp in sorted(d['groups'], key=int):
    for text in d['groups'][grp]:
        f = maccert.parse(text, names0)
        top = max(sum(W(v) * x for v, x in zip(names0, m)) for m in f)
        h = {}
        for m, c in f.items():
            e = [0] * n
            deg = 0
            for v, x in zip(names0, m):
                deg += W(v) * x
                if not x:
                    continue
                if v in zero:
                    c = 0
                    break
                if v in pars0 and not univ:
                    c = c * coef[v] ** x
                    e[pos['s']] += x
                else:
                    e[pos[v]] += x
            if not c:
                continue
            assert (top - deg) % HW == 0, 'a defect is not divisible by the homogeniser weight'
            e[pos['k']] = (top - deg) // HW
            e = tuple(e)
            h[e] = h.get(e, 0) + c
        h = {m: c for m, c in h.items() if c}
        if h:
            den = lcm(*[c.denominator for c in h.values()])
            g = {m: int(c * den) for m, c in h.items()}
            assert len({sum(a * b for a, b in zip(w, m)) for m in g}) == 1
            assert len({sum(a * b for a, b in zip(odd, m)) % 2 for m in g}) == 1
            gens.append(g)
par = [v for v in ('k', 'a', 'b', 'g', 's') if v in names]
mult_e = [0] * n
if args.mult != '1':
    for tok in args.mult.split('*'):
        v, _, pw = tok.partition('^')
        mult_e[pos[v]] += int(pw or 1)
DM = args.N - sum(a * b for a, b in zip(w, mult_e))


def forms(i, left, cur, out):
    v = par[i]
    if i == len(par) - 1:
        if left % W(v) == 0:
            out.append(cur + [left // W(v)])
        return
    x = 0
    while x * W(v) <= left:
        forms(i + 1, left - x * W(v), cur + [x], out)
        x += 1


flist = []
if DM >= 0:
    forms(0, DM, [], flist)
targets_all = []
for mu in flist:
    e = list(mult_e)
    for v, x in zip(par, mu):
        e[pos[v]] += x
    txt = '*'.join(f'{v}^{x}' for v, x in zip(par, mu) if x) or '1'
    targets_all.append((tuple(e), txt))
work = Path(args.work or (ROOT / f'swarm/M127/scratch/review/work_b{args.beta}_{args.grading}_{args.which.replace(":", "_")}_{args.N}'))
work.mkdir(parents=True, exist_ok=True)
exe = work / 'dixon_abcd'
if not args.sizes:
    subprocess.run(['cc', '-O3', '-march=native', '-fopenmp', str(ROOT / 'swarm/M120/lane/dixon_abcd.c'), '-o',
                    str(exe)], check=True)
say(f'zero {zero}; grading {args.grading} (weights {dict(zip(names, w))}); {args.which}; system {Path(args.raw).name} '
    f'(sha256 {hashlib.sha256(raw).hexdigest()[:16]}..): {n} variables, {len(gens)} generators of degrees '
    f'{sorted(sum(a * b for a, b in zip(w, next(iter(g)))) for g in gens)}; degree {args.N}; multiplier {args.mult}; '
    f'prime {args.prime}')
P = args.prime
for parity in ((0, 1) if args.parity == 'both' else (int(args.parity),)):
    target = {}
    for e, txt in targets_all:
        if sum(a * b for a, b in zip(odd, e)) % 2 == parity:
            target[maccert.pack(e)] = txt
    cols = maccert.monomials(w, odd, args.N, parity)
    if not cols:
        say(f'parity {parity}: no monomials of degree {args.N}')
        continue
    colset = set(cols)
    assert all(m in colset for m in target)
    rows, row = maccert.rows_of(names, w, odd, gens, args.N, parity)
    touched = set()                              # columns met by some row (the others are zero columns: dropped)
    for i in range(len(rows)):
        for m, _ in row(i):
            touched.add(m)
    assert touched <= colset
    ncols_all = len(cols)
    del colset, cols
    order = sorted((m for m in touched if m not in target), key=lambda m: maccert.lead_key(m, n)) + list(target)
    del touched
    cpos = {m: i for i, m in enumerate(order)}
    say(f'parity {parity}: {ncols_all} monomials of degree {args.N}, {len(order) - len(target)} of them (non-target) '
        f'met by a row')
    piv, data = {}, array.array('q')
    nnz = 0
    for i in range(len(rows)):
        ent = [(cpos[m], c) for m, c in row(i)]
        nnz += len(ent)
        lead = min((j for j, c in ent if c % P), default=None)
        if lead is not None and lead not in piv:
            piv[lead] = i
        if args.sizes:
            continue
        data.append(len(ent))
        for j, c in ent:
            if abs(c) >> 78:
                raise RuntimeError('a coefficient of 78 bits or more')
            data.append(j); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
    pl = sorted(piv.items())
    nt = len(target)
    tri_k = []
    for lead, i in pl:
        if lead >= len(order) - nt:
            v = [0] * nt
            for m, c in row(i):
                v[cpos[m] - (len(order) - nt)] = c % P
            tri_k.append(v)
    nr, nc = len(rows) - len(pl), len(order) - len(pl)
    say(f'parity {parity}: {len(rows)} rows ({nnz} non-zeros), {len(order)} columns ({nt} target columns), '
        f'{len(pl)} triangular pivot rows; dense block {nr} x {nc} = {4 * nr * nc / 2**30:.2f} GB in 32 bits')
    if args.sizes:
        continue
    if 4 * nr * nc / 2**30 > float(os.environ.get('M127_MAXGB', '3.0')):
        say(f'RESULT parity {parity}: dense block larger than M127_MAXGB: not run (unfinished, no conclusion)')
        sys.exit(3)
    fin, fout = work / f'probe_p{parity}.in', work / f'probe_p{parity}.out'
    with open(fin, 'wb') as fh:
        array.array('q', [len(rows), len(order), len(pl), P, 1, 0, 1]).tofile(fh)
        array.array('q', [x for pr in pl for x in pr]).tofile(fh)
        data.tofile(fh)
    del data, cpos
    env = dict(os.environ, ABCD_S32='1')
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(args.threads), 'probe', str(nt)],
                            stdout=subprocess.PIPE, text=True, env=env)
    last = ''
    for ln in proc.stdout:
        last = ln.strip()
        say('  ' + last)
    if proc.wait() != 0 or not last.startswith('PROBE rank'):
        say(f'RESULT parity {parity}: the probe failed ({last})')
        sys.exit(3)
    with open(fout, 'rb') as fh:
        head = array.array('q'); head.fromfile(fh, 4)
        rank, r1, rank2, nk = head
        pc = array.array('q'); pc.fromfile(fh, rank)
        kk = array.array('q'); kk.fromfile(fh, nk * nt)
    fin.unlink(); fout.unlink()
    tl = list(target.values())
    M = tri_k + [list(kk[i * nt:(i + 1) * nt]) for i in range(nk)]
    red, pivcols = [], []
    for v in M:
        for rv, c in zip(red, pivcols):
            if v[c]:
                f = v[c]
                v = [(x - f * y) % P for x, y in zip(v, rv)]
        c = next((j for j, x in enumerate(v) if x), None)
        if c is None:
            continue
        inv = pow(v[c], -1, P)
        v = [x * inv % P for x in v]
        red = [[(x - rv[c] * y) % P for x, y in zip(rv, v)] if rv[c] else rv for rv in red]
        red.append(v); pivcols.append(c)
    inside = [tl[c] for v, c in zip(red, pivcols) if sum(1 for x in v if x) == 1]
    say(f'RESULT parity {parity}: {ncols_all} monomials of degree {args.N}, dim I_N = {rank} (triangular {r1}); '
        f'K_N: dimension {len(red)} of {nt} target monomials (forms in {par} times {args.mult})')
    say(f'RESULT parity {parity}: monomials mu with mu * {args.mult} in the ideal: {", ".join(inside) or "none"}')
    for v in red[:20]:
        say('  form: ' + ' + '.join(f'{x}*{tl[j]}' for j, x in enumerate(v) if x))
say('done')
