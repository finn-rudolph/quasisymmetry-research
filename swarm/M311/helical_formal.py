"""M311: nonlinear persistence test at the case-3 exception (E_3) in a force-free cylinder, exact over Q(i).

Background B (cylinder, as in cyl_kernel.py): Bt(1) = 1/2, Bz(1) = 1, lam = 4/5 + lam1 x, x = r - 1, shearless
resonant at x = 0 for u = theta + kappa z, kappa = -1/2.  lam1 = -48/125 gives rho = 12, i.e. (E_3): k = 3.
Second field: helically symmetric, B~ = B + eps b1 + eps^2 b2 + eps^3 b3, functions of (x, u), harmonics e^{i l u}.
  * lambda~ = Lambda~(x~) with x~ := chi_h^{-1}(chi~_h), chi~_h the helical flux of B~ (d_r chi = r B^u,
    d_u chi = -r B_r), chi_h that of B. So lambda~ is a flux function of B~ by construction, and B~ has the
    level sets of chi~_h as tori (for k >= 3 they are graphs x = c (1 + O(c^{k-2}))).
  * Lambda~ = lam + eps^2 dLam2 + ...; dLam2 (equivalently the mean part n0 of nu2) is fixed by the profile:
    psi~(S~_c) = psi(c) for S~_c = {x~ = c}. This is (H6): helical flux = F(toroidal flux) with B's F.
  * The trace is fixed: b_p = O(x) for all p. b1 = the (E_3) mode (b = O(x^3)) of harmonics +-1.
At each order eps^p, b_p solves the linearisation at B with a forcing from lower orders. An obstruction would
show as an inconsistent linear system (EmptySet), or as a radial l = 0 constraint <nu b_r> != 0, or as a
violated profile condition. The script prints what it finds and checks the full equations at the end.
"""
import sympy as sp
I = sp.I
N = 15            # series length (orders 0..N-1)
T = 7             # orders trusted for the final residual check
x = sp.symbols('x')
kap = sp.Rational(-1, 2)
Bt0, Bz0 = sp.Rational(1, 2), sp.Integer(1)
lam0 = sp.Rational(4, 5)
lam1 = sp.Rational(-48, 125)

def z(): return [sp.Integer(0)]*N
def add(*a): return [sp.expand(sum(t[i] for t in a)) for i in range(N)]
def sc(c, a): return [sp.expand(c*t) for t in a]
def mul(a, b): return [sp.expand(sum(a[i]*b[n-i] for i in range(n+1))) for n in range(N)]
def dx(a): return [sp.expand((i+1)*a[i+1]) for i in range(N-1)] + [sp.Integer(0)]
def integ(a): return [sp.Integer(0)] + [sp.expand(a[i-1]/i) for i in range(1, N)]
def conj(a): return [sp.expand(sp.conjugate(t)) for t in a]
def inv(a):  # 1/a for a[0] != 0
    r = [sp.Integer(0)]*N; r[0] = sp.Integer(1)/sp.sympify(a[0])
    for n in range(1, N):
        r[n] = sp.expand(-sum(a[i]*r[n-i] for i in range(1, n+1))/a[0])
    return r
def divx(a, p):  # a / x^p, a must vanish to order p
    for i in range(p):
        assert sp.simplify(a[i]) == 0, ('divx', p, i, a[i])
    return a[p:] + [sp.Integer(0)]*p
X1 = [sp.Integer(0)]*N; X1[0] = sp.Integer(1); X1[1] = sp.Integer(1)          # r = 1 + x
lamS = [sp.Integer(0)]*N; lamS[0] = lam0; lamS[1] = lam1

