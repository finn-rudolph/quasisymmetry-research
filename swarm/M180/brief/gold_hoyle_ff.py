"""M180 brief, first test (b2): force-free Gold-Hoyle base, constant pressure (dp = 0).
Resonant mode on the uniform-twist band. Eliminate c (divergence) and b (binormal row)
and substitute into the radial row. Expected: the result is a nonzero multiple of a
(no derivative survives), which is the linearized constraint dB . grad(lambda_0) = 0 with
lambda_0' != 0, so a = 0 and then b = c = 0. Exits 0 if confirmed."""
import sys
import sympy as sp
r = sp.symbols("r", positive=True)
m, beta = sp.symbols("m beta", nonzero=True)
I = sp.I
a = sp.Function("a")(r)
b, c = sp.symbols("b c")
# rows from cylinder_glue.py output with q = 0 (Gold-Hoyle, Bz = 1/(1+beta^2 r^2))
binorm = m*(1+beta**2*r**2)*(beta*r*b + c) + 2*I*beta*r*a
div_c = (m*b - I*sp.diff(r*a, r))/(beta*m*r)
bsol = sp.solve(binorm.subs(c, div_c), b)[0]
csol = sp.simplify(div_c.subs(b, bsol))
B = sp.simplify(bsol); C = csol
radial = (beta**3*r**3*sp.diff(B, r) + beta**3*r**2*B + beta**2*r**2*sp.diff(C, r)
          - 2*beta**2*r*C + beta*r*sp.diff(B, r) + 3*beta*B + sp.diff(C, r))
res = sp.factor(sp.simplify(sp.expand(radial)))
print("b(a) =", sp.factor(B))
print("radial row after elimination =", res)
lam0 = 2*beta/(1+beta**2*r**2)
print("lambda_0' =", sp.factor(sp.diff(lam0, r)))
derivs = [d for d in res.atoms(sp.Derivative)]
print("derivatives of a left in the radial row:", derivs)
ok = (len(derivs) == 0) and sp.simplify(res.subs(a, 0)) == 0 and sp.simplify(res) != 0
print("CONFIRMED: radial row is (nonzero factor) * a, so a = b = c = 0" if ok else "NOT CONFIRMED")
sys.exit(0 if ok else 1)
