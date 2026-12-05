"""Referee check (X81 hodograph.md): (1) the Jacobi identity for the invariant twist in physical space;
(2) the toroidal equation in hodograph variables (x, t). Independent of the lane's code."""
import sympy as sp
R, z = sp.symbols('R z')
# ---- (1) physical space: psi with GS psi_zz = -psi_RR + psi_R/R - K(psi) - R^2 P(psi); K = I I', P = P'
psi = sp.Function('psi')(R, z)
K = sp.Function('K'); P = sp.Function('P'); Iw = sp.Function('I')
chi = sp.Function('chi')(R, z)           # stream function: A = -chi_z/R, Z = chi_R/R  (divergence identically 0)
A = -sp.diff(chi, z)/R; Zf = sp.diff(chi, R)/R
def gs_reduce(e):
    """Replace every derivative of psi with z-order >= 2 using GS, repeatedly."""
    for _ in range(8):
        reps = {}
        for dv in e.atoms(sp.Derivative):
            if dv.expr != psi: continue
            vs = dict(dv.variable_count)
            nz = vs.get(z, 0); nR = vs.get(R, 0)
            if nz >= 2:
                base = -sp.diff(psi, R, 2) + sp.diff(psi, R)/R - K(psi) - R**2*P(psi)
                rest = []
                if nR: rest += [(R, nR)]
                if nz - 2: rest += [(z, nz - 2)]
                reps[dv] = sp.diff(base, *rest) if rest else base
        if not reps: return e
        e = e.xreplace(reps)
    raise RuntimeError
q, r = sp.diff(psi, R), sp.diff(psi, z)
T = q*(sp.diff(A, z)+sp.diff(Zf, R)) - 2*r*sp.diff(A, R)
U = -r*(sp.diff(A, z)+sp.diff(Zf, R)) + 2*q*sp.diff(Zf, z)
Nt = r**2*sp.diff(A, R) - q*r*(sp.diff(A, z)+sp.diff(Zf, R)) + q**2*sp.diff(Zf, z)   # = I^2 A / R (toroidal)
# LHS by hand: I R[d_z(T/(IR)) - d_R(U/(IR))] = T_z - U_R + U/R - (I'/I)(psi_z T - psi_R U)
assert sp.expand(r*T - q*U + 2*Nt) == 0          # so the I' term is +2 (I I'/I^2) Nt = 2 K A/R by the toroidal eq.
lhs = sp.diff(T, z) - sp.diff(U, R) + U/R + 2*K(psi)*A/R
m = A*q + Zf*r
DsM = sp.diff(m, R, 2) - sp.diff(m, R)/R + sp.diff(m, z, 2)
Kp = sp.simplify(sp.diff(K(psi), R)/sp.diff(psi, R))    # K'(psi) as the same Subs object GS reduction produces
Pp = sp.simplify(sp.diff(P(psi), R)/sp.diff(psi, R))
print('K\' object:', Kp)
rhs = DsM + Kp*m + R**2*Pp*m
diff = sp.expand(gs_reduce(sp.expand(lhs - rhs)))
print('Jacobi identity residual mod GS (divergence built in, toroidal used once):', diff)
assert diff == 0
print('(1) I R [d_z(T/(IR)) - d_R(U/(IR))] = Delta_* m + [(I I\')\' + R^2 P\'\'] m  mod divergence, GS, toroidal: OK')

# ---- (2) hodograph variables at a point: symbols for jets
qs, rs, qx, qt, rt, ax, at, hx, ht, a = sp.symbols('q r q_x q_t r_t a_x a_t h_x h_t a')
rx = rs*qt - qs*rt          # mixed partials t_Rz = t_zR
# physical derivatives of a function F(x,t): F_R = F_x + q F_t, F_z = r F_t
qR, qz = qx + qs*qt, rs*qt
rR, rz = rs*qt, rs*rt
aR, az = ax + qs*at, rs*at
hR, hz = hx + qs*ht, rs*ht
A_ = rs*a; AR = rR*a + rs*aR; Az = rz*a + rs*az
ZR = hR - qR*a - qs*aR; Zz = hz - qz*a - qs*az
merid = rs**2*AR - qs*rs*(Az + ZR) + qs**2*Zz
Sx = 2*qs*qx + 2*rs*rx
S = qs**2 + rs**2
claim = rs*(S*ax + Sx*a/2 - qs*hx)
print('(2) meridional strain along (r,-q) = r [S a_x + S_x a/2 - q h_x]:', sp.expand(merid - claim) == 0)
assert sp.expand(merid - claim) == 0
# divergence in hodograph variables
div = AR + A_/(1+0) * 0
Rr = sp.Symbol('Rr')
divp = AR + A_/Rr + Zz
print('    divergence = r (a_x + a/R + h_t):', sp.expand(divp - rs*(ax + a/Rr + ht)) == 0)
assert sp.expand(divp - rs*(ax + a/Rr + ht)) == 0
print('PASS')
