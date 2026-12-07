"""Referee: profile strata of the two B = 4 survivors (L = 4X/3, L = 4X; P = L/2) at h_F = 0, from all own faces."""
import pickle, time
import sympy as sp
t0 = time.time()
F = {k: sp.sympify(v) for k, v in pickle.load(open('scratch/M154review/wall_faces_h0.pkl', 'rb')).items()}
X, L, dL, d2L, d3L, P, dP, d2P, d3P, B = sp.symbols('X L dL d2L d3L P dP d2P d3P B')
prof = sp.symbols('hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG')
res = {}
for lv in (sp.Rational(4, 3), sp.Integer(4)):
    Lx = lv * X
    dX = -X**2
    jets = [Lx]
    for k in range(3):
        jets.append(sp.expand(sp.diff(jets[-1], X) * dX))
    sub = {B: 4, L: jets[0], dL: jets[1], d2L: jets[2], d3L: jets[3], P: jets[0]/2, dP: jets[1]/2, d2P: jets[2]/2, d3P: jets[3]/2}
    conds = []
    for nm, f in F.items():
        g = sp.expand(f.xreplace(sub))
        cs = sp.Poly(g, X).coeffs() if g != 0 else []
        conds += [c for c in cs if c != 0]
        print(f'  L = {lv} X, {nm}: {"0" if g == 0 else str(len(cs)) + " X-coefficients"}')
    nonconst = [c for c in conds if not c.is_number]
    assert len(nonconst) == len(conds), 'a profile-free coefficient is nonzero: survivor excluded at the face level'
    Gb = sp.groebner(conds, *prof, order='lex')
    print(f'L = {lv} X: stratum ideal', list(Gb.exprs))
    free = [q for q in prof if not any(sp.Poly(g, *prof).LM() == sp.Poly(q, *prof).LM() for g in Gb.exprs)]
    print('   free profiles (not a leading term):', free)
    res[str(lv)] = [str(g) for g in Gb.exprs]
pickle.dump(res, open('scratch/M154review/wall_strata_h0.pkl', 'wb'))
print(f'done {time.time()-t0:.1f}s')
