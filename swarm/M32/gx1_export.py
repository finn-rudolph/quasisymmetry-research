"""M32 gx1: COPY of swarm/M21/export21.py (M21: explicit polynomial model of vacuum stage 10 over a FIXED 2-jet, exact mod p)
with one more family of 2-jets: GENERAL (no parity) AXIS-TYPE second jets  u0 = B0 = e_z,
    Hess chi(0) = [[-P,-T,1],[-T,P,0],[1,0,0]],  Du(0) = [[u11,u12,1],[u21,-u11,0],[-1,0,0]]   (kappa = 1),
jetname "axis:P,T,u11,u12,u21" (integers).  Transverse strain: s1 = u11, s2 = (u12+u21)/2; torsion of the axis = -u12;
Hess_perp psi = [[-T-u21, P+u11],[P+u11, T+u12]]; W0 = 2 (T + u12).  Output goes to swarm/M32/runs.  Original docstring:

M21: explicit polynomial model of vacuum stage 10 over a FIXED 2-jet (exact mod p, python-flint nmod_mpoly).

Parametrisation (all level-L equations are linear in the level-L unknowns with a constant matrix Sigma_L, since the
1-jet is fixed):  X_L = part_L(X_<L) + A_L a_L + J_L j_L,  where K_L = ker Sigma_L, J_L = ker T_{L+1} (junk: invisible one
level up, T_{L+1} = first-generation transfer, a constant matrix for a fixed 2-jet), A_L a complement.  The level-(L+1)
conditions Ccal_{L+1} N_{L+1} = 0 (M18 Lemma 1) split into rank(T_{L+1}) equations that determine a_L polynomially
(constant pivots) and the non-absorbed equations E_{L+1} (Lemma B), which involve the junk variables of levels <= L-1
... (the variables j_L do not enter E_{L+1}).  Model "full": variables j_3..j_8, equations E_6..E_10; its zero set is
exactly the set of stage-9 jets over the 2-jet (modulo the level-9 kernel and the determined coordinates) that extend
to stage 10.  Model "red": the same after eliminating every variable that occurs with a constant pivot.

usage: export21.py <jetname> [prime]     jetname in {x13, gen, x7}   (x7: validation at X7's exact W = 0 solution)
"""
import sys, os, time, gzip, json
from math import comb
import numpy as np
from flint import nmod_mpoly_ctx, Ordering
HERE32 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE32, '..', 'M21'))
from gen21 import *

name = sys.argv[1] if len(sys.argv) > 1 else 'x13'
p = int(sys.argv[2]) if len(sys.argv) > 2 else 32003
MODEL = sys.argv[3] if len(sys.argv) > 3 else 'M33'      # 'M33': junk variables only;  'A63': all kernel coordinates
assert MODEL in ('M33', 'A63')
VP = 'j' if MODEL == 'M33' else 'c'
LTOP = 10
OUT = os.path.join(HERE32, 'runs')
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


def frac(num, den=1):
    return int(num) % p * inv(int(den) % p, p) % p


# ------------------------------------------------------------------ the fixed 2-jet (levels 1, 2) as a stage vector
def jet_from_data(B0, u0, H, U):
    """chi = B0.x + x^T H x / 2,  u = u0 + U x  (U[i][j] = d_j u_i); entries rational (pairs) or ints"""
    chi = R.zero(); u = [R.zero() for _ in range(3)]
    E1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for i in range(3):
        chi[R.idx[E1[i]]] = frac(*B0[i]) if isinstance(B0[i], tuple) else frac(B0[i])
        u[i][0] = frac(u0[i])
        for j in range(3):
            u[i][R.idx[E1[j]]] = frac(U[i][j])
            e = tuple(E1[i][k] + E1[j][k] for k in range(3))
            chi[R.idx[e]] = (chi[R.idx[e]] + frac(H[i][j]) * (inv(2, p) if i == j else inv(2, p))) % p
    return S.pack(chi, u)


if name == 'x13':      # X13's fixed second jet (swarm/X13/result.md, "Main fixed-second-jet experiment")
    X2 = jet_from_data([0, 0, 1], [1, 0, 1], [[0, 0, 1], [0, 1, 0], [1, 0, -1]], [[1, 0, 1], [0, -1, 0], [-1, 0, 0]])
elif name == 'gen':    # a second rational 2-jet in normal form without the reflection y -> -y: a = 2, s = 1, t = 2, lam = 1
    X2 = jet_from_data([0, 0, 1], [2, 0, 1], [[1, 1, 1], [1, 1, 1], [1, 1, -2]], [[1, 1, 3], [3, -1, 3], [-3, -3, 0]])
