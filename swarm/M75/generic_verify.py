# Last updated 2026-11-23 03:50 by M75 (Claude Fable 5.2)
"""M75 route 1: gcd-based verification of the generic statement (theorem.md, Proposition 2), independent of how the
factors are normalised or printed. For m = 1, 2, 3 and the eliminations s of macelim.py with U_m last (perms and seeds
below): (1) the last echelon row is exactly the coordinate vector of U_m (support {U_m}, constant coefficient);
(2) for every A2-dependent content factor phi of the first elimination there is an elimination s such that
gcd(phi, psi) is constant for EVERY content factor psi of s (polynomial gcd in Q[r, z, A2]): phi is not common.
Then the gcd over s of the content products is 1 in Q(r, z)[A2].
usage: generic_verify.py [seeds]"""
import sys
sys.path.insert(0, 'swarm/M75')
import macelim
SEEDS = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [11, 12, 13, 14]
allok = True
for m, perms in ((1, ('321', '231')), (2, ('312', '132')), (3, ('123', '213'))):
    E = []
    for perm in perms:
        for seed in SEEDS:
            R = macelim.run(11, perm, seed, verbose=False)
            col, prow = R['T'][-1]
            unit_row = R['full'] and R['name'](col) == '1*U%d' % m and set(prow) == {col} and prow[col].is_constant() and not prow[col].is_zero()
            E.append((perm, seed, unit_row, list(R['contents'].values())))
            if not unit_row: allok = False
    print('m=%d: %d eliminations, last row = e_U%d in all: %s' % (m, len(E), m, all(e[2] for e in E)), flush=True)
    first = [f for f in E[0][3] if f.degrees()[2]]
    for phi in first:
        killer = None
        for perm, seed, ok, C in E[1:]:
            if all(phi.gcd(psi).is_constant() for psi in C):
                killer = (perm, seed); break
        if killer is None: allok = False
        print('   phi (deg %d, %d terms): coprime to every content factor of elimination %s' % (phi.total_degree(), len(phi), killer), flush=True)
print('GENERIC STATEMENT verified by gcds: %s' % allok)
