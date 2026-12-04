"""M141 brief, first test, step 2: positive and negative controls for the reduced pressure system of reduce_p.py,
by Taylor series mod a large prime along the flow X (exact mod p).

Controls, all on the symmetric fixed set Fix = (k0, P1, T0) (k1 = P0 = P2 = T1 = 0), b11 = 0, c21 = c03 = 0:
  (a) X31's H = 0 component (swarm/X31/pressure_new_family.md, constants from
      swarm/X31/runs/pressure_frequency_solutions.json) at random F_p-points of H = 0, at both symmetry points
      (kappa^2 = A + B and A - B): Xi-hat must vanish to every order along the orbit;
  (b) the same with one coordinate perturbed: must fail;
  (c) a helix with pressure (fixed point of X, constants solved): Killing control;
  (d) random points: the number of vanishing even orders.
Usage: controls_p.py [N=16] [npts=4]
"""
import random
import sys
import json
import time

import sympy

sys.argv = sys.argv[:1] + sys.argv[1:]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 16
NPTS = int(sys.argv[2]) if len(sys.argv) > 2 else 4
sys.argv = sys.argv[:1]
import io, contextlib  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    import reduce_p as R  # noqa: E402  (builds the reduced system; 1 s)

PR = 1000000007          # 2 and 3 are squares mod PR (PR = 7 mod 8, 11 mod 12)
STATE = ['k0', 'k1', 'P0', 'P1', 'P2', 'T0', 'T1']
rng = random.Random(20261204)


def inv(a):
    return pow(a % PR, PR - 2, PR)


