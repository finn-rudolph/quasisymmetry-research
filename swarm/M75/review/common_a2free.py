# Last updated 2026-11-23 04:07 by the referee of M75 (Claude Opus 5.5)
"""Referee check (theorem.md Prop. 2, Remark): for m = 1, 2, 3 and the eight eliminations of generic_verify.py, the
irreducible content factors common to ALL eight (tested by polynomial gcd, not by printed strings), split into
A2-dependent and A2-free ones. The two-dimensional components of the intersection of the eight hypersurfaces c_s = 0
are the cylinders over the common A2-free factors.  usage: common_a2free.py"""
import sys
sys.path.insert(0, 'swarm/M75')
import macelim
for m, perms in ((1, ('321', '231')), (2, ('312', '132')), (3, ('123', '213'))):
    E = [list(macelim.run(11, perm, seed, verbose=False)['contents'].values()) for perm in perms for seed in (11, 12, 13, 14)]
    common = [f for f in E[0] if all(any(not f.gcd(g).is_constant() for g in C) for C in E[1:])]
    print('m=%d: factors of elimination 1 sharing a factor with every other elimination: %s' % (
        m, [(str(f), 'A2' if f.degrees()[2] else 'A2-free') for f in common]), flush=True)
