"""T2: axis/reduction.md formula (1): nullity J_L (X18 engine) = 4L - 1 + dim V_(L-1)(B) (referee engine vjet.py),
at axis and off-axis points, regular and non-regular. Also prints dim V_n - dim W_n (two_step (2))."""
import sys, json, time
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/review/core'); sys.path.insert(0, 'swarm/X79/brief')
sys.path.insert(0, 'swarm/X25'); sys.path.insert(0, 'swarm/X18')
from vjet import Ring, dims
from flint import nmod_mat
from seeds import scalar
from linearize import jacobian
import solovev_certificate as X25
from axis_seed import axis_rank, gs_axis_series


def B_solovev(R, A, c, I, R0, Rc, zc):
    p = R.p
    A, c, I, R0, Rc, zc = (scalar(v, p) for v in (A, c, I, R0, Rc, zc))
    X = R.var(0, Rc); Y = R.var(1); Z = R.var(2, zc)
    q = (R.mul(X, X) + R.mul(Y, Y)) % p; qi = R.inv(q)
    Iq = (I * qi) % p
    B0 = (2 * c * R.mul(Z, X) - R.mul(Iq, Y)) % p
    B1 = (2 * c * R.mul(Z, Y) + R.mul(Iq, X)) % p
    B2 = (-4 * A * ((q - R.const(R0 * R0)) % p) - 2 * c * R.mul(Z, Z)) % p
    return [B0, B1, B2]


def B_axis(R, R0, F, G, I, P):
    """general class-T data at the axis (R0,0,0); GS series c[j,k] from brief/axis_seed.gs_axis_series"""
    p = R.p; N = R.N
    cc = gs_axis_series(N + 2, p, R0, list(F), list(G), list(I), list(P))
    r0 = scalar(R0, p)
    X = R.var(0, r0); Y = R.var(1); Z = R.var(2)
    q = (R.mul(X, X) + R.mul(Y, Y)) % p; qi = R.inv(q)
    Q = (q - R.const(r0 * r0)) % p
    Qp = [R.const(1)]; Zp = [R.const(1)]
    for _ in range(N + 3):
        Qp.append(R.mul(Qp[-1], Q)); Zp.append(R.mul(Zp[-1], Z))
    psi = R.zero(); psiz = R.zero(); psiQ = R.zero()
    for j in range(N + 3):
        for k in range(N + 3 - j):
            v = int(cc[j, k]) if j < cc.shape[0] and k < cc.shape[1] else 0
            if not v:
                continue
            if j + k <= N: psi = (psi + v * R.mul(Qp[j], Zp[k])) % p
            if k >= 1 and j + k - 1 <= N: psiz = (psiz + (k * v % p) * R.mul(Qp[j], Zp[k - 1])) % p
            if j >= 1 and j + k - 1 <= N: psiQ = (psiQ + (j * v % p) * R.mul(Qp[j - 1], Zp[k])) % p
    Iv = R.compose1([scalar(v, p) for v in I], psi)
    B0 = (R.mul(R.mul(psiz, qi), X) - R.mul(R.mul(Iv, qi), Y)) % p
    B1 = (R.mul(R.mul(psiz, qi), Y) + R.mul(R.mul(Iv, qi), X)) % p
    B2 = (-2 * psiQ) % p
    return [B0, B1, B2]


def x18_solovev(L, p, A, c, I, R0, Rc, zc):
    S, X = X25.seed(L, p, a=A, c=c, I=I, R0=R0, Rc=Rc, zc=zc)
    r = nmod_mat(jacobian(S, X).tolist(), p).rank()
    return S.nunk - r


if __name__ == '__main__':
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 40009
    Ls = [9] if len(sys.argv) < 3 else [int(v) for v in sys.argv[2].split(',')]
    sol = [(2, '1', '0'), (2, '1', '1/2'), (4, '1', '0'), (4, '1', '1/2'), (4, '1', '1/10'), (2, '7/5', '0'),
           (2, '1/2', '0')]  # (c, Rc, zc): axis, regular off-axis, round axis, off-axis round, midplane (G=0) points
    for L in Ls:
        for c, Rc, zc in sol:
            t = time.time()
            R = Ring(L, p)
            B = B_solovev(R, 1, c, 1, 1, Rc, zc)
            d = dims(B, R, L - 1)
            nx = x18_solovev(L, p, 1, c, 1, 1, Rc, zc)
            print(json.dumps(dict(case=f'solovev c={c}', R=Rc, z=zc, L=L, p=p, x18_nullity=nx, formula=4 * L - 1 + d['dimV'],
                                  dimV=d['dimV'], V_minus_W=d['dimV'] - d['dimW3'], n_plus_9=L - 1 + 9,
                                  match=nx == 4 * L - 1 + d['dimV'], sec=round(time.time() - t, 1))), flush=True)
        # general data at the axis: one generic, one round, design (1,2)
        gen = dict(R0=1, F=[0, 0, Fr(3, 2), Fr(-2, 7), Fr(5, 3), Fr(1, 4), Fr(-3, 5), 2, Fr(1, 3), Fr(-1, 2)],
                   G=[0, Fr(1, 3), Fr(2, 5), Fr(-1, 3), Fr(4, 7), 1, Fr(-2, 3), Fr(1, 6)],
                   I=[1, Fr(2, 3), Fr(-1, 5), Fr(1, 7), 3], P=[0, -20, Fr(3, 4), Fr(-5, 6), Fr(2, 9)])
        rnd = dict(R0=1, F=[0, 0, Fr(3, 2), Fr(-2, 7), Fr(5, 3), Fr(1, 4), Fr(-3, 5), 2, Fr(1, 3), Fr(-1, 2)],
                   G=[0, 0, Fr(2, 5), Fr(-1, 3), Fr(4, 7), 1, Fr(-2, 3), Fr(1, 6)],
                   I=[1, Fr(2, 3), Fr(-1, 5), Fr(1, 7), 3], P=[0, -24 - Fr(2, 3), Fr(3, 4), Fr(-5, 6), Fr(2, 9)])
        for name, data in (('generic', gen), ('round a=d=12,b=0', rnd)):
            t = time.time()
            R = Ring(L, p)
            B = B_axis(R, **data)
            d = dims(B, R, L - 1)
            nx = axis_rank(L, p, **data)['nullity']
            print(json.dumps(dict(case=name, L=L, p=p, x18_nullity=nx, formula=4 * L - 1 + d['dimV'], dimV=d['dimV'],
                                  V_minus_W=d['dimV'] - d['dimW3'], n_plus_9=L - 1 + 9, match=nx == 4 * L - 1 + d['dimV'],
                                  sec=round(time.time() - t, 1))), flush=True)
