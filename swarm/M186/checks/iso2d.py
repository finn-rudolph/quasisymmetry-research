"""M186 check 10: the identities used on the joining jets, on an exact local isodynamic rotational field.

Unit-strength shell of shells.md: psi_rho = f = rho (K - P rho^2/2), psi_Z = sqrt(c), c = rho^2 - a - f^2, with
profiles solving  P' = 3P^2/2,  K' = P(-6K^2+3KPa-2)/(2(Pa-2K)),  a' = (4K^2-8KPa+3P^2a^2-4)/(Pa-2K).
Base point rho0 = 5/4, |grad psi| = 3/4, (psi_rho, psi_Z) = (9/20, 3/5), a = 1, P = 1, K = 913/800 (all rational).
2D power series modulo a prime, own derivation of the rows (generic2d.build).  Closedness is not used: local algebra.

usage: iso2d.py <prime index 0|1>
"""
import sys
import numpy as np
import generic2d as g2
S, P, NT, n, fr, inv_ = g2.S, g2.P, g2.NT, g2.n, g2.fr, g2.inv_
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

# ---- profiles as 1D series mod p in s = psi (psi = 0 at the base point)
def m1(a, b):
    r = [0]*n
    for i, x in enumerate(a):
        if x:
            for j in range(n - i):
                r[i + j] = (r[i + j] + x*b[j]) % P
    return r
def inv1(a):
    r = [0]*n; r[0] = inv_(a[0])
    for k in range(1, n):
        r[k] = (-sum(a[j]*r[k - j] for j in range(1, k + 1))*r[0]) % P
    return r
add1 = lambda a, b, s=1: [(x + s*y) % P for x, y in zip(a, b)]
sc1 = lambda a, c: [x*c % P for x in a]
c1 = lambda c: [c % P] + [0]*(n - 1)
int1 = lambda a: [0] + [a[i]*inv_(i + 1) % P for i in range(n - 1)]
K0, P0, a0 = fr(913, 800), 1, 1
K, Pp, a = c1(K0), c1(P0), c1(a0)
for _ in range(n + 1):
    den = inv1(add1(m1(Pp, a), sc1(K, 2), -1))
    KK, KPa, PPaa = m1(K, K), m1(m1(K, Pp), a), m1(m1(Pp, Pp), m1(a, a))
    dK = m1(m1(Pp, add1(add1(sc1(KPa, 3), sc1(KK, 6), -1), c1(2), -1)), sc1(den, inv_(2)))
    dP = sc1(m1(Pp, Pp), fr(3, 2))
    da = m1(add1(add1(add1(sc1(KK, 4), sc1(KPa, 8), -1), sc1(PPaa, 3)), c1(4), -1), den)
    K, Pp, a = add1(c1(K0), int1(dK)), add1(c1(P0), int1(dP)), add1(c1(a0), int1(da))
def compose(prof, psi):
    r = S.const(prof[-1])
    for cf in reversed(prof[:-1]): r = r*psi + cf
    return r
# ---- psi by Picard iteration
x = np.zeros((n, n), dtype=np.int64); x[1, 0] = 1; x = S(x)
rho = x + fr(5, 4)
def intZ(F):
    r = np.zeros((n, n), dtype=np.int64)
    for j in range(n - 1): r[:, j + 1] = F.a[:, j]*inv_(j + 1) % P
    return S(r*g2.MASK)
def intR0(F):
    r = np.zeros((n, n), dtype=np.int64)
    for i in range(n - 1): r[i + 1, 0] = F.a[i, 0]*inv_(i + 1) % P
    return S(r)
psi = S.const(0)
for _ in range(NT + 3):
    f = rho*(compose(K, psi) - compose(Pp, psi)*rho*rho*inv_(2))
    cc = rho*rho - compose(a, psi) - f*f
    psi = intR0(f) + intZ(cc.sqrt(fr(3, 5)))
