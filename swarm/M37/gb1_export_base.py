"""M37 gb1: stage <= LTOP model of GENERAL vacuum jets at an axis-type point over a BASE POINT of the second-jet space,
with the velocity symbolic.  Modified copy of M32's gx7_export_sym.py (same linear algebra, M16's jet library through
M21's gen21; exact mod p, python-flint nmod_mpoly); the only changes: the two symbolic directions of the second jet,
no parity bookkeeping (labels 'gen'), output in swarm/M37/runs.

Second jet (normal form, kappa = 1): Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]], grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]].
Base point (theorem.md Lemma H): x = P + u11 = Re z, y = T + u12 = Im z (W0 = -4y), t = T + u21 (det Q = -y t - x^2).
Fixed integers x, y, t; symbolic:  q11 = u11,  Tt = T;   P = x - q11, u12 = y - Tt, u21 = t - Tt.
For x != 0 no jet over this slice is invariant under the half-turn (those need P = u11 = 0).

With --slice triple the three integers are (T, u12, u21) and the symbolic parameters are Pp = P, q11 = u11 (the slice of
M32's gx7 / M36): then W0 = -4 (T + u12) and s2 = (u12 + u21)/2 are fixed, so W != 0 and S != 0 hold on the whole slice
without any saturation; the slice contains the invariant jets (at Pp = q11 = 0).

usage: gb1_export_base.py x y t [--slice base|triple] [--p prime] [--L 10] [--tag name]
Writes runs/<tag>.json (names, polynomials as strings).
"""
import sys, os, time, json, argparse
from math import comb
import numpy as np
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M21'))
from gen21 import *        # noqa  (lib21 helpers, M16's vj: Stage, rref, nullspace, inv, hom, deg_part, lap)
HERE = os.path.dirname(os.path.abspath(__file__))     # gen21's star-import rebinds HERE to swarm/M21: restore

ap = argparse.ArgumentParser()
ap.add_argument('x', type=int); ap.add_argument('y', type=int); ap.add_argument('t', type=int)
ap.add_argument('--p', type=int, default=32003)
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--tag', default='')
ap.add_argument('--slice', default='base', choices=['base', 'triple'])
A = ap.parse_args()
p, LTOP = A.p, A.L
t00 = time.time()
S = Stage(LTOP, p)
R = S.R
lev, rlev = S.collev, S.rowlev
nunk = S.nunk
colsL = {L: np.nonzero(lev == L)[0] for L in range(1, LTOP + 1)}
rowsL = {L: np.nonzero(rlev == L)[0] for L in range(1, LTOP + 1)}
is_chi = np.array([c[0] == 'chi' for c in S.cols])
chi_idx = np.nonzero(is_chi)[0]
u_idx = np.nonzero(~is_chi)[0]
Hb, hdeg, free = R.harmonic_basis()
# sigma-signs of the unknowns
sgn = np.zeros(nunk, dtype=np.int64)
for i, c in enumerate(S.cols):
    if c[0] == 'chi':
        m = free[c[2]]
        sgn[i] = -(-1) ** (m[1] + m[2])
    else:
        m = R.mons[c[3]]
        sgn[i] = (-(-1) ** (m[1] + m[2])) if c[2] == 0 else ((-1) ** (m[1] + m[2]))


def frac(num, den=1):
    return int(num) % p * inv(int(den) % p, p) % p


def jet2(Pv, Tv, u11, u12, u21):
    chi = R.zero(); u = [R.zero() for _ in range(3)]
    E1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    Hm = [[-Pv, -Tv, 1], [-Tv, Pv, 0], [1, 0, 0]]
    Um = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]]
    chi[R.idx[(0, 0, 1)]] = 1; u[2][0] = 1
    for i in range(3):
        for j in range(3):
            u[i][R.idx[E1[j]]] = Um[i][j] % p
            e = tuple(E1[i][k] + E1[j][k] for k in range(3))
            chi[R.idx[e]] = (chi[R.idx[e]] + Hm[i][j] * inv(2, p)) % p
    return S.pack(chi, u)


if A.slice == 'base':        # (x, y, t) fixed; q11 = u11, Tt = T symbolic; P = x - u11, u12 = y - T, u21 = t - T
    X2 = jet2(A.x, 0, 0, A.y, A.t)
    dXA = (jet2(A.x - 1, 0, 1, A.y, A.t) - X2) % p
    dXB = (jet2(A.x, 1, 0, A.y - 1, A.t - 1) - X2) % p
    params = ['q11', 'Tt']
else:                        # triple (T, u12, u21) = (x, y, t) fixed; Pp = P, q11 = u11 symbolic (M32's / M36's slice)
    X2 = jet2(0, A.x, 0, A.y, A.t)
    dXA = (jet2(1, A.x, 0, A.y, A.t) - X2) % p
    dXB = (jet2(0, A.x, 1, A.y, A.t) - X2) % p
    params = ['Pp', 'q11']