elif name.startswith('axis:'):
    P_, T_, u11_, u12_, u21_ = [int(v) for v in name[5:].split(',')]
    X2 = jet_from_data([0, 0, 1], [0, 0, 1], [[-P_, -T_, 1], [-T_, P_, 0], [1, 0, 0]], [[u11_, u12_, 1], [u21_, -u11_, 0], [-1, 0, 0]])
    name = 'axis_' + name[5:].replace(',', '_').replace('-', 'm')
elif name == 'x7':     # validation: 2-jet of X7's exact rank-one non-Killing solution (chi = log r + z), W = 0 on it
    src = open(os.path.join(HERE, 'x7_tangent.py')).read().split("S3 = Stage(3, p)")[0]
    src = src.replace("Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10", "Lmax = 10").replace(
        "dd = int(sys.argv[2]) if len(sys.argv) > 2 else 0", "dd = 0").replace("p = P", "p = %d" % p)
    g7 = {}
    exec(src, g7)
    S7, Xseed = g7['seed'](LTOP)
    assert S7.nunk == nunk and not np.any(S7.residual(Xseed) % p)
    X2 = Xseed.copy(); X2[lev >= 3] = 0
else:
    raise SystemExit('unknown jet name')
res2 = S.residual(X2) % p
assert not np.any(res2[rlev <= 2]), '2-jet does not satisfy the level-1,2 equations'

# ------------------------------------------------------------------ bilinear structure of the residual
J0 = S.jacobian(np.zeros(nunk, dtype=np.int64))
Jb2 = S.jacobian(X2)                       # symbol blocks (level L rows x level L cols) and the level-2 pairings
Hc = {}                                    # Hc[j] : rows x u-unknowns, coefficient of X_j X_k in row i  (j a chi unknown)
for j in chi_idx:
    if lev[j] > LTOP - 1:
        continue
    e = np.zeros(nunk, dtype=np.int64); e[j] = 1
    Hc[int(j)] = (S.jacobian(e) - J0) % p
print('bilinear structure extracted, time', round(time.time() - t00, 1), flush=True)
u_by_lev = {L: np.array([k for k in u_idx if lev[k] == L]) for L in range(1, LTOP + 1)}
chi_by_lev = {L: np.array([j for j in chi_idx if lev[j] == L]) for L in range(1, LTOP + 1)}


def ccal_matrix(L):
    """E_L (level-L equation values) -> [Delta(B0.grad e_dot + B0.e_br)]_{L-4}   (M18 Lemma 1)"""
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
    return M % p


def matinv(A):
    n_ = A.shape[0]
    Rr, piv = rref(np.hstack([A % p, np.eye(n_, dtype=np.int64)]), p)
    assert piv[:n_] == list(range(n_)), 'singular'
    return Rr[:, n_:]


def indep_rows(A):
    """indices of rank(A) independent rows"""
    _, piv = rref(A.T.copy() % p, p)
    return np.array(piv, dtype=int)


# ------------------------------------------------------------------ numeric linear algebra per level
LA = {}
for L in range(3, LTOP):
    cols, rows = colsL[L], rowsL[L]
    Sig = Jb2[np.ix_(rows, cols)] % p
    _, pc = rref(Sig, p); pc = np.array(pc, dtype=int)
    pr = indep_rows(Sig[:, pc])
    Spp_inv = matinv(Sig[np.ix_(pr, pc)])
    K = nullspace(Sig, p)
    print('level', L, 'kernel dimension', K.shape[1], '(generic: %d)' % (L + 5), flush=True)
    Cn = ccal_matrix(L + 1)
    Mn = Jb2[np.ix_(rowsL[L + 1], cols)] % p
    T = Cn @ (Mn @ K % p) % p
    _, tp = rref(T, p); tp = np.array(tp, dtype=int)
    Tn = nullspace(T, p)
    Ab = K[:, tp]; Jb = K @ Tn % p
    tr = indep_rows(T[:, tp])
    Binv = matinv(T[np.ix_(tr, tp)])
    F = nullspace(T.T.copy(), p).T
    LA[L] = dict(cols=cols, rows=rows, pc=pc, pr=pr, Spp_inv=Spp_inv, K=K, Ccal_next=Cn, T=T, Ab=Ab, Jb=Jb, tr=tr, Binv=Binv, F=F)
    print('level', L, ': kernel', K.shape[1], 'rank T_%d' % (L + 1), len(tp), 'junk', Jb.shape[1],
          'non-absorbed conditions at stage %d:' % (L + 1), F.shape[0], flush=True)
