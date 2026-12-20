"""M311: generic order-by-order construction of the helical (E_3) family to eps^P, exact over Q(i).

Same background and conventions as helical_formal.py (cylinder of cyl_kernel.py at lam1 = -48/125, rho = 12, k = 3,
u = theta + kap z, kap = -1/2, x = r - 1). Independent of helical_formal.py's hand-derived K2, K3 and profile formula:
  * x~ := chi_h^{-1}(chi~_h) by Taylor inversion at every eps order:
      x_p = (chi_p - sum_{n>=2} chi_h^{(n)}/n! [delta^n]_p) / chi_h',  delta = sum_q eps^q x_q;
  * lambda~ = Lambda~(x~), Lambda~ = lam0 + lam1 s + sum_{q>=2} eps^q dL_q(s), expanded generically;
  * profile psi~(S~_c) = psi(c) from the full flux functional
      psi~(c) = <int_0^{X~(c,u)} (1+x) B~_z(x,u) dx>_u,  X~(c,.) the inverse of x~(., u),
    imposed at every eps order (it fixes the mean part dL_p of Lambda~ at even p; at odd p it is checked).
  * b_p solves curl b_p - lam b_p - nu_lin B = forcing, div b_p = 0, b_p = O(x) (trace), at each harmonic.
Checks printed: consistency of every forced system, full residual of curl B~ = lambda~ B~ and div B~ per eps order,
profile residual per eps order, admissibility (every x_p = O(x)), and the leading coefficients for comparison with
helical_formal.txt.  Usage: helical_order.py P N.
"""
import sys
from math import factorial
import sympy as sp
I = sp.I
P = int(sys.argv[1]) if len(sys.argv) > 1 else 4
N = int(sys.argv[2]) if len(sys.argv) > 2 else 15
T = 7
kap = sp.Rational(-1, 2)
Bt0, Bz0 = sp.Rational(1, 2), sp.Integer(1)
lam0 = sp.Rational(4, 5)
lam1 = sp.Rational(sys.argv[3]) if len(sys.argv) > 3 else sp.Rational(-48, 125)   # -48/125: rho 12, (E_3)
KM = int(sys.argv[4]) if len(sys.argv) > 4 else 3      # order of the eps^1 mode, b = O(x^KM) (k = KM)
Z0 = sp.Integer(0)
# argv[6] == 'canon': N-independent gauge for the free (E_k) modes: [x^KM] b_theta = 1 at eps^1 (harmonic 1) and
# [x^KM] b_theta = 0 at every harmonic for p >= 2. Default: all free symbols set to 0 (a truncation-dependent
# choice of the homogeneous parts; every choice gives a formal solution, but growth is only meaningful in a fixed gauge).
CANON = len(sys.argv) > 6 and sys.argv[6] == 'canon'
print('P =', P, ' N =', N, ' lam1 =', lam1, ' mode b = O(x^%d)' % KM, ' trusted orders x^0..x^%d' % (T-1),
      ' gauge:', 'canonical' if CANON else 'free symbols = 0', flush=True)

def z(): return [Z0]*N
def one():
    s = z(); s[0] = sp.Integer(1); return s
def add(*a): return [sp.expand(sum((t[i] for t in a), Z0)) for i in range(N)]
def sc(c, a): return [sp.expand(c*t) for t in a]
def mul(a, b): return [sp.expand(sum((a[i]*b[n-i] for i in range(n+1)), Z0)) for n in range(N)]
def dx(a): return [sp.expand((i+1)*a[i+1]) for i in range(N-1)] + [Z0]
def dxn(a, n):
    for _ in range(n):
        a = dx(a)
    return a
def integ(a): return [Z0] + [sp.expand(a[i-1]/i) for i in range(1, N)]
def conj(a): return [sp.expand(sp.conjugate(t)) for t in a]
def inv(a):
    r = z(); r[0] = sp.Integer(1)/sp.sympify(a[0])
    for n in range(1, N):
        r[n] = sp.expand(-sum((a[i]*r[n-i] for i in range(1, n+1)), Z0)/a[0])
    return r
def divx(a, p):
    for i in range(p):
        assert sp.expand(a[i]) == 0, ('divx', p, i, a[i])
    return a[p:] + [Z0]*p
def iszero(a): return all(sp.expand(t) == 0 for t in a)
def low(a, upto=None):
    upto = N if upto is None else upto
    return min([n for n in range(upto) if sp.expand(a[n]) != 0], default=None)
