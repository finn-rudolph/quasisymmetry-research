"""M64: the first obstruction function on s0 = 0 (stage 8, from the raw row T[3,1,0]) and M52's L.
Runs strata.py's elimination at L = 8 on s0 = 0 and prints the degrees of the polynomial left and the factorised
coefficient of a3v in it (M52: "L in the a3v-coefficient of E0 = c4, s1v-coefficient -h0 g0").
usage (repository root): swarm/sw run M64 swarm/M64/e0.py
"""
import sys, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['strata.py', '8', 'sym', 'sym', '0', '1,-2,0']
ns = runpy.run_path(os.path.join(HERE, 'strata.py'))
polys, names, ix = ns['polys'], ns['names'], ns['ix']
for st, f, lab in polys:
    dg = {names[i]: int(d) for i, d in enumerate(f.degrees()) if d}
    print('left: stage %d from %s: %d terms, degrees %s' % (st, lab, len(f), dg))
    for v in ('a3v', 'a2v', 'nr3'):
        if dg.get(v, 0) == 1:
            c = f.derivative(ix[v])
            co, fs = c.factor()
            print('   coefficient of %s: %s * %s' % (v, co, ' * '.join('(%s)^%d' % (str(b), e) for b, e in fs)))
