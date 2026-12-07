"""Check of the subagent's reading of X73's complex reducible Q = 0 family (X73/review/zq_indep.txt, printed control
rows on the section K = 1, Kb = k, g = 0, gb = delta, Dk = delta, after a = 0, omF = 17/4, hFF = hFFF = 0,
lFF = -73/16, lFG = -11 omG/4, where all level-4 rows vanish identically). Copies the four printed level-5 rows and
asks: for which constants do W12, W21 vanish identically in k, and what are H04, H22 there?"""
import sympy as sp

I, delta, k, hFFFF, omG, mFFF, mFFG, mFGG, lGG = sp.symbols("I delta k hFFFF omG mFFF mFFG mFGG lGG")
I = sp.I
H04 = -(-28*delta**3*omG + 35*delta**2*k + 64*hFFFF*k**3)/(1536*k**3)
W12 = -I*delta*(32*delta*mFFG - 336*delta*omG + 32*k*mFFF - 317*k)/32
W21 = -I*delta*(160*delta**2*lGG + 32*delta**2*mFGG - 32*delta**2*omG**2 + 64*delta*k*mFFG - 692*delta*k*omG
                + 32*k**2*mFFF - 317*k**2)/32
H22 = -(-28*delta**3*omG + 64*delta**2*k*mFFF - 599*delta**2*k + 64*hFFFF*k**3)/(256*k)
eqs = sp.Poly(sp.expand(W12*32/(-I*delta)), k).coeffs() + sp.Poly(sp.expand(W21*32/(-I*delta)), k).coeffs()
sol = sp.solve(eqs, [mFFF, mFFG, mFGG, omG], dict=True)
print("W12 = W21 = 0 identically in k (delta != 0) iff", sol)
for s in sol:
    h04, h22 = sp.factor(H04.subs(s)), sp.factor(H22.subs(s))
    print("there H04 =", h04, "; H22 =", h22, "; H04/H22 =", sp.simplify(h04/h22))
    assert sp.simplify(h04/h22 - 1/(6*k**2)) == 0 and h22 != 0
print("so H03 = W12 = W21 = 0 (and all level-4 rows) on a moving curve where H22 != 0 and Xi_5 varies with k")