def syms_of(obj):
    s = set()
    if isinstance(obj, dict):
        for v in obj.values():
            s |= syms_of(v)
    elif isinstance(obj, list):
        for v in obj:
            s |= syms_of(v)
    else:
        s |= sp.sympify(obj).free_symbols
    return s
def subs_all(obj, rep):
    if isinstance(obj, dict):
        return {k: subs_all(v, rep) for k, v in obj.items()}
    if isinstance(obj, list):
        return [subs_all(v, rep) for v in obj]
    return sp.expand(sp.sympify(obj).subs(rep))

X1 = z(); X1[0] = sp.Integer(1); X1[1] = sp.Integer(1)
lamS = z(); lamS[0] = lam0; lamS[1] = lam1
Bt = z(); Bz = z(); Bt[0] = Bt0; Bz[0] = Bz0
for n in range(N-1):
    s = sum((lamS[j]*Bz[n-j] for j in range(n+1)), Z0) + sum((lamS[j]*Bz[n-1-j] for j in range(n)), Z0)
    Bt[n+1] = sp.expand((s - Bt[n] - n*Bt[n])/(n+1))
    Bz[n+1] = sp.expand(-sum((lamS[j]*Bt[n-j] for j in range(n+1)), Z0)/(n+1))
Br = z()
B0 = [Br, Bt, Bz]
F1 = add(mul(Bt, inv(X1)), sc(kap, Bz))
assert all(isinstance(t, sp.Rational) for t in F1)
assert F1[0] == 0 and F1[1] == 0
chp = mul(X1, F1)
chd = {1: chp}
for n in range(2, P+2):
    chd[n] = dx(chd[n-1])
inv_chp_x2 = inv(divx(chp, 2))
def div_chp(a): return mul(divx(a, 2), inv_chp_x2)

# Fourier dicts: l -> series (scalars) or l -> [3 series] (vectors)
def hadd(*ds):
    out = {}
    for d in ds:
        for l, v in d.items():
            out[l] = add(out[l], v) if l in out else v
    return out
def hvadd(*ds):
    out = {}
    for d in ds:
        for l, v in d.items():
            out[l] = [add(out[l][i], v[i]) for i in range(3)] if l in out else v
    return out
def hsc(c, d): return {l: sc(c, v) for l, v in d.items()}
def hp(A, Bd):
    out = {}
    for l1, a in A.items():
        for l2, b in Bd.items():
            m = mul(a, b)
            out[l1+l2] = add(out[l1+l2], m) if (l1+l2) in out else m
    return out
def hvec(nu, b):
    out = {}
    for l1, a in nu.items():
        for l2, bb in b.items():
            cur = out.get(l1+l2, [z(), z(), z()])
            out[l1+l2] = [add(cur[i], mul(a, bb[i])) for i in range(3)]
    return out
def hdx(d, n): return {l: dxn(v, n) for l, v in d.items()}

def rcurl(b, l):
    br, bt, bz = b
    return [add(sc(I*l, bz), sc(-I*l*kap, mul(X1, bt))),
            mul(X1, add(sc(I*l*kap, br), sc(-1, dx(bz)))),
            add(dx(mul(X1, bt)), sc(-I*l, br))]
def rdiv(b, l):
    br, bt, bz = b
    return add(dx(mul(X1, br)), sc(I*l, bt), sc(I*l*kap, mul(X1, bz)))

def solve_harm(l, f, kmin, free_n0=False, E=None, tag=''):
    E = N-2 if E is None else E
    syms = []
    b = []
    for c in 'rtz':
        co = list(sp.symbols(f'{c}{tag}_{kmin}:{N}'))
        syms += co
        b.append([Z0]*kmin + co)
    n0 = None
    if free_n0:
        n0 = list(sp.symbols(f'n{tag}_0:{N}')); syms += n0
    rc = rcurl(b, l)
    eqs = []
    for i in range(3):
        if l != 0:
            e = add(mul(F1, mul(X1, rc[i])), sc(-1, mul(mul(mul(X1, X1), F1), mul(lamS, b[i]))),
                    sc(lam1/(I*l), mul(mul(X1, X1), mul(b[0], B0[i]))),
                    sc(-1, mul(mul(mul(X1, X1), F1), f[i])))
        else:
            e = add(rc[i], sc(-1, mul(X1, mul(lamS, b[i]))), sc(-1, mul(X1, mul(n0, B0[i]))),
                    sc(-1, mul(X1, f[i])))
        eqs += e[:E]
    eqs += rdiv(b, l)[:E]
    sol = sp.linsolve(eqs, syms)
    if sol == sp.S.EmptySet:
        return None
    (s,) = sol
    rep = dict(zip(syms, s))
    bsol = [[sp.expand(sp.sympify(t).subs(rep)) for t in comp] for comp in b]
    nsol = [sp.expand(sp.sympify(t).subs(rep)) for t in n0] if free_n0 else None
    return bsol, nsol

