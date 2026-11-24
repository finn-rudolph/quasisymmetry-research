# Last updated 2026-11-24 09:50 by M83 (Claude Fable 5.2)
"""M83 (extension): bookkeeping of the cover of stratum (a) by charts. A zero has the valuation vector
nu = (alpha2, alpha3, sigma, n, m) = minus the valuations of (a2v, a3v, s1v, nr2, nr3); stratum (a) is max(nu) > 0.
A unit closes the zeros of a rational polyhedral cone (given by inequalities). This script enumerates all integer
vectors nu in a box and lists the ones that no unit of the chosen cover contains: an empirical completeness check of
the cover (the proof is the valuative argument in theorem.md Sec. 8), and a way to see what a missing unit must cover.
usage: cover.py BOX unit1,unit2,...        (unit names below; BOX = bound of the entries)"""
import sys, itertools
from fractions import Fraction as F
B = int(sys.argv[1]); chosen = sys.argv[2].split(',')
w = (2, 3, 1, 1, 1); wt = (2, 4, 1, 1, 2)
def ray(omega, c, strict=()):
    """the chart c of the closure of weights omega (omega_c > 0): nu_c > 0 and nu_i/omega_i-type inequalities
    nu_i * omega_c <= omega_i * nu_c; strict: indices i for which the inequality must be an equality-excluded ...
    (points where the unit does not apply are given by STRICT inequalities at all i in a tuple of 'strict')"""
    def f(nu):
        if nu[c] <= 0: return False
        if any(nu[i] * omega[c] > omega[i] * nu[c] for i in range(5)): return False
        for S in strict:           # bad stratum: all i in S strictly below
            if all(nu[i] * omega[c] < omega[i] * nu[c] for i in S): return False
        return True
    return f
