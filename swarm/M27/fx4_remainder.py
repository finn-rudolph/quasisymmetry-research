"""Lemma F, nonlinear remainder: for each polynomial E(jets of k, h, a, g) and perturbations with
   delta k_i, delta h_i = O(X^(j+1-i)),  delta g_i = O(X^(j+cg-i)) (cg = 0: step A; cg = 1: step B),  delta a_i = 0,
the part of E(bg + delta) that is at least quadratic in delta is O(X^(2j + c)), c = min over the monomials of E of the sum
of the two smallest offsets (with multiplicity) of its perturbed variables.  Prints c for each polynomial."""
import pickle
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
for cg in (0, 1):
    off = {}
    for v in names:
        if v[0] in 'kh':
            off[v] = 1 - int(v[1:])
        elif v[0] == 'g':
            off[v] = cg - int(v[1:])
    print('offsets (delta v = O(X^(j + off))):  k_i, h_i: 1 - i;  g_i: %d - i' % cg)
    for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im'):
        best = None; arg = None
        for mon in d['polys'][nm]:
            offs = []
            for v, e in zip(names, mon):
                if e and v in off:
                    offs += [off[v]] * e
            if len(offs) >= 2:
                offs.sort()
                c = offs[0] + offs[1]
                if best is None or c < best:
                    best = c; arg = [(v, e) for v, e in zip(names, mon) if e]
        print('   %-7s: quadratic remainder O(X^(2j%+d))   (attained by a monomial %s)' % (nm, best, arg))