nj = {L: (LA[L]['Jb'].shape[1] if MODEL == 'M33' else LA[L]['K'].shape[1]) for L in range(3, 9)}
names = [('%s%d_%d' % (VP, L, i)) for L in range(8, 2, -1) for i in range(nj[L])]
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
gens = dict(zip(names, ctx.gens()))
ZERO = ctx.from_dict({})


def const(c):
    c = int(c) % p
    return ctx.from_dict({(0,) * len(names): c}) if c else ZERO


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
        X[i] = const(X2[i])


def bilin(G, L, Xloc):
    """G . N_L(X): N_L = sum over chi unknowns j and u unknowns k with lev j + lev k = L + 1, both levels in [2, L-1]"""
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
            C = G @ Hc[int(j)][np.ix_(rows, ks)] % p           # ncomb x len(ks)
            nzr = np.nonzero(np.any(C, axis=1))[0]
            for r_ in nzr:
                y = lincomb(C[r_], Xk)
                if not y.is_zero():
                    out[r_] = out[r_] + Xj * y
    return out


EQ = {}
stats = []
for L in range(3, 9):
    la = LA[L]
    t0 = time.time()
    # (1) particular solution on the pivot rows
    G = (-la['Spp_inv']) % p
    Gfull = np.zeros((len(la['pc']), len(la['rows'])), dtype=np.int64); Gfull[:, la['pr']] = G
    part = bilin(Gfull, L, X)
    for i in la['cols']:
        X[i] = ZERO
    for c, f in zip(la['pc'], part):
        X[la['cols'][c]] = f
    # (2) free variables of this level: junk coordinates (M33) or all kernel coordinates (A63)
    jv = [gens['%s%d_%d' % (VP, L, i)] for i in range(nj[L])]
    Bas = la['Jb'] if MODEL == 'M33' else la['K']
    for c, i in enumerate(la['cols']):
        row = Bas[c]
        if np.any(row):
            X[i] = X[i] + lincomb(row, jv)
    # (3) level-(L+1) conditions, (4) absorbed coordinates and non-absorbed equations
    r = bilin(la['Ccal_next'], L + 1, X)
    if MODEL == 'M33':
        a = [lincomb((-la['Binv'][q]) % p, [r[i] for i in la['tr']]) for q in range(la['Binv'].shape[0])]
        EQ[L + 1] = [lincomb(la['F'][q], r) for q in range(la['F'].shape[0])]
        # (5) complete level L
        for c, i in enumerate(la['cols']):
            row = la['Ab'][c]
            if np.any(row):
                X[i] = X[i] + lincomb(row, a)
    else:
        EQ[L + 1] = r
    nt = max(len(X[i]) for i in la['cols'])
    stats.append((L, nt))
    print('level', L, 'built: max terms of a jet coefficient', nt, '; stage', L + 1, 'equations:', len(EQ[L + 1]),
          'max terms', max([len(e) for e in EQ[L + 1]] + [0]), 'max degree', max([e.total_degree() for e in EQ[L + 1]] + [0]),
          'time', round(time.time() - t0, 1), flush=True)
# stage 10: E_10 = F_10 Ccal_10 [ N_10(levels <= 8) + M_{10,9} part_9 ],  part_9 = -Sigma_pp^-1 N_9 on the pivot rows
t0 = time.time()
la9 = LA[9]
FC = la9['F'] @ la9['Ccal_next'] % p                                   # 19 x rows_10
for i in colsL[9]:
    X[i] = ZERO                                                        # level 9 handled through the combined functional
e10 = bilin(FC, 10, X)                                                 # pairs (3,8), (4,7), (5,6) [level 9 is zero here]
M109 = Jb2[np.ix_(rowsL[10], colsL[9])] % p
G9 = np.zeros((FC.shape[0], len(la9['rows'])), dtype=np.int64)
G9[:, la9['pr']] = (FC @ M109[:, la9['pc']] % p) @ ((-la9['Spp_inv']) % p) % p
e10b = bilin(G9, 9, X)
EQ[10] = [x_ + y_ for x_, y_ in zip(e10, e10b)]
print('stage 10 equations:', len(EQ[10]), 'max terms', max(len(e) for e in EQ[10]), 'max degree',
      max(e.total_degree() for e in EQ[10]), 'time', round(time.time() - t0, 1), flush=True)
full = [e for L in range(4, 11) for e in EQ.get(L, [])]
full = [e for e in full if not e.is_zero()]
print('MODEL %s:' % MODEL, len(names), 'variables,', len(full), 'equations, total terms', sum(len(e) for e in full),
      'max degree', max(e.total_degree() for e in full), 'time', round(time.time() - t00, 1), flush=True)

