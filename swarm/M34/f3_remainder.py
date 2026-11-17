"""Nonlinear remainder orders for the five polynomials of (L13) (cf. swarm/M27/fx4_remainder.py).

For perturbations delta k_i = O(X^(j+ck-i)), delta h_i = O(X^(j+ch-i)), delta g_i = O(X^(j+cg-i)), delta a_i = 0, the part of
E(bg + delta) of degree >= 2 in delta is O(X^(2j+c)), c = min over the monomials of E of [sum of the two smallest offsets of
its perturbed variables (with multiplicity)] + [order in X of the remaining factors on the background].
Background orders: unperturbed factors g_i contribute max(M - i, 0) (g has a zero of order M at x0), a_i: max(1 - i, 0)
(a(x0) = 0); k_i, h_i: 0.  Usage: f3_remainder.py ck ch cg [M]"""
import sys, pickle
ck, ch, cg = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
M = int(sys.argv[4]) if len(sys.argv) > 4 else 0
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
off = {}; bgo = {}
for v in names:
    if v == 'I':
        continue
    i = int(v[1:])
    if v[0] == 'k':
        off[v] = ck - i; bgo[v] = 0
    elif v[0] == 'h':
        off[v] = ch - i; bgo[v] = 0
    elif v[0] == 'g':
        off[v] = cg - i; bgo[v] = max(M - i, 0)
    else:
        bgo[v] = max(1 - i, 0)
print('offsets: k_i: %d - i; h_i: %d - i; g_i: %d - i;  background zero of g of order %d' % (ck, ch, cg, M))
for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im'):
    best = None; arg = None
    for mon in d['polys'][nm]:
        fac = []
        for v, e in zip(names, mon):
            if e and v != 'I':
                fac += [v] * e
        pert = [v for v in fac if v in off]
        if len(pert) < 2:
            continue
        # choose the two perturbed factors minimising offsets + background order of the rest
        bestm = None
        for x in range(len(pert)):
            for y in range(x + 1, len(pert)):
                rest = list(fac)
                rest.remove(pert[x]); rest.remove(pert[y])
                c = off[pert[x]] + off[pert[y]] + sum(bgo[v] for v in rest)
                if bestm is None or c < bestm:
                    bestm = c
        if best is None or bestm < best:
            best = bestm; arg = [(v, e) for v, e in zip(names, mon) if e]
    print('   %-7s: remainder O(X^(2j%+d))   (attained by %s)' % (nm, best, arg))