# background: r Bt' = r lam Bz - Bt, Bz' = -lam Bt
Bt = [sp.Integer(0)]*N; Bz = [sp.Integer(0)]*N; Bt[0] = Bt0; Bz[0] = Bz0
L = lamS
for n in range(N-1):
    s = sum(L[j]*Bz[n-j] for j in range(n+1)) + sum(L[j]*Bz[n-1-j] for j in range(n))
    Bt[n+1] = sp.expand((s - Bt[n] - n*Bt[n])/(n+1))
    Bz[n+1] = sp.expand(-sum(L[j]*Bt[n-j] for j in range(n+1))/(n+1))
Br = z()
invr = inv(X1)
F1 = add(mul(Bt, invr), sc(kap, Bz))                      # B.grad u
print('F1 =', F1[:4], flush=True)
assert all(isinstance(t, sp.Rational) for t in F1), 'inexact background'
assert F1[0] == 0 and F1[1] == 0
chp = mul(X1, F1)                                          # chi_h'
chpp = dx(chp); chppp = dx(chpp)
inv_chp_x2 = inv(divx(chp, 2))                             # x^2 / chi_h'
def div_chp(a): return mul(divx(a, 2), inv_chp_x2)         # a / chi_h'
inv_F1_x2 = inv(divx(F1, 2))
def div_F1(a): return mul(divx(a, 2), inv_F1_x2)

def rcurl(b, l):  # r * curl b for harmonic l (u = theta + kap z)
    br, bt, bz = b
    return [add(sc(I*l, bz), sc(-I*l*kap, mul(X1, bt))),
            mul(X1, add(sc(I*l*kap, br), sc(-1, dx(bz)))),
            add(dx(mul(X1, bt)), sc(-I*l, br))]
def rdiv(b, l):
    br, bt, bz = b
    return add(dx(mul(X1, br)), sc(I*l, bt), sc(I*l*kap, mul(X1, bz)))

def solve_harm(l, f, kmin, free_n0=False, E=N-2):
    """curl b - lam b - nu_lin B = f, div b = 0, b = O(x^kmin).  l != 0: nu_lin = lam1 chi_l/chi_h' with
    chi_l = -r b_r/(i l); equation multiplied by r^2 F1.  l = 0: nu_lin = n0(x) unknown, multiplied by r."""
    syms = []
    b = []
    for c in 'rtz':
        co = list(sp.symbols(f'{c}{kmin}:{N}'))
        syms += co
        b.append([sp.Integer(0)]*kmin + co)
    n0 = None
    if free_n0:
        n0 = list(sp.symbols(f'n0:{N}')); syms += n0
    rc = rcurl(b, l)
    Bv = [Br, Bt, Bz]
    eqs = []
    for i in range(3):
        if l != 0:
            e = add(mul(F1, mul(X1, rc[i])), sc(-1, mul(mul(mul(X1, X1), F1), mul(lamS, b[i]))),
                    sc(lam1/(I*l), mul(mul(X1, X1), mul(b[0], Bv[i]))),
                    sc(-1, mul(mul(mul(X1, X1), F1), f[i])))
        else:
            e = add(rc[i], sc(-1, mul(X1, mul(lamS, b[i]))), sc(-1, mul(X1, mul(n0, Bv[i]))),
                    sc(-1, mul(X1, f[i])))
        eqs += e[:E]
    eqs += rdiv(b, l)[:E]
    sol = sp.linsolve(eqs, syms)
    if sol == sp.S.EmptySet:
        return None
    (s,) = sol
    sub = dict(zip(syms, s))
    bsol = [[sp.expand(sp.sympify(t).subs(sub)) if not isinstance(t, int) else t for t in comp] for comp in b]
    nsol = [sp.expand(sp.sympify(t).subs(sub)) for t in n0] if free_n0 else None
    free = set()
    for comp in bsol:
        for t in comp:
            free |= sp.sympify(t).free_symbols
    if nsol:
        for t in nsol:
            free |= sp.sympify(t).free_symbols
    return bsol, nsol, free

def setfree(obj, free, val=0, keep=None):
    rep = {s: (1 if (keep is not None and s == keep) else val) for s in free}
    return [[sp.expand(sp.sympify(t).subs(rep)) for t in comp] for comp in obj]

