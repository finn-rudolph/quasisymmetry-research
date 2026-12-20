"""First test for M290 (brief writer): does the sum of two helically symmetric linear Beltrami
fields (same eigenvalue lam, different pitch) pass the weak-QS invariant test?

Necessary condition for a nonzero symmetry field u'' with [u'',b]=0, u''(|b|)=0: u'' annihilates
F=|b|^2, G=b.grad F, H=b.grad G, so dF^dG^dH must vanish identically.  We evaluate
T = det(dF,dG,dH) (cylindrical coordinate derivatives) at sample points.

Fields (Chandrasekhar-Kendall): psi = J_m(g r) cos(m th + k z), g^2 + k^2 = lam^2,
B = lam curl(psi z) + curl curl(psi z):  B_r = lam psi_th/r + psi_rz, B_th = -lam psi_r + psi_thz/r,
B_z = g^2 psi.  Background (Lundquist): (0, J1(lam r), J0(lam r)).
Controls: single helical mode (T must vanish), curl b - lam b (must vanish).
"""
import sys
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
r, th, z = sp.symbols('r th z', positive=True)
lam = sp.Integer(1)

def ck(m, k):
    g = sp.sqrt(lam**2 - k**2)
    psi = sp.besselj(m, g*r)*sp.cos(m*th + k*z)
    Br = lam*sp.diff(psi, th)/r + sp.diff(psi, r, z)
    Bt = -lam*sp.diff(psi, r) + sp.diff(psi, th, z)/r
    Bz = g**2*psi
    return [Br, Bt, Bz]

B0 = [sp.Integer(0), sp.besselj(1, lam*r), sp.besselj(0, lam*r)]

def curl_res(b):
    br, bt, bz = b
    cr = sp.diff(bz, th)/r - sp.diff(bt, z)
    ct = sp.diff(br, z) - sp.diff(bz, r)
    cz = (sp.diff(r*bt, r) - sp.diff(br, th))/r
    return [cr - lam*br, ct - lam*bt, cz - lam*bz]

def bdot(b, f):
    return b[0]*sp.diff(f, r) + b[1]*sp.diff(f, th)/r + b[2]*sp.diff(f, z)

def T_expr(b):
    F = b[0]**2 + b[1]**2 + b[2]**2
    G = bdot(b, F)
    H = bdot(b, G)
    M = sp.Matrix([[sp.diff(f, v) for v in (r, th, z)] for f in (F, G, H)])
    return M

def evalM(f, pt):
    A = mp.matrix(f(*[mp.mpf(x) for x in pt]))
    return mp.det(A), max(abs(A[i, j]) for i in range(3) for j in range(3))

eps = sp.Rational(1, 5)
cases = {
    'single (1,1/2)': [B0[i] + eps*ck(1, sp.Rational(1, 2))[i] for i in range(3)],
    'sum (1,1/2)+(1,-1/2)': [B0[i] + eps*(ck(1, sp.Rational(1, 2))[i] + ck(1, -sp.Rational(1, 2))[i]) for i in range(3)],
    'sum (1,1/2)+(2,1/3)': [B0[i] + eps*(ck(1, sp.Rational(1, 2))[i] + ck(2, sp.Rational(1, 3))[i]) for i in range(3)],
}
pts = [(0.3, 0.7, 0.4), (0.5, 1.9, -1.1), (0.21, 4.0, 2.5)]
for name, b in cases.items():
    cres = curl_res(b)
    fc = sp.lambdify((r, th, z), cres, modules='mpmath', cse=True)
    cr = max(abs(x) for x in fc(mp.mpf('0.37'), mp.mpf('1.3'), mp.mpf('0.6')))
    M = sp.lambdify((r, th, z), T_expr(b).tolist(), modules='mpmath', cse=True)
    out = []
    for pt in pts:
        d, sc = evalM(M, pt)
        out.append('%.3e (rel %.3e)' % (float(d), float(abs(d)/sc**3)))
    print(name, '| curl residual %.1e |' % float(cr), ' ; '.join(out), flush=True)