def chi_of(bl, l):   # helical flux of harmonic l: d_r chi = r b^u, d_u chi = -r b_r
    if l != 0:
        return sc(-1/(I*l), mul(X1, bl[0]))
    return integ(add(bl[1], sc(kap, mul(X1, bl[2]))))

# eps-power coefficients of (sum_q eps^q src[q])^n, src[q]: dict l -> series
def dpow(src, n, m, memo):
    if n == 0:
        return {0: one()} if m == 0 else {}
    if m < n:
        return {}
    if n == 1:
        return src.get(m, {})
    key = (n, m)
    if key in memo:
        return memo[key]
    out = {}
    for q in range(1, m-n+2):
        if q in src and src[q]:
            out = hadd(out, hp(src[q], dpow(src, n-1, m-q, memo)))
    memo[key] = out
    return out

b = {}      # p -> l -> [br, bt, bz]
xs = {}     # p -> l -> x_p (label change)
nu = {}     # p -> l -> nu_p (lambda~ - lambda at eps^p)
dL = {}     # p -> series, Lambda~ change at eps^p
Xs = {}     # p -> l -> X_p (inverse label, as series in c)
memoD = {}
memoE = {}
G0 = integ(mul(X1, Bz))

def K_and_S(p):
    D = {n: dpow(xs, n, p, memoD) for n in range(2, p+1)}
    Ksum = {}
    for n in range(2, p+1):
        Ksum = hadd(Ksum, hsc(sp.Rational(1, factorial(n)), hp({0: chd[n]}, D[n])))
    K = {l: sc(-1, div_chp(v)) for l, v in Ksum.items()}
    S = {}
    for q in range(2, p):
        if q not in dL:
            continue
        for n in range(1, p-q+1):
            S = hadd(S, hsc(sp.Rational(1, factorial(n)), hp({0: dxn(dL[q], n)}, dpow(xs, n, p-q, memoD))))
    return K, S

def X_order(p, xs_p):
    """X_p = - sum_{q=1}^{p} sum_{n=0}^{p-q} x_q^{(n)}/n! [dX^n]_{p-q}  (uses X_m, m < p, and x_q, q <= p)."""
    src = dict(xs); src[p] = xs_p
    out = {}
    for q in range(1, p+1):
        for n in range(0, p-q+1):
            En = dpow(Xs, n, p-q, memoE)
            if not En:
                continue
            out = hadd(out, hsc(-sp.Rational(1, factorial(n)), hp(hdx(src[q], n), En)))
    return out

def profile_order(p, bp, Xp):
    """[eps^p] of psi~(c) - psi(c), the l = 0 part: sum_{q,n} G_q^{(n)}/n! [dX^n]_{p-q}."""
    Xsrc = dict(Xs); Xsrc[p] = Xp
    memo = {}
    tot = z()
    for q in range(0, p+1):
        if q == 0:
            Gq = {0: G0}
        else:
            bq = b[q] if q < p else bp
            Gq = {l: integ(mul(X1, v[2])) for l, v in bq.items()}
        for n in range(0, p-q+1):
            if q == 0 and n == 0:
                continue
            En = dpow(Xsrc, n, p-q, memo) if n >= 1 else ({0: one()} if p == q else {})
            if not En:
                continue
            term = hp(hdx(Gq, n), En)
            if 0 in term:
                tot = add(tot, sc(sp.Rational(1, factorial(n)), term[0]))
    return tot

# ---------------- eps^1 ----------------
res = solve_harm(1, [z(), z(), z()], KM, tag='m')
assert res is not None
b1p, _ = res
lowsyms = set()
for comp in b1p:
    for t in comp[:7]:
        lowsyms |= sp.sympify(t).free_symbols
