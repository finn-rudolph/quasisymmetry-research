"""Check that Landreman's sheared family (refs/analytic_3d_equilibrium.tex, sec. sheared_family)
has separated total pressure p+|B|^2/2 = F(x,y) - V(z), the hypothesis of graph fact 9fb472d0.
Numerical (mpmath, 50 digits, central differences with step 1e-12): force balance residual and the
mixed derivatives d_x d_z, d_y d_z of the total pressure at sample points. Numerical CLAIM, not exact."""
import mpmath as mp
mp.mp.dps = 50
eps, S, lam = mp.mpf('0.3'), mp.mpf('1.2'), mp.mpf('1.4')

def field(x, y, z):
    w = mp.mpc(x, y); wb = mp.conj(w)
    K = wb*mp.sqrt(1 + eps/wb**2)
    if mp.re(K/wb*wb) < 0: pass
    Xi = w*K + mp.pi/2 - S
    W = 1j*mp.sin(Xi)/(2*K)
    E = mp.exp(-1j*lam*z)
    Bh = E*W
    Bz = mp.re(E*mp.cos(Xi))/lam
    psi = (mp.sin(lam*z)**2 + mp.re(E*mp.cos(Xi))**2)/2
    return [mp.re(Bh), mp.im(Bh), Bz], -psi/lam**2

h = mp.mpf('1e-12')
def d(f, X, i):
    a = list(X); b = list(X); a[i] += h; b[i] -= h
    fa, fb = f(*a), f(*b)
    if isinstance(fa, list):
        return [(u - v)/(2*h) for u, v in zip(fa, fb)]
    return (fa - fb)/(2*h)

B = lambda x, y, z: field(x, y, z)[0]
P = lambda x, y, z: field(x, y, z)[1]
TOT = lambda x, y, z: P(x, y, z) + sum(c**2 for c in B(x, y, z))/2
pts = [(1.0, 0.2, 0.1), (0.8, -0.3, 0.25), (1.3, 0.05, -0.2), (0.9, 0.35, -0.05), (1.1, -0.1, 0.3)]
worst = {}
for X in pts:
    X = [mp.mpf(str(c)) for c in X]
    b = B(*X); dB = [d(B, X, i) for i in range(3)]  # dB[i][j] = d_i B_j
    J = [dB[1][2] - dB[2][1], dB[2][0] - dB[0][2], dB[0][1] - dB[1][0]]
    JxB = [J[1]*b[2] - J[2]*b[1], J[2]*b[0] - J[0]*b[2], J[0]*b[1] - J[1]*b[0]]
    gp = [d(P, X, i) for i in range(3)]
    div = sum(dB[i][i] for i in range(3))
    dTz = lambda x, y, z: d(TOT, [x, y, z], 2)
    vals = {'divB': div, 'force': max(abs(JxB[i] - gp[i]) for i in range(3)),
            'dxdz_total': d(dTz, X, 0), 'dydz_total': d(dTz, X, 1),
            'dz_total (scale)': dTz(*X)}
    for k, v in vals.items():
        worst[k] = max(worst.get(k, 0), abs(v))
for k, v in worst.items():
    print(f'{k:18s} max |value| over 5 points: {mp.nstr(v, 3)}')
ok = all(worst[k] < 1e-15 for k in ['divB', 'force', 'dxdz_total', 'dydz_total'])
print('force balance and separated total pressure at sample points (numerical, tol 1e-15):', ok)
