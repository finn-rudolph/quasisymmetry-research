"""M89: the full 2-jet of u = N/W (every component, every monomial of degree <= 2, M31 frame) from qexp's fields
against the independent engine ref89_u2jet.py, with (h0, g0, s0) and every line unknown symbolic and the c-jets
NOT solved (qexp's chi_at_stage(6) on fresh unknowns: cr5_0, ci5_0 = ref89's c5r, c5i).  A comparison of the two
engines on all 3 x 10 coefficients, not only the three of the dictionary.
usage: python swarm/M89/review/ref89_compare.py      (from the repository root)
"""
import sys
import runpy
import sympy as sp
sys.path.insert(0, 'swarm/M31')
import qexp

sys.argv = ['ref89_u2jet.py', 'good']
mine = runpy.run_path('swarm/M89/review/ref89_u2jet.py')
U3, W03 = mine['U3'], mine['W03'].as_expr()

E = qexp.QEng(6, 'sym', 'sym', 'sym', verbose=False)
chi, ls = E.chi_at_stage(6)          # no solve_stage: every c-jet is a free unknown
res = E.fields(chi)
Nq, (Wq, _) = res['N'], res['W']
names = E.names
syms = {n: sp.Symbol(n) for n in names}
ren = {'a%dv' % n: 'a%d' % n for n in range(2, 6)}
ren.update({'s%dv' % n: 's%d' % n for n in range(1, 4)})
ren.update({'cr5_0': 'c5r', 'ci5_0': 'c5i'})


def tosym(f):
    f = E.canon(f)
    out = 0
    for mon, co in f.to_dict().items():
        t = sp.Rational(int(co.p), int(co.q))
        for j, e in enumerate(mon):
            if e:
                nm = names[j]
                t *= (1 / sp.Symbol('g0') if nm == 'zg' else sp.Symbol(ren.get(nm, nm))) ** int(e)
        out += t
    return sp.expand(out)


x, y, z, t = sp.symbols('x y z t')
mono = lambda k: x ** k[0] * y ** k[1] * z ** k[2]
Ws = sum(tosym(v) * mono(k) for k, v in Wq.items() if sum(k) <= 2)
Ns = [sum(tosym(v) * mono(k) for k, v in Ni[0].items() if sum(k) <= 2) for Ni in Nq]
inv = sp.series(1 / Ws.subs({x: t * x, y: t * y, z: t * z}), t, 0, 3).removeO()
uq = [sp.Poly(sp.expand(sp.series(Ni.subs({x: t * x, y: t * y, z: t * z}) * inv, t, 0, 3).removeO().subs(t, 1)),
              x, y, z) for Ni in Ns]
nbad, ncoef = 0, 0
for i in range(3):
    keys = set(k for k in U3[i]) | set(m for m in uq[i].monoms() if sum(m) <= 2)
    for k in sorted(keys):
        a = sp.expand(U3[i][k].as_expr() / W03) if k in U3[i] else 0
        b = sp.expand(uq[i].coeff_monomial(mono(k)))
        ncoef += 1
        if sp.simplify(a - b) != 0:
            nbad += 1
            print('DIFF u%s %s: ref89 %s | qexp %s' % ('xyz'[i], k, a, b))
print('2-jet of u = N/W, M31 frame, (h0, g0, s0) symbolic, c-jets free: %d non-zero coefficients compared, %d differ'
      % (ncoef, nbad))
print('ALL EQUAL:', nbad == 0)
sys.exit(0 if nbad == 0 else 3)
