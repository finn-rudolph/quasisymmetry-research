"""Theorem 7(a),(b) of M126 at the stellarator-symmetric Killing jet p_B: rank of dF_12, kernel = Killing + v_e
(sigma-fixed), second-order obstruction D^2F_12[v_e,v_e] not in Im dF_12, but D^2F_11[...] in Im dF_11; sanity checks;
Lemma 7.2(b) at p_B (rank of dF_12 on T_det, v_e in T_det)."""
import sys
import time
import random
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M126/review/A2_ranks')
from jetlib import *

T0 = time.time()
S = System()
consts = {'hFF': gq(-5008, 625), 'omF': gq(3, 10), 'omG': G0, 'hFFF': gq(144616, 3125),
          'lFF': gq(-55491, 2500), 'lFG': G0, 'lGG': gq(1, 2)}
MM = 12
p = killing_point(G1, 1, gq(0, 1, 3, 10), consts, MM)
assert p['g'] == gq(0, 1, 8, 5) and p['hF'] == gq(-16, 25)
print('p_B is sigma-fixed:', sigma_vec([p[c] for c in coords(MM)], MM) == [p[c] for c in coords(MM)])


def killing_tangents(p, m, Jm):
    dP = killing_dP(p, 1, m)
    r0 = [i for i, (n, j) in enumerate(S.rows(m)) if j == 0]
    J0 = [Jm[i] for i in r0]
    Cm = columns_to_matrix([matvec(J0, x) for x in dP])
    out = []
    for y in nullspace(Cm):
        x = [G0] * len(coords(m))
        for coef, d in zip(y, dP):
            if not giszero(coef):
                x = [gadd(a, gmul(coef, b)) for a, b in zip(x, d)]
        out.append(x)
    return out


def iszerovec(x):
    return all(giszero(z) for z in x)


def vadd(x, y): return [gadd(a, b) for a, b in zip(x, y)]
def vsub(x, y): return [gsub(a, b) for a, b in zip(x, y)]
def vscale(c, x): return [gmul(c, a) for a in x]


def q2(v, m, check_lin=None):
    """D^2 F_m(p)[v,v] = d^2/dt^2 F_m(p + t v) at t = 0 (and D F_m(p) v, F_m(p))"""
    c0, c1, c2 = S.column(p, vec_to_dict(v, m), m, T=2)
    return c0, c1, c2


def rk(vecs):
    return rank_flint(columns_to_matrix(vecs))


m = MM
t = time.time()
J, vals = S.jacobian(p, m)
assert iszerovec(vals)
cs = coords(m)
print(f'J_12 at p_B: {len(J)} x {len(J[0])}, rank {rank_flint(J)} (own rref {rank_own(J)}), dim J_12 = {len(cs)} '
      f'({time.time() - t:.1f} s)')
ker = nullspace(J)
kill = killing_tangents(p, m, J)
print(f'dim ker = {len(ker)}; Killing tangents: rank {rk(kill)}, in ker: {all(iszerovec(matvec(J, k)) for k in kill)}')
# sigma on the Killing tangent space
skill = [sigma_vec(k, m) for k in kill]
print('Killing tangent space sigma-invariant:', rk(kill + skill) == 9,
      '; even part dim', rk([vadd(a, b) for a, b in zip(kill, skill)]),
      '; odd part dim', rk([vsub(a, b) for a, b in zip(kill, skill)]))
# sigma-fixed part of the kernel
n = len(cs)
Smat = columns_to_matrix([vsub(sigma_vec([G1 if i == j else G0 for i in range(n)], m),
                               [G1 if i == j else G0 for i in range(n)]) for j in range(n)])
fixker = nullspace(J + Smat)
print('dim (ker dF_12 cap Fix sigma) =', len(fixker))
ve = None
for x in fixker:
    if rk(kill + [x]) == 10:
        ve = x
        break
assert ve is not None
vs = star_vec(ve, m)
vr = vadd(ve, vs)
if iszerovec(vr) or rk(kill + [vr]) < 10:
    vr = vscale(GI, vsub(ve, vs))