assert len(lowsyms) == 1, lowsyms
amp = list(lowsyms)[0]
rep = {s: (1 if s == amp else 0) for s in syms_of(b1p)}
if CANON:
    rep0 = {s: 0 for s in syms_of(b1p) if s != amp}
    lead = sp.expand(sp.sympify(b1p[1][KM]).subs(rep0))      # = a * amp
    a = sp.expand(lead.coeff(amp))
    assert a != 0 and sp.expand(lead - a*amp) == 0
    rep = dict(rep0); rep[amp] = 1/a
b1p = subs_all(b1p, rep)
b[1] = {1: b1p, -1: [conj(c) for c in b1p]}
xs[1] = {l: div_chp(chi_of(b[1][l], l)) for l in (1, -1)}
nu[1] = {l: sc(lam1, xs[1][l]) for l in (1, -1)}
Xs[1] = X_order(1, xs[1])
print('eps^1: mode amplitude symbol', amp, '; b1_r leading (x^KM, x^KM+1)', b1p[0][KM:KM+2], flush=True)

consistent = True
for p in range(2, P+1):
    K, S = K_and_S(p)
    forc = {}
    for a in range(1, p):
        forc = hvadd(forc, hvec(nu[a], b[p-a]))
    bp, xsp, nup = {}, {}, {}
    for l in range(p, 0, -2):
        nk = add(sc(lam1, K.get(l, z())), S.get(l, z()))
        fl = forc.get(l, [z(), z(), z()])
        f = [add(fl[i], mul(nk, B0[i])) for i in range(3)]
        assert not syms_of(f)
        lf = min([v for v in (low(c) for c in f) if v is not None], default=None)
        r = solve_harm(l, f, 1, tag=f'{p}{l}')
        print(f'eps^{p}: l={l}: forcing from x^{lf}; system consistent: {r is not None}', flush=True)
        if r is None:
            consistent = False
            continue
        bl, _ = r
        if CANON:
            fr = syms_of(bl)
            lowf = set()
            for comp in bl:
                for t in comp[:T]:
                    lowf |= sp.sympify(t).free_symbols
            bl = subs_all(bl, {s: 0 for s in fr - lowf})
            assert len(lowf) <= 1, ('more than one low-order free symbol', p, l, lowf)
            if lowf:
                s0 = list(lowf)[0]
                e = sp.expand(bl[1][KM])
                a = sp.expand(e.coeff(s0))
                assert a != 0 and not syms_of(sp.expand(e - a*s0))
                bl = subs_all(bl, {s0: -sp.expand(e - a*s0)/a})
            print(f'  gauge: [x^{KM}] b_theta = {bl[1][KM]} (low-order free symbols {sorted(map(str, lowf))})',
                  flush=True)
        bl = subs_all(bl, {s: 0 for s in syms_of(bl)})
        bp[l] = bl; bp[-l] = [conj(c) for c in bl]
        for ll in (l, -l):
            xsp[ll] = add(div_chp(chi_of(bp[ll], ll)), K.get(ll, z()))
            nup[ll] = add(sc(lam1, xsp[ll]), S.get(ll, z()))
    if p % 2 == 0:
        f0 = forc.get(0, [z(), z(), z()])
        print(f'eps^{p}: l=0 radial constraint (must vanish):', [sp.expand(t) for t in f0[0][:T]], flush=True)
        r = solve_harm(0, f0, 1, free_n0=True, tag=f'{p}0')
        print(f'eps^{p}: l=0 system consistent: {r is not None}', flush=True)
        if r is None:
            consistent = False
        else:
            b0l, n0 = r
            bp[0] = b0l
            xsp[0] = add(div_chp(chi_of(b0l, 0)), K.get(0, z()))
            Xp = X_order(p, xsp)
            prof = profile_order(p, bp, Xp)
            free = sorted(syms_of([b0l, n0]), key=str)
            npr = min(N-3, max(N-2-p, T+1))      # impose c^0..c^{npr-1}; at least the trusted orders and one more
            if CANON:
                npr = N-3                        # canonical runs: impose the profile as far as the series reach
            psol = sp.linsolve([sp.expand(t) for t in prof[:npr]], free)
            print(f'eps^{p}: profile solvable (orders c^0..c^{npr-1}): {psol != sp.S.EmptySet}', flush=True)
            if psol == sp.S.EmptySet:
                consistent = False
                del bp[0], xsp[0]
            else:
                (ps,) = psol
                rep = dict(zip(free, ps))
                left = syms_of(list(ps))
                rep = {s: sp.sympify(v).subs({t: 0 for t in left}) for s, v in rep.items()}
                rep.update({t: 0 for t in left})
                bp[0] = subs_all(b0l, rep)
                n0 = subs_all(n0, rep)
                xsp[0] = add(div_chp(chi_of(bp[0], 0)), K.get(0, z()))
                nup[0] = n0
                dL[p] = add(n0, sc(-lam1, xsp[0]), sc(-1, S.get(0, z())))
                print(f'  dL_{p} (x^0..x^6):', dL[p][:7], flush=True)
    b[p], xs[p], nu[p] = bp, xsp, nup
    assert not syms_of([bp, xsp, nup])
    Xs[p] = X_order(p, xs[p])
    memoD.clear(); memoE.clear()

