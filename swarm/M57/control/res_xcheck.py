# Last updated 2026-11-19 15:29 by M57
"""Independent spot check of the modular resultants of Lemma C (K40): Singular (its own resultant, characteristic P,
polynomials written here from the exact certificates) evaluates Res_h(A'(h, c), B'(h, c)) and Res_h(A'(h, c), C'(h, c))
at random c; they must equal S12(c), S13(c) of closure_check.py / res_modp.py (saved with --save in res_modp.py
format: OUT_S12_P.npz, OUT_S13_P.npz).  usage: res_xcheck.py CERT_A CERT_B CERT_C S12.npz S13.npz [k]"""
import sys, os, json, random
import numpy as np
from flint import nmod_poly
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from singrun import run
sys.set_int_max_str_digits(0)


def stripped(fn):
    c = json.load(open(fn))
    D = {(int(a), int(b)): int(v) for a, b, v in c['D']}
    va, vb = min(a for a, b in D), min(b for a, b in D)
    return {(a - va, b - vb): v for (a, b), v in D.items()}


A, B, C = (stripped(f) for f in sys.argv[1:4])
Z12, Z13 = np.load(sys.argv[4]), np.load(sys.argv[5])
P = int(Z12['P'])
assert int(Z13['P']) == P
S12 = nmod_poly([int(x) for x in Z12['R']], P)
S13 = nmod_poly([int(x) for x in Z13['R']], P)
k = int(sys.argv[6]) if len(sys.argv) > 6 else 3
rng = random.Random(2026)
cs = [rng.randrange(1, P) for _ in range(k)]


def at(D, c):
    co = {}
    for (a, b), v in D.items():
        co[a] = (co.get(a, 0) + v * pow(c, b, P)) % P
    return '+'.join('%d*h^%d' % (v, a) for a, v in sorted(co.items()) if v)


L = ['ring r = %d, (h), dp;' % P]
for j, c in enumerate(cs):
    L.append('poly a%d = %s; poly b%d = %s; poly c%d = %s;' % (j, at(A, c), j, at(B, c), j, at(C, c)))
    L.append('print("R12 %d " + string(resultant(a%d, b%d, h))); print("R13 %d " + string(resultant(a%d, c%d, h)));' % (
        j, j, j, j, j, j))
L.append('quit;')
fn = os.path.join(os.path.dirname(HERE), 'work', 'res_xcheck_%d.sing' % P)
open(fn, 'w').write('\n'.join(L) + '\n')
rc, el, peak, why = run(fn, fn + '.out', 900, 2.0)
out = {}
for l in open(fn + '.out').read().split('\n'):
    p = l.split()
    if len(p) == 3 and p[0] in ('R12', 'R13'):
        out[(p[0], int(p[1]))] = int(p[2]) % P
ok = True
for j, c in enumerate(cs):
    a, b = out.get(('R12', j)), out.get(('R13', j))
    e12, e13 = int(S12(c)), int(S13(c))
    ok = ok and a == e12 and b == e13
    print('c = %d: Singular Res(A,B) %s vs S12(c) %d; Res(A,C) %s vs S13(c) %d' % (c, a, e12, b, e13))
print('Singular rc %s, %.1f s; RESULT: %s' % (rc, el, 'AGREE' if ok else 'DISAGREE'))
os.remove(fn) if ok else None
os.remove(fn + ".out") if ok else None