# ------------------------------------------------------------------ guard W0 (affine in the level-3 junk variables)
S3 = Stage(3, p)
def w0_at(vals3):
    Xn = np.array([int(X2[i]) if lev[i] <= 2 else 0 for i in range(nunk)], dtype=np.int64)
    sub = {('%s3_%d' % (VP, i)): int(v) for i, v in enumerate(vals3)}
    for i in colsL[3]:
        f = X[i]
        # X[i] for level 3 involves only j3 variables
        val = f.subs({k: sub.get(k, 0) for k in names})
        Xn[i] = int(val.leading_coefficient()) if not val.is_zero() else 0
    bd = base_data(S3, Xn[:S3.nunk])
    return bd['W0'], bd
w00, bd0 = w0_at([0] * nj[3])
W0poly = const(w00)
for i in range(nj[3]):
    e = [0] * nj[3]; e[i] = 1
    wi, _ = w0_at(e)
    W0poly = W0poly + int((wi - w00) % p) * gens['%s3_%d' % (VP, i)]
chk = [int(v) for v in np.random.default_rng(5).integers(0, p, nj[3])]
wchk, _ = w0_at(chk)
_wv = W0poly.subs({('%s3_%d' % (VP, i)): chk[i] for i in range(nj[3])})
assert (0 if _wv.is_zero() else int(_wv.leading_coefficient())) == wchk % p, 'W0 is not affine in the level-3 variables?'
print('guard W0 =', W0poly, ' G0 =', bd0['G0'], ' S(0) nonzero:', bool(np.any(bd0['S0'])), flush=True)


def write_ms(fname, variables, polys, extra=()):
    """msolve input (variables / characteristic / polynomials), xz-compressed; split into parts below 1.9 MB:
    part 0 holds the two header lines and the first polynomials, later parts continue the polynomial list
    (concatenate the decompressed parts in order to get the msolve file)."""
    import lzma
    lines = [str(e).replace(' ', '') for e in polys] + list(extra)
    head = ','.join(variables) + '\n' + str(p) + '\n'
    for f_old in os.listdir(OUT):
        if f_old.startswith(fname + '.part') or f_old == fname + '.xz':
            os.remove(os.path.join(OUT, f_old))
    blob = (head + ',\n'.join(lines) + '\n').encode()
    comp = lzma.compress(blob, preset=9)
    if len(comp) < 1900000:
        open(os.path.join(OUT, fname + '.xz'), 'wb').write(comp)
        return [len(comp)]
    sizes = []; part = 0; cur = head; k = 0
    while k < len(lines):
        cur_lines = []
        while k < len(lines):
            trial = cur_lines + [lines[k]]
            txt = (cur if part == 0 and not cur_lines else '') 
            cur_lines.append(lines[k]); k += 1
            if sum(len(x) for x in cur_lines) > 2500000:
                break
        txt = (head if part == 0 else '') + ',\n'.join(cur_lines) + (',\n' if k < len(lines) else '\n')
        comp = lzma.compress(txt.encode(), preset=9)
        assert len(comp) < 2000000, 'chunk too large'
        open(os.path.join(OUT, fname + '.part%d.xz' % part), 'wb').write(comp)
        sizes.append(len(comp)); part += 1
    return sizes


def used_vars(polys):
    used = set()
    for e in polys:
        degs = e.degrees()
        for nm, dg in zip(names, degs):
            if dg > 0:
                used.add(nm)
    return [nm for nm in names if nm in used]


# ------------------------------------------------------------------ validation hooks (run before the files are written)
def evalp(f, point):
    v = f.subs(point)
    return 0 if v.is_zero() else int(v.leading_coefficient())


def numeric_jet(point):
    Xn = np.zeros(nunk, dtype=np.int64)
    for i in range(nunk):
        if X[i] is not None and lev[i] <= 8:
            Xn[i] = evalp(X[i], point)
    return Xn