ve_c = ve           # a complex representative (as returned by the nullspace)
ve = vr             # the real representative
print('v_e: real:', star_vec(ve, m) == ve, '; sigma v_e = v_e:', sigma_vec(ve, m) == ve,
      '; in ker:', iszerovec(matvec(J, ve)), '; ker = Killing + C v_e:', rk(kill + [ve]) == 10 == len(ker))
print('v_e (nonzero components):', {c: gstr(x) for c, x in vec_to_dict(ve, m).items()})

# ---- second-order obstruction at m = 12
t = time.time()
c0, c1, qe = q2(ve, m)
print(f'T=2 evaluation along v_e ({time.time() - t:.1f} s): F(p)=0: {iszerovec(c0)}, dF(p)v_e = 0: {iszerovec(c1)}')
rows12 = S.rows(m)
print('D^2F_12[v_e,v_e] nonzero:', not iszerovec(qe))
print('THEOREM 7(b), m=12: D^2F_12[v_e,v_e] in Im dF_12(p_B):', in_image(J, qe))
_, _, qc = q2(ve_c, m)
print('   same with the complex representative from the nullspace:', in_image(J, qc))

# ---- m = 11: restriction
m11 = 11
rows11 = S.rows(m11)
ri = [rows12.index(r) for r in rows11]
ci = [cs.index(c) for c in coords(m11)]
J11 = [[J[r][c] for c in ci] for r in ri]
q11 = [qe[r] for r in ri]
print('rank dF_11(p_B) =', rank_flint(J11), '(dim J_11 = 36)')
print('THEOREM 7(b), m=11: D^2F_11[v_e,v_e] (rows of F_11) in Im dF_11(p_B):', in_image(J11, q11))
ve11 = [ve[c] for c in ci]
_, c1_11, q11d = q2(ve11, m11)
print('   direct m=11 evaluation along v_e|J_11 gives the same vector:', q11d == q11, '; dF_11 v = 0:',
      iszerovec(c1_11))
# independent: the sigma-fixed non-Killing kernel direction computed at m = 11 itself
ker11 = nullspace(J11)
kill11 = killing_tangents(p, m11, J11)
n11 = len(coords(m11))
S11 = columns_to_matrix([vsub(sigma_vec([G1 if i == j else G0 for i in range(n11)], m11),
                              [G1 if i == j else G0 for i in range(n11)]) for j in range(n11)])
fix11 = nullspace(J11 + S11)
w = next(x for x in fix11 if rk(kill11 + [x]) == 10)
_, _, qw = q2(w, m11)
print(f'   m=11 from scratch: dim ker {len(ker11)}, dim fixed ker {len(fix11)}; '
      f'D^2F_11[w,w] in Im dF_11 for the m=11 sigma-fixed non-Killing kernel vector w: {in_image(J11, qw)}')

# ---- sanity checks at m = 12
# split the Killing tangent space into sigma-even and sigma-odd parts (bases)
def basis_of(vecs):
    out = []
    for x in vecs:
        if not iszerovec(x) and rk(out + [x]) == len(out) + 1:
            out.append(x)
    return out


keven = basis_of([vadd(a, b) for a, b in zip(kill, skill)])
kodd = basis_of([vsub(a, b) for a, b in zip(kill, skill)])
print(f'Killing basis: {len(keven)} even, {len(kodd)} odd; even ones sigma-fixed:',
      all(sigma_vec(k, m) == k for k in keven), '; odd ones anti-fixed:',
      all(sigma_vec(k, m) == vscale(G(-1), k) for k in kodd))
for label, basis in (('raw nullspace basis', kill), ('even', keven), ('odd', kodd)):
    ok_kk, ok_shift = [], []
    for k in basis:
        _, ck1, qk = q2(k, m)
        assert iszerovec(ck1)
        ok_kk.append(in_image(J, qk))
        _, _, qek = q2(vadd(ve, k), m)
        ok_shift.append(in_image(J, vsub(qek, qe)))
    print(f'[{label}] D^2F_12[k,k] in Im:', ok_kk)
    print(f'[{label}] D^2F_12[v_e+k,v_e+k] - D^2F_12[v_e,v_e] in Im:', ok_shift)