assert not np.any(S.residual(X2)[rlev <= 2] % p)
assert not np.any(S.residual((X2 + 3 * dXA + 5 * dXB) % p)[rlev <= 2] % p)
# check: sigma maps the residual of a random vector to +- the residual (equivariance of the system)
rng = np.random.default_rng(3)
Xr = rng.integers(0, p, nunk); Xr[lev == 1] = X2[lev == 1]
r1 = S.residual(Xr) % p; r2 = S.residual((sgn * Xr) % p) % p
assert np.all((r1 == r2) | (r1 == (-r2) % p)), 'system not sigma-equivariant in this basis'

J0 = S.jacobian(np.zeros(nunk, dtype=np.int64))
Jb2 = S.jacobian(X2)
Hc = {}
for j in chi_idx:
    if lev[j] > LTOP - 1:
        continue
    e = np.zeros(nunk, dtype=np.int64); e[j] = 1
    Hc[int(j)] = (S.jacobian(e) - J0) % p
u_by_lev = {L: np.array([k for k in u_idx if lev[k] == L]) for L in range(1, LTOP + 1)}
chi_by_lev = {L: np.array([j for j in chi_idx if lev[j] == L]) for L in range(1, LTOP + 1)}
print('bilinear structure extracted (%.1fs)' % (time.time() - t00), flush=True)


def ccal_matrix(L):
    """level-L equation values -> [Delta(B0.grad e_dot + B0.e_br)]_(L-4)  (M18 Lemma 1); also the parity of each condition"""
    chi, u = S.fields(X2)
    B0 = [int(R.d(chi, k)[0]) for k in range(3)]
    rows = rowsL[L]
    M = np.zeros((comb(L - 2, 2), len(rows)), dtype=np.int64)
    for c, i in enumerate(rows):
        nm, _, comp, m = S.rows[i]
        ser = R.zero()
        if nm == 'dot':
            ed = R.zero(); ed[m] = 1
            ser = R.red(sum(B0[k] * R.d(ed, k) for k in range(3)))
        elif nm == 'br':
            ser[m] = B0[comp]
        else:
            continue
        M[:, c] = deg_part(R, lap(R, ser), L - 4)
    par = ['even' if (m[1] + m[2]) % 2 == 1 else 'odd' for m in hom(L - 4)]
    return M % p, par


def matinv(Am):
    n_ = Am.shape[0]
    Rr, piv = rref(np.hstack([Am % p, np.eye(n_, dtype=np.int64)]), p)
    assert piv[:n_] == list(range(n_)), 'singular'
    return Rr[:, n_:]


def indep_rows(Am):
    _, piv = rref(Am.T.copy() % p, p)
    return np.array(piv, dtype=int)


LA = {}
names = []
for L in range(3, LTOP):
    cols, rows = colsL[L], rowsL[L]
    Sig = Jb2[np.ix_(rows, cols)] % p
    _, pc = rref(Sig, p); pc = np.array(pc, dtype=int)
    pr = indep_rows(Sig[:, pc])
    Spp_inv = matinv(Sig[np.ix_(pr, pc)])
    sg = sgn[cols]
    Kp = np.zeros((len(cols), 0), dtype=np.int64); Km = Kp.copy()
    ip = np.nonzero(sg == 1)[0]; im = np.nonzero(sg == -1)[0]
    Np_ = nullspace(Sig[:, ip], p); Nm_ = nullspace(Sig[:, im], p)
    Kp = np.zeros((len(cols), Np_.shape[1]), dtype=np.int64); Kp[ip] = Np_
    Km = np.zeros((len(cols), Nm_.shape[1]), dtype=np.int64); Km[im] = Nm_
    assert Kp.shape[1] + Km.shape[1] == L + 5, (L, Kp.shape, Km.shape)
    Cn, par = ccal_matrix(L + 1)
    LA[L] = dict(cols=cols, rows=rows, pc=pc, pr=pr, Spp_inv=Spp_inv, K=np.hstack([Kp, Km]), ne=Kp.shape[1], no=Km.shape[1],
                 Ccal_next=Cn, par_next=par)
    names += ['e%d_%d' % (L, i) for i in range(Kp.shape[1])] + ['o%d_%d' % (L, i) for i in range(Km.shape[1])]
    print('level %d: kernel %d = %d even + %d odd; stage-%d conditions: %d (%d even, %d odd)'
          % (L, L + 5, Kp.shape[1], Km.shape[1], L + 1, len(par), par.count('even'), par.count('odd')), flush=True)
allnames = names + params
ctx = nmod_mpoly_ctx.get(tuple(allnames), p, Ordering.degrevlex)
gens = dict(zip(allnames, ctx.gens()))
ZERO = ctx.from_dict({})


def const(c):
    c = int(c) % p
    return ctx.from_dict({(0,) * len(allnames): c}) if c else ZERO