def prod_harm(A, Bd):  # Fourier product of dicts l -> series
    out = {}
    for l1, a in A.items():
        for l2, b in Bd.items():
            out[l1+l2] = add(out.get(l1+l2, z()), mul(a, b))
    return out
def vec_prod(nu, b):  # dict l -> nu series, dict l -> [br,bt,bz]
    out = {}
    for l1, a in nu.items():
        for l2, bb in b.items():
            cur = out.get(l1+l2, [z(), z(), z()])
            out[l1+l2] = [add(cur[i], mul(a, bb[i])) for i in range(3)]
    return out

# ---------------- eps^1: the (E_3) mode, harmonics +-1 -----------------
res = solve_harm(1, [z(), z(), z()], 3)
assert res is not None
b1p, _, free = res
low = set()
for comp in b1p:
    for t in comp[:7]:
        low |= sp.sympify(t).free_symbols
print('eps^1: free parameters', sorted(map(str, free)), ' those entering orders < 7:', sorted(map(str, low)),
      flush=True)
assert len(low) == 1
amp = list(low)[0]
b1p = setfree(b1p, free, 0, keep=amp)
print('  b1_r(l=1) leading:', b1p[0][3:6], flush=True)
b1 = {1: b1p, -1: [conj(c) for c in b1p]}
x1 = {l: sc(-1/(I*l), div_F1(b1[l][0])) for l in (1, -1)}    # x1_l = chi_l/chi_h' = -b_r/(i l F1)
nu1 = {l: sc(lam1, x1[l]) for l in (1, -1)}
print('  x1 (tilt) leading:', x1[1][:4], '  -> tilt order j0 = 2 expected', flush=True)

# ---------------- eps^2: harmonics 0, +-2 -----------------
x1sq = prod_harm(x1, x1)
K2 = {l: sc(-sp.Rational(1, 2), div_chp(mul(chpp, x1sq[l]))) for l in x1sq}    # x2 = chi2/chi_h' + K2
f2 = vec_prod(nu1, b1)
print('eps^2: radial l=0 constraint <nu1 b1_r> =', [sp.simplify(t) for t in f2[0][0][:T]], flush=True)
# l = 2
f2_2 = [add(f2[2][i], sc(lam1, mul(K2[2], [Br, Bt, Bz][i]))) for i in range(3)]
res = solve_harm(2, f2_2, 1)
print('  l=2 forced system consistent:', res is not None, flush=True)
b2p, _, free2 = res
print('  l=2 free parameters:', sorted(map(str, free2)), flush=True)
b2p = setfree(b2p, free2, 0)
# l = 0 (mean): nu2_0 = n0 free, fixed by the profile
res0 = solve_harm(0, f2[0], 1, free_n0=True)
print('  l=0 forced system consistent:', res0 is not None, flush=True)
b20, n0, free0 = res0
print('  l=0 free parameters:', sorted(map(str, free0)), flush=True)
# profile at eps^2: P2(c) = W <X2> + W'/2 <X1^2> + (1+c) <b1_z X1> + int_0^c (1+x) b2_z,0 = 0
W = mul(X1, Bz)
X1d = {l: sc(-1, x1[l]) for l in x1}
r_bu0 = add(b20[1], sc(kap, mul(X1, b20[2])))               # r b^u for l = 0
chi2_0 = integ(r_bu0)
x2_0 = add(div_chp(chi2_0), K2[0])
mean_x1dx1 = add(mul(dx(x1[1]), x1[-1]), mul(dx(x1[-1]), x1[1]))
mX2 = add(sc(-1, x2_0), mean_x1dx1)
mX1sq = add(mul(X1d[1], X1d[-1]), mul(X1d[-1], X1d[1]))
mb1X1 = add(mul(b1[1][2], X1d[-1]), mul(b1[-1][2], X1d[1]))
P2 = add(mul(W, mX2), sc(sp.Rational(1, 2), mul(dx(W), mX1sq)), mul(X1, mb1X1), integ(mul(X1, b20[2])))
peqs = [sp.expand(t) for t in P2[:N-3]]
psol = sp.linsolve(peqs, sorted(free0, key=str))
print('  profile equations solvable:', psol != sp.S.EmptySet, flush=True)
(ps,) = psol
rep = dict(zip(sorted(free0, key=str), ps))
leftover = set()
for t in ps:
    leftover |= sp.sympify(t).free_symbols
