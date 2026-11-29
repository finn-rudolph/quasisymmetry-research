"""Referee's independent engine for statements/AX.md (M119 review).

Builds the stage-L system directly from the statement's definitions, with no use of u = N/W as a series, of [u,B],
div u, or of M119's selection of rows:
  chi = sum_k q_k, q_k harmonic, sigma-odd, homogeneous of degree k, given by its x-Cauchy data
        a_k_j = coefficient of x^p y^j z^(n-j) (p = 0 for odd k, 1 for even k, n = k - p);
  B = grad chi, F = B.B, G = B.grad F, H = B.grad G, N = grad F x grad G, W = B.N,
  T = grad H . N, D = grad W . N   (truncated power series, exact over Q);
  (N1) chi_y(0) = 1, chi_z(0) = 0; (N2) chi_xy(0) = 1; h0 = -chi_xz(0)  [substituted: they fix a_1, a_2];
  W(0) = 2 g0, N_x(0) = N_z(0) = 0  [(N4): u(0) = N(0)/W(0) parallel to e_y]                [equations];
  s0 = -(1/2)(d_z u_x + d_x u_z)(0) = -(d_z N_x + d_x N_z)(0) / (2 W(0))  (since N_x(0) = N_z(0) = 0)
       written as  (d_z N_x + d_x N_z)(0) + 2 s0 W(0) = 0                                    [equation];
  all coefficients of T and D of total degree <= L - 4                                       [equations].
The Cauchy coordinates are named like M119's (a{k}k{j}) so that the five coordinates w = (a4k0, a4k1, a4k2, a3k0,
a3k1) can be compared; every coordinate, including M119's 'modes' j >= 3, is an unknown here.

usage: python direct_engine.py L h g s [--char p] [--out file.sing] [--task unit|eqs]
  writes a Singular program: linear pivots (leading variable of degree 1 in lp, variables ordered by stage
  descending, top Cauchy index first), then a Groebner basis of the nonlinear remainders.
"""
import argparse
from fractions import Fraction
from itertools import product
import flint
import sys

ap = argparse.ArgumentParser()
ap.add_argument('L', type=int)
ap.add_argument('h'); ap.add_argument('g'); ap.add_argument('s')
ap.add_argument('--char', default='0')
ap.add_argument('--out', required=True)
ap.add_argument('--task', default='unit', choices=('unit', 'eqs'))
ap.add_argument('--python-linear', action='store_true', help='do the linear phase here (python-flint); the Singular file then holds only the nonlinear remainders')
ap.add_argument('--fix', action='append', default=[], help='name=rational: add the equation name - rational (e.g. a3k1=1/7)')
ap.add_argument('--values', help='JSON file {name: rational}: evaluate every equation there and report (no Singular file)')
args = ap.parse_args()
L = args.L
h0, g0, s0 = (Fraction(v) for v in (args.h, args.g, args.s))

# unknowns: a_k_j for k = 3..L, all j
names = []
for k in range(L, 2, -1):   # stage descending; within a stage the top Cauchy indices j >= 3 first, then j = 0, 1, 2
    p = 1 - k % 2
    n = k - p
    names += [f'a{k}k{j}' for j in range(n, 2, -1)] + [f'a{k}k{j}' for j in range(min(3, n + 1))]
ctx = flint.fmpq_mpoly_ctx.get(tuple(names), 'lex')
gens = dict(zip(names, ctx.gens()))
zero = ctx.from_dict({})
one = ctx.from_dict({(0,) * len(names): 1})


def const(c):
    c = Fraction(c)
    return ctx.from_dict({(0,) * len(names): flint.fmpq(c.numerator, c.denominator)}) if c else zero


def monos(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d - a + 1)]


# chi as a dict monomial -> mpoly
chi = {}
for k in range(1, L + 1):
    p = 1 - k % 2
    n = k - p
    for j in range(n + 1):
        if k == 1:
            val = const(1) if j == 1 else zero           # chi = y + ...   (N1)
        elif k == 2:
            val = const(1) if j == 1 else const(-h0)     # xy - h0 xz      (N2), h0
        else:
            val = gens[f'a{k}k{j}']
        chi[(p, j, n - j)] = val
    # harmonic continuation in x: a(a-1) c[a,b,c] = -((b+2)(b+1) c[a-2,b+2,c] + (c+2)(c+1) c[a-2,b,c+2])
    for a in range(p + 2, k + 1, 2):
        for b in range(k - a + 1):
            c = k - a - b
            v = chi.get((a - 2, b + 2, c), zero) * (b + 2) * (b + 1) + chi.get((a - 2, b, c + 2), zero) * (c + 2) * (c + 1)
            chi[(a, b, c)] = v * flint.fmpq(-1, a * (a - 1))


