"""M141 brief, first test, step 3: sizes of the census conditions N_0 = Xi-hat, N_2 = X^2 Xi-hat on the symmetric fixed
set Fix = (k0, P1, T0) (k1 = P0 = P2 = T1 = 0), b11 = c21 = c03 = 0, all other constants symbolic; their degrees in
the level-4 constants lam = (c30, c12, j2, I4) and in the level-3 constants (nu, b20, b02, I2, pp). Exact over Q.
X^2 f on Fix is computed as sum_v (d(Xf)/dv)|Fix (Xv)|Fix, so only X Xi-hat is formed in full.
"""
import sys
import time
import io
import contextlib

sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import reduce_p as R  # noqa: E402
from flint import fmpq  # noqa: E402

t0 = time.time()
g, idx, red = R.g, R.idx, R.red
SYMZERO = ['b11', 'c21', 'c03']
LAM = ['c30', 'c12', 'j2', 'I4']
LOW = ['b20', 'b02', 'I2', 'pp']


def setzero(p, names):
    ii = [idx[n] for n in names]
    d = {m: c for m, c in p.to_dict().items() if all(m[i] == 0 for i in ii)}
    return R.ctx.from_dict(d) if d else R.zero


Xh = setzero(R.Xh, SYMZERO)
Cb = setzero(R.Cb, SYMZERO)
T2 = setzero(R.T2expr, SYMZERO)
S = R.S
# P3 = -Cb/S, S = (P0^2 + T0^2)/T0. Work with P3 as a symbol and multiply through by S at the end of each X step:
# X f = f_y . F(y) with F_P2 = P3. We keep P3 symbolic in X Xi-hat (it enters linearly), then substitute on Fix,
# where S = T0, so P3|Fix = -Cb|Fix * Ti.
FIXZERO = ['k1', 'P0', 'P2', 'T1']
dtab = dict(R.dtab)
dtab['T1'] = T2
dtab['P2'] = g['P3']   # symbolic


def D(p):
    out = R.zero
    dg = p.degrees()
    for nm, dv in dtab.items():
        i = idx[nm]
        if dg[i] > 0:
            out = out + p.derivative(i) * dv
    return red(out)


def fix(p):
    return setzero(p, FIXZERO)


P3fix = red(-fix(Cb) * g['Ti'])


def subP3(p, P3val):
    """substitute P3 -> P3val (p is polynomial in P3)."""
    i3 = idx['P3']
    groups = {}
    for m, c in p.to_dict().items():
        mm = list(m)
        e = mm[i3]
        mm[i3] = 0
        groups.setdefault(e, {})[tuple(mm)] = c
    out = R.zero
    for e, d in groups.items():
        t = R.ctx.from_dict(d)
        for _ in range(e):
            t = red(t * P3val)
        out = out + t
    return red(out)


def report(name, p):
    dg = p.degrees()
    lam_monos = set()
    for m in p.to_dict():
        lam_monos.add(tuple(m[idx[c]] for c in LAM))
    print('%s on Fix: %d terms; degree in lam %s (total <= %d, %d lam-monomials); degrees in %s: %s; in the state: %s'
          % (name, len(p), {c: dg[idx[c]] for c in LAM}, max(sum(t) for t in lam_monos), len(lam_monos),
             LOW + ['nu'], [dg[idx[c]] for c in LOW + ['nu']],
             {v: dg[idx[v]] for v in ('k0', 'L', 'P1', 'T0', 'Ti')}), flush=True)


N0 = fix(Xh)
report('N_0 = Xi-hat', N0)
X1 = D(Xh)                       # X Xi-hat, with P3 symbolic (linear)
print('X Xi-hat (full, P3 symbolic): %d terms; %.1fs' % (len(X1), time.time() - t0), flush=True)
# N_1 on Fix must vanish (parity)
N1 = fix(subP3(X1, -Cb * g['Ti']))
print('N_1 on Fix is zero (parity): %s' % N1.is_zero(), flush=True)
# N_2 = sum_v (dX1/dv)|Fix (Xv)|Fix ; P3 is a function of the state through Cb: X1 contains P3 linearly, so
# X(X1) = (dX1/dv) F_v + (dX1/dP3) X(P3) with X(P3) = X(-Cb/S). On Fix: X(-Cb/S) = -(X Cb)/S + Cb X(S)/S^2,
# and X(S)|Fix = d/ds((P0^2+T0^2)/T0)|Fix = 0 (P0 = T1 = 0 there), so X(P3)|Fix = -(X Cb)|Fix * Ti.
XCb_fix = fix(subP3(D(Cb), P3fix))
XP3_fix = red(-XCb_fix * g['Ti'])
Fv = {nm: fix(subP3(dv, P3fix)) for nm, dv in dtab.items()}
N2 = R.zero
for nm in dtab:
    i = idx[nm]
    if nm not in ('P3', 'P4', 'P5', 'P6') and X1.degrees()[i] > 0 and not Fv[nm].is_zero():
        N2 = N2 + red(fix(subP3(X1.derivative(i), P3fix)) * Fv[nm])
if X1.degrees()[idx['P3']] > 0:
    N2 = N2 + red(fix(subP3(X1.derivative(idx['P3']), P3fix)) * XP3_fix)
N2 = red(N2)
report('N_2 = X^2 Xi-hat', N2)
print('time %.1fs' % (time.time() - t0), flush=True)
