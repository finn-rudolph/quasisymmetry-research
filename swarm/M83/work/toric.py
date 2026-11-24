# Last updated 2026-11-23 22:00 by M83 (Claude Fable 5.2)
"""M83 (extension): a toric (monomial) chart of the ratio space of the five jet unknowns, at one parameter value t0,
full rows modulo p (Singular). The chart is given by new variables and, for each of a2v, a3v, s1v, nr2, nr3, a
Laurent monomial in them; "boundary" variables may occur with negative exponents, the others are affine. Every row
is transformed and multiplied by the monomial in the boundary variables that makes it a polynomial without a
monomial factor (generator-level strict transform). theta = the product of the boundary variables.
Prints: dim/mult of the chart ideal I, the smallest k with theta^k in I, and E_k = V(I : theta^k) (the boundary
points where theta^k is not in I locally) with minimal primes.
usage: toric.py SYS.json P t0 CHART kmax      CHART e.g. "vars=a2,a3,sig,n,m;bd=n;a2v=a2;a3v=a3;s1v=n^-1;nr2=sig*n;nr3=m*n^-1" """
import sys, json, re
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); t0 = int(sys.argv[3]) % P; spec = sys.argv[4]; kmax = int(sys.argv[5])
d = dict(item.split('=', 1) for item in spec.split(';'))
V = d['vars'].split(','); bd = d['bd'].split(','); names = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
def mono(s):
    e = [0] * len(V)
    if s.strip() in ('1', ''): return e
    for f in s.split('*'):
        n, _, a = f.partition('^'); e[V.index(n)] += int(a) if a else 1
    return e
A = [mono(d[n]) for n in names]
def transform(rows_terms):
    out = []
    for terms in rows_terms:
        r = {}
        for e, c in terms.items():
            u = tuple(sum(A[i][j] * e[i] for i in range(5)) for j in range(len(V)))
            r[u] = (r.get(u, 0) + c) % P
        r = {u: c for u, c in r.items() if c}
        if not r: continue
        mn = [min(u[j] for u in r) for j in range(len(V))]
        for j, v in enumerate(V):
            if v not in bd: assert mn[j] >= 0, 'negative exponent of the affine variable %s' % v
            if v not in bd: mn[j] = 0
        out.append({tuple(u[j] - mn[j] for j in range(len(V))): c for u, c in r.items()})
    return out
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    dd = {}
    for kk, e, c in p_['terms']:
        key = tuple(e[:5]); dd[key] = (dd.get(key, 0) + int(c) * pow(t0, int(kk), P)) % P
    rows.append({a: v for a, v in dd.items() if v})
T = transform(rows)
def ps(r): return '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a)) for u, c in r.items())
theta = d.get('th', '*'.join(bd))      # th=... in the chart spec overrides the product of the boundary variables
code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\nprint("I: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n' % (P, ','.join(V), ',\n'.join(ps(r) for r in T)) +
        'poly th = %s;\nint k; int i; int kk = 0; ideal Q; list L;\nideal Bd = std(Is + ideal(th));\nprint("boundary I + theta: dim " + string(dim(Bd)) + " mult " + string(mult(Bd)));\n' % theta +
        'for (k = 1; k <= %d; k++) {\n  if (kk == 0) {\n  Q = std(quotient(Is, ideal(th^k)));\n  if (reduce(1, Q) == 0) { kk = k; print("E_" + string(k) + ": empty: theta^" + string(k) + " in I"); } else {\n' % kmax +
        '    print("E_" + string(k) + ": dim " + string(dim(Q)) + " mult " + string(mult(Q)));\n    L = minAssGTZ(Q);\n    for (i = 1; i <= size(L); i++) { print("   component dim " + string(dim(std(L[i]))) + ": " + string(std(L[i]))); }\n  } }\n}\nquit;\n')
print('p = %d, t0 = %d, chart %s; theta = %s' % (P, t0, spec, theta))
print(singular(code, timeout=600))
