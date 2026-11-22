"""M69: which support columns of total degree <= d does each order leave out (X38's sections at P1)?  If degasc and
degasc_r7 leave out the same columns at the level where the syzygy of the F points lives (d = 5), their
denominators share the same Pluecker coordinate of the level-5 syzygy space, hence a common factor.
usage: python swarm/M69/prior/excluded_cols.py
Last updated 2026-11-22 10:49 by the M69 prior-art check (Claude Opus 5.5)"""
import json
supp = json.load(open('swarm/X38/work/l11_w2,1,3,2,5,1.supp'))['support']
cols = [(i, tuple(m)) for i, s in enumerate(supp) for m in s]
ST = {'degasc': 'l11_best_degasc', 'degasc_r7': 'l11_third', 'degasc_rev': 'l11_best_degasc_rev'}
sel = {o: {(i, tuple(m)) for i, m in json.load(open('swarm/X38/work/%s.st' % f))['pivot_unknowns']} for o, f in ST.items()}
for d in range(0, 12):
    lev = [c for c in cols if sum(c[1]) <= d]
    ex = {o: sorted(c for c in lev if c not in s) for o, s in sel.items()}
    print('level <= %2d: %4d columns; left out: %s; degasc == degasc_r7: %s; degasc == degasc_rev: %s' % (
        d, len(lev), {o: len(v) for o, v in ex.items()}, ex['degasc'] == ex['degasc_r7'], ex['degasc'] == ex['degasc_rev']))
    if d == 5:
        for o in ex:
            print('    %s leaves out (core row, cofactor monomial):' % o, ex[o])
