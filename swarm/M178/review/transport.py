"""Independent M178 check. Run from the root with SW_MEM_GB=1 SW_THREADS=1
swarm/sw run M178 swarm/M178/review/transport.py.

Use t=w*s and normals U,V rotating about T at rate rho in t. At pi,
N=-U and B=-V. Integrate one cell only, without Frenet denominators.
The Taylor tail estimate is in REVIEW.md. No imports from M178 or X31.
"""
import json
from pathlib import Path

from flint import arb, arb_mat, ctx

ctx.dps = 95
PI = arb.pi()
I = arb_mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
DATA = Path('swarm/X31/runs')


def transport(A, w, rho, *, steps=32, order=104, cells=1, sample=None):
    alpha = (A + (A*A-1).sqrt()).sqrt()
    a, b = alpha/w, 1/(w*alpha)
    assert 0 < b < a < 9 and b < 6 and abs(rho) < 1 and 0 < 1/w < 7
    assert cells in (1, 3)
    h = PI/steps
    assert 0 < h < arb(1)/10
    # On |z-t_j|<=1/2, |cos z|, |sin z|<2. Max row sum <30.
    # Every real starting entry is <= 32 by check at each step.
    tail = 32*arb(15).exp()*(2*h)**(order+1)/(1-2*h)
    err = arb(0, tail)
    rows = [[I[i, j] for j in range(3)]+[arb(0)] for i in range(3)]
    for step in range(steps*cells):
        t = step*h
        if sample is not None:
            sample(t, rows, a, b)
        co, si = [t.cos()], [t.sin()]
        for n in range(1, order):
            co.append(-si[-1]/n)
            si.append(co[-2]/n)
        C, S = [a*x for x in co], [b*x for x in si]
        for row in rows:
            assert all(abs(x) < 32 for x in row)
            T, U, V, X = ([v] for v in row)
            for n in range(order):
                # Coefficients of a cos(t) U - b sin(t) V, etc.
                ct, st, bend = arb(0), arb(0), arb(0)
                for j in range(n+1):
                    ct += C[j]*T[n-j]
                    st += S[j]*T[n-j]
                    bend += C[j]*U[n-j]-S[j]*V[n-j]
                T.append(bend/(n+1))
                U.append((-ct+rho*V[n])/(n+1))
                V.append((st-rho*U[n])/(n+1))
                X.append(T[n]/(w*(n+1)))
            for j, coeff in enumerate((T, U, V, X)):
                value = coeff[-1]
                for z in reversed(coeff[:-1]):
                    value = value*h+z
                row[j] = value+err
    M = arb_mat([[u, -v, -z] for u, v, z, x in rows])
    d = arb_mat([[x] for u, v, z, x in rows])
    return M, d


def norm(V):
    return sum(x*x for x in V.entries()).sqrt()


def angle(M):
    return 2*(norm(M-I)/arb(8).sqrt()).asin()


def test(A, w, rho, delta=None, fourth=False):
    M, d = transport(A, w, rho)
    z = M-M.transpose()
    v = arb_mat([[z[2, 1]], [z[0, 2]], [z[1, 0]]])
    pitch = (v.transpose()*d)[0, 0]/norm(v)
    print('rho', rho.str(8), 'delta', delta, 'L0', (PI/w).str(10),
          'norm(d)', norm(d).str(14), 'theta/pi', (angle(M)/PI).str(14),
          'pitch', pitch.str(12), flush=True)
    if fourth:
        assert abs(pitch) > 1
        return
    d3, M3 = (I+M+M*M)*d, M*M*M
    if delta is None:
        assert abs(angle(M)-2*PI/3) < arb('1e-45')
        # Exact terminating A,w,J values in the JSON differ from the
        # actual X31 roots. Even the unshifted decimals have nonzero drift.
        assert arb('1e-61') < abs(pitch) < arb('1e-58')
        assert all(abs(x) < arb('1e-45') for x in d3.entries()+(M3-I).entries())
        print('  three cells: each position and frame defect entry < 1e-45')
    else:
        pos = norm(d3)*w/(3*PI)
        theta = angle(M3)
        print('  three cells: |d|/L', pos.str(17), 'theta', theta.str(17))
        assert arb('0.7844') < pos/arb(delta) < arb('0.7845')
        assert arb('2.2950') < theta/arb(delta) < arb('2.2951')
        assert abs(pitch) > arb(delta)/10


if __name__ == '__main__':
    for row in json.loads((DATA/'closure_mp.json').read_text()):
        A, w, J = [arb(row[key]) for key in ('A', 'nu', 'I2')]
        test(A, w, J/w)
        if row['rho'] == '0.2':
            for delta in ('1e-9', '1e-10', '1e-12', '1e-13'):
                test(A*(1+arb(delta)), w, J/w, delta)
    box = json.loads((DATA/'pressure_fourth_candidate_cert.json').read_text())
    A, x, r = [arb(box['center'][key], box['radius']) for key in ('A', 'x', 'r')]
    test(A, x.sqrt(), r, fourth=True)
    print('All transport checks passed')