rep = {s: sp.sympify(v).subs({t: 0 for t in leftover}) for s, v in rep.items()}
b20 = [[sp.expand(sp.sympify(t).subs(rep)) for t in comp] for comp in b20]
n0 = [sp.expand(sp.sympify(t).subs(rep)) for t in n0]
r_bu0 = add(b20[1], sc(kap, mul(X1, b20[2])))               # recompute with the profile solution substituted
chi2_0 = integ(r_bu0)
x2_0 = add(div_chp(chi2_0), K2[0])
P2chk = add(mul(W, add(sc(-1, x2_0), mean_x1dx1)), sc(sp.Rational(1, 2), mul(dx(W), mX1sq)), mul(X1, mb1X1),
            integ(mul(X1, b20[2])))
print('  profile residual after substitution (x^0..x^%d):' % (N-4), [sp.simplify(t) for t in P2chk[:N-3]], flush=True)
lefts = set()
for comp in b20:
    for t in comp:
        lefts |= sp.sympify(t).free_symbols
for t in n0 + chi2_0:
    lefts |= sp.sympify(t).free_symbols
assert not lefts, ('symbols left at eps^2', lefts)
print('  leftover (top-order) parameters set to 0:', sorted(map(str, leftover)), flush=True)
print('  n0 (mean lambda change at eps^2, x^0..x^6):', n0[:7], flush=True)
print('  b2_0 leading (theta, z):', b20[1][:5], b20[2][:5], flush=True)
b2 = {0: b20, 2: b2p, -2: [conj(c) for c in b2p]}
# x2 for all harmonics, nu2
chi2 = {0: chi2_0, 2: sc(-1/(I*2), mul(X1, b2[2][0])), -2: sc(-1/(I*(-2)), mul(X1, b2[-2][0]))}
x2 = {l: add(div_chp(chi2[l]), K2.get(l, z())) for l in (0, 2, -2)}
dLam2 = add(n0, sc(-lam1, x2[0]))                          # nu2_0 = lam1 x2_0 + dLam2 = n0
nu2 = {0: n0, 2: sc(lam1, x2[2]), -2: sc(lam1, x2[-2])}
print('  dLam2 (change of Lambda~ at eps^2):', dLam2[:7], flush=True)

# ---------------- eps^3: harmonics +-1, +-3 -----------------
x1x2 = prod_harm(x1, x2); x1cu = prod_harm(x1sq, x1)
K3 = {l: sc(-1, div_chp(add(mul(chpp, x1x2.get(l, z())), sc(sp.Rational(1, 6), mul(chppp, x1cu.get(l, z()))))))
      for l in (1, 3, -1, -3)}
dL2p = dx(dLam2)
nu3k = {l: add(sc(lam1, K3[l]), mul(dL2p, x1[l]) if l in x1 else z()) for l in (1, 3, -1, -3)}
f3a = vec_prod(nu1, b2); f3b = vec_prod(nu2, b1)
ok3 = {}
b3 = {}
for l in (1, 3):
    f = [add(f3a.get(l, [z()]*3)[i], f3b.get(l, [z()]*3)[i], mul(nu3k[l], [Br, Bt, Bz][i])) for i in range(3)]
    fs = set()
    for comp in f:
        for t in comp:
            fs |= sp.sympify(t).free_symbols
    assert not fs, ('symbols in eps^3 forcing', fs)
    print(f'eps^3: l={l} lowest x-order of the forcing:',
          min([n for comp in f for n in range(N) if comp[n] != 0], default=None), flush=True)
    res = solve_harm(l, f, 1)
    ok3[l] = res is not None
    print(f'eps^3: l={l} forced system consistent:', ok3[l], flush=True)
    if res is not None:
        bp, _, fr = res
        print(f'  l={l} free parameters:', sorted(map(str, fr)), flush=True)
        b3[l] = setfree(bp, fr, 0); b3[-l] = [conj(c) for c in b3[l]]

