"""R*(9), a = 1 core: the two equations linear in k3v1 without k4v2, k5v1; eliminate k3v1; factor."""
import json, sys, re, time
from flint import fmpq_mpoly_ctx, fmpz_mpoly_ctx, fmpq
d = json.load(open(sys.argv[1]))
names = d['names']
C = fmpq_mpoly_ctx.get(names, 'degrevlex')
env = {n: C.gen(i) for i, n in enumerate(names)}
def parse(s):
    return eval(re.sub(r'(\d+)/(\d+)', r'C.constant(Q(\1,\2))', s.replace('^', '**')), {'C': C, 'Q': fmpq}, env)
eqs = [parse(s) for s in d['equations']]
def prim(e):
    # primitive integer polynomial (as fmpq_mpoly with integer coprime coefficients)
    fac = e.factor()
    return e * (1 / e.leading_coefficient())
def coeffs_in(e, var):
    j = names.index(var); out = {}
    for m, c in e.to_dict().items():
        mm = list(m); i = mm[j]; mm[j] = 0
        out.setdefault(i, {})[tuple(mm)] = c
    return {i: C.from_dict(dd) for i, dd in out.items()}
iz = names.index('k3v3'); i1 = names.index('k3v1'); i4 = names.index('k4v2'); i5 = names.index('k5v1')
low = [e for e in eqs if e.degrees()[i4] == 0 and e.degrees()[i5] == 0]
# distinct up to scalar
uniq = []
for e in low:
    en = prim(e)
    if not any(en == u for u in uniq):
        uniq.append(en)
print('equations without k4v2,k5v1 (distinct):', [(int(e.total_degree()), len(e)) for e in uniq])
uniq.sort(key=lambda e: e.total_degree())
EA, EB = uniq[0], uniq[1]
ca = coeffs_in(EA, 'k3v1'); cb = coeffs_in(EB, 'k3v1')
A1, B1 = ca[1], ca[0]; A2, B2 = cb[1], cb[0]
ts = time.time()
for nm, f in (('A1', A1), ('B1', B1), ('A2', A2), ('B2', B2)):
    c, fl = f.factor()
    print(nm, 'terms', len(f), 'factors:', [(str(g) if len(g) < 12 else f'<{len(g)} terms, deg {g.total_degree()}, degz {g.degrees()[iz]}>', int(k)) for g, k in fl])
R1 = A1 * B2 - A2 * B1
print('R1 terms', len(R1), 'deg', R1.total_degree(), 'deg in z', R1.degrees()[iz], time.time() - ts)
c, fl = R1.factor()
print('R1 factors:', [(str(g) if len(g) < 12 else f'<{len(g)} terms, deg {g.total_degree()}, degz {g.degrees()[iz]}>', int(k)) for g, k in fl], time.time() - ts)
