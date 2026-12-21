"""Referee of M277: closure of conic axes by an independent computation (not X31's closing map, not the half-turn
lines of conic_closure.py).

For K = A + e cos(2 om l), e = sqrt(A^2 - 1), k = sqrt(K), tau = J - om/K, integrate Frenet-Serret
(T' = k N, N' = -k T + tau B, B' = -tau N, X' = T) over ONE cell [0, pi/|om|] and read the rigid motion
g = (R, t) with frame(pi/|om|) = R frame(0), X(pi/|om|) = t. Its rotation angle phi and its pitch t.u along the
rotation axis u decide closure: g^m = id iff t.u = 0 and m phi in 2 pi Z. Then integrate the WHOLE claimed closed
curve (length L of the lane) and report |X(L) - X(0)|, the frame defect, and a crude embedding number
(least distance between points more than one cell apart along the curve / diameter).

Engines: scipy DOP853 (rtol = atol = 1e-13) for all members; mpmath odefun (Taylor, 30 digits) for the vacuum conic.
Also: X31's H and pp (swarm/X31/runs/pressure_frequency_solutions.json), evaluated at the lane's midpoints by this
script (not the lane's code), and I2 = J + (n - om) A.
Usage: python closure_indep.py
"""
import json
import re

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def mid(s):
    m = re.match(r'\[\s*([-+0-9.eE]+)', s) if isinstance(s, str) else None
    return mp.mpf(m.group(1)) if m else mp.mpf(s)


def rhs(l, y, A, e, om, J):
    K = A + e * np.cos(2 * om * l)
    k = np.sqrt(K)
    tau = J - om / K
    T, N, B = y[3:6], y[6:9], y[9:12]
    return np.concatenate([T, k * N, -k * T + tau * B, -tau * N])


def frenet(A, om, J, L, dense=False):
    e = np.sqrt(A * A - 1)
    y0 = np.array([0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1], dtype=float)
    return solve_ivp(rhs, (0, L), y0, method='DOP853', rtol=1e-13, atol=1e-13, args=(A, e, om, J),
                     dense_output=dense)


def screw(y):
    R = np.array([y[3:6], y[6:9], y[9:12]]).T          # columns T, N, B at the end (frame at 0 is the identity)
    t = y[0:3]
    phi = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    w, v = np.linalg.eig(R)
    u = np.real(v[:, np.argmin(abs(w - 1))])
    u /= np.linalg.norm(u)
    return phi, float(t @ u), R


