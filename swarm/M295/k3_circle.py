"""M295: three line-time harmonics, type (R), the case where every line of the curve C is a circle.

On C: c_1 = (R/2) n+, c_2 = c_3 = 0 (frame e1, e2, e3, n+ = (1,-i,0), n- = (1,i,0), t = e^{i tau}).
  X_s = l e3 + 2 Re((alpha_s c_1 + gamma_s e3) t)                     [solutions of (1), (2) with c_2 = c_3 = 0 on C]
  X_n = b_0 + 2 Re(b_1 t + b_2 t^2 + b_3 t^3), b_k = d_n c_k, subject to
        harmonics 1..4 of X_n . X_tau = 0  and  b_3 . b_3 = 0 (top coefficient null on D, Lemma KK), which give
        b_3 = nu3 n+,  b_1 = A n+ + nu3 n- + D e3,  b_2 = (conj(B0)/2) n+ + eps2 e3,  B0 = b_0 . (e1 + i e2).
We print the harmonics 1..5 and the mean of det(X_s, X_n, X_tau)/R (the volume equation wants harmonics 1..5 = 0,
mean = mu R) and solve them for the case gamma_s != 0 (the plane of the circles turns along C).
Exit status 0 iff the computation finished.
"""
import sys
import sympy as sp

t = sp.symbols("t")
I = sp.I
R, l, b3 = sp.symbols("R l b3", positive=True)
names = "alpha_s gamma_s A D nu3 eps2 B0"
z = sp.symbols(names)
zb = sp.symbols(" ".join(n + "b" for n in names.split()))
al_s, ga_s, A, D, nu3, eps2, B0 = z
al_sb, ga_sb, Ab, Db, nu3b, eps2b, B0b = zb
NP, NM, E3 = sp.Matrix([1, -I, 0]), sp.Matrix([1, I, 0]), sp.Matrix([0, 0, 1])


def dot(a, b):
    return sp.expand((a.T * b)[0])


def lc(e, k, shift=10):
    return sp.factor(sp.Poly(sp.expand(e * t**shift), t).coeff_monomial(t ** (shift + k)))


c1, c1b = R / 2 * NP, R / 2 * NM
Xtau = I * c1 * t - I * c1b / t
Xs = l * E3 + (al_s * c1 + ga_s * E3) * t + (al_sb * c1b + ga_sb * E3) / t
b0 = sp.Matrix([(B0 + B0b) / 2, (B0 - B0b) / (2 * I), b3])
bb1, bb1b = A * NP + nu3 * NM + D * E3, Ab * NM + nu3b * NP + Db * E3
bb2, bb2b = B0b / 2 * NP + eps2 * E3, B0 / 2 * NM + eps2b * E3
bb3, bb3b = nu3 * NP, nu3b * NM
Xn = b0 + bb1 * t + bb1b / t + bb2 * t**2 + bb2b / t**2 + bb3 * t**3 + bb3b / t**3
ok = True
Qn = dot(Xn, Xtau)
c = all(lc(Qn, k) == 0 for k in (1, 2, 3, 4, -1, -2, -3, -4))
print(("PASS  " if c else "FAIL  ") + "harmonics 1..4 of X_n . X_tau vanish for the stated b_k")
ok = ok and c
c = dot(bb3, bb3) == 0 and all(lc(dot(Xs, Xtau), k) == 0 for k in (1, 2, 3, -1, -2, -3)) \
    and all(lc(dot(Xs.diff(t) * t * I, Xtau), k) == 0 for k in (1, 2, 3, -1, -2, -3))
print(("PASS  " if c else "FAIL  ") + "b_3 null; X_s solves (1) and (2)")
ok = ok and c
J = sp.expand(sp.Matrix.hstack(Xs, Xn, Xtau).det() / R)
harm = {k: lc(J, k) for k in range(0, 6)}
for k in range(5, -1, -1):
    print(f"  harmonic {k} of det/R: {harm[k]}")
# case gamma_s != 0
eqs = [harm[k] for k in range(1, 6) if harm[k] != 0]
print("  solving harmonics 1..5 = 0 for (nu3, eps2, B0b, D, l) with gamma_s != 0:")
sol = sp.solve(eqs, [nu3, eps2, B0b, l], dict=True)
for s_ in sol:
    print(f"    {s_}")
    print(f"      remaining harmonics: {[sp.factor(e.subs(s_)) for e in eqs]}")
    print(f"      mean (mu R) on this branch: {sp.factor(harm[0].subs(s_))}")
print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