# ---------------- checks ----------------
print('---- checks ----', flush=True)
nu0 = {0: lamS}
b0 = {0: B0}
allok = consistent
for p in range(1, P+1):
    if p not in b:
        continue
    rhs = {}
    for a in range(0, p+1):
        na = nu0 if a == 0 else nu.get(a, {})
        bb = b0 if p-a == 0 else b.get(p-a, {})
        rhs = hvadd(rhs, hvec(na, bb))
    lowres = None
    for l in sorted(set(b[p]) | set(rhs)):
        bl = b[p].get(l, [z(), z(), z()])
        rc = rcurl(bl, l)
        rr = rhs.get(l, [z(), z(), z()])
        for comp in [add(rc[i], sc(-1, mul(X1, rr[i]))) for i in range(3)] + [rdiv(bl, l)]:
            v = low(comp, N-3)
            if v is not None and (lowres is None or v < lowres):
                lowres = v
    prof = profile_order(p, b[p], Xs[p])
    lp = low(prof, N-3)
    adm = min([v for v in (low(s, N-4) for s in xs[p].values()) if v is not None], default=None)
    ok = (lowres is None or lowres >= T) and (lp is None or lp >= T) and (adm is None or adm >= 1)
    allok = allok and ok
    print(f'eps^{p}: lowest nonzero residual order {lowres}; profile residual from x^{lp}; '
          f'min order of x_p {adm}; harmonics {sorted(b[p])}; ok {ok}', flush=True)
print('compare helical_formal.txt: n0 at eps^2 =', nu[2][0][:5] if 2 in nu and 0 in nu[2] else None, flush=True)
print('compare helical_formal.txt: x1 leading =', xs[1][1][:4], flush=True)
print('FINAL: all forced systems consistent and all checks pass to eps^%d:' % P, allok, flush=True)

# optional (argv[5] == 'growth'): size of the eps-coefficients, a weak indication on convergence in eps.
# A_p = max over harmonics, components and x^0..x^6 of |coefficient|; d_p = |[x^3] dL_p| (even p).
if len(sys.argv) > 5 and sys.argv[5] == 'growth':
    TR = N - 5      # x-orders trusted for this report (the residual check is zero through x^{N-4} at least)
    print('---- growth (floats of exact values; x-orders <= %d) ----' % TR, flush=True)
    print('m_p = lowest x-order of b_p (all harmonics, components); c_p(i) = max |[x^{m_p+i}] b_p|', flush=True)
    prev = None
    for p in range(1, P+1):
        if p not in b:
            break
        orders = [low(comp, TR+1) for l in b[p] for comp in b[p][l]]
        orders = [o for o in orders if o is not None]
        mp = min(orders) if orders else None
        cs = []
        if mp is not None:
            for i in range(3):
                n = mp + i
                if n <= TR:
                    cs.append(max(float(sp.Abs(comp[n])) for l in b[p] for comp in b[p][l]))
        A = max(float(sp.Abs(t)) for l in b[p] for comp in b[p][l] for t in comp[:T])
        dlow = low(dL[p], TR+1) if p in dL else None
        dval = float(sp.Abs(dL[p][dlow])) if dlow is not None else None
        ratio = (cs[0]/prev) if (cs and prev) else None
        print(f'p = {p}: m_p = {mp}  c_p(0,1,2) = {["%.4e" % c for c in cs]}  c_p(0)/c_(p-1)(0) = '
              f'{None if ratio is None else "%.4f" % ratio}  max|b_p| on x^0..x^{T-1} = {A:.4e}  '
              f'dL_p: lowest order {dlow}, |coef| {None if dval is None else "%.4e" % dval}', flush=True)
        prev = cs[0] if cs else None
