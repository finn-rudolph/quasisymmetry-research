"""Symbolic cylindrical check of Lemma E; no numerical tolerances."""
import sympy as s

r, phi, z = s.symbols('r phi z', positive=True)
A, a, k, ell = s.symbols('A a k ell', nonzero=True)
L = phi + k*s.log(r) + ell
B = s.Matrix([0, A, A*a*r*L])
p = A**2*(a*z-s.log(r)-a*a*r*r*L*L/2)

def curl(V):
    return s.Matrix([s.diff(V[2],phi)/r-s.diff(V[1],z),
                     s.diff(V[0],z)-s.diff(V[2],r),
                     (s.diff(r*V[1],r)-s.diff(V[0],phi))/r])

def grad(V):
    # Orthonormal cylindrical basis; columns are derivatives along e_r,e_phi,e_z.
    return s.Matrix([[s.diff(V[0],r),(s.diff(V[0],phi)-V[1])/r,s.diff(V[0],z)],
                     [s.diff(V[1],r),(s.diff(V[1],phi)+V[0])/r,s.diff(V[1],z)],
                     [s.diff(V[2],r),s.diff(V[2],phi)/r,s.diff(V[2],z)]])

J = curl(B)
u = -J
dp = s.Matrix([s.diff(p,r),s.diff(p,phi)/r,s.diff(p,z)])
checks = {'divB': [s.trace(grad(B))], 'force': J.cross(B)-dp,
          'parallel_current': [J.dot(B)+A*A*a*k],
          'divu': [s.trace(grad(u))], 'commutator': grad(B)*u-grad(u)*B,
          'strain_B': (grad(u)+grad(u).T)*B,
          'cross_flux': B.cross(u)-dp}
for name, values in checks.items():
    assert all(s.simplify(v)==0 for v in values), name
    print(name, 'identically zero', flush=True)
print('S_u(r,z) =', s.simplify((grad(u)+grad(u).T)[0,2]/2))
print('B(|B|^2) =', s.simplify((B.T*s.Matrix([s.diff(B.dot(B),r),s.diff(B.dot(B),phi)/r,s.diff(B.dot(B),z)]))[0]))