random.seed(1)
for trial in range(3):
    k = [G0] * len(cs)
    for kv in keven:
        k = vadd(k, vscale(G(random.randint(-5, 5), 0), kv))
    lam = G(random.randint(1, 5), 0)
    _, _, qq = q2(vadd(vscale(lam, ve), k), m)
    print(f'random real lambda*v_e + k, k even Killing (trial {trial}): D^2F in Im: {in_image(J, qq)}; '
          f'D^2F - lambda^2 D^2F[v_e,v_e] in Im: {in_image(J, vsub(qq, vscale(gmul(lam, lam), qe)))}')
    _, _, qk = q2(k, m)
    print(f'   D^2F[k,k] in Im: {in_image(J, qk)}')
# the full second-order test on Fix(sigma): is [q(v_e)] in the span of the classes [B(v_e,k)], k even Killing?
Bs = []
for k in keven:
    _, _, qp = q2(vadd(ve, k), m)
    _, _, qm = q2(vsub(ve, k), m)
    Bs.append(vscale(gq(1, 4), vsub(qp, qm)))          # B(v_e, k) by polarisation
M0 = [row + [b[i] for b in Bs] for i, row in enumerate(J)]
M1 = [row + [qe[i]] for i, row in enumerate(M0)]
print('rank [dF | B(v_e,k_even)] =', rank_flint(M0), '; with D^2F[v_e,v_e] appended:', rank_flint(M1),
      '(obstruction on Fix sigma survives all v = lambda v_e + k iff the rank grows)')
# the same with odd Killing vectors included (non-symmetric curves; not claimed by the theorem)
Bo = []
for k in kodd:
    _, _, qp = q2(vadd(ve, k), m)
    _, _, qm = q2(vsub(ve, k), m)
    Bo.append(vscale(gq(1, 4), vsub(qp, qm)))
M0o = [row + [b[i] for b in Bs + Bo] for i, row in enumerate(J)]
M1o = [row + [qe[i]] for i, row in enumerate(M0o)]
print('with all 9 Killing directions: rank [dF | B(v_e,k)] =', rank_flint(M0o), '; with D^2F[v_e,v_e]:',
      rank_flint(M1o))

# ---- Lemma 7.2(b) at p_B: T_det
import sympy as sp
m0, tp, be, de = sp.symbols('m0 tp be de')
nu0 = sp.sqrt(tp ** 2 - 4 * be ** 2)
r0 = 2 * be / (tp + nu0)
Om = nu0 - de
fam = {'K': m0 * (1 - r0), 'Kb': m0 * (1 - r0), 'g': sp.I * Om * m0 * (1 + r0), 'gb': -sp.I * Om * m0 * (1 + r0),
       'hF': -Om ** 2}
for j in range(m + 1):
    fam[f'Q{j}'] = (2 * sp.I * tp) ** j * sp.I * be
    fam[f'Qb{j}'] = (-2 * sp.I * tp) ** j * (-sp.I * be)
at = {m0: sp.Rational(3, 2), tp: 1, be: sp.Rational(3, 10), de: 0}


def tog(z):
    z = sp.nsimplify(sp.simplify(z))
    re_, im_ = sp.re(z), sp.im(z)
    return (fmpq(int(sp.fraction(re_)[0]), int(sp.fraction(re_)[1])), fmpq(int(sp.fraction(im_)[0]), int(sp.fraction(im_)[1])))


base = {c: tog(e.subs(at)) for c, e in fam.items()}
print('family at (m0, tau\', beta, delta) = (3/2, 1, 3/10, 0) reproduces p_B:', all(base[c] == p[c] for c in base))
Tdet = []
for par in (m0, tp, be, de):
    d = {c: tog(sp.diff(e, par).subs(at)) for c, e in fam.items()}
    Tdet.append([d.get(c, G0) for c in cs])
for c in ('hFF', 'omF', 'hFFF', 'lFF', 'lGG'):
    Tdet.append([G1 if x == c else G0 for x in cs])
print('dim T_det =', rk(Tdet), '; rank of dF_12 on T_det =', rk([matvec(J, x) for x in Tdet]),
      '; v_e in T_det:', rk(Tdet + [ve]) == rk(Tdet), '; T_det sigma-fixed:', all(sigma_vec(x, m) == x for x in Tdet))
print(f'total {time.time() - T0:.1f} s')
