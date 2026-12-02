"""X74 brief writer's first test, part 1: X18's stage-L criterion at Solov'ev c = 2 off the regular set.

Stage-L Jacobian of the full MHS one-system (X18 `linearize.jacobian`) at the Solov'ev seed of X25
(psi = (R^2-1)^2 + 2 R^2 z^2, I = 1, P' = -12), evaluated at points (Rc, 0, zc) in the plane y = 0:
the regular control (1, 1/2) (X25: rank 673, nullity 58 at L = 9), points on the midplane z = 0, where
G = B.grad|B|^2 vanishes (G is odd in z), and points near and on the magnetic axis (1, 0).
X18's symmetric family N_L has dimension 5L + 13 on U = {G != 0, dF ^ dG != 0} with dp, C != 0; nullity
5L + 13 is the regular value. Modular ranks (lower bounds for the rank over Q). Prints one line per run.
Usage: python swarm/X74/brief/rank_scan.py [--L 9,10,11] [--primes 40009,40031]
"""
import argparse, json, sys, time
from fractions import Fraction
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/X25')
from solovev_certificate import seed          # noqa: E402  (also puts swarm/X18 on sys.path)
from seeds import diagnostics                 # noqa: E402
from linearize import jacobian                # noqa: E402

POINTS = [('1', '1/2', 'regular control (X25)'),
          ('1', '1/4', 'off midplane, nearer the axis'),
          ('1', '1/10', 'off midplane, near the axis'),
          ('1/2', '0', 'midplane, inboard (G = 0)'),
          ('3/4', '0', 'midplane, inboard (G = 0)'),
          ('5/4', '0', 'midplane, outboard (G = 0)'),
          ('11/10', '0', 'midplane, near axis (G = 0)'),
          ('1', '0', 'magnetic axis (dp = 0)'),
          ('3/4', '1/100', 'just off the midplane'),
          ('7/5', '1/3', 'generic point')]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--L', default='9,10,11'); ap.add_argument('--primes', default='40009,40031')
    a = ap.parse_args()
    for L in map(int, a.L.split(',')):
        for p in map(int, a.primes.split(',')):
            for Rc, zc, label in POINTS:
                t = time.time()
                S, X = seed(L, p, Rc=Rc, zc=zc)
                dg = diagnostics(S, X)
                assert dg['residual_max'] == 0, dg
                A = jacobian(S, X)
                r = nmod_mat(A.tolist(), p).rank()
                R, z = Fraction(Rc), Fraction(zc)
                psi = (R * R - 1) ** 2 + 2 * R * R * z * z
                print(json.dumps(dict(L=L, prime=p, R=Rc, z=zc, psi=str(psi), where=label, rank=r,
                                      nullity=S.nunk - r, regular_nullity=5 * L + 13, rows=S.neq, cols=S.nunk,
                                      G=dg['G'], dFxdG=dg['invariant_cross'], C0=dg['C0'], gradp0=dg['gradp0'],
                                      sec=round(time.time() - t, 2))), flush=True)


if __name__ == '__main__':
    main()
