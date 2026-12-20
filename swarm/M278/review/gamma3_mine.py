"""M278 referee: points of Gamma_3 from MY X162-derived equations (conic_x162_2_1_13.pkl), the identification of
X158's point (j2 = 0) and X31's a = 2 point (bC = 0), and one meeting point of the half-turn lines with my plain
Frenet integrator (closure_mine.py conventions; lambda = 2: om = W, tau = W (v - 1/K))."""
import pickle, sympy as sp, mpmath as mp
mp.mp.dps = 25
A, v, W = sp.symbols('A v W')
d = pickle.load(open("swarm/M278/review/conic_x162_2_1_13.pkl", "rb"))
loc = {'A': A, 'v': v, 'W': W}
left = [sp.numer(sp.together(sp.sympify(e, locals=loc))) for e in d['left'].values()]
eqs = [sp.lambdify((A, v, W), e, 'mpmath') for e in left]
j2 = sp.lambdify((A, v, W), sp.sympify(d['sol']['j2'], locals=loc), 'mpmath')
bC = sp.lambdify((A, v, W), sp.sympify(d['sol']['bC'], locals=loc), 'mpmath')
pp = sp.lambdify((A, v, W), sp.sympify(d['sol']['pp'], locals=loc), 'mpmath')
def on_curve(a, v0, w0):
    s = mp.findroot(lambda vv, ww: [f(a, vv, ww)/ww**2 for f in eqs], [mp.mpf(v0), mp.mpf(w0)])
    return s[0], s[1]
# X158's point: j2 = 0 on Gamma_3 (solve the three equations F, G, j2 in (A, v, W))
s = mp.findroot(lambda a, vv, ww: [eqs[0](a, vv, ww)/ww**2, eqs[1](a, vv, ww)/ww**2, j2(a, vv, ww)], [mp.mpf('2.05147'), mp.mpf('1.17004'), mp.mpf('0.22313')])
print("X158's point (j2 = 0):", [mp.nstr(t, 12) for t in s], " pp =", mp.nstr(pp(*s), 10), " bC =", mp.nstr(bC(*s), 8))
s = mp.findroot(lambda a, vv, ww: [eqs[0](a, vv, ww)/ww**2, eqs[1](a, vv, ww)/ww**2, bC(a, vv, ww)], [mp.mpf('1.10478'), mp.mpf('0.46401'), mp.mpf('0.15037')])
print("bC = 0 point:", [mp.nstr(t, 12) for t in s], " W^2 =", mp.nstr(s[2]**2, 10), " j2 =", mp.nstr(j2(*s), 8), " pp =", mp.nstr(pp(*s), 8))
print("   X31's a = 2 point (X31 fourth_complete_theorem.md): A = 1.1047775, J/om = 0.4640089, om^2 = 0.0226128")

def zeta(a, vv, om):
    rt = mp.sqrt(a*a - 1)
    def F(t, y):
        K = a + rt*mp.cos(2*om*t); k = mp.sqrt(K); tau = om*(vv - 1/K)
        T, N, B = y[0:3], y[3:6], y[6:9]
        return [k*N[i] for i in range(3)] + [-k*T[i] + tau*B[i] for i in range(3)] + [-tau*N[i] for i in range(3)] + list(T)
    y = mp.odefun(F, 0, [mp.mpf(t) for t in [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]], tol=mp.mpf(10)**(-20), degree=24)(mp.pi/(2*om))
    n1, Y = y[3:6], y[9:12]
    z = Y[2]*n1[0] - Y[0]*n1[2]          # Y . (e2 x n1), e2 = N(0)
    return z, mp.acos(n1[1])/mp.pi
vv, ww = mp.mpf('-0.29109'), mp.mpf('0.730889')
vals = []
for a in (mp.mpf('1.27'), mp.mpf('1.29')):
    vv, ww = on_curve(a, vv, ww)
    z, ang = zeta(a, vv, ww)
    vals.append((a, vv, ww, z))
    print(f"alpha branch A={mp.nstr(a, 6)} v={mp.nstr(vv, 10)} W={mp.nstr(ww, 10)} j2={mp.nstr(j2(a, vv, ww), 8)} z={mp.nstr(z, 8)} angle/pi={mp.nstr(ang, 10)}")
lo, hi = vals
for it in range(30):
    a = (lo[0] + hi[0])/2
    vv, ww = on_curve(a, lo[1], lo[2])
    z, ang = zeta(a, vv, ww)
    if mp.sign(z) == mp.sign(lo[3]): lo = (a, vv, ww, z)
    else: hi = (a, vv, ww, z)
print(f"meeting on alpha at A = {mp.nstr(a, 12)}, angle/pi = {mp.nstr(ang, 10)} (lane: A ~ 1.281247, 0.787677)")