a2, a3, s, n, m = range(5)
U = {
 'nr2w': ray(w, n), 'a2vw': ray(w, a2), 'a3vw': ray(w, a3),
 # w-chart s1v off l_0 and w-chart nr3 off l_0' / Vx are covered by the three charts above (overlap); listed for checks only
 'nr2wt': ray(wt, n), 'a2vwt': ray(wt, a2), 'a3vwt': ray(wt, a3), 'nr3wt': ray(wt, m),
 # B_s: a2v, a3v integral, s1v_raw = nr2*s1v integral, nr3/s1v integral, s1v non-integral
 'Bs': lambda nu: nu[s] > 0 and nu[a2] <= 0 and nu[a3] <= 0 and nu[n] <= -nu[s] and nu[m] <= nu[s],
 'Bn': lambda nu: nu[m] > 0 and nu[a2] <= 0 and nu[a3] <= 0 and nu[n] <= -nu[m] and nu[s] <= nu[m],
 # chart v of the blow-up of l_0, theta = T: a3v = T^-3, s1v = 1/(T W), a2v = Up/T^2, nr2 = R W/T, nr3 = m/(T W); T -> 0, W integral
 'vT': lambda nu: nu[a3] > 0 and 3 * nu[s] >= nu[a3] and 3 * nu[a2] <= 2 * nu[a3] and 3 * nu[n] <= 2 * nu[a3] - 3 * nu[s] and nu[m] <= nu[s],
 # corners of the charts u and r of the same blow-up (no zero of the rows mod p there, off t = 2/3)
 'cu': lambda nu: nu[a2] > 0 and 2 * nu[s] > nu[a2] and 2 * nu[a3] <= 3 * nu[a2] and nu[n] <= nu[a2] - nu[s] and nu[m] <= nu[s],
 'cr': lambda nu: -nu[s] < nu[n] < nu[s] and nu[a2] <= nu[s] + nu[n] and 2 * nu[a3] <= 3 * (nu[s] + nu[n]) and nu[m] <= nu[s],
 # the chart 'a3v alone' (no zero at all mod p)
 'a3alone': lambda nu: nu[a3] > 0 and all(nu[i] <= 0 for i in (a2, s, n, m)),
 # corners of the four two-variable charts of the blow-up of the vertex [0:0:1:0:0] of the wt-closure (cone spanned
 # by wt = (2,4,1,1,2) and (0,0,1,-1,1)): t1 = v(T) > 0, t2 = v(U) > 0
 #   u~: a2v = T^-2, a3v = V T^-4, s1v = 1/(T U), nr2 = R U/T, nr3 = Q T^-2 U^-1
 'cut': lambda nu: nu[a2] > 0 and 2 * nu[s] > nu[a2] and nu[a3] <= 2 * nu[a2] and nu[n] <= nu[a2] - nu[s] and nu[m] <= nu[a2] // 2 * 0 + (nu[a2] / 2 + nu[s]),
 #   v~: a3v = T^-4, a2v = Up T^-2, s1v = 1/(T W), nr2 = R W/T, nr3 = Q T^-2 W^-1
 'cvt': lambda nu: nu[a3] > 0 and 4 * nu[s] > nu[a3] and 2 * nu[a2] <= nu[a3] and nu[n] <= nu[a3] / 2 - nu[s] and nu[m] <= nu[a3] / 4 + nu[s],
 #   r~: nr2 = Z/T, a2v = Up/T^2, a3v = Vp/T^4, s1v = 1/(T Z), nr3 = Q T^-2 Z^-1 ; t1 = (s + n)/2, t2 = (s - n)/2
 'crt': lambda nu: -nu[s] < nu[n] < nu[s] and nu[a2] <= nu[s] + nu[n] and nu[a3] <= 2 * (nu[s] + nu[n]) and nu[m] <= (nu[s] + nu[n]) / 2 + nu[s],
 #   q~: nr3 = T^-2 Y^-1, s1v = 1/(T Y), a2v = Up/T^2, a3v = Vp/T^4, nr2 = R Y/T ; t1 = m - s, t2 = 2s - m
 'cqt': lambda nu: nu[s] < nu[m] < 2 * nu[s] and nu[a2] <= 2 * (nu[m] - nu[s]) and nu[a3] <= 4 * (nu[m] - nu[s]) and nu[n] <= 2 * nu[m] - 3 * nu[s],
 # nr3 side (s1v and nr3 exchanged; mp = s1v/nr3)
 'vpT': lambda nu: nu[a3] > 0 and 3 * nu[m] >= nu[a3] and 3 * nu[a2] <= 2 * nu[a3] and 3 * nu[n] <= 2 * nu[a3] - 3 * nu[m] and nu[s] <= nu[m],
 'upT': lambda nu: nu[a2] > 0 and 2 * nu[m] >= nu[a2] and 2 * nu[a3] <= 3 * nu[a2] and nu[n] <= nu[a2] - nu[m] and nu[s] <= nu[m],
 'rpT': lambda nu: -nu[m] <= nu[n] <= nu[m] and nu[m] > 0 and nu[a2] <= nu[m] + nu[n] and 2 * nu[a3] <= 3 * (nu[m] + nu[n]) and nu[s] <= nu[m] and nu[m] + nu[n] > 0,
 # ---- the order-1 cover (theorem.md Sec. 9): cone (wt, w) at nr2 (charts P3, PN, theta = T U), the cone (wt, e'') with
 # e'' = (0,0,1,-2,2) (charts X2, X3, XN, theta = T) and the cone (wt, e'', e) (charts Z2, Z3, ZN, theta = T)
 'P3': lambda nu: nu[n] > 0 and 3 * nu[n] <= nu[a3] <= 4 * nu[n] and nu[a2] <= 2 * nu[n] and nu[s] <= nu[n] and nu[m] <= nu[a3] - 2 * nu[n],
 'PN': lambda nu: nu[n] > 0 and nu[n] <= nu[m] <= 2 * nu[n] and nu[a3] <= nu[m] + 2 * nu[n] and nu[a2] <= 2 * nu[n] and nu[s] <= nu[n],
 'X2': lambda nu: nu[a2] > 0 and nu[m] >= nu[a2] and nu[a3] <= 2 * nu[a2] and 2 * nu[s] <= nu[m] and 2 * nu[n] <= 3 * nu[a2] - 2 * nu[m],
 'X3': lambda nu: nu[a3] > 0 and 2 * nu[m] >= nu[a3] and 2 * nu[a2] <= nu[a3] and 2 * nu[s] <= nu[m] and 4 * nu[n] <= 3 * nu[a3] - 4 * nu[m],
 'XN': lambda nu: nu[m] + nu[n] > 0 and nu[m] - 2 * nu[n] >= 0 and 3 * nu[a2] <= 2 * (nu[m] + nu[n]) and 3 * nu[a3] <= 4 * (nu[m] + nu[n]) and 2 * nu[s] <= nu[m],
 'Z2': lambda nu: nu[a2] > 0 and 2 * (nu[m] - nu[s]) >= nu[a2] and 2 * nu[s] >= nu[m] and nu[a3] <= 2 * nu[a2] and 2 * nu[n] <= 3 * nu[a2] - 2 * nu[m],
 'Z3': lambda nu: nu[a3] > 0 and 4 * (nu[m] - nu[s]) >= nu[a3] and 2 * nu[s] >= nu[m] and 2 * nu[a2] <= nu[a3] and 4 * nu[n] <= 3 * nu[a3] - 4 * nu[m],
 'ZN': lambda nu: nu[n] + nu[m] > 0 and 2 * nu[m] - 3 * nu[s] - nu[n] >= 0 and 2 * nu[s] >= nu[m] and 3 * nu[a2] <= 2 * (nu[n] + nu[m]) and 3 * nu[a3] <= 4 * (nu[n] + nu[m]),
}
un = []
tot = 0
for nu in itertools.product(range(-B, B + 1), repeat=5):
    if max(nu) <= 0: continue
    tot += 1
    if not any(U[k](nu) for k in chosen): un.append(nu)
print('box %d: %d vectors with max > 0; not covered by {%s}: %d' % (B, tot, ','.join(chosen), len(un)))
def cls(nu):
    mu = max(F(nu[i], w[i]) for i in range(5))
    dom = [('a2v', 'a3v', 's1v', 'nr2', 'nr3')[i] for i in range(5) if F(nu[i], w[i]) == mu]
    return '+'.join(dom)
import collections
cnt = collections.Counter(cls(nu) for nu in un)
print('  uncovered vectors by their w-dominant coordinates:', dict(cnt))
for nu in un[:12]: print('   e.g.', nu, cls(nu))
