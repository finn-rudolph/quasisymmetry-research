"""REVIEW_3 (referee): own check of the region-I / forced-family coefficients of X84 region_I.md, general profile.

Chart: the REVIEW_2 referee's fixed-valuation field (review/c2/own_conic.build, rows review/eng.py), profile
'general' (every profile symbolic, omega_F = 4 + w4, w4 a unit), so b = w4 and K = 2 lFG + (4 + w4) omG.
Own solve: z from W31 (unit pivot), then P from W30 on that graph (Newton from the axial or affine start), with the
precision of P tracked; then H30, H40..H42 and the tangency T_P on the graph, compared with region_I.md:
  H30 at q^(2s+f): axial F0 X (14 X + 1/c + 4K/b)/3, affine (175 X + 72 K/b) F0 X/54 (times X... see below)
  H41, H42 at q^(3s+f), T_P at q^(3s-f): the B, C, G formulas with R = c X (on the tie A = L, S = X).
Usage: R_region.py N M K order branch
"""
import sys
import time
from pathlib import Path
from flint import fmpq as Q
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
import own_conic  # noqa: E402

N, M, K, order = (int(a) for a in sys.argv[1:5])
branch = sys.argv[5]
reflect = 'reflect' in sys.argv[6:]
PROFILE = 'Kzero' if 'Kzero' in sys.argv[6:] else 'general'
t0 = time.time()
r, ch, lam = own_conic.build(N, M, K, order, 1, 2, PROFILE, reflect)
g = r.g
q, P, z, X, c, d, V, w4 = (g[n] for n in ('q', 'P', 'z', 'X', 'c', 'd', 'V', 'w4'))
b = w4
Kp = r.red(2 * g['lFG'] + (4 + w4) * g['omG']) if PROFILE == 'general' else r.zero
f = 2 * K - 2 * M - N          # q-order of F
s = K - N                      # q-order of L
a = K - M                      # q-order of A
F0 = r.red(-b * X**2)           # F = F0 q^f
coeff = lambda p, i: r.coeff(p, 'q', i)
print(("REFLECTED (stationary d) " if reflect else "") + f"(p, m) = ({Q(K, N)}, {Q(M, N)}), f = {f}, s = {s}, order {order}, branch {branch}", flush=True)

W30, W31 = ch.row('W30'), ch.row('W31')
if f == 0:
    # F a unit (forced family): joint solve of W30, W31 for (P, z); the 2x2 determinant is the unit monomial
    assert branch == 'axial'
    from own_lib import solve_normals
    sol, det = solve_normals(r, [W30, W31], ['P', 'z'])
    print('joint (W30, W31) determinant in (P, z)', det, flush=True)
    pp, Z = sol['P'], sol['z']
    op = 0
else:
    piv = r.part(r.subs(W31.derivative('z'), {'q': r.zero, 'P': r.zero, 'z': r.zero}), 0)
    print('W31 pivot', piv, flush=True)
    ip = r.inv_monomial(piv)
    Z = r.zero
    for _ in range(order + 2):
        res = r.subs(W31, {'z': Z})
        if res == 0:
            break
        Z = r.red(Z - r.low(res)[1] * ip)
    assert r.subs(W31, {'z': Z}) == 0
    Wg = r.subs(W30, {'z': Z})
    pp = r.zero if branch == 'axial' else r.red(-F0 * g['iV'] * q**f / 16)
    op, lead = r.low(r.subs(Wg.derivative('P'), {'P': pp}))
    lead = coeff(lead, op)
    print('W30 P-pivot order', op, 'coefficient', lead, flush=True)
    il = r.inv_monomial(lead)
    for k in range(0, order + 1):
        cf = coeff(r.subs(Wg, {'P': pp}), k)
        if cf == 0:
            continue
        assert k > op, ("start is not a root", k, cf)
        pp = r.red(pp - cf * il * q**(k - op))
    assert r.subs(Wg, {'P': pp}) == 0