# ---------------- final check: residual of the full equations to eps^3 ----------------
# Assemble B~ and lambda~ = Lambda~(x~) as eps-polynomials per harmonic, and evaluate curl B~ - lambda~ B~,
# div B~ at orders x^0..x^{T-1}, eps^1..eps^3 (the eps^0 part is B's own equation).
eps = sp.symbols('eps')
def assemble(dicts):
    out = {}
    for p, d in dicts:
        for l, v in d.items():
            out[l] = [add(out.get(l, [z()]*3)[i], sc(eps**p, v[i])) for i in range(3)]
    return out
Bt_ = assemble([(1, b1), (2, b2), (3, b3)])
Bt_[0] = [add(Bt_.get(0, [z()]*3)[i], [Br, Bt, Bz][i]) for i in range(3)]
nu_ = {}
for p, d in [(1, nu1), (2, nu2), (3, {l: add(sc(lam1, div_chp(sc(-1/(I*l), mul(X1, b3[l][0])))), nu3k[l])
                                       for l in b3})]:
    for l, v in d.items():
        nu_[l] = add(nu_.get(l, z()), sc(eps**p, v))
nu_[0] = add(nu_.get(0, z()), lamS)
lhs = {}
for l, b in Bt_.items():
    rc = rcurl(b, l)
    lhs[l] = [rc[i] for i in range(3)] + [rdiv(b, l)]
rhs = vec_prod(nu_, Bt_)
worst = 0
lowest = {1: None, 2: None, 3: None}
for l in sorted(set(lhs) | set(rhs)):
    a = lhs.get(l, [z()]*4); bb = rhs.get(l, [z()]*3)
    resids = [add(a[i], sc(-1, mul(X1, bb[i]))) for i in range(3)] + [a[3]]
    for i, resid in enumerate(resids):
        for n in range(N-3):
            e = sp.expand(resid[n])
            for p in (1, 2, 3):
                c = sp.simplify(e.coeff(eps, p))
                if c != 0:
                    if lowest[p] is None or n < lowest[p]:
                        lowest[p] = n
                    if n < T:
                        worst += 1
                        if worst < 6:
                            print('  residual: l', l, 'comp', i, 'x^', n, 'eps^', p, ':', c, flush=True)
print('lowest x-order of a nonzero residual, per eps power (None = none below x^%d):' % (N-3), lowest, flush=True)
# admissibility: S = {x~ = 0} is a regular level of B~'s collar iff every x_p = O(x) (chi~_h - chi_h(0) = O(x^3))
x3 = {l: add(div_chp(sc(-1/(I*l), mul(X1, b3[l][0]))), K3[l]) for l in b3}
adm = {}
for p, d in [(1, x1), (2, x2), (3, x3)]:
    for l, s in d.items():
        adm[(p, l)] = min([n for n in range(N-4) if sp.simplify(s[n]) != 0], default=None)
print('lowest x-order of x_p, per (eps power, harmonic):', adm, flush=True)
print('ADMISSIBLE (all x_p = O(x)):', all(v is None or v >= 1 for v in adm.values()), flush=True)
print('FINAL: nonzero residual coefficients (x^0..x^%d, eps^1..eps^3, all harmonics):' % (T-1), worst, flush=True)
print('FINAL: forced systems consistent at eps^2 (l=0,2) and eps^3 (l=1,3):',
      res0 is not None and ok3.get(1) and ok3.get(3), flush=True)