def lincomb(coefs, polys):
    out = ZERO
    for c, f in zip(coefs, polys):
        c = int(c)
        if c and not f.is_zero():
            out = out + c * f
    return out


X = [None] * nunk
for i in range(nunk):
    if lev[i] <= 2:
        f = const(X2[i])
        if dXA[i]:
            f = f + int(dXA[i]) * gens[params[0]]
        if dXB[i]:
            f = f + int(dXB[i]) * gens[params[1]]
        X[i] = f


def bilin(G, L, Xloc):
    rows = rowsL[L]
    out = [ZERO] * G.shape[0]
    for l in range(2, L):
        m = L + 1 - l
        if m < 2 or m > L - 1:
            continue
        ks = u_by_lev[m]
        Xk = [Xloc[k] for k in ks]
        for j in chi_by_lev[l]:
            Xj = Xloc[int(j)]
            if Xj.is_zero():
                continue
            C = G @ Hc[int(j)][np.ix_(rows, ks)] % p
            nzr = np.nonzero(np.any(C, axis=1))[0]
            for r_ in nzr:
                y = lincomb(C[r_], Xk)
                if not y.is_zero():
                    out[r_] = out[r_] + Xj * y
    return out


EQ = []          # (stage, parity, poly)
RALL = {}        # stage -> full list of condition polynomials (zeros included), for the validation
for L in range(3, LTOP):
    la = LA[L]
    t0 = time.time()
    G = (-la['Spp_inv']) % p
    Gfull = np.zeros((len(la['pc']), len(la['rows'])), dtype=np.int64); Gfull[:, la['pr']] = G
    part = bilin(Gfull, L, X)
    for i in la['cols']:
        X[i] = ZERO
    for c, f in zip(la['pc'], part):
        X[la['cols'][c]] = f
    jv = [gens['e%d_%d' % (L, i)] for i in range(la['ne'])] + [gens['o%d_%d' % (L, i)] for i in range(la['no'])]
    for c, i in enumerate(la['cols']):
        row = la['K'][c]
        if np.any(row):
            X[i] = X[i] + lincomb(row, jv)
    r = bilin(la['Ccal_next'], L + 1, X)
    RALL[L + 1] = r
    for f, par in zip(r, la['par_next']):
        if not f.is_zero():
            EQ.append((L + 1, par, f))
    print('level %d built; stage %d: %d equations, max terms %d (%.1fs)'
          % (L, L + 1, len(r), max([len(f) for f in r] + [0]), time.time() - t0), flush=True)


# ---- validation: random point, polynomial jet vs M16's residual (pivot rows of every level and the conditions)
def evalp(f, point):
    v = f.subs(point)
    return 0 if v.is_zero() else int(v.leading_coefficient())


rng = np.random.default_rng(1)
point = {nm: int(v) for nm, v in zip(allnames, rng.integers(0, p, len(allnames)))}
Xn = np.zeros(nunk, dtype=np.int64)
for i in range(nunk):
    if X[i] is not None and lev[i] <= LTOP - 1:
        Xn[i] = evalp(X[i], point)
ok = True
for L in range(3, LTOP):
    la = LA[L]
    Y = Xn.copy(); Y[lev > L] = 0
    res = S.residual(Y) % p
    ok &= not np.any(res[la['rows'][la['pr']]])
    resn = res[rowsL[L + 1]]
    vals = la['Ccal_next'] @ resn % p
    mine = np.array([evalp(f, point) for f in RALL[L + 1]])
    ok &= not np.any((vals - mine) % p)
print('validation (random point: pivot rows hold, conditions = Ccal x residual):', bool(ok), flush=True)
tag = A.tag or ('gb1_%d_%d_%d_p%d_L%d' % (A.x, A.y, A.t, p, LTOP)).replace('-', 'm')
out = dict(names=allnames, p=p, L=LTOP, x=A.x, y=A.y, t=A.t, slice=A.slice, params=params,
           eqs=[[st, 'gen', str(f).replace(' ', '')] for st, par, f in EQ])
os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
json.dump(out, open(os.path.join(HERE, 'runs', tag + '.json'), 'w'))
if A.slice == 'base':
    print('guards: W0 = -4 y = %d, det Q = -y t - x^2 = %d, x = %d (x != 0: no invariant jet over the slice)' % (-4 * A.y, -A.y * A.t - A.x ** 2, A.x))
else:
    print('guards: W0 = -4 (T + u12) = %d, 2 s2 = u12 + u21 = %d (both must be non-zero: then W != 0 and S != 0 on the whole slice)' % (-4 * (A.x + A.y), A.y + A.t))
print('MODEL: %d variables (%d kernel coordinates + %s), %d equations, max degree %d; written runs/%s.json (%.1fs)'
      % (len(allnames), len(names), params, len(EQ), max(f.total_degree() for st, par, f in EQ), tag, time.time() - t00), flush=True)
