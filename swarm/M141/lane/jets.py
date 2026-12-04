"""M141: the census conditions in P-coordinates, exact over Q.

The odd jets P1, P3, P5, ... of P at the symmetry point s0 are free coordinates; kappa and T follow from (K) and Q2.
D is the total derivative with P_i' = P_(i+1) free (no P''' = -Cb/S substitution), so D does not touch
lam = (c30, c12, j2, I4), and

  N_2m  = D^2m Xi-hat |Fix,     C_2m = D^2m C3hat |Fix,     C3hat = S P3 + Cb,

are affine in lam. Fix: k1 = T1 = 0 and P_even = 0 (b11 = c21 = c03 = 0). The system {N_2m = 0, C_2m = 0, all m}
is the level-<=4 system on Fix (C_2m = 0 for all m makes the free P-jets those of the flow P''' = -Cb/S).

Truncation: D lowers the degree in the odd variables (k1, T1, P_even) by at most one, so for D^n f |Fix a term of odd
degree > n - j after j steps is dropped.

Usage: jets.py M  -> N_0..N_2M and C_0..C_2(M-1), pickled to scratch/jets_M<M>.pkl (fmpq_mpoly as dicts).
"""
import sys
import time
import pickle
import io
import contextlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'brief'))
M = int(sys.argv[1]) if len(sys.argv) > 1 else 2
sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import reduce_p as R  # noqa: E402
from flint import fmpq_mpoly_ctx, Ordering, fmpq  # noqa: E402

t0 = time.time()
NMAX = 2 * M                     # highest derivative order
PM = NMAX + 4                    # P-jets needed: C_2m involves P_(2m+3)
CON = ['nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
names = ['L', 'nui', 'Ti', 'k0', 'k1', 'T0', 'T1'] + ['P%d' % i for i in range(PM + 1)] + CON
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
g = dict(zip(names, ctx.gens()))
idx = {n: i for i, n in enumerate(names)}
zero = ctx.from_dict({})
relL, relnu, relT = g['L'] * g['k0'] - 1, g['nui'] * g['nu'] - 1, g['Ti'] * g['T0'] - 1
ODD = [idx['k1'], idx['T1']] + [idx['P%d' % i] for i in range(0, PM + 1, 2)]


def red(p):
    p = divmod(p, relL)[1]
    p = divmod(p, relnu)[1]
    return divmod(p, relT)[1]


def tr(p, drop=('b11', 'c21', 'c03')):
    """reduce_p ring -> this ring, with b11 = c21 = c03 = 0."""
    out = {}
    for m, c in p.to_dict().items():
        if any(m[R.idx[d]] for d in drop):
            continue
        mm = [0] * len(names)
        for i, e in enumerate(m):
            if e:
                nm = R.names[i]
                if nm.startswith('T') and nm not in ('T0', 'T1', 'Ti'):
                    raise ValueError(nm)
                mm[idx[nm]] = e
        out[tuple(mm)] = out.get(tuple(mm), fmpq(0)) + c
    return ctx.from_dict(out)


KPP = tr(R.KPP)
T2 = tr(R.T2expr)
S = tr(R.S)
Cb = tr(R.Cb)
Xh = tr(R.Xh)
C3h = S * g['P3'] + Cb
dtab = {'k0': g['k1'], 'k1': KPP, 'T0': g['T1'], 'T1': T2, 'L': red(-g['L'] ** 2 * g['k1']),
        'Ti': red(-g['Ti'] ** 2 * g['T1'])}
for i in range(PM):
    dtab['P%d' % i] = g['P%d' % (i + 1)]


def odd_deg(m):
    return sum(m[i] for i in ODD)


def trunc(p, k):
    d = {m: c for m, c in p.to_dict().items() if odd_deg(m) <= k}
    return ctx.from_dict(d) if d else zero


def D(p):
    out = zero
    dg = p.degrees()
    for nm, dv in dtab.items():
        i = idx[nm]
        if dg[i] > 0:
            out = out + p.derivative(i) * dv
    assert dg[idx['P%d' % PM]] == 0
    return red(out)


def fix(p):
    return trunc(p, 0)


def chain(f, n, label):
    out = {}
    cur = trunc(f, n)
    for j in range(n + 1):
        if j % 2 == 0:
            out[j] = fix(cur)
            print('  %s^(%d) on Fix: %d terms (chain %d terms); %.1fs' % (label, j, len(out[j]), len(cur),
                                                                          time.time() - t0), flush=True)
        if j < n:
            cur = trunc(D(cur), n - j - 1)
    return out


N = chain(Xh, NMAX, 'N')
C = chain(C3h, NMAX - 2, 'C') if NMAX >= 2 else {0: fix(C3h)}
out = {'names': names, 'N': {k: {m: (int(c.p), int(c.q)) for m, c in v.to_dict().items()} for k, v in N.items()},
       'C': {k: {m: (int(c.p), int(c.q)) for m, c in v.to_dict().items()} for k, v in C.items()}}
(HERE / 'scratch').mkdir(exist_ok=True)
import os  # noqa: E402
tgt = HERE / 'scratch' / ('jets_M%d.pkl' % M)
tmp = tgt.with_suffix('.tmp%d' % os.getpid())
with open(tmp, 'wb') as fh:
    pickle.dump(out, fh)
os.replace(tmp, tgt)          # atomic: concurrent jobs never read a partial file

LAM = ['c30', 'c12', 'j2', 'I4']
for lab, dct in (('N', N), ('C', C)):
    for k, p in dct.items():
        dg = p.degrees()
        pj = {nm: dg[idx[nm]] for nm in names if nm.startswith('P') and dg[idx[nm]]}
        print('%s_%d: %d terms; lam degrees %s; P-jet degrees %s; constants %s' % (
            lab, k, len(p), [dg[idx[c]] for c in LAM], pj,
            {c: dg[idx[c]] for c in CON[:5]}), flush=True)
print('done %.1fs' % (time.time() - t0))
