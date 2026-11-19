"""M45: scan of the real function rho_k(s) = Im(det(M_k(s) - 1) exp(-i alpha/2)), alpha = arg det M_k = sgn * 10 pi k q(s).

Zeros of rho_k = tori psi_S = s whose linearised one-torus system has a non-zero periodic solution in mode k.
Usage:  swarm/sw run M45 swarm/M45/scan.py <k> <s0> <s1> <n> [c] [nproc]
        swarm/sw run M45 swarm/M45/scan.py root <k> <sa> <sb> [c]      (brentq on a sign change)
"""
import sys
import numpy as np
import sympy as sp
from multiprocessing import Pool
from scipy.optimize import brentq
sys.path.insert(0, 'swarm/M45')
import regular as rg


def rho(args):
    s, kv, c = args
    M, nfev = rg.monodromy(s, kv, c)
    q = float(rg.q_factor(s, c))
    d = np.linalg.det(M - np.eye(5))
    dm = np.linalg.det(M)
    # det M = exp(+10 pi i k q) (found numerically; the printed phase error checks it)
    alpha = 10 * np.pi * kv * q
    phase = abs(dm - np.exp(1j * alpha))
    val = d * np.exp(-0.5j * alpha)
    sv = np.linalg.svd(M - np.eye(5), compute_uv=False)
    return s, q, val, phase, sv[-1], sv[-2], abs(dm)


if __name__ == '__main__':
    if sys.argv[1] == 'root':
        kv = int(sys.argv[2]); sa = float(sys.argv[3]); sb = float(sys.argv[4])
        c = float(sp.Rational(sys.argv[5])) if len(sys.argv) > 5 else 2.0
        f = lambda s: rho((s, kv, c))[2].imag
        r = brentq(f, sa, sb, xtol=1e-13, rtol=1e-13)
        s, q, val, phase, s1, s2, adm = rho((r, kv, c))
        print(f'k = {kv} c = {c}: root s = {r:.12f}, q = {q:.10f}, k q = {kv * q:.10f}, rho = {val:.3e}, '
              f'smallest singular values of M - 1: {s1:.3e} {s2:.3e}')
    else:
        kv = int(sys.argv[1]); s0 = float(sys.argv[2]); s1 = float(sys.argv[3]); n = int(sys.argv[4])
        c = float(sp.Rational(sys.argv[5])) if len(sys.argv) > 5 else 2.0
        nproc = int(sys.argv[6]) if len(sys.argv) > 6 else 4
        ss = np.linspace(s0, s1, n)
        with Pool(nproc) as pool:
            out = pool.map(rho, [(s, kv, c) for s in ss])
        prev = None
        for s, q, val, phase, sv1, sv2, adm in out:
            flag = ''
            if prev is not None and prev * val.imag < 0:
                flag = '  <-- sign change'
            prev = val.imag
            print(f's = {s:.5f} q = {q:.5f} kq = {kv * q:.4f} rho = {val.imag:+.6e} (Re {val.real:.1e}, phase err {phase:.1e}, '
                  f'|detM| {adm:.6f}) smin = {sv1:.3e} {sv2:.3e}{flag}', flush=True)
