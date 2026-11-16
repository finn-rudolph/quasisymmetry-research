"""Analyse the 11 level-4 coefficient equations on the class G = 0 (from g0_level4.py)."""
import sympy as sp, pickle
eqs = {k: sp.sympify(v) for k, v in pickle.load(open('swarm/M23/runs/g0_level4_eqs.pkl', 'rb')).items()}
nu, A, I2, c03 = sp.symbols('nu A I2 c03')
e40, e31, e22, e13, e04, pp2 = sp.symbols('e40 e31 e22 e13 e04 pp2')
print('--- pure constraints on (nu, A, I2):')
pure = []
for k in ("('Q4', -4, 0)", "('Q4', -2, 0)"):
    f = sp.factor(eqs[k]); pure.append(f)
    print('  ', k, ':', f)
print('--- odd group (e31, e13; c03 gauge):')
odd = [eqs[k] for k in ("('Q4', 1, 1)", "('c2', 1, 1)", "('c3', 0, 0)", "('c3', 2, 0)")]
for f in odd: print('   ', sp.factor(f))
M = sp.Matrix([[sp.diff(f, x) for x in (e31, e13)] + [sp.expand(-(f - sp.diff(f, e31) * e31 - sp.diff(f, e13) * e13))] for f in odd])
print('   rank of coefficient matrix:', M[:, :2].rank(), ' augmented:', M.rank())
print('--- even group (e40, e22, e04, pp2):')
ev = [eqs[k] for k in ("('Q4', 0, 0)", "('Q4', 2, 0)", "('c2', 0, 0)", "('c2', 2, 0)", "('c3', 1, 1)")]
X = (e40, e22, e04, pp2)
M = sp.Matrix([[sp.diff(f, x) for x in X] + [sp.expand(-(f - sum(sp.diff(f, x) * x for x in X)))] for f in ev])
print('   coefficient matrix:'); sp.pprint(M[:, :4].applyfunc(sp.factor), wrap_line=False)
print('   rank coefficient:', M[:, :4].rank(), ' augmented rank:', M.rank())
det = sp.factor(M.det())
print('   augmented 5x5 determinant (compatibility):', det)
pickle.dump({'pure': [str(p) for p in pure], 'det': str(det)}, open('swarm/M23/runs/g0_level4_constraints.pkl', 'wb'))
