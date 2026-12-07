"""Referee: the exceptional amplitudes B = 1, 4 on the wall at h_F = 0 (b constant, so P = L/2), own faces.
Then the profile strata of the survivors from all own faces.  Writes scratch/M154review/wall_survivors_h0.pkl."""
import pickle, time
import sympy as sp
t0 = time.time()
F = {k: sp.sympify(v) for k, v in pickle.load(open('scratch/M154review/wall_faces_h0.pkl', 'rb')).items()}
R = pickle.load(open('scratch/M154review/wall_reduced_h0.pkl', 'rb'))
W11 = sp.sympify(R['W11'])
X, L, dL, d2L, d3L, P, dP, d2P, d3P, B = sp.symbols('X L dL d2L d3L P dP d2P d3P B')
l, U_, Ud = sp.symbols('l U_ Ud')
prof = sp.symbols('hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG')
out = {}
for bv in (1, 4):
    print(f'=== B = {bv}')
    base = {B: bv, P: L/2, dP: dL/2, d2P: d2L/2, d3P: d3L/2}
    w11 = sp.expand(W11.xreplace(base))
    piv = sp.diff(w11, dL)
    print(' W11 pivot in dL:', sp.factor(piv))
    dLs = sp.solve(w11, dL)[0]
    Uf = sp.expand(sp.cancel(dLs.xreplace({L: X*l}) / X**2))
    assert not Uf.has(X)
    print(' U(l) = dL/X^2 =', sp.factor(Uf))
    El = Uf + l
    def E(g): return sp.expand(sp.diff(g, l) * El)
    Udf = sp.expand(E(Uf) - 2*Uf)
    d3 = sp.expand(E(Udf) - 3*Udf)   # d3L / X^4
    def scal(f, w):
        g = sp.expand(f.xreplace(base).xreplace({L: X*l, dL: X**2*Uf, d2L: X**3*Udf, d3L: X**4*d3}))
        return g
    polys = {}
    for nm in ('R1', 'R1-R2'):
        g = sp.expand(sp.cancel(scal(F[nm], 0)))
        g = sp.factor(g)
        polys[nm] = g
        print(f' {nm}:', g)
    # C3: E1 = c30 - (omF X^2 + hFF)/8 ; f = 8 c30 / X^2 = omF + hFF/X^2, E^2 f - 2 E f = 0
    pE1 = sp.expand(F['E1'] - F['E1'].subs(dict.fromkeys(prof, 0)))
    c30 = sp.expand(F['E1'] - pE1)
    f = sp.cancel(scal(-8*c30, 0) / X**2)
    assert not f.has(X)
    J = sp.factor(sp.expand(E(E(f)) - 2*E(f)))
    polys['J'] = J
    print(' J:', J)
    fix = sp.factor(El)
    print(' fixed point U + l:', fix)
    nz = [k for k, v in polys.items() if v != 0]
    print(' l moving excluded iff one of these is a nonzero polynomial in l:', nz)
    g = sp.gcd_list([sp.expand(v) for v in polys.values()] + [sp.expand(El)])
    print(' l constant: gcd(W30, W31, J, U + l) =', sp.factor(g))
    for root in sp.roots(sp.Poly(g, l)).keys() if sp.Poly(g, l).degree() > 0 else []:
        print(f'  survivor l = {root}: L = {root} X, P = L/2, B = {bv}')
        out[(bv, root)] = True
print(f'done {time.time()-t0:.1f}s')
pickle.dump({str(k): v for k, v in out.items()}, open('scratch/M154review/wall_survivors_h0.pkl', 'wb'))
