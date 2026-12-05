"""M132 referee, addendum 4: copy of lane/census_match.py with the two C53t survivors added (merged log
rounds/R15/cluster_out/M132_C53t/C53t_31463542.txt). Original docstring:

M132: are the census survivors of all orders <= 30 exactly the reductions of P*? (Stronger than the census's own
helical flag, which only tests |K|^2 constant to order 12.)

For p = 13, 41, 53 and both square roots r of D mod p, reduce P*'s exact coordinates (exact_point.json: gam^2, gam bet,
bet^2, rho and the five constants, each a + b sqrt D) mod p and compare with every survivor the census reported (from
the committed merge outputs, copied below). Twisted-chart survivors (g, b) mean gam = sqrt(nu) g, bet = sqrt(nu) b, so
gam^2 = nu g^2, gam bet = nu g b, bet^2 = nu b^2; the constants are reported untwisted. Exact mod p."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[2] / 'lane'
sys.path.insert(0, str(HERE))
from orbit_ideal import coords_mod, D
from sympy import sqrt_mod, legendre_symbol

SURV = {  # p (37: none expected, gam bet = 0 there): [(chart, nu, (gam, bet, rho), (hF, hFF, omF, lFF, lGG)), ...]
    13: [('k=1', 1, (4, 4, 9), (2, 2, 6, 1, 8)), ('k=1', 1, (9, 9, 9), (2, 2, 6, 1, 8)),
         ('twisted', 2, (1, 1, 5), (8, 0, 10, 4, 10)), ('twisted', 2, (12, 12, 5), (8, 0, 10, 4, 10))],
    41: [('k=1', 1, (11, 25, 10), (10, 40, 33, 20, 32)), ('k=1', 1, (30, 16, 10), (10, 40, 33, 20, 32)),
         ('k=1', 1, (18, 26, 39), (17, 10, 3, 5, 4)), ('k=1', 1, (23, 15, 39), (17, 10, 3, 5, 4))],
    37: [],
    53: [('k=1', 1, (12, 22, 9), (22, 41, 18, 28, 19)), ('k=1', 1, (41, 31, 9), (22, 41, 18, 28, 19)),
         ('twisted', 2, (9, 43, 1), (33, 35, 2, 43, 4)), ('twisted', 2, (44, 10, 1), (33, 35, 2, 43, 4))],
    61: [],
}
KEYS = ('gam*gam', 'gam*bet', 'bet*bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG')

ok = True
for p, surv in SURV.items():
    if sqrt_mod(D % p, p) is None:   # added: D a non-residue, no F_p-rational conjugate of P*
        print('p = %d: D a non-residue, no F_p-rational conjugate of P*; survivors reported (both charts): %d' % (p, len(surv)))
        ok &= not surv
        continue
    roots = sorted({int(sqrt_mod(D % p, p)), (-int(sqrt_mod(D % p, p))) % p})
    red = {}
    for r in roots:
        cm = coords_mod(p, r)
        red[r] = None if cm is None else tuple(cm[k] for k in KEYS)
        print('p = %d, sqrt D -> %d: P* reduces to (gam^2, gam bet, bet^2, rho, c) = %s' % (p, r, red[r]))
    hit = set()
    for chart, nu, (g, b, rho), c in surv:
        inv = ((nu * g * g) % p, (nu * g * b) % p, (nu * b * b) % p, rho % p) + tuple(x % p for x in c)
        m = [r for r in roots if red[r] == inv]
        hit.update(m)
        print('  survivor %-7s (g, b, rho) = %s, c = %s -> invariants %s: %s'
              % (chart, (g, b, rho), c, inv, ('= P* with sqrt D -> %d' % m[0]) if m else 'NO MATCH'))
        ok &= bool(m)
    print('  conjugates of P* seen at p = %d: %s of %d' % (p, sorted(hit), len(roots)))
    for r in roots:  # where an unseen conjugate must appear: the twisted chart (nu the least non-residue)
        if r in hit or red[r] is None:
            continue
        G, Z, B, rho = red[r][:4]
        if G * Z % p == 0:
            print('  conjugate sqrt D -> %d: gam bet = 0 mod p: outside the census domain (gam bet != 0)' % r)
            continue
        if legendre_symbol(G, p) == 1:
            print('  conjugate sqrt D -> %d: not seen, though gam^2 = %d is a square: MISSED' % (r, G))
            ok = False
            continue
        nu = next(a for a in range(2, p) if legendre_symbol(a, p) == -1)
        g = int(sqrt_mod(G * pow(nu, -1, p) % p, p))
        b = Z * pow(nu * g, -1, p) % p
        print('  conjugate sqrt D -> %d: gam^2 = %d a non-square: expected in the twisted chart (nu = %d) as '
              '(g, b, rho) = %s and %s, c = %s' % (r, G, nu, (g, b, rho), ((-g) % p, (-b) % p, rho), red[r][4:]))
print('every survivor is a reduction of P*: %s' % ok)
sys.exit(0 if ok else 3)
