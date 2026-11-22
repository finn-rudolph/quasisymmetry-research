# Last updated 2026-11-22 02:42 by the referee of M66 (Claude Opus 5.5)
"""Referee check: M66's three Z^1 functionals of stage 10 (`result.md` Sec. 2.5, the rows with E_C and A0, which the
lane checked with engine G1 only) on the image of the POOLED engine (`prior/general_pooled.py`: whole fibre, no named
directions) at random rational general 4-jets.

For p = sum_k p_k Z^k in the stage-10 image (L = 10, m = 3), l = Re(conj(lambda) zeta), lambda = eta + 2 sigma:
    R(p) := d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3),   c''(p) := [x^3] p_3 - (i/3) [x^2 y] p_3,
and the claim is (all three Z^1 functionals at once, as a polynomial identity in P_2(x, y)):
    R(p) = 144 r^2 Re(i E_C c'') + Re(3 A0 c'' zeta^2),   E_C = (eta - sigma)(5 eta + 4 sigma),
    A0 = A0h / (-i sigma eta), A0h = the polynomial printed in `runs/a5d_A0.txt` (2-jet and level-3 coordinates t_i).
The 4-jet is built by engine G1 at rational values (only to know the t_i of its level-3 coordinates) and handed to the
pooled engine, which re-solves levels 3-4 with these free values and must reproduce it exactly.
Negative controls: 144 -> 143; A0 -> A0 + 1.
usage: python swarm/M66/review/ref_z1_functionals.py [seed ...]
"""
import sys
import re
import random
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/M66/prior')
sys.path.insert(0, 'swarm/M66')
import general_pooled as gp
from m66lib import Engine, cst

L = 10
txt = open('swarm/M66/runs/a5d_A0.txt').read()
ReA = re.search(r'Re A0h = (.*)', txt).group(1)
ImA = re.search(r'Im A0h = (.*)', txt).group(1)
NAMES = ['P', 'h', 'u11', 'u12', 'u21'] + ['t%d' % i for i in range(8)]


def evalpoly(s, env):
    return eval(s.replace('^', '**'), {'__builtins__': {}}, env)


def cm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdiv(a, b):
    n = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / n, (a[1] * b[0] - a[0] * b[1]) / n)


def run(seed):
    rng = random.Random(seed)

    def rr():
        v = Fr(rng.randint(-9, 9), rng.randint(1, 7))
        return v if v else Fr(1, 3)
    j2 = [rr() for _ in range(5)]
    t3 = [rr() for _ in range(8)]
    w4 = [rr() for _ in range(9)]
    E = Engine(L - 1, verbose=False, j2=[cst(v) for v in j2], sub3=[cst(v) for v in t3], sub4=[cst(v) for v in w4])
    topoly = lambda f: {e[:3]: Fr(str(c)) for e, c in f.to_dict().items()}
    chi_t, u_t = topoly(E.bg[0]), [topoly(c) for c in E.bg[1]]
    chi, u = gp.background(tuple(j2), rng, 0, target=(chi_t, u_t))
    assert all(chi.get(m, 0) == chi_t.get(m, 0) for m in set(chi) | set(chi_t))
    assert all(u[i].get(m, 0) == u_t[i].get(m, 0) for i in range(3) for m in set(u[i]) | set(u_t[i]))
    # pooled image of the stage-10 fibre on Phi_6
    lv = [7, 8, 9]
    unk = [e for k in lv for e in gp.unknowns(k)]
    B = gp.pgrad(chi)
    gF = gp.pgrad(gp.pdot(B, B))
    bcols, pcols = [], []
    for e in unk:
        f, w = gp.unit(e)
        bcols.append(gp.rows(gp.linres(chi, u, f, w), lv))
        raw = gp.padd(gp.pdot(w, gF), gp.pdot(u, gp.pgrad(gp.psc(2, gp.pdot(B, gp.pgrad(f))))))
        pcols.append(gp.degpart(gp.plap(gp.degpart(raw, 8)), 6))
    bkeys = sorted(set().union(*[set(c) for c in bcols]))
    lin = gp.Lin('exact')
    K = lin.kernel(lin.mat(bcols, bkeys))
    mons = gp.monos(6)
    img = lin.mat(pcols, mons) * K
    vecs = [{mons[i]: Fr(str(img[i, j])) for i in range(len(mons)) if img[i, j] != 0} for j in range(img.ncols())]
    # structure constants
    P, h, u11, u12, u21 = j2
    s2 = (u12 + u21) / 2
    sig, eta = (u11, s2), (-P, h)
    lam = (eta[0] + 2 * sig[0], eta[1] + 2 * sig[1])
    EC = cm((eta[0] - sig[0], eta[1] - sig[1]), (5 * eta[0] + 4 * sig[0], 5 * eta[1] + 4 * sig[1]))
    # the t_i of G1's level-3 coordinates (t3 is fixed by Phi_0 = 0 and does not enter A0h)
    env = dict(zip(NAMES, list(j2) + t3))
    A0h = (evalpoly(ReA, env), evalpoly(ImA, env))
    mis = cm((0, -1), cm(sig, eta))          # -i sigma eta
    A0 = cdiv(A0h, mis)
    l = {(1, 0, 0): lam[0], (0, 1, 0): lam[1]}

    def zp(p, k):
        return {(m[0], m[1], 0): c for m, c in p.items() if m[2] == k}

    def lap2(p):
        return gp.padd(gp.pd(gp.pd(p, 0), 0), gp.pd(gp.pd(p, 1), 1))

    def check(p, k144=144, dA=0):
        assert all(m[2] <= 3 for m in p), 'image reaches Z^>=4'
        p1, p2, p3 = zp(p, 1), zp(p, 2), zp(p, 3)
        pt = gp.padd(p1, gp.psc(4, gp.pmul(l, p2)), gp.psc(12, gp.pmul(gp.pmul(l, l), p3)))
        R = gp.pd(lap2(pt), 1)
        c2 = (p3.get((3, 0, 0), Fr(0)), -p3.get((2, 1, 0), Fr(0)) / 3)
        iEc = cm((0, 1), cm(EC, c2))               # i E_C c''
        r2 = {(2, 0, 0): Fr(1), (0, 2, 0): Fr(1)}
        A = (A0[0] + dA, A0[1])
        w = cm((3, 0), cm(A, c2))                  # 3 A0 c''; Re(w zeta^2) = w_r (x^2 - y^2) - w_i 2xy
        want = gp.padd(gp.psc(k144 * iEc[0], r2), {(2, 0, 0): w[0], (0, 2, 0): -w[0], (1, 1, 0): -2 * w[1]})
        diff = gp.padd(R, gp.psc(-1, want))
        return not diff
    nz3 = sum(1 for p in vecs if zp(p, 3))
    ok = all(check(p) for p in vecs)
    c1 = not all(check(p, k144=143) for p in vecs)
    c2_ = not all(check(p, dA=1) for p in vecs)
    print('seed %d: 2-jet %s; fibre %d vectors (%d with a Z^3 part); identity on all: %s; controls fail: %s %s'
          % (seed, ','.join(str(v) for v in j2), len(vecs), nz3, ok, c1, c2_), flush=True)
    return ok and c1 and c2_


seeds = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
res = [run(s) for s in seeds]
print('VERDICT:', 'the three Z^1 functionals annihilate the pooled image at every point' if all(res) else 'FAILED')
