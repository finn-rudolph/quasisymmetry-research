"""Referee check (X81 generic_ed.md): derive the angular-sector ED equations from the cylindrical strain of
v = e^{lam phi}(A, Bv, Z) (+ phi*(alpha d_phi + beta d_z) at lam = 0) for the direction (s_z, 1, -s_R), independently
of the lane's code, and compare with the four normalized equations of generic_ed.md.
Unknown functions are replaced by jet symbols so that every identity is a polynomial identity (fast)."""
import sympy as sp
import itertools
x, y, phi = sp.symbols('x y phi')
d, L, g, al, be, M = sp.symbols('d L g alpha beta M')
R = 1 + x
# generic polynomials of degree 5 with symbolic coefficients stand in for the unknown functions (identities are
# linear in the unknowns' jets of order <= 3, so degree 5 polynomials with independent coefficients suffice)
def gen(name, deg=5):
    cs = []
    expr = 0
    for i in range(deg+1):
        for j in range(deg+1-i):
            c = sp.Symbol(f'{name}_{i}_{j}'); cs.append(c); expr += c*x**i*y**j
    return expr
W = gen('w'); A = gen('a'); Bv = gen('b'); Z = gen('z')

def strain(vR, vp, vz):
    D = sp.diff
    S = sp.zeros(3, 3)
    S[0, 0] = D(vR, x)
    S[1, 1] = D(vp, phi)/R + vR/R
    S[2, 2] = D(vz, y)
    S[0, 1] = S[1, 0] = (D(vR, phi)/R + D(vp, x) - vp/R)/2
    S[0, 2] = S[2, 0] = (D(vR, y) + D(vz, x))/2
    S[1, 2] = S[2, 1] = (D(vp, y) + D(vz, phi)/R)/2
    div = D(vR, x) + vR/R + D(vp, phi)/R + D(vz, y)
    return S, div

s = d*W
q, r = sp.diff(s, x), sp.diff(s, y)
Bdir = sp.Matrix([r, 1, -q])
qW, rW = sp.diff(W, x), sp.diff(W, y)
def aux(A_, Z_):
    T = qW*(sp.diff(A_, y)+sp.diff(Z_, x)) - 2*rW*sp.diff(A_, x)
    U = 2*qW*sp.diff(Z_, y) - rW*(sp.diff(A_, y)+sp.diff(Z_, x))
    N = rW**2*sp.diff(A_, x) - qW*rW*(sp.diff(A_, y)+sp.diff(Z_, x)) + qW**2*sp.diff(Z_, y)
    return T, U, N
def zero(e):
    n = sp.numer(sp.together(e))
    return sp.expand(n) == 0

# ---- nonzero exponent lam = L d; vertical amplitude Zphys = Z + M/L
lam = L*d
E = sp.exp(lam*phi)
S, div = strain(E*A, E*Bv, E*(Z + M/L))
rows = [sp.expand((S*Bdir)[i]/E) for i in range(3)]
div = sp.expand(div/E)
T, U, N = aux(A, Z)
# phi row minus r*(R row) + q*(z row) = S_phiphi - m^T S m: no Bv derivatives
phirow = rows[1] - r*rows[0] + q*rows[2]
assert zero(phirow - ((A + lam*Bv)/R - d**2*N))
print('phi combination: (A + lam Bv)/R = d^2 N            OK')
assert zero(div - (sp.diff(A, x) + sp.diff(Z, y) + (A + lam*Bv)/R))
print('divergence: A_x + Z_y + (A + lam Bv)/R               OK')
assert zero(2*rows[0] - (lam*A/R + sp.diff(Bv, x) - Bv/R - d*T))
assert zero(2*rows[2] - (sp.diff(Bv, y) + lam*(Z + M/L)/R - d*U))
print('R, z rows: Bv_x - Bv/R + lam A/R = dT, Bv_y + lam Zphys/R = dU   OK')
# lane's four equations with g = d^2, after eliminating Bv = (R d^2 N - A)/lam
rho = 1 + g*L**2
G = {g: d**2}
eqAx = (sp.diff(A, x) - (rho*A/R - g*L*T + g*R*sp.diff(N, x))).subs(G)
eqAy = (sp.diff(A, y) - (g*L*(L*Z+M)/R - g*L*U + g*R*sp.diff(N, y))).subs(G)
eqZy = (sp.diff(Z, y) - (-sp.diff(A, x) - g*N)).subs(G)
twist = (sp.diff(T, y) - sp.diff(U, x) + rho*U/R - g*L*sp.diff(N, y) + L*sp.diff(Z, x)/R
         - (2+g*L**2)*(L*Z+M)/R**2).subs(G)
Bsol = (R*d**2*N - A)/lam
rowR = (lam*A/R + sp.diff(Bsol, x) - Bsol/R - d*T)
rowZ = (sp.diff(Bsol, y) + lam*(Z + M/L)/R - d*U)
assert zero(rowR*lam + eqAx)
assert zero(rowZ*lam + eqAy)
assert zero((sp.diff(A, x) + sp.diff(Z, y) + d**2*N) - eqZy)
print('A_x, A_y, Z_y equations = -lam*(R row), -lam*(z row), divergence      OK')
# twist = compatibility after substituting A_y
compat = sp.diff(eqAx, y) - sp.diff(eqAy, x) + (1 + d**2*L**2)/R*eqAy
assert zero(compat - d**2*L*twist)
print('d_y(A_x eq) - d_x(A_y eq) + rho/R (A_y eq) = +g L * twist            OK')

# ---- zero exponent with Jordan source alpha d_phi + beta d_z
S0, div0 = strain(A, Bv + al*R*phi, Z + be*phi)
rows0 = [sp.expand((S0*Bdir)[i]) for i in range(3)]
rows0 = [sp.expand(sp.numer(sp.together(e)))/sp.denom(sp.together(e)) for e in rows0]
div0 = sp.expand(sp.numer(sp.together(div0)))/sp.denom(sp.together(div0))
for e in rows0 + [div0]:
    assert not sp.expand(sp.numer(sp.together(e))).has(phi)
phirow0 = rows0[1] - r*rows0[0] + q*rows0[2]
assert zero(phirow0 - (al + A/R - d**2*N))
print('L=0: phi combination: A + alpha R = R d^2 N  (so A = R(u + g N), u = -alpha)   OK')
assert zero(div0 - (sp.diff(A, x) + A/R + al + sp.diff(Z, y)))
assert zero((div0 - phirow0) - (sp.diff(Z, y) + sp.diff(A, x) + d**2*N))
print('L=0: divergence - phi combination = Z_y + A_x + g N              OK')
assert zero(2*rows0[0] - (R*sp.diff(Bv/R, x) - d*T))
assert zero(2*rows0[2] - (sp.diff(Bv, y) + be/R - d*U))
curl = sp.diff(d*T/R, y) - sp.diff(d*U/R - be/R**2, x)
twist0 = sp.diff(T, y) - sp.diff(U, x) + U/R - 2*M/R**2
assert zero(curl*R/d - twist0.subs(M, be/d))
print('L=0: curl of grad(Bv/R) = (d/R) * twist(L=0) with M = beta/d       OK')
print('PASS')
