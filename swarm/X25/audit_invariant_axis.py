"""Independent sparse polynomial replay of both invariant-axis certificates."""
from pathlib import Path
import json
import sympy as s

c = s.Symbol('c', real=True)
N = 7
all_monomials = [(i, n-i) for n in range(N+1) for i in range(n+1)]
low = [(i, n-i) for n in range(N) for i in range(n+1)]
row_of = {ij: k for k, ij in enumerate(low)}
nb, nr = len(all_monomials), len(low)
P = lambda x: s.Poly(x, c, domain=s.QQ)
zero = P(0)
M = {}

def multiply(a, b):
    out = {}
    for (i,j), av in a.items():
        for (k,l), bv in b.items():
            out[(i+k,j+l)] = out.get((i+k,j+l), 0) + av*bv
    return out

def add_term(eq, field, multiplier, derivative=None):
    for j, (ix, iy) in enumerate(all_monomials):
        ex = [ix, iy]
        factor = 1
        if derivative is not None:
            factor = ex[derivative]
            if not factor:
                continue
            ex[derivative] -= 1
        for (mx,my), value in multiplier.items():
            power = (ex[0]+mx, ex[1]+my)
            if sum(power) >= N:
                continue
            key = (eq*nr+row_of[power], field*nb+j)
            M[key] = M.get(key, zero) + P(factor*value)

def scaled(a, scale):
    return {k: scale*v for k,v in a.items()}

one = {(0,0): 1}
R = {(0,0): 1, (1,0): 1}
R2 = {(0,0): 1, (1,0): 2, (2,0): 1}
# Independently expanded derivatives of (R^2-1)^2+c R^2 y^2.
q = {(1,0): 8, (2,0): 12, (3,0): 4, (0,2): 2*c, (1,2): 2*c}
r = {(0,1): 2*c, (1,1): 4*c, (2,1): 2*c}
# Unknown fields indexed as A, eta, Z.
add_term(0,0,R,0); add_term(0,0,one); add_term(0,2,R,1)
add_term(1,0,scaled(r,2),0); add_term(1,1,R,0)
add_term(1,0,scaled(q,-1),1); add_term(1,2,scaled(q,-1),0)
add_term(2,0,r,1); add_term(2,2,r,0); add_term(2,1,R,1)
add_term(2,2,scaled(q,-2),1)
add_term(3,1,multiply(R2,r),0)
add_term(3,1,scaled(multiply(R2,q),-1),1); add_term(3,0,scaled(one,2))
for extra, col in enumerate([0,nb,2*nb,2*nb+all_monomials.index((1,0))]):
    M[(4*nr+extra,col)] = P(1)
shape = [4*nr+4, 3*nb]
assert shape == [116,108]

base = Path(__file__).parent/'runs'
regular = json.loads((base/'invariant_axis_degree7_certificate.json').read_text())
assert regular['degree'] == N and regular['shape'] == shape
assert regular['indices'] == [list(t) for t in all_monomials]
assert len(regular['certificates']) == 1
regular_vector = [P(s.sympify(t, locals={'c':c}))
                  for t in regular['certificates'][0]['left_null']]
expected = P(32*c**2*(7040*c**3-35248*c**2+32229*c-9472))
assert regular_vector[-1] == expected
assert P(s.sympify(regular['certificates'][0]['obstruction'], locals={'c':c})) == expected
assert P(s.sympify(regular['gcd'], locals={'c':c})) == expected

algebraic = json.loads((base/'invariant_axis_cubic_certificate.json').read_text())
assert algebraic['degree'] == N and algebraic['shape'] == shape
f = P(7040*c**3-35248*c**2+32229*c-9472)
assert P(s.sympify(algebraic['minimal_polynomial'], locals={'c':c})) == f
assert f.is_irreducible
algebraic_vector = [P(s.sympify(t, locals={'c':c}))
                    for t in algebraic['left_null_mod_polynomial']]
assert algebraic_vector[-1].rem(f) == P(1)

for vec, modulus in [(regular_vector,None),(algebraic_vector,f)]:
    assert len(vec) == shape[0]
    cols = [zero for _ in range(shape[1])]
    for (row,col), coefficient in M.items():
        cols[col] += vec[row]*coefficient
    for col in cols:
        residual = col if modulus is None else col.rem(modulus)
        assert residual.is_zero

answer = {
    'shape':shape,
    'assembly':'independent monomial-shift assembly from explicit q,r polynomials',
    'polynomial_left_null_columns_verified':shape[1],
    'polynomial_rhs':str(expected.as_expr()),
    'quotient_left_null_columns_verified':shape[1],
    'quotient_rhs':1,
    'cubic_irreducible_over_Q':True,
    'rank_recomputation':False,
    'conclusion':'no normalized invariant mode for any real c>0',
}
(base/'invariant_axis_independent_audit.json').write_text(json.dumps(answer,indent=2)+'\n')
print(json.dumps(answer,sort_keys=True),flush=True)