prec = order - op + 1          # P known modulo q^prec
zz = Z if f == 0 else r.subs(Z, {'P': pp})
print('P known modulo q^%d; P =' % prec, [str(coeff(pp, k)) for k in range(min(prec, f + 3))], flush=True)
sub = {'P': pp, 'z': zz}
out = {}
for k in (('H30', 'H40', 'H41', 'H42', 'H43', 'H44', 'H31', 'H32', 'H33') if a == s else ('H30',)):
    out[k] = r.subs(ch.row(k), sub)
field = {k: r.subs(v, sub) for k, v in ch.field.items() if k not in sub}


def D(h):
    return r.red(sum((h.derivative(k) * v for k, v in field.items()), r.zero))


out['TP'] = r.red(D(pp) - K * lam * pp - zz)
R = r.red(c * X)
Bp = r.red(133 * R**2 + (20 * b - 21) * R - 1)
Cp = r.red(1176 * R**2 + (192 * b - 186) * R - 9)
Gp = r.red(22400 * R**2 + (4096 * b - 3552) * R - 176)
Fc = F0 if f == 0 else r.zero
ic, id_, iV, ib = g['ic'], g['id'], g['iV'], g['iw4']
if a == s:
    if branch == 'axial':
        exp = {'H30': (2 * s + f, r.red(F0 * X * (14 * X + ic + 4 * Kp * ib) / 3)),
               'H41': (3 * s + f, r.red(F0 * X * (64 * c * V**2 * Bp + d * Fc * Cp) * ic**3 * id_ * iV / 512)),
               'H42': (3 * s + f, r.red(-F0 * X * (32 * c * V**2 * Bp + d * Fc * Cp) * ic**3 * id_ * iV / 256)),
               'TP': (3 * s - f, r.red(X * (c * V**2 * Gp + d * Fc * Cp) * ic * iV * r.inv_monomial(F0) / 384))}
    else:
        exp = {'H30': (2 * s + f, r.red(F0 * X * (175 * X + 72 * Kp * ib) / 54)),
               'H41': (3 * s + f, r.red(-Q(805, 4608) * F0 * X**3 * (16 * c * V**2 + d * Fc) * ic * id_ * iV)),
               'H42': (3 * s + f, r.red(Q(805, 4608) * F0 * X**3 * (16 * c * V**2 - d * Fc) * ic * id_ * iV))}
elif a < s:   # u^2 leads: 14/3 F A^2 (axial), 175/54 F A^2 (affine)
    exp = {'H30': (f + 2 * a, r.red(F0 * X**2 * (Q(14, 3) if branch == 'axial' else Q(175, 54))))}
elif PROFILE == 'Kzero' and branch == 'affine':   # K = 0: the u l^k coefficients vanish, u^2 leads
    exp = {'H30': (f + 2 * a, r.red(F0 * X**2 * Q(175, 54)))}
else:         # u l leads: (1/c + 4K/b)/3 F A L (axial), (4K/(3b)) F A L (affine)
    exp = {'H30': (f + a + s, r.red(F0 * X * ((ic + 4 * Kp * ib) / 3 if branch == 'axial' else 4 * Kp * ib / 3)))}
for k, v in out.items():
    first = next((j for j in range(order + 1) if coeff(v, j) != 0), None)
    line = f"{k}: first nonzero q-order {first}"
    if k in exp:
        o, e = exp[k]
        lower = all(coeff(v, j) == 0 for j in range(o))
        determined = o < prec + (0 if k == 'TP' else op)   # crude bound printed for the record
        line += f"; predicted order {o}, lower zero {lower}, equal to region_I.md formula {r.red(coeff(v, o) - e) == 0}"
        if reflect and k in ('H41', 'H43', 'H31', 'H33'):
            line += f"; equal to minus the formula {r.red(coeff(v, o) + e) == 0}"
        if r.red(coeff(v, o) - e) != 0:
            line += f"\n    got {coeff(v, o)}\n    exp {e}"
    print(line, flush=True)
print('time', round(time.time() - t0, 1), 's; complete', flush=True)
