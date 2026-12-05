"""Referee re-derivation of X81 straight_continuation.md / X79 continuation.md eq. (2)-(3).
Own cylindrical strain formulas; checks that the lane's (s,u)-system (3) is equivalent
to div v = 0, (sym Dv) B = 0 with B = (s_z, 1, -s_R), angular derivative = L (scalar symbol)."""
import sympy as sp
u, v, L, rho = sp.symbols('u v L rho')
s = sp.Function('s')(u, v)
P = sp.Function('P')(u, v); M = sp.Function('M')(u, v); b = sp.Function('b')(u, v)
R = rho + (u + v)/2
z_ = None
dR = lambda F: sp.diff(F, u) + sp.diff(F, v)
dz = lambda F: sp.I*sp.diff(F, u) - sp.I*sp.diff(F, v)
a = (P + M)/2
c = (P - M)/(2*sp.I)
# strain, orthonormal cylindrical frame, angular derivative -> L
SRR = dR(a); Szz = dz(c); Spp = (L*b + a)/R
SRp = sp.Rational(1, 2)*(L*a/R + dR(b) - b/R)
SRz = sp.Rational(1, 2)*(dz(a) + dR(c))
Spz = sp.Rational(1, 2)*(dz(b) + L*c/R)
mR = dz(s); mz = -dR(s)            # B = (s_z, 1, -s_R)
E1 = dR(a) + a/R + L*b/R + dz(c)  # div
E2 = SRR*mR + SRz*mz + SRp
E3 = SRz*mR + Szz*mz + Spz
E4 = SRp*mR + Spz*mz + Spp
p = sp.diff(s, u); q = sp.diff(s, v)
Pu, Pv, Mu, Mv, bu, bv = [sp.Symbol(n) for n in 'Pu Pv Mu Mv bu bv'.split()]
rep = {sp.diff(P, u): Pu, sp.diff(P, v): Pv, sp.diff(M, u): Mu, sp.diff(M, v): Mv,
       sp.diff(b, u): bu, sp.diff(b, v): bv}
eqs = [sp.expand(e.subs(rep)) for e in (E1, E2, E3, E4)]
sol = sp.solve(eqs, [Mu, Mv, bu, bv], dict=True)
assert len(sol) == 1
sol = sol[0]
E = (P + M + 2*L*b)/(2*R)
# X79 (2)
x79 = {Mv: -E - Pu,
       Mu: -(1 + 2*p*q)*E/(2*q**2) - (p**2/q**2)*Pv,
       bu: -sp.I*(1/q + p)*E - (2*sp.I*p**2/q)*Pv + (b - L*M)/(2*R),
       bv: -sp.I*q*E - 2*sp.I*p*Pv + (b - L*P)/(2*R)}
for k in (Mu, Mv, bu, bv):
    print('X79 (2)', k, sp.simplify(sol[k] - x79[k]) == 0)
# lane (3): in (s,u) coords. F_s = F_v/q ; F_u|s = F_u|v - p F_v/q
h = p/q
X = M + h*P
Y = b + 2*sp.I*p*P
def D(F, var):
    return sp.diff(F, var).subs(rep)
def ds(F): return D(F, v)/q
def du_s(F): return D(F, u) - p*D(F, v)/q
checks = {
 'X_s': ds(X) - (-(E + du_s(P))/q + ds(h)*P),
 'Y_s': ds(Y) - (-sp.I*E + (b - L*P)/(2*R*q) + 2*sp.I*ds(p)*P),
 'Mu-hPu': du_s(M) - h*du_s(P) - (-E/(2*q**2)),
 'b_u': du_s(b) - (-sp.I*E/q + ((1 - h)*b - L*(M - h*P))/(2*R)),
}
for k, e in checks.items():
    e = sp.expand(e.subs(sol))
    print('lane (3)', k, sp.simplify(e) == 0)
# lane's intermediate claim (straight_continuation.md): mixed components and contractions
print('E formula: E = -2q^2 M_u + 2pq(P_u+M_v) - 2p^2 P_v :',
      sp.simplify((-2*q**2*Mu + 2*p*q*(Pu + Mv) - 2*p**2*Pv).subs(sol) - E) == 0)