def trunc(S, d):
    return {m: v for m, v in S.items() if sum(m) <= d and not v.is_zero()}


def deriv(S, i):
    out = {}
    for m, v in S.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = v * m[i]
    return out


def mul(S1, S2, d):
    out = {}
    by1 = {}
    for m, v in S1.items():
        by1.setdefault(sum(m), []).append((m, v))
    by2 = {}
    for m, v in S2.items():
        by2.setdefault(sum(m), []).append((m, v))
    for d1, l1 in by1.items():
        for d2, l2 in by2.items():
            if d1 + d2 > d:
                continue
            for m1, v1 in l1:
                for m2, v2 in l2:
                    m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
                    out[m] = out.get(m, zero) + v1 * v2
    return trunc(out, d)


def add(*Ss):
    out = {}
    for S in Ss:
        for m, v in S.items():
            out[m] = out.get(m, zero) + v
    return {m: v for m, v in out.items() if not v.is_zero()}


def neg(S):
    return {m: -v for m, v in S.items()}


def dot(U, V, d):
    return add(*(mul(U[i], V[i], d) for i in range(3)))


def grad(S):
    return [deriv(S, i) for i in range(3)]


def cross(U, V, d):
    return [add(mul(U[1], V[2], d), neg(mul(U[2], V[1], d))),
            add(mul(U[2], V[0], d), neg(mul(U[0], V[2], d))),
            add(mul(U[0], V[1], d), neg(mul(U[1], V[0], d)))]


B = [trunc(deriv(chi, i), L - 1) for i in range(3)]
F = dot(B, B, L - 1)
gF = [trunc(x, L - 2) for x in grad(F)]
G = dot(B, gF, L - 2)
gG = [trunc(x, L - 3) for x in grad(G)]
H = dot(B, gG, L - 3)
gH = [trunc(x, L - 4) for x in grad(H)]
N = cross(gF, gG, L - 3)
W = dot(B, N, L - 3)
gW = [trunc(x, L - 4) for x in grad(W)]
T = dot(gH, N, L - 4)
D = dot(gW, N, L - 4)

O = (0, 0, 0)
eqs = []
labels = []
eqs.append(W.get(O, zero) - const(2 * g0)); labels.append('W(0)=2g')
eqs.append(N[0].get(O, zero)); labels.append('N_x(0)')
eqs.append(N[2].get(O, zero)); labels.append('N_z(0)')
dzNx = N[0].get((0, 0, 1), zero)
dxNz = N[2].get((1, 0, 0), zero)
eqs.append(dzNx + dxNz + W.get(O, zero) * flint.fmpq(2 * s0.numerator, s0.denominator)); labels.append('s0')
for d in range(L - 3):
    for name, S in (('T', T), ('D', D)):
        for m in monos(d):
            v = S.get(m, zero)
            if not v.is_zero():
                eqs.append(v); labels.append(f'{name}{list(m)}')


def sing(poly):
    s = str(poly).replace('**', '^')
    return s if s else '0'


for fx in args.fix:
    nm, val = fx.split('=')
    eqs.append(gens[nm] - const(Fraction(val))); labels.append(f'fix {fx}')
if args.values:
    import json, sys
    vals = {k: Fraction(v) for k, v in json.load(open(args.values)).items()}
    point = [flint.fmpq(vals[nm].numerator, vals[nm].denominator) if nm in vals else flint.fmpq(0) for nm in names]
    missing = [nm for nm in names if nm not in vals]
    bad = [(lab, q(*point)) for lab, q in zip(labels, eqs) if q(*point) != 0]
    print(f'L={L}, (h0,g0,s0)=({h0},{g0},{s0}): {len(eqs)} equations evaluated; {len(bad)} nonzero; '
          f'unknowns without a value (set to 0): {missing}')
    for lab, v in bad[:20]:
        print('  nonzero:', lab, v)
    sys.exit(0 if not bad else 1)

