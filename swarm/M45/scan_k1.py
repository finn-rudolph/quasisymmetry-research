"""M45: k = 1: besides the two Killing multipliers (= 1), does a third Floquet multiplier of M_1(s) reach 1?
Prints the third smallest singular value of M_1 - 1 and the remaining multipliers along s.
Usage: swarm/sw run M45 swarm/M45/scan_k1.py <s0> <s1> <n> [c]"""
import sys
import numpy as np
import sympy as sp
from multiprocessing import Pool
sys.path.insert(0, 'swarm/M45')
import regular as rg


def one(args):
    s, c = args
    M, _ = rg.monodromy(s, 1, c)
    sv = np.linalg.svd(M - np.eye(5), compute_uv=False)
    ev = np.linalg.eigvals(M)
    rest = sorted(ev, key=lambda e: abs(e - 1))[2:]
    return s, sv, rest


if __name__ == '__main__':
    s0, s1, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    c = float(sp.Rational(sys.argv[4])) if len(sys.argv) > 4 else 2.0
    with Pool(4) as pool:
        out = pool.map(one, [(s, c) for s in np.linspace(s0, s1, n)])
    for s, sv, rest in out:
        print(f's = {s:.4f}: singular values of M_1 - 1: {sv[2]:.3e} {sv[3]:.1e} {sv[4]:.1e} | other multipliers: ' +
              ' '.join(f'{abs(e):.4f}*e^(2 pi i {np.angle(e) / (2 * np.pi):+.4f})' for e in rest), flush=True)