def sqrt_mod(a):
    a %= PR
    if a == 0:
        return 0
    if pow(a, (PR - 1) // 2, PR) != 1:
        return None
    # PR = 3 mod 4
    return pow(a, (PR + 1) // 4, PR)


def to_modp(poly, cvals):
    """fmpq_mpoly -> dict {state-exponent tuple over (L, nui, Ti, k0, k1, P0..P3, T0, T1, nu): coeff mod PR}"""
    keep = ['L', 'nui', 'Ti', 'k0', 'k1', 'P0', 'P1', 'P2', 'P3', 'T0', 'T1', 'nu']
    ki = [R.idx[n] for n in keep]
    out = {}
    for m, c in poly.to_dict().items():
        for n, e in enumerate(m):
            if e and R.names[n] not in keep and R.names[n] not in cvals:
                raise ValueError('unexpected variable ' + R.names[n])
        v = int(c.p) % PR * inv(int(c.q)) % PR
        for n, e in enumerate(m):
            if e and R.names[n] in cvals and R.names[n] not in keep:
                v = v * pow(cvals[R.names[n]] % PR, e, PR) % PR
        if v:
            key = tuple(m[i] for i in ki)
            out[key] = (out.get(key, 0) + v) % PR
    return {k: v for k, v in out.items() if v}


def smul(a, b):
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        if x:
            for j in range(n - i):
                out[i + j] += x * b[j]
    return [x % PR for x in out]


def sinv(a):
    n = len(a)
    out = [0] * n
    i0 = inv(a[0])
    out[0] = i0
    for k in range(1, n):
        s = sum(a[j] * out[k - j] for j in range(1, k + 1)) % PR
        out[k] = (-s * i0) % PR
    return out


def seval(pd, ser, n):
    """evaluate the dict polynomial at the series ser (list per variable, in keep order), truncated to n terms."""
    pw = {}
    res = [0] * n
    for key, c in pd.items():
        t = [c] + [0] * (n - 1)
        for vi, e in enumerate(key):
            if e:
                if (vi, e) not in pw:
                    b = ser[vi][:n]
                    p = b
                    for _ in range(e - 1):
                        p = smul(p, b)
                    pw[(vi, e)] = p
                t = smul(t, pw[(vi, e)])
        res = [(x + y) % PR for x, y in zip(res, t)]
    return res


def orbit_xi(y0, cvals, n=N):
    """Taylor coefficients 0..n-1 of Xi-hat along the orbit of X through y0 (dict over STATE), mod PR."""
    KPP = to_modp(R.KPP, cvals)
    T2 = to_modp(R.T2expr, cvals)
    S = to_modp(R.S, cvals)
    Cb = to_modp(R.Cb, cvals)
    Xh = to_modp(R.Xh, cvals)
    nu = cvals['nu'] % PR
    ys = {v: [y0[v] % PR] + [0] * n for v in STATE}
    for m in range(n):
        L = sinv(ys['k0'][:m + 1] + [0] * 0)
        Ti = sinv(ys['T0'][:m + 1])
        ser = [L, [inv(nu)] + [0] * m, Ti, ys['k0'][:m + 1], ys['k1'][:m + 1], ys['P0'][:m + 1],
               ys['P1'][:m + 1], ys['P2'][:m + 1], [0] * (m + 1), ys['T0'][:m + 1], ys['T1'][:m + 1],
               [nu] + [0] * m]
        Sv = seval(S, ser, m + 1)
        Cv = seval(Cb, ser, m + 1)
        P3 = [(-x) % PR for x in smul(Cv, sinv(Sv))]
        F = {'k0': ys['k1'][:m + 1], 'k1': seval(KPP, ser, m + 1), 'P0': ys['P1'][:m + 1],
             'P1': ys['P2'][:m + 1], 'P2': P3, 'T0': ys['T1'][:m + 1], 'T1': seval(T2, ser, m + 1)}
        for v in STATE:
            ys[v][m + 1] = F[v][m] * inv(m + 1) % PR
    m = n
    L = sinv(ys['k0'][:m])
    Ti = sinv(ys['T0'][:m])
    ser = [L, [inv(nu)] + [0] * (m - 1), Ti] + [ys[v][:m] for v in ('k0', 'k1', 'P0', 'P1', 'P2')] \
        + [[0] * m, ys['T0'][:m], ys['T1'][:m], [nu] + [0] * (m - 1)]
    # Xi-hat has P-order 2, so P3 does not enter
    assert all(k[8] == 0 for k in Xh)
    return seval(Xh, ser, m), ys


def nzero_prefix(xs):
    k = 0
    for x in xs:
        if x:
            break
        k += 1
    return k


SYMC = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2', 'I2', 'pp', 'I4']

# ---- (a) X31's family
fam = json.load(open('swarm/X31/runs/pressure_frequency_solutions.json'))
A_, J_, nu_, om_ = sympy.symbols('A J nu om')
exprs = {}
for blk in ('Q2', 'Q3'):
    for k, v in fam[blk].items():
        exprs[k] = sympy.sympify(v, locals={'A': A_, 'J': J_, 'nu': nu_, 'om': om_})
Fp = 4 * (2 * nu_ - om_) * (J_**2 + (nu_ - om_)**2) * (3 * J_**2 + 6 * nu_**2 - 8 * nu_ * om_ + 3 * om_**2)
Gp = -8 * om_ * (2 * nu_ - om_) * J_ * (J_**2 + (nu_ - om_)**2) + 4 * (3 * nu_ - om_) * J_**2 \
    - 2 * (20 * nu_**3 - 43 * nu_**2 * om_ + 32 * nu_ * om_**2 - 8 * om_**3)
Hp = (A_**2 - 1) * (A_ * Fp + Gp) - 3 * A_ * om_ + 8 * J_
print('X31 family: constants', sorted(exprs), flush=True)


def ev(e, sub):
    num, den = sympy.fraction(sympy.together(e))
    nv = int(sympy.Poly(num, A_, J_, nu_, om_).eval(tuple(sub)) % PR) if num.free_symbols else int(num) % PR
    dv = int(sympy.Poly(den, A_, J_, nu_, om_).eval(tuple(sub)) % PR) if den.free_symbols else int(den) % PR
    return nv * inv(dv) % PR


def roots_mod(poly_coeffs):
    from flint import nmod_poly
    f = nmod_poly(poly_coeffs, PR)
    return [int(r) for r, _ in f.roots()]


def family_point():
    while True:
        A = rng.randrange(2, PR)
        B = sqrt_mod(A * A - 1)
        if not B:
            continue
        nu = rng.randrange(1, PR)
        om = rng.randrange(1, PR)
        if (nu - om) % PR == 0 or (2 * nu - om) % PR == 0:
            continue
        HJ = sympy.Poly(Hp.subs({A_: A, nu_: nu, om_: om}), J_)
        cs = [int(c) % PR for c in reversed(HJ.all_coeffs())]
        rts = roots_mod(cs)
        if not rts:
            continue
        J = rts[0]
        out = []
        for sgnB in (1, -1):
            k2 = (A + sgnB * B) % PR
            k0 = sqrt_mod(k2)
            if not k0:
                out.append(None)
                continue
            cv = {k: ev(exprs[k], (A, J, nu, om)) for k in exprs}
            cv['I2'] = (J + (nu - om) * A) % PR
            cv['nu'] = nu
            cv['c21'] = cv['c03'] = 0
            P1 = (1 - nu * inv(om)) * (-om * om + om * om * inv(k2 * k2)) % PR
            T0 = (om - nu) * (A - inv(k2)) % PR
            y0 = {'k0': k0, 'k1': 0, 'P0': 0, 'P1': P1, 'P2': 0, 'T0': T0, 'T1': 0}
            out.append((y0, cv))
        if all(out):
            return (A, J, nu, om), out


t0 = time.time()
for it in range(NPTS):
    par, pts = family_point()
    for lab, (y0, cv) in zip(('A+B', 'A-B'), pts):
        xs, _ = orbit_xi(y0, cv)
        print('(a) X31 family, (A, J, nu, om) = %s, symmetry point kappa^2 = %s: Xi-hat coefficients 0..%d all zero: %s'
              % (par, lab, N - 1, all(x == 0 for x in xs)), flush=True)
    # (b) perturbations
    y0, cv = pts[0]
    for what in ('P1', 'T0', 'I4', 'c12'):
        y1, c1 = dict(y0), dict(cv)
        if what in y1:
            y1[what] = (y1[what] + 1) % PR
        else:
            c1[what] = (c1[what] + 1) % PR
        xs, _ = orbit_xi(y1, c1)
        print('    (b) perturbed %s: first nonzero Xi-hat coefficient at order %d' % (what, nzero_prefix(xs)), flush=True)
print('time %.1fs' % (time.time() - t0), flush=True)

# ---- (c) helix with pressure: fixed point of X on Fix; solve pp (T2expr = 0), c30 (Cb = 0), j2 (Xi-hat = 0)
for it in range(NPTS):
    k0 = rng.randrange(2, PR)
    nu = rng.randrange(1, PR)
    cv = {c: rng.randrange(PR) for c in SYMC}
    cv['b11'] = cv['c21'] = cv['c03'] = 0
    cv['nu'] = nu
    T0 = nu * (inv(k0 * k0) - k0 * k0) * inv(2) % PR
    y0 = {'k0': k0, 'k1': 0, 'P0': 0, 'P1': 0, 'P2': 0, 'T0': T0, 'T1': 0}
    # solve pp from T2expr = 0, then (c30, j2) from Cb = Xi-hat = 0 (both affine in c30 and j2), at s0
    pt = lambda: [[inv(k0)], [inv(nu)], [inv(T0)], [k0], [0], [0], [0], [0], [0], [T0], [0], [nu]]
    val = lambda poly: seval(to_modp(poly, cv), pt(), 1)[0]
    vals = []
    for x in (0, 1, 2):
        cv['pp'] = x
        vals.append(val(R.T2expr))
    assert (vals[2] - 2 * vals[1] + vals[0]) % PR == 0
    cv['pp'] = (-vals[0]) * inv(vals[1] - vals[0]) % PR
    M = []
    for poly in (R.Cb, R.Xh):
        cv['c30'], cv['j2'] = 0, 0
        f0 = val(poly)
        cv['c30'] = 1
        fa = (val(poly) - f0) % PR
        cv['c30'], cv['j2'] = 0, 1
        fb = (val(poly) - f0) % PR
        M.append((fa, fb, f0))
    det = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % PR
    cv['c30'] = (-M[0][2] * M[1][1] + M[1][2] * M[0][1]) * inv(det) % PR
    cv['j2'] = (-M[1][2] * M[0][0] + M[0][2] * M[1][0]) * inv(det) % PR
    assert val(R.Cb) == 0 and val(R.Xh) == 0 and val(R.T2expr) == 0
    xs, ys = orbit_xi(y0, cv)
    kpp = ys['k1'][1]
    print('(c) helix: k0 = %d, nu = %d: X(y0) = 0: %s; Xi-hat coefficients all zero: %s'
          % (k0, nu, all(ys[v][1] == 0 for v in STATE), all(x == 0 for x in xs)), flush=True)

# ---- (d) random symmetric points: how many orders vanish (generically only the odd ones)
for it in range(NPTS):
    cv = {c: rng.randrange(PR) for c in SYMC}
    cv['b11'] = cv['c21'] = cv['c03'] = 0
    cv['nu'] = rng.randrange(1, PR)
    y0 = {'k0': rng.randrange(1, PR), 'k1': 0, 'P0': 0, 'P1': rng.randrange(PR), 'P2': 0,
          'T0': rng.randrange(1, PR), 'T1': 0}
    xs, _ = orbit_xi(y0, cv)
    print('(d) random symmetric point: zero pattern of the Xi-hat coefficients 0..%d: %s'
          % (N - 1, ''.join('0' if x == 0 else 'x' for x in xs)), flush=True)
print('done %.1fs' % (time.time() - t0))