def check_random(seed=1):
    """identity check at a random point: polynomial jet vs M16's residual"""
    rng = np.random.default_rng(seed)
    point = {nm: int(v) for nm, v in zip(names, rng.integers(0, p, len(names)))}
    Xn = numeric_jet(point)
    ok = True
    for L in range(3, 9):
        la = LA[L]
        Y = Xn.copy(); Y[lev > L] = 0
        res = S.residual(Y) % p
        ok &= not np.any(res[la['rows'][la['pr']]])                          # pivot rows of level L hold
        if L + 1 <= 9:
            resn = res[rowsL[L + 1]]                                         # level L+1 residual with level L+1 unknowns zero
            if MODEL == 'M33':
                vals = la['F'] @ (la['Ccal_next'] @ resn % p) % p
                absorbed = la['Ccal_next'] @ resn % p
                ok &= not np.any(absorbed[la['tr']] % p)                     # the absorbed conditions hold by construction
            else:
                vals = la['Ccal_next'] @ resn % p
            mine = np.array([evalp(e, point) for e in EQ[L + 1]])
            ok &= not np.any((vals - mine) % p)
    # stage 10: level 9 = particular solution
    Y = Xn.copy(); Y[lev > 8] = 0
    res9 = S.residual(Y) % p
    x9 = np.zeros(len(colsL[9]), dtype=np.int64)
    x9[la9['pc']] = ((-la9['Spp_inv']) % p) @ res9[rowsL[9]][la9['pr']] % p
    Y[colsL[9]] = x9
    res10 = S.residual(Y) % p
    vals = FC @ res10[rowsL[10]] % p
    mine = np.array([evalp(e, point) for e in EQ[10]])
    ok &= not np.any((vals - mine) % p)
    return bool(ok)


print('validation V1 (random point, polynomial model vs M16 residual):', check_random(1), check_random(2), flush=True)

if name == 'x7':
    # V2: the exact X7 solution must be a zero of every equation (with W0 = 0)
    point = {}
    Xn = np.array([int(X2[i]) if lev[i] <= 2 else 0 for i in range(nunk)], dtype=np.int64)
    okc = True
    for L in range(3, 9):
        la = LA[L]
        # coordinates: X_L(seed) = part + Ab a + Jb j  ->  solve for j (a is determined, check consistency)
        pt = dict(point); pt.update({nm: 0 for nm in names if nm not in pt})
        base = np.array([evalp(X[i], pt) for i in la['cols']])            # part + Ab a at j_L = 0 (lower j's inserted)
        diff = (Xseed[la['cols']] - base) % p
        sol, _ = solve_affine(la['Jb'] if MODEL == 'M33' else la['K'], diff, p)
        okc &= sol is not None
        if sol is None:
            break
        for i in range(nj[L]):
            point['%s%d_%d' % (VP, L, i)] = int(sol[i])
    print('V2: X7 exact jet lies in the parametrised family through level 8:', okc)
    if okc:
        vals = [evalp(e, point) for e in full]
        print('V2: all', len(full), 'equations vanish at the exact X7 jet:', not any(vals), ' W0 there:', evalp(W0poly, point), flush=True)
    VAL_POINT = point if okc else None
else:
    VAL_POINT = None

sz = write_ms('core_%s_p%d_%s.ms' % (name, p, MODEL), used_vars(full), full)
print('written runs/core_%s_p%d_%s.ms(.partK).xz' % (name, p, MODEL), sz, 'bytes;  variables used:', len(used_vars(full)), flush=True)
# the same system with the Rabinowitsch variable for the guard:  tW * W0 - 1 = 0   (rank-two stratum W != 0)
sat_terms = []
for mon, cf in W0poly.to_dict().items():
    vs = '*'.join((nm if e_ == 1 else '%s^%d' % (nm, e_)) for nm, e_ in zip(names, mon) if e_)
    sat_terms.append('%d*tW' % int(cf) + ('*' + vs if vs else ''))
sat_line = '+'.join(sat_terms) + '+%d' % (p - 1)
sz2 = write_ms('core_%s_p%d_%s_sat.ms' % (name, p, MODEL), ['tW'] + used_vars(full), full, extra=[sat_line])
print('written runs/core_%s_p%d_%s_sat.ms.xz' % (name, p, MODEL), sz2, flush=True)
json.dump({'jet': name, 'prime': int(p), 'variables': names, 'nj': {str(k): int(v) for k, v in nj.items()},
           'W0': str(W0poly), 'G0': int(bd0['G0']), 'n_equations': int(len(full)),
           'model': MODEL, 'equations_per_stage': {str(L): len([e for e in EQ.get(L, []) if not e.is_zero()]) for L in range(4, 11)},
           'terms': int(sum(len(e) for e in full)), 'max_degree': int(max(e.total_degree() for e in full)),
           'stage_of_equation': [L for L in range(4, 11) for e in EQ.get(L, []) if not e.is_zero()],
           'used_variables': used_vars(full), 'val_point': VAL_POINT},
          open(os.path.join(OUT, 'core_%s_p%d_%s.json' % (name, p, MODEL)), 'w'), indent=1)
print('done, total time', round(time.time() - t00, 1))
