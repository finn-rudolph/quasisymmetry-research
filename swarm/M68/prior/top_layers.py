"""M68: why is the escape locus of the stage-9 cover a cone?  For each stage-9 row core[0..4] of CORE10 and each
layer of its B-weighted degree in x (B = (2, 4, 1, 3, 2), M42/M46's weight at infinity; layer 0 = top), the set of
total degrees in (h0, g0, s0) of its coefficients.  If in the top layer of every row all coefficients are
homogeneous of one degree, the top-form system at infinity is invariant under (h, g, s) -> lam (h, g, s), so the
escapes it governs happen on cones.  Also tested: the weight x -> lam^(B_i - c) x for c = 0, 1 (whole-row
homogeneity, which M64 found absent).
usage: python swarm/M68/prior/top_layers.py
Last updated 2026-11-22 11:00 by the M68 prior-art checker (Claude Opus 5.5)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
import m46lib
core = L.core()
for j in range(5):
    d, lay = m46lib.layers(core[j], m46lib.B)
    print('core[%d]: B-degree %d, %d terms' % (j, d, len(core[j])))
    for k in sorted(lay)[:4]:
        degs = sorted({sum(a) for e, cp in lay[k].items() for a in cp})
        print('   layer %d (B-degree %d): %d x-monomials, parameter degrees %s' % (k, d - k, len(lay[k]), degs))
    # combined grading: B-degree(x) + parameter degree, per term
    comb = sorted({m46lib.bdeg(e) + sum(a) for e, cp in core[j].items() for a in cp})
    print('   B-degree(x) + parameter degree over all terms: %s' % comb)

# Is there a grading x_i -> lam^(w_i) x_i, (h, g, s) -> lam (h, g, s) under which the B-top layer of every row is
# homogeneous (w . e + |a| = c_j on every term of the top layer of row j)?  Exact linear algebra (sympy).
import sympy
w = sympy.symbols('w0:5')
c = sympy.symbols('c0:5')
for depth in (1, 2):
    eqs = []
    for j in range(5):
        d, lay = m46lib.layers(core[j], m46lib.B)
        for k in range(depth):
            for e, cp in lay.get(k, {}).items():
                for a in cp:
                    eqs.append(sum(wi * ei for wi, ei in zip(w, e)) + sum(a) - c[j] - (0 if k == 0 else sympy.Symbol('t%d_%d' % (j, k))))
    sol = sympy.linsolve(eqs, list(w) + list(c) + sorted({s for q in eqs for s in q.free_symbols} - set(w) - set(c), key=str))
    print('grading making the top %d B-layer(s) of every row homogeneous (layer k with its own constant): %s'
          % (depth, sol))
# the same for the whole rows (any constant per row)
eqs = [sum(wi * ei for wi, ei in zip(w, e)) + sum(a) - c[j] for j in range(5) for e, cp in core[j].items() for a in cp]
print('grading making whole rows homogeneous: %s' % sympy.linsolve(eqs, list(w) + list(c)))

# Numerical check of the grading found above (independent of sympy): with mu^5 = lam, the B-top form T_j of row j
# satisfies T_j(lam P, mu^(-v) x) = mu^(c_j) T_j(P, x), v = (7, 19, 1, 13, 7), at random P, x, mu mod p.
import random
p = 65521
rnd = random.Random(5)
v = (7, 19, 1, 13, 7)
for j in range(5):
    d, lay = m46lib.layers(core[j], m46lib.B)
    top = lay[0]

    def T(P, x):
        tot = 0
        for e, cp in top.items():
            xm = 1
            for xi, ei in zip(x, e):
                xm = xm * pow(xi, ei, p) % p
            for a, c in cp.items():
                tot = (tot + c * xm * pow(P[0], a[0], p) * pow(P[1], a[1], p) * pow(P[2], a[2], p)) % p
        return tot
    P = [rnd.randrange(1, p) for _ in range(3)]
    x = [rnd.randrange(1, p) for _ in range(5)]
    ratios = set()
    for mu in (2, 3, 5, 7):
        lam = pow(mu, 5, p)
        x2 = [xi * pow(mu, (p - 1 - vi) % (p - 1), p) % p for xi, vi in zip(x, v)]
        r = T([lam * q % p for q in P], x2) * pow(T(P, x), p - 2, p) % p
        k = [k for k in range(-200, 201) if pow(mu, k % (p - 1), p) == r]
        ratios.add(tuple(k[:1]))
    print('core[%d] B-top form: T(lam P, mu^-v x) / T(P, x) = mu^k with k = %s for mu = 2, 3, 5, 7' % (j, sorted(ratios)))
