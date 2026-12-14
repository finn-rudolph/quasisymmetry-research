"""Internal formula checks for companions 04–07. Run from the checkout with
SW_CORES=0-3 SW_MEM_GB=4 swarm/sw run X174 swarm/X174/check_examples.py
"""

import sympy as sp

R, u = sp.symbols("R u", positive=True)
z, C = sp.symbols("z C", real=True)
q = R**2
s = (q - 1)**2 + q*z**2
mid = {R: 1, z: 0}
vertical = ((q - 1)**4 + (q/2 - 24*q*(q - 1)**2)*z**2
            + (48*q**2 - 32*q)*z**4 - 64*q*z**6/5)
radial = ((q - 1)**2/8
          + sp.Rational(3, 2)*((q**2/2 + q)*sp.log(q) - 5*q**2/4 + q + sp.Rational(1, 4))
          - 3*(q*sp.log(q) - q + 1)*z**2 + z**4)
K = sp.Matrix([0, R, 0])
checks = 0


def zero(*terms):
    global checks
    for term in terms:
        residual = sp.factor(sp.expand_log(term))
        if residual != 0:
            raise ValueError(residual)
        checks += 1


def grad(p):
    return sp.Matrix([sp.diff(p, R), 0, sp.diff(p, z)])


def sample(name, flux, pressure, current, hess):
    # Orthonormal cylindrical frame (e_R, e_phi, e_z) with R > 0.
    B = (K.cross(grad(flux)) + K)/q
    bR, bPhi, bz = B
    J = sp.Matrix([-sp.diff(bPhi, z), sp.diff(bR, z) - sp.diff(bz, R),
                   sp.diff(R*bPhi, R)/R])
    zero(*(J - current*K), *(J.cross(B) - grad(pressure)),
         sp.diff(R*bR, R)/R + sp.diff(bz, z), B.dot(grad(flux)), B.dot(K) - 1,
         *(B.cross(K) - grad(flux)))
    F = B.dot(B)
    zero(*((B - K).subs(mid)), F.subs(mid) - 1,
         *((grad(F) + sp.Matrix([2, 0, 0])).subs(mid)), *grad(pressure).subs(mid),
         sp.sympify(flux).subs(mid), *grad(flux).subs(mid))
    H = sp.hessian(flux, (R, z)).subs(mid)
    zero(*(H - sp.diag(*hess)))
    print(name, "Hessian diagonal in (R,z)", list(H.diagonal()), "rank", H.rank())
    return B


sample("resonant", sp.S.Zero, 0, 0, (0, 0))
varying = sample("varying", -s, -10*s, -10, (-8, -2))
zero(*(varying - sp.Matrix([-2*R*z, 1/R, 4*(q - 1) + 2*z**2])))
sample("vertical", vertical, -vertical, 1, (0, 1))
sample("radial", radial, -radial, 1, (1, 0))

# Check the reversed action and squared label on the punctured filling.
zero(*(varying.cross(-K) - grad(s + C)), varying.dot(-K) + 1,
     *(grad(s**2)/(2*s) - grad(s + C)),
     sp.diff(sp.sqrt(u) + C, u) - 1/(2*sp.sqrt(u)))
print("Passed", checks, "exact scalar identities.")
