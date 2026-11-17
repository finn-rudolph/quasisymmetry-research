"""[M36: unmodified COPY of swarm/M32/gx7_export_sym.py, so that the output lands in swarm/M36/runs]
M32 gx7: stage <= LTOP (default 9) model of GENERAL vacuum jets at an axis-type point with a PARITY-ADAPTED kernel
basis and, optionally, the two parity-odd second-jet parameters (P, u11) SYMBOLIC.  Exact mod p (python-flint
nmod_mpoly); built on M16's jet library (swarm/M16/vj.py) in the way of M21's export21.py (model A63: every kernel
coordinate of the levels 3..LTOP-1 is a variable; the equations are the conditions Ccal_(L+1) N_(L+1), L+1 <= LTOP).

Second jet (normal form, kappa = 1):  u0 = B0 = e_z,
    Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]],    grad u(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]].
Half-turn sigma about e_x (the Frenet normal):  (chi, u) -> (-chi o sigma, -sigma_* u) maps jets to jets and acts
diagonally (+-1) on M16's unknowns; P and u11 are odd, T, u12, u21 even.  Kernel coordinates: e<L>_<i> (even),
o<L>_<i> (odd).  Each condition is a coefficient of a monomial x^a y^b z^c of Phi; for invariant data Phi is
sigma-odd, so the conditions with b + c even vanish identically at o = 0, P = u11 = 0: they are the ODD equations
(odd functions of (o, P, u11)); those with b + c odd are the EVEN equations (the conditions of the invariant jets).

usage: gx7_export_sym.py T u12 u21 [--P v|sym] [--u11 v|sym] [--p prime] [--L 9] [--tag name]
Writes runs/<tag>.json (names, parity of equations, polynomials as strings).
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
ap.add_argument('T', type=int); ap.add_argument('u12', type=int); ap.add_argument('u21', type=int)
ap.add_argument('--P', default='sym'); ap.add_argument('--u11', default='sym')
ap.add_argument('--p', type=int, default=32003)
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--tag', default='')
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


symP, sym11 = (A.P == 'sym'), (A.u11 == 'sym')
P0 = 0 if symP else int(A.P); a0 = 0 if sym11 else int(A.u11)
X2 = jet2(P0, A.T, a0, A.u12, A.u21)
dXP = (jet2(P0 + 1, A.T, a0, A.u12, A.u21) - X2) % p
dX11 = (jet2(P0, A.T, a0 + 1, A.u12, A.u21) - X2) % p
assert not np.any(S.residual(X2)[rlev <= 2] % p)
assert not np.any(S.residual((X2 + 3 * dXP + 5 * dX11) % p)[rlev <= 2] % p)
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
params = (['Pp'] if symP else []) + (['q11'] if sym11 else [])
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
        if symP and dXP[i]:
            f = f + int(dXP[i]) * gens['Pp']
        if sym11 and dX11[i]:
            f = f + int(dX11[i]) * gens['q11']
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
# parity check of the equations: f(e, -o, -P, -u11) = +f (even) or -f (odd)
flip = [(-gens[n]) if (n[0] == 'o' or n in params) else gens[n] for n in allnames]
okpar = True
for st, par, f in EQ:
    g2 = f.compose(*flip)
    okpar &= (g2 - f).is_zero() if par == 'even' else (g2 + f).is_zero()
print('parity of the equations as labelled:', bool(okpar), flush=True)
tag = A.tag or ('gx7_%d_%d_%d_P%s_u%s_p%d_L%d' % (A.T, A.u12, A.u21, A.P, A.u11, p, LTOP)).replace('-', 'm')
out = dict(names=allnames, p=p, L=LTOP, T=A.T, u12=A.u12, u21=A.u21, P=A.P, u11=A.u11, params=params,
           eqs=[[st, par, str(f).replace(' ', '')] for st, par, f in EQ])
json.dump(out, open(os.path.join(HERE, 'runs', tag + '.json'), 'w'))
print('MODEL: %d variables (%d kernel coordinates + %s), %d equations (%d even, %d odd), max degree %d; written runs/%s.json (%.1fs)'
      % (len(allnames), len(names), params, len(EQ), sum(1 for e in EQ if e[1] == 'even'), sum(1 for e in EQ if e[1] == 'odd'),
         max(f.total_degree() for st, par, f in EQ), tag, time.time() - t00), flush=True)
