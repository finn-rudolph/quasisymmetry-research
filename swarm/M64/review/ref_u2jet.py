"""Referee of M64: the 2-jet dictionary used in result.md Sec. 3 item 6 (N17 = Omega_0), checked from e50's fields.
In M31's frame (B0 = e_y, x = symmetry line) the slaved field u = N / W (N = grad F x grad G, W = N.B) is expanded to
degree 2 at a rational parameter point with the line unknowns symbolic, after solving the stage-5 and stage-6 c-jets
from qexp's pivot rows (own Gauss-Jordan, as in ref_dict.py).  With M40's frame (x, y, z)_40 = (x, -z, y)_31
(M31's (x, y, z) is M40's (x, z, -y)) the claims are
   [x^2] u_y(40) = -[x^2] u_z(31) = -ni2,   [x y] u_x(40) = -[x z] u_x(31) = 2 s1 + 2 ni2,   q = 2 [x^2] u_z(40) = 2 [x^2] u_y(31) = 2 nr2.
Found: the second holds only up to a background term: [x y] u_x(40) = 2 s1 + 2 ni2 - 2 s0 (so M64's form is right at s0 = 0,
where it is used).
usage: python ref_u2jet.py h0 g0 s0 [path to swarm/M50]"""
import sys
from fractions import Fraction
import sympy as sp
from flint import fmpq
sys.path.insert(0, sys.argv[4] if len(sys.argv) > 4 else 'swarm/M50')
from e50 import Exporter, cjet_names, cjet_stage

PT = tuple(Fraction(v) for v in sys.argv[1:4])
L = 6
QEXP = {5: ['T[0,1,0]', 'T[0,0,1]'], 6: ['T[1,1,0]', 'T[1,0,1]']}
Ex = Exporter(L, point=PT, p=0, verbose=False)
raw = Ex.raw()
names, gen, ix = Ex.names, Ex.gen, Ex.ix
cj = cjet_names(L)
fq = lambda c: sp.Rational(int(c.p), int(c.q))
solved = {}
for w in (5, 6):
    imgs = [solved.get(n, gen[n]) for n in names]
    R = dict((lab, f.compose(*imgs)) for lab, f in raw[w])
    top = [n for n in cj if cjet_stage(n) == w]
    A = sp.Matrix([[fq(R[lab].derivative(ix[n]).leading_coefficient()) if R[lab].degrees()[ix[n]] else 0 for n in top]
                   for lab in QEXP[w]])
    Ai = A.inv()
    bs = []
    for r, lab in enumerate(QEXP[w]):
        f = R[lab]
        for k, n in enumerate(top):
            if A[r, k]:
                f = f - gen[n] * fmpq(int(A[r, k].p), int(A[r, k].q))
        bs.append(f)
    for k, n in enumerate(top):
        e = Ex.zero
        for r in range(len(bs)):
            if Ai[k, r]:
                e = e - bs[r] * fmpq(int(Ai[k, r].p), int(Ai[k, r].q))
        solved[n] = e
imgs = [solved.get(n, gen[n]) for n in names]
N = [{k: v.compose(*imgs) for k, v in Ni.items() if sum(k) <= 2} for Ni in Ex.X]
W = {k: v.compose(*imgs) for k, v in Ex.W.items() if sum(k) <= 2}
W0 = W[(0, 0, 0)]
assert W0.is_constant()
w0 = fq(W0.leading_coefficient())
print('W(0) =', w0, '(2 g0 =', 2 * sp.Rational(PT[1].numerator, PT[1].denominator), ')')
syms = {n: sp.Symbol(n) for n in names}


def tosym(f):
    out = 0
    for mon, co in f.to_dict().items():
        t = fq(co)
        for j, e in enumerate(mon):
            if e:
                t *= syms[names[j]] ** int(e)
        out += t
    return sp.expand(out)


x, y, z = sp.symbols('x y z')
Ws = sum(tosym(v) * x ** k[0] * y ** k[1] * z ** k[2] for k, v in W.items())
Ns = [sum(tosym(v) * x ** k[0] * y ** k[1] * z ** k[2] for k, v in Ni.items()) for Ni in N]
t = sp.Symbol('t')
inv = sp.series(1 / Ws.subs({x: t * x, y: t * y, z: t * z}), t, 0, 3).removeO()
u = [sp.expand(sp.series(Ni.subs({x: t * x, y: t * y, z: t * z}) * inv, t, 0, 3).removeO().subs(t, 1)) for Ni in Ns]
P = [sp.Poly(ui, x, y, z) for ui in u]
c = lambda i, m: sp.expand(P[i].coeff_monomial(m))
print('u(0) (M31 frame) =', [c(i, 1) for i in range(3)])
print('[x^2] u_z(31)   =', c(2, x ** 2), '   (claim: ni2)')
print('[x z] u_x(31)   =', c(0, x * z), '   (claim: -(2 s1 + 2 ni2))')
print('[x^2] u_y(31)   =', c(1, x ** 2), '   (claim: nr2)')
s0 = sp.Rational(PT[2].numerator, PT[2].denominator)
ok1 = sp.expand(c(2, x ** 2) - syms['ni2']) == 0 and sp.expand(c(1, x ** 2) - syms['nr2']) == 0
ok2 = sp.expand(c(0, x * z) + 2 * syms['s1v'] + 2 * syms['ni2'] - 2 * s0) == 0
print('[x^2]u_y(40) = -ni2 and q = 2 nr2 exactly: %s;  [xy]u_x(40) = 2 s1 + 2 ni2 - 2 s0 exactly: %s;  M64 form (no s0 term) exact: %s'
      % (ok1, ok2, sp.expand(c(0, x * z) + 2 * syms['s1v'] + 2 * syms['ni2']) == 0))
