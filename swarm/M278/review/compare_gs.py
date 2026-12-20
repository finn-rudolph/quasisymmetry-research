"""M278 referee: compare the second Gamma_3 equation of the X162 derivation (conic_x162.py 2 1 3) with the lane's
G_s (curve.txt): same common zeros with F_s (resultant in y)."""
import pickle, re, sympy as sp
A, v, W, y = sp.symbols('A v W y')
d = pickle.load(open("swarm/M278/review/conic_x162_2_1_13.pkl", "rb"))
loc = {'A': A, 'v': v, 'W': W}
left = {k: sp.sympify(e, locals=loc) for k, e in d['left'].items()}
Fs_lane = None; Gs_lane = None
for line in open("swarm/M278/curve.txt"):
    if line.startswith("F_s = "): Fs_lane = sp.sympify(line[6:], locals={'A': A, 'v': v, 'y': y})
    if line.startswith("G_s = "): Gs_lane = sp.sympify(line[6:], locals={'A': A, 'v': v, 'y': y})
mine = {k: sp.numer(sp.together(e)).subs(W, sp.sqrt(y)) for k, e in left.items()}
mine = {k: sp.factor(sp.expand(e)) for k, e in mine.items()}
for k, e in mine.items():
    print(k, "factors:", [(str(f)[:80], m) for f, m in sp.factor_list(e)[1]])
Fm = [e for k, e in mine.items() if "Q3" in k][0]
Gm = [e for k, e in mine.items() if "Q4" in k][0]
fF = max(sp.factor_list(Fm)[1], key=lambda t: len(str(t[0])))[0]
fG = max(sp.factor_list(Gm)[1], key=lambda t: len(str(t[0])))[0]
print("F (mine) / F_s (lane):", sp.simplify(fF/Fs_lane))
r1 = sp.factor_list(sp.resultant(Fs_lane, fG, y))
r2 = sp.factor_list(sp.resultant(Fs_lane, Gs_lane, y))
big1 = [f for f, m in r1[1] if sp.Poly(f, A, v).total_degree() > 3]
big2 = [f for f, m in r2[1] if sp.Poly(f, A, v).total_degree() > 3]
print("mine: Res_y factors (deg):", [(sp.Poly(f, A, v).degree(A), sp.Poly(f, A, v).degree(v), m) for f, m in r1[1]])
print("lane: Res_y factors (deg):", [(sp.Poly(f, A, v).degree(A), sp.Poly(f, A, v).degree(v), m) for f, m in r2[1]])
print("big factors equal up to constant:", [sp.simplify(a/b).is_number for a in big1 for b in big2])
# prem check: G_mine is a Q(A,v)-combination of G_lane modulo F_s ?
q1 = sp.rem(sp.Poly(fG, y), sp.Poly(Fs_lane, y)); q2 = sp.rem(sp.Poly(Gs_lane, y), sp.Poly(Fs_lane, y))
a1, b1 = q1.all_coeffs() if q1.degree() == 1 else (0, q1.all_coeffs()[0])
a2, b2 = q2.all_coeffs() if q2.degree() == 1 else (0, q2.all_coeffs()[0])
print("remainders mod F_s proportional (a1 b2 - a2 b1 == 0):", sp.simplify(sp.together(a1*b2 - a2*b1)) == 0)