if args.python_linear:
    # Linear phase in python-flint, same rule as the Singular version below: in lex order (variables as in `names`),
    # an equation whose leading monomial is a single variable x reads c*x + r(variables below x), c a nonzero
    # rational; it becomes the pivot x = -r/c. Pivot expressions are kept in non-pivot variables only.
    gl = list(ctx.gens())
    piv = {}                       # index -> expression in non-pivot variables

    def red(q):
        if not piv:
            return q
        imgs = [piv.get(i, gl[i]) for i in range(len(gl))]
        return q.compose(*imgs)

    E = list(eqs); unit = False
    while True:
        changed = False; Q = []
        for q in E:
            r = red(q)
            if r.is_zero():
                continue
            lm = r.monoms()[0]
            if sum(lm) == 0:
                unit = True; break
            if sum(lm) == 1:
                i = lm.index(1)
                c = r.leading_coefficient()
                e = -(r - gl[i] * c) / c
                assert all(m[i] == 0 for m in e.monoms())
                imgs = [e if k == i else gl[k] for k in range(len(gl))]
                for k in list(piv):
                    piv[k] = piv[k].compose(*imgs)
                piv[i] = e
                changed = True
            else:
                Q.append(r)
        if unit:
            break
        E = [red(q) for q in Q]
        E = [q for q in E if not q.is_zero()]
        if not changed:
            break
    print(f'linear phase: {len(piv)} pivots, {len(E)} nonlinear remainders, unit={unit}')
    print('pivot variables:', ' '.join(names[i] for i in sorted(piv)))
    if not unit:
        free = sorted({names[k] for q in E for m in q.monoms() for k, e in enumerate(m) if e})
        print('variables of the remainders:', ' '.join(free))
        with open(args.out, 'w') as f:
            f.write(f'// direct engine, python linear phase: L={L}, (h0,g0,s0)=({h0},{g0},{s0}); {len(piv)} pivots\n')
            if not E:
                f.write('"RESULT triangular: no nonlinear remainders";\n')
            else:
                f.write(f'ring rr=({args.char}),({",".join(free)}),dp; short=0; option(redSB);\n')
                f.write('ideal E2=\n' + ',\n'.join(sing(q) for q in E) + ';\n')
                f.write('ideal S2 = std(E2);\nif (S2[1] == 1) { "RESULT unit ideal (remainders)"; }\n'
                        'else { "RESULT not unit: dim"; dim(S2); "vdim"; vdim(S2); }\n')
        import pickle
        with open(args.out + '.piv.txt', 'w') as f:
            for i in sorted(piv):
                f.write(f'{names[i]} = {sing(piv[i])}\n')
    else:
        print('RESULT unit ideal (a nonzero constant in the linear phase)')
        open(args.out, 'w').write('"RESULT unit ideal (linear phase)";\n')
    sys.exit(0)

used = [nm for nm in names if any(any(e[names.index(nm)] for e in q.monoms()) for q in eqs)]
with open(args.out, 'w') as f:
    f.write(f'// direct engine: L={L}, (h0,g0,s0)=({h0},{g0},{s0}); {len(eqs)} nonzero equations; '
            f'{len(used)} of {len(names)} unknowns occur\n')
    f.write(f'ring r=({args.char}),({",".join(used)}),lp; short=0; option(redSB); option(redTail);\n')
    f.write('ideal E=\n' + ',\n'.join(sing(q) for q in eqs) + ';\n')
    if args.task != 'eqs':
        # Linear phase: an equation whose leading monomial (lp) is a single variable x is c*x + (terms in variables
        # below x), c a nonzero constant; it becomes a pivot. The pivots have pairwise distinct leading variables (a
        # triangular Groebner basis K); the remainders are reduced by K and do not contain those variables. So the
        # ideal is the unit ideal iff the ideal of the remainders is, and its zeros are the graph of K over the zeros
        # of the remainders (all other unknowns free).
        f.write('''
ideal K; int i, changed, unit; poly f; ideal Q; unit = 0;
while (1) {
  changed = 0; Q = 0;
  for (i = 1; i <= size(E); i++) {
    f = reduce(E[i], K);
    if (f != 0) {
      if (deg(lead(f)) == 0) { unit = 1; }
      else {
        if (deg(lead(f)) == 1) { K = K + ideal(f / leadcoef(f)); attrib(K, "isSB", 1); changed = 1; }
        else { Q = Q + ideal(f); }
      }
    }
  }
  E = Q;
  if (changed == 0 or unit == 1) { break; }
}
"pivots"; size(K); "nonlinear remainders"; size(E);
if (unit == 1) { "RESULT unit ideal (a nonzero constant in the linear phase)"; }
else {
  if (size(E) == 0) { "RESULT triangular: no nonlinear remainders"; }
  else {
    "variables of the remainders"; print(variables(E));
    ideal VE = variables(E); int nv = size(VE); string vs = string(VE[1]);
    for (i = 2; i <= nv; i++) { vs = vs + "," + string(VE[i]); }
    execute("ring rr=(" + charstr(r) + "),(" + vs + "),dp;");
    ideal E2 = imap(r, E); option(redSB); ideal S2 = std(E2);
    if (S2[1] == 1) { "RESULT unit ideal (remainders)"; }
    else { "RESULT not unit: dim"; dim(S2); "vdim"; vdim(S2); }
  }
}
''')
print(f'wrote {args.out}: {len(eqs)} equations, {len(used)} unknowns')
