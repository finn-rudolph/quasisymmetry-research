"""Referee: reduced residue system on the wall (w = 1) at h_F = 0 from the own faces (wall_faces_own.py).
Scaled variables b = B, l = L/X, p = P/X, E = d/X (E X = -X).  Writes scratch/M154review/wall_reduced_h0.pkl."""
import pickle, time
import sympy as sp
t0 = time.time()
F = {k: sp.sympify(v) for k, v in pickle.load(open('scratch/M154review/wall_faces_h0.pkl', 'rb')).items()}
X, L, dL, d2L, P, dP, d2P, B = sp.symbols('X L dL d2L P dP d2P B')
b, l, p, U_, V_, Ud, Vd = sp.symbols('b l p U_ V_ Ud Vd')
prof = sp.symbols('hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG')
pf = [q for q in prof]
def profpart(f): return sp.expand(f - f.subs(dict.fromkeys(pf, 0)))
pE1, pE2 = profpart(F['E1']), profpart(F['E2'])
print('profile part of E1:', sp.factor(pE1), '| of E2:', sp.factor(pE2))
r = sp.cancel(pE2 / pE1)
print('ratio E2/E1 of the profile parts:', sp.factor(r))
W11 = sp.expand(sp.fraction(sp.cancel(F['E2'] - r * F['E1']))[0])
assert profpart(W11) == 0
W11 = sp.factor(W11)
print('W11 (profile-free E2 - r E1, numerator):', len(sp.Add.make_args(sp.expand(W11))), 'terms')
W30 = F['R1']
M = sp.Matrix([[sp.diff(f, z) for z in (dL, dP)] for f in (W11, W30)])
det = sp.factor(M.det())
print('det of (W11, W30) in (dL, dP):', det)
sol = sp.solve([W11, W30], [dL, dP], dict=True)[0]
def scaled(f, d):
    g = sp.cancel(f.xreplace({L: X*l, P: X*p, dL: X**2*U_, dP: X**2*V_, d2L: X**3*Ud, d2P: X**3*Vd, B: b}) / X**d)
    assert not g.has(X), ('weight', d)
    return g
U = sp.cancel(scaled(sol[dL], 2)); V = sp.cancel(scaled(sol[dP], 2))
field = {b: b*(2*p - l), l: U + l, p: V + p}
def E(g): return sp.cancel(sum(sp.diff(g, z)*w for z, w in field.items()))
sub = {U_: U, V_: V, Ud: sp.cancel(E(U) - 2*U), Vd: sp.cancel(E(V) - 2*V)}
N = sp.cancel(scaled(F['R1-R2'], 3).xreplace(sub))
Nn, Nd = sp.fraction(N)
print('N numerator factors:', [(sp.Poly(q, b, l, p).total_degree(), e, q if sp.Poly(q, b, l, p).total_degree() < 3 else '') for q, e in sp.factor_list(Nn)[1]], '| denominator', sp.factor(Nd))
# C3 face: profile part and the rest
c30 = sp.expand(F['E1'] - pE1)
print('E1 profile part / X^2 structure:', sp.factor(pE1))
# write E1 = c30 + k*(omF X^2 + hFF) with k a constant (checked)
k = sp.cancel(pE1 / (prof[3]*X**2 + prof[0]))
print('k =', k)
assert k.is_number
f = sp.cancel(scaled(sp.expand(-c30 / k), 2).xreplace(sub))   # f = omF + hFF/X^2 on the residue
J = sp.cancel(E(E(f)) - 2*E(f))
Jn, Jd = sp.fraction(J)
print('J numerator factors:', [(sp.Poly(q, b, l, p).total_degree(), e) for q, e in sp.factor_list(Jn)[1]], '| denominator', sp.factor(Jd))
pickle.dump({'U': str(U), 'V': str(V), 'N': str(N), 'J': str(J), 'f': str(f), 'W11': str(W11), 'det': str(det)},
            open('scratch/M154review/wall_reduced_h0.pkl', 'wb'))
print(f'done {time.time()-t0:.1f}s')
