"""Referee's exact unit-ideal certificate for a polynomial system in the five coordinates w (M119 review).

Input: the nonlinear remainders written by direct_engine.py --python-linear (a .sing file with 'ideal E2=...;'), in
the variables (a4k0, a4k1, a4k2, a3k0, a3k1) with weights (4, 3, 2, 2, 1) (or any subset of variables, weight 1 for
others). Builds the weighted Macaulay matrix of all monomial multiples of weighted degree <= D, chooses independent
rows and columns modulo a prime (only to choose them), solves the square system over Q (python-flint, exact) for a row
combination equal to the constant 1 on the chosen columns, and then checks that combination against EVERY column in
exact integer arithmetic. A pass is an exact certificate: 1 is a Q-linear combination of monomial multiples of the
input polynomials, so they have no common complex zero. A failure decides nothing.

usage: python macaulay_cert.py FILE.sing D [prime]
"""
import math, re, sys, time
import flint

t0 = time.time()
path, D = sys.argv[1], int(sys.argv[2])
prime = int(sys.argv[3]) if len(sys.argv) > 3 else 32003
txt = open(path).read()
ring_vars = re.search(r'ring rr=\([^)]*\),\(([^)]*)\)', txt).group(1).split(',')
WEIGHT = {'a4k0': 4, 'a4k1': 3, 'a4k2': 2, 'a3k0': 2, 'a3k1': 1}
wts = [WEIGHT.get(v, 1) for v in ring_vars]
ctx = flint.fmpq_mpoly_ctx.get(tuple(ring_vars), 'deglex')
env = dict(zip(ring_vars, ctx.gens()))
body = txt.split('ideal E2=\n', 1)[1].split(';\n', 1)[0]
polys = [eval(re.sub(r'(\d+)/(\d+)', r'flint.fmpq(\1,\2)', p.strip().replace('^', '**')), {'flint': flint, **env})
         for p in body.split(',\n')]


def wdeg(m):
    return sum(a * b for a, b in zip(m, wts))


def monomials(budget, i=0):
    if i == len(wts):
        return [()]
    return [(e,) + rest for e in range(budget // wts[i] + 1) for rest in monomials(budget - e * wts[i], i + 1)]


cols = sorted(monomials(D), key=lambda m: (wdeg(m), m))
assert cols[0] == (0,) * len(wts)
cidx = {m: i for i, m in enumerate(cols)}
rows = []                                   # sparse integer rows: list of (col, int)
for f in polys:
    den = math.lcm(*(int(c.q) for c in f.coeffs()))
    terms = [(m, int(c * den)) for m, c in zip(f.monoms(), f.coeffs())]
    wf = max(wdeg(m) for m, _ in terms)
    for s in monomials(D - wf):
        rows.append([(cidx[tuple(a + b for a, b in zip(m, s))], c) for m, c in terms])
nr, nc = len(rows), len(cols)
print(f'{len(polys)} polynomials, weights {dict(zip(ring_vars, wts))}, D = {D}: {nr} rows x {nc} columns')
Mp = flint.nmod_mat(nr, nc, prime)
for i, r in enumerate(rows):
    for j, c in r:
        Mp[i, j] = c % prime
# independent rows: pivot columns of the transpose
Rt, rk = Mp.transpose().rref()
R = []
for i in range(rk):
    j = next(j for j in range(nr) if int(Rt[i, j]) != 0)
    R.append(j)
Ms = flint.nmod_mat(rk, nc, prime)
for a, i in enumerate(R):
    for j, c in rows[i]:
        Ms[a, j] = c % prime
Rr, rk2 = Ms.rref()
assert rk2 == rk
C = [next(j for j in range(nc) if int(Rr[i, j]) != 0) for i in range(rk)]
print(f'rank mod {prime}: {rk}; constant column among the pivot columns: {0 in C}  ({time.time() - t0:.1f} s)')
if 0 not in C:
    print('RESULT no certificate (the constant is not in the row span mod p at this degree)')
    sys.exit(1)
# solve  sum_a x_a M[R_a, C_b] = delta_{C_b, 0}  over Q:  A x = e with A[b][a] = M[R_a, C_b]
cpos = {j: b for b, j in enumerate(C)}
A = flint.fmpz_mat(rk, rk)
for a, i in enumerate(R):
    for j, c in rows[i]:
        if j in cpos:
            A[cpos[j], a] = c
e = flint.fmpz_mat(rk, 1)
e[cpos[0], 0] = 1
x = A.solve(e)                             # fmpq_mat; raises if singular
L = math.lcm(*(int(x[a, 0].q) for a in range(rk)))
xi = [int(x[a, 0].p) * (L // int(x[a, 0].q)) for a in range(rk)]
acc = [0] * nc
for a, i in enumerate(R):
    if xi[a]:
        for j, c in rows[i]:
            acc[j] += xi[a] * c
ok = acc[0] == L and all(v == 0 for v in acc[1:])
print(f'exact check over all {nc} columns: {ok}; denominator {L.bit_length()} bits; '
      f'{sum(1 for v in xi if v)} rows used ({time.time() - t0:.1f} s)')
print('RESULT unit ideal (exact certificate)' if ok else 'RESULT check FAILED')
sys.exit(0 if ok else 2)
