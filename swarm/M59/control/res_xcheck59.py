# Last updated 2026-11-19 19:40 by M59
"""Independent spot check of the modular resultants of Lemma C (K40), after M57's control/res_xcheck.py: Singular
alone (own parsing of the certificates' D blocks here; stripping of h^a s^b and of the C7 factors by exact division
in Singular over Q; reduction to characteristic P; its own `resultant`) evaluates Res_h(A(h, c), B(h, c)) and
Res_h(A(h, c), C(h, c)) at k random c and compares them with S12(c), S13(c) of closure59.py --save (OUT_S12_P.npz,
OUT_S13_P.npz).  For C the h-degree at c must be the formal one (checked).
usage: res_xcheck59.py CERT_A CERT_B CERT_C S12.npz S13.npz [k]"""
import sys, os, random, subprocess
import numpy as np
from flint import nmod_poly

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))


def readD(fn):
    with open(fn) as f:
        f.readline()
        kind, n = f.readline().split()
        assert kind == 'D'
        return [tuple(int(x) for x in f.readline().split()) for _ in range(int(n))]


def sp(T):
    return '+'.join('(%d)*h^%d*s^%d' % (c, a, b) for a, b, c in T)


Ds = [readD(f) for f in sys.argv[1:4]]
Z12, Z13 = np.load(sys.argv[4]), np.load(sys.argv[5])
P = int(Z12['P'])
assert int(Z13['P']) == P
S12 = nmod_poly([int(x) for x in Z12['R']], P)
S13 = nmod_poly([int(x) for x in Z13['R']], P)
k = int(sys.argv[6]) if len(sys.argv) > 6 else 3
cs = [random.Random(2027).randrange(1, P) for _ in range(k)]
cs = [random.Random(2027 + j).randrange(1, P) for j in range(k)]
L = ['ring r = 0, (h, s), dp;']
for nm, T in zip('ABC', Ds):
    a = min(x[0] for x in T)
    b = min(x[1] for x in T)
    L.append('poly %s = (%s) / (h^%d*s^%d);' % (nm, sp(T), a, b))
    for c7 in ('3*h-4*s', '4*h+3*s', '32*h^5+32*h^3+48*h^2*s+3*s'):
        L.append('while (%s / (%s) * (%s) == %s) { %s = %s / (%s); }' % (nm, c7, c7, nm, nm, nm, c7))
L.append('ring rp = %d, (h, s), dp;' % P)
L.append('poly A = imap(r, A); poly B = imap(r, B); poly C = imap(r, C);')
L.append('print("DEGH " + string(deg(A, intvec(1,0))) + " " + string(deg(B, intvec(1,0))) + " " + string(deg(C, intvec(1,0))));')
for j, c in enumerate(cs):
    L.append('poly a%d = subst(A, s, %d); poly b%d = subst(B, s, %d); poly c%d = subst(C, s, %d);' % (j, c, j, c, j, c))
    L.append('print("DC %d " + string(deg(c%d)));' % (j, j))
    L.append('print("R12 %d " + string(resultant(a%d, b%d, h))); print("R13 %d " + string(resultant(a%d, c%d, h)));' % (
        j, j, j, j, j, j))
L.append('quit;')
fn = os.path.join(os.path.dirname(HERE), 'work', 'res_xcheck59_%d.sing' % P)
open(fn, 'w').write('\n'.join(L) + '\n')
r = subprocess.run(['Singular', '-q', '--no-warn', fn], capture_output=True, text=True, timeout=3000,
                   stdin=subprocess.DEVNULL)
out = {}
degh = None
for l in r.stdout.split('\n'):
    p = l.split()
    if len(p) == 3 and p[0] in ('R12', 'R13', 'DC'):
        out[(p[0], int(p[1]))] = int(p[2]) % P if p[0] != 'DC' else int(p[2])
    if p and p[0] == 'DEGH':
        degh = [int(x) for x in p[1:]]
ok = degh is not None and not [l for l in r.stdout.split('\n') if l.lstrip().startswith('?')]
for j, c in enumerate(cs):
    a, b, dc = out.get(('R12', j)), out.get(('R13', j)), out.get(('DC', j))
    e12, e13 = int(S12(c)), int(S13(c))
    ok = ok and a == e12 and b == e13 and dc is not None and degh is not None and dc == degh[2]
    print('c = %d: Singular Res(A,B) %s vs S12(c) %d; Res(A,C) %s vs S13(c) %d; deg_h C(h, c) %s (formal %s)' % (
        c, a, e12, b, e13, dc, degh[2] if degh else None))
print('h-degrees of the stripped A, B, C (Singular): %s; RESULT: %s' % (degh, 'AGREE' if ok else 'DISAGREE'))