f = rho*(compose(K, psi) - compose(Pp, psi)*rho*rho*inv_(2)); cc = rho*rho - compose(a, psi) - f*f
pr, pz = psi.dr(), psi.dz()
low = lambda ser, lose=3: not (ser.a*np.fromfunction(lambda i, j: (i + j <= NT - lose), (n, n)).astype(np.int64)).any()
say("prime", P, "| psi solves psi_rho = f and psi_Z = sqrt(c) to order", NT - 3, ":", low(pr - f) and low(pz - cc.sqrt(fr(3, 5))))
G = (pr*pr + pz*pz).sqrt(fr(3, 4))
aS = compose(a, psi); A = aS.sqrt(1)
say("unit strength, G^2 = rho^2 - a(psi):", low(G*G - (rho*rho - aS)))
g = dict(rho=rho, psi=psi, G=G, A=A, pp=compose(Pp, psi), gam=psi*fr(1, 5) + fr(-3, 5))
g['T'] = lambda F: (pz*F.dr() - pr*F.dz())/G
g['N'] = lambda F: (pr*F.dr() + pz*F.dz())/G
g['Tv'] = (pz/G, -pr/G); g['Nv'] = (pr/G, pz/G)

# ---- common line, eight columns
mat, v = g2.build(g, False); v = g2.common(v)
Z = lambda ser: ser.iszero()
b = G/rho; Pser = g['pp']
say("H = 0:", Z(v['Hh']), "| chi = 0:", Z(v['chi']), "| g = eta t:", Z(v['gg'] - v['eta']*v['t']),
    "| Shat = -2(1+eta)t:", Z(v['Shat'] + (v['eta'] + 1)*v['t']*2), "| p_u = 2g:", Z(v['p_u'] - v['gg']*2))
say("beta = rho P/b (normal force, Lemma 1):", Z(v['beta'] - rho*Pser/b),
    "| J c/Q = 2P/b^2:", Z(v['Jx']*v['c']/(-(v['eta'] + 1)*inv_(2)) - Pser*2/(b*b)))
Ap = g['N'](A)/(G)           # A'(psi) = N A / |grad psi|
ju = v['X'](v['L']) + v['ell']*v['k']*v['L']
say("j_u = (A' + A p')/b^3:", Z(ju - (Ap + A*Pser)/(b*b*b)),
    "| c_u (coefficient of u in P e at D^0) = 0:", Z(v['PR']['e']['u'][0]),
    "| k/G = a U0/G^4 + x P/G^2:", Z(v['k']/G - (aS*(f/rho)/(G*G*G*G) + rho*rho*Pser/(G*G))))
p8 = g2.interp(mat, 8, 50)
wcol = all(not F.get('Xs0', {}) or all(Z(cf) for cf in F['Xs0'].values()) for F in v['rows'])
say("eight-column determinant identically zero:", p8 == [0], "| w column (X s0 entries) vanishes in all eight rows:", wcol)
p6 = g2.interp([r[:6] for r in mat[:6]], 6, 40)
a16 = v['Jx'].c0()**2*v['Ip'].c0()*g2.krylov(v['L18'][0], v['L18'][1], v) % P
say("six-column degree", len(p6) - 1, "| a16/[J^2 I' det(L_f M_f^i)] =", p6[-1]*inv_(a16) % P)
# ---- different lines, nine columns on the isodynamic reference
mat, v = g2.build(g, True); v = g2.common(v)
p6 = g2.interp([r[:6] for r in mat[:6]], 6, 40); p9 = g2.interp(mat, 9, 75)
T = v['T']; gc = v['c']*v['c']*((rho*rho).inv() + (v['om'] + v['C'])*(v['om'] + v['C']))
Jc = v['Jc']; Wc = Jc*T(T(gc)) - T(Jc)*T(gc) + Jc*Jc*Jc*2
QC = v['Q']/v['c']; C18 = S.const(1)
for _ in range(18): C18 = C18*v['C']
pred9 = (QC*QC*QC*C18*Wc).c0()*2*p6[-1] % P
say("nine columns on the isodynamic reference: degree six-column %d, nine-column %d | a37/[2 a16 (Q/c)^3 C^18 W_c] = %s"
    % (len(p6) - 1, len(p9) - 1, p9[37]*inv_(pred9) % P if len(p9) > 37 and pred9 else None))
# geometry of the outer phase: g_c and omega + C on the join
zeta = g['gam']             # C = gamma |B|^2/b, |B| = 1: zeta = gamma
say("omega + C = (A + zeta x)/(rho G):", Z(v['om'] + v['C'] - (A + zeta*rho*rho)/(rho*G)),
    "| g_c = (1 + 2 A zeta + zeta^2 x)/G^4:", Z(gc - (zeta*A*2 + zeta*zeta*rho*rho + 1)/(G*G*G*G)),
    "| X x = 2 x U0/G^2:", Z(v['X'](rho*rho) - rho*f*2/(G*G)))
open(__file__.replace('.py', '_p%d.txt' % g2.PRIMES.index(P)), 'w').write("\n".join(out) + "\n")
