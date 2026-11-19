"""M42: where do stage-9 solutions escape on a drop plane?  Line p(t) = p_d + t*v crossing the plane at t = 0.
B-homogenise the symbolic core restricted to the line (x0 of weight 1), saturate by x0 (closure of the affine family),
then add t = x0 = 0: points at infinity of the closure over p_d (minimal primes, Singular mod p).
usage: sink.py h,g,s(p_d) vh,vg,vs"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
pd = [Fraction(a) for a in sys.argv[1].split(',')]; v = [Fraction(a) for a in sys.argv[2].split(',')]
q = 32003; B = (2, 4, 1, 3, 2)
sym = load_sym()
import sympy as sp
t = sp.Symbol('t')
polys = []
for f in sym:
    m = max(dot(B, e) for e in f)
    terms = {}
    for e, cp in f.items():
        c = sum(sp.Rational(val.numerator, val.denominator) * (pd[0] + v[0] * t) ** a * (pd[1] + v[1] * t) ** b * (pd[2] + v[2] * t) ** cc
                for (a, b, cc), val in cp.items())
        c = sp.Poly(sp.expand(c), t)
        for (k,), cf in c.terms():
            key = (k, m - dot(B, e)) + tuple(e)
            terms[key] = terms.get(key, 0) + cf
    s = []
    for key, cf in terms.items():
        cf = sp.Rational(cf); cm = (int(cf.p) % q) * pow(int(cf.q) % q, -1, q) % q
        if cm:
            mono = '*'.join('%s^%d' % (n, k) for n, k in zip(['t', 'x0'] + X, key) if k)
            s.append('%d' % cm + ('*' + mono if mono else ''))
    polys.append('+'.join(s))
scr = 'LIB "elim.lib"; LIB "primdec.lib";\nring r = %d, (t, x0, %s), dp;\n' % (q, ','.join(X))
scr += 'ideal I = %s;\n' % ',\n'.join(polys)
scr += 'def JJ = sat(I, x0); ideal J; if (typeof(JJ) == "list") { J = JJ[1]; } else { J = JJ; }\n'
scr += 'print("closure: dim " + string(dim(std(J))));\nideal K = J + ideal(t, x0); K = std(K); print("over t=0 at infinity: dim " + string(dim(K)));\n'
scr += 'list L = minAssGTZ(K); int k; for (k = 1; k <= size(L); k++) { ideal Q = std(L[k]); print("component: dim " + string(dim(Q))); print(Q); }\nquit;\n'
r = subprocess.run(['timeout', '1500', 'Singular', '-q'], input=scr, capture_output=True, text=True)
print(r.stdout[-3000:], r.stderr[-500:])
