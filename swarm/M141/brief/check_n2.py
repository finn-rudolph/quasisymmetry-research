"""M141 brief: cross-check of the symbolic N_0, N_2 on Fix (sizes_p.py) against the Taylor series of controls_p.py at
random symmetric points mod 1000000007: N_0 = coefficient 0, N_2 = 2 * coefficient 2."""
import sys, io, contextlib, random
sys.argv = ['x', '6', '1']
with contextlib.redirect_stdout(io.StringIO()):
    import controls_p as C
    import sizes_p as Z
PR, inv = C.PR, C.inv
rng = random.Random(7)
ok = True
for it in range(5):
    cv = {c: rng.randrange(PR) for c in C.SYMC}
    cv['b11'] = cv['c21'] = cv['c03'] = 0
    cv['nu'] = rng.randrange(1, PR)
    y0 = {'k0': rng.randrange(1, PR), 'k1': 0, 'P0': 0, 'P1': rng.randrange(PR), 'P2': 0, 'T0': rng.randrange(1, PR), 'T1': 0}
    xs, _ = C.orbit_xi(y0, cv, 4)
    pt = [[inv(y0['k0'])], [inv(cv['nu'])], [inv(y0['T0'])], [y0['k0']], [0], [0], [y0['P1']], [0], [0], [y0['T0']], [0], [cv['nu']]]
    n0 = C.seval(C.to_modp(Z.N0, cv), pt, 1)[0]
    n2 = C.seval(C.to_modp(Z.N2, cv), pt, 1)[0]
    good = n0 == xs[0] and n2 == 2 * xs[2] % PR
    ok &= good
    print('point %d: N_0 agrees %s, N_2 agrees %s' % (it, n0 == xs[0], n2 == 2 * xs[2] % PR))
print('ALL AGREE' if ok else 'MISMATCH')
