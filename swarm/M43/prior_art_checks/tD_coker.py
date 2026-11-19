"""prior M43, test D: first-order obstruction at O*(p), symbolic in p: Jacobian J of the B-faces at
O*(p) = (s1, s2, nr2, nr3, ni2) = (-32/g0, 0, 1, 0, 32/g0); left kernel c of J; c^T l_k(O*) for the sigma^k layers.
Exact over Q(h0, g0, s0) (sympy)."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
t0 = time.time()
h0, g0, s0 = sp.symbols('h0 g0 s0')
xs = sp.symbols('s1 s2 nr2 nr3 ni2')
B = (2, 4, 1, 3, 2)
sym = load_sym()
def cpoly(cp):
    return sum(sp.Rational(v.numerator, v.denominator) * h0**a * g0**b * s0**c for (a, b, c), v in cp.items())
def layer(q, k):
    m = max(dot(B, e) for e in q)
    return sum(cpoly(cp) * sp.prod([v**ee for v, ee in zip(xs, e)]) for e, cp in q.items() if dot(B, e) == m - k)
O = dict(zip(xs, (-32/g0, 0, 1, 0, 32/g0)))
F = [layer(q, 0) for q in sym]
J = sp.Matrix([[sp.together(sp.diff(f, v).subs(O)) for v in xs] for f in F])
J = J.applyfunc(sp.factor)
print('J(O*(p)) =', J, flush=True)
print('rank over Q(p):', J.rank(simplify=True), '%.1fs' % (time.time() - t0), flush=True)
C = J.T.nullspace(simplify=True)
C = [c.applyfunc(sp.factor) for c in C]
print('left kernel dim', len(C)); [print('   c =', list(c)) for c in C]
for k in (1, 2):
    lk = sp.Matrix([sp.factor(sp.together(layer(q, k).subs(O))) for q in sym])
    print('layer %d at O*(p):' % k, list(lk), flush=True)
    for c in C:
        print('   c^T l%d =' % k, sp.factor(sp.together((c.T * lk)[0])), flush=True)
print('done %.1fs' % (time.time() - t0))
