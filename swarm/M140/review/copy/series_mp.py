"""M140: the same series engine in mpmath arithmetic (object arrays), built from series_engine.py's source by
textual substitution (dtype, coefficients, linear solves). For refining and confirming single points."""
from pathlib import Path
import mpmath as mp
import numpy as np

mp.mp.dps = 40
src = (Path(__file__).resolve().parent / 'series_engine.py').read_text()
src = src.replace('dtype=complex', 'dtype=object')
src = src.replace('c = complex(num / den)', 'c = mp.mpc(mp.mpf(num) / den)')
src = src.replace('c *= 1j ** e', 'c *= mp.mpc(0, 1) ** e')
src = src.replace('half_i = -0.5j', 'half_i = mp.mpc(0, -0.5)')
src = src.replace("x[..., n] = np.linalg.solve(A0, rhs[..., None])[..., 0]", "x[..., n] = gsolve(A0, rhs)")
src = src.replace("out['detA0'] = np.linalg.det(Amat[..., 0])", "out['detA0'] = gdet(Amat[..., 0])")
src = src.replace('import numpy as np', 'import numpy as np\nimport mpmath as mp')
assert src.count('dtype=complex') == 0


def gsolve(A0, rhs):
    out = np.zeros(rhs.shape, dtype=object)
    for b in range(A0.shape[0]):
        M = mp.matrix([[A0[b, i, j] for j in range(A0.shape[2])] for i in range(A0.shape[1])])
        v = mp.matrix([rhs[b, i] for i in range(rhs.shape[1])])
        x = mp.lu_solve(M, v)
        for i in range(rhs.shape[1]):
            out[b, i] = x[i]
    return out


def gdet(A0):
    return np.array([mp.det(mp.matrix([[A0[b, i, j] for j in range(A0.shape[2])] for i in range(A0.shape[1])]))
                     for b in range(A0.shape[0])], dtype=object)


ns = {'gsolve': gsolve, 'gdet': gdet, '__name__': 'series_mp_inner', '__file__': __file__}
exec(compile(src, 'series_engine_mp', 'exec'), ns)
phi_series = ns['phi_series']
cubic_AAA = ns['cubic_AAA']


def state_mp(z, w0=6):
    """z: 14 mpf (log kappa, Re g, Re Q, Im Q, Re Q1, Im Q1, J, log(-hF), hFF, omF, omG, lFF, lFG, lGG)."""
    kap = mp.exp(z[0])
    g = mp.mpc(z[1], mp.mpf(w0) / (4 * kap))
    Q = mp.mpc(z[2], z[3])
    Q1 = mp.mpc(z[4], z[5])
    x0 = np.array([[mp.mpc(kap), mp.mpc(kap), g, mp.conj(g), Q, mp.conj(Q), Q1, mp.conj(Q1), mp.mpc(z[6])]],
                  dtype=object)
    consts = np.array([[mp.mpc(-mp.exp(z[7]))] + [mp.mpc(z[i]) for i in range(8, 14)]], dtype=object)
    return x0, consts


def residuals_mp(z, J):
    x0, consts = state_mp(z)
    out = phi_series(x0, consts, J=J, extra_k=3)
    a = out['a'][0]
    cols = [out['k'][0, 1].real]
    for j in range(1, J + 1):
        MA = cubic_AAA(out['M'][0, :, j], a)
        cols += [out['Xi'][0, j].real, MA.real, MA.imag, out['L'][0, j].real]
    return cols, out