def member(label, A, om, J, L, ncell_expected=None):
    A, om, J, L = float(A), float(om), float(J), float(L)
    cell = np.pi / abs(om)
    s1 = frenet(A, om, J, cell)
    phi, pitch, _ = screw(s1.y[:, -1])
    m = L / cell
    sol = frenet(A, om, J, L, dense=True)
    yL = sol.y[:, -1]
    gap = np.linalg.norm(yL[0:3])
    fdef = np.linalg.norm(yL[3:] - np.array([1, 0, 0, 0, 1, 0, 0, 0, 1]))
    M = 600 * max(1, int(round(m)))
    ls = np.linspace(0, L, M, endpoint=False)
    X = sol.sol(ls)[0:3].T
    diam = max(np.linalg.norm(X - X[j], axis=1).max() for j in range(0, M, max(1, M // 50)))
    least = np.inf
    for i in range(0, M, 3):
        dl = np.abs(ls - ls[i])
        dl = np.minimum(dl, L - dl)
        mask = dl > cell
        if mask.any():
            least = min(least, np.linalg.norm(X[mask] - X[i], axis=1).min())
    print('%-26s cells %6.3f  phi/pi %.12f  pitch %+.3e  |X(L)-X(0)| %.2e  frame %.2e  least/diam %.3f/%.3f'
          % (label, m, phi / np.pi, pitch, gap, fdef, least, diam), flush=True)
    return phi, pitch, gap, fdef, least


# ---------------------------------------------------------------- X31's formulas
data = json.load(open('swarm/X31/runs/pressure_frequency_solutions.json'))
SA, SJ, Snu, Som = sp.symbols('A J nu omega')
syms = {str(x): x for x in (SA, SJ, Snu, Som)}
Hx = sp.sympify(data['residuals'][0], locals=syms)
ppx = sp.sympify(data['Q2']['pp'], locals=syms)
fsyms = sorted(Hx.free_symbols | ppx.free_symbols, key=str)
print('X31 H, pp free symbols:', fsyms)
Hf = sp.lambdify(fsyms, Hx, 'mpmath')
ppf = sp.lambdify(fsyms, ppx, 'mpmath')


def x31(A, om, J, n):
    env = {'A': A, 'J': J, 'nu': n, 'omega': om, 'om': om}
    args = [env[str(s)] for s in fsyms]
    return Hf(*args), ppf(*args)


mp.mp.dps = 30
print('\n=== vacuum conic: one cell, mpmath Taylor (30 digits) and DOP853')
Av = mp.mpf('3.7481243052488845431594708108093524855216698768213')
nv = mp.mpf('1.0245819880420186257605963158104287263829601030258')
omv = mp.mpf('1.0850227682025682316313461367627901927099744213521') * nv
Jv = (omv - nv) * Av
ev_ = mp.sqrt(Av * Av - 1)


def mrhs(l, y):
    K = Av + ev_ * mp.cos(2 * omv * l)
    k = mp.sqrt(K)
    tau = Jv - omv / K
    T, N, B = y[3:6], y[6:9], y[9:12]
    return list(T) + [k * x for x in N] + [-k * a + tau * b for a, b in zip(T, B)] + [-tau * x for x in N]


sol = mp.odefun(mrhs, 0, [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1])
y = sol(mp.pi / omv)
R = mp.matrix([[y[3 + 3 * j + i] for j in range(3)] for i in range(3)])
t = mp.matrix(y[0:3])
tr = R[0, 0] + R[1, 1] + R[2, 2]
phi = mp.acos((tr - 1) / 2)
# rotation axis from the antisymmetric part
u = mp.matrix([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
u = u / mp.norm(u)
pitch = (t.T * u)[0]
print('mpmath: cell rotation phi/pi =', mp.nstr(phi / mp.pi, 20), ' pitch t.u =', mp.nstr(pitch, 20),
      ' (lane: translation 2d = 0.09901599004660112785, |cos theta| = 0.273066)')
print('        cos(phi/2) =', mp.nstr(mp.cos(phi / 2), 15))
H0, pp0 = x31(Av, omv, Jv, nv)
print('X31 H, pp at the vacuum point:', mp.nstr(H0, 5), mp.nstr(pp0, 5), ' I2 =', mp.nstr(Jv + (nv - omv) * Av, 5))
member('vacuum conic (DOP853)', Av, omv, Jv, 7 * mp.pi / omv)

print('\n=== certified closed members of M277 (midpoints of the boxes)')
files = [('closed_certified.json', None), ('closed_certified2_ff.json', None), ('closed_certified2_fp.json', None),
         ('closed_certified2_sm.json', None)]
rows = []
for f, _ in files:
    for d in json.load(open('swarm/M277/' + f)):
        rows.append((f, d))
# the first force-free member (forcefree_certify.txt), digits from classification.md section 7
rows.insert(0, ('forcefree_certify.txt', dict(kind='ff', p=1, q=3, A='2.0598933352217466145', om='0.9179841047460399478',
                                              J='-0.29217368518453411593', n='1.3527553477419913',
                                              L='10.26682042972491552')))
worst = {}
for f, d in rows:
    A, om, J, n, L = (mid(d[k]) for k in ('A', 'om', 'J', 'n', 'L'))
    lab = '%s %d/%d (%s)' % (d['kind'], d['p'], d['q'], f.split('.')[0].replace('closed_certified', 'cc'))
    phi, pitch, gap, fdef, least = member(lab, A, om, J, L)
    I2 = J + (n - om) * A
    line = '    n/om = %+.12f  I2 = %+.12f' % (float(n / om), float(I2))
    if d['kind'] in ('ff', 'sm'):
        H, pp = x31(A, om, J, n)
        line += '  X31 H = %.2e  pp = %+.6e' % (float(H), float(pp))
        if 'I2' in d:
            line += '  (lane I2 %s)' % d['I2'][:22]
    if d['kind'] == 'fp':
        line += '  lane pp = %s  V1 = %s' % (d.get('pp', '')[:18], d.get('V1', '')[:18])
    print(line, flush=True)
    worst[lab] = (gap, fdef)
print('\nlargest closure gap over the 22 members: %.2e (frame %.2e)'
      % (max(v[0] for v in worst.values()), max(v[1] for v in worst.values())))
