"""M293 cluster job (Singular). Groebner basis of the symbolic-g local system with g a variable.
Generators: M3 M4 M5 M6 B6 (swarm/M293/out/sym_real_6.json, nu^4 -> y) and L1; guards H, y, lam(g) (Rabinowitsch).
Expected: the unit ideal.
usage (repository root): python -u swarm/M293/cluster/gb_job.py <outdir> --char P [--seconds S] [--fix g=1/3]
Exit 0 with an answer, 3 without.
"""
import argparse, json, os, re, sys, time
from fractions import Fraction
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument('outdir'); ap.add_argument('--char', type=int, required=True)
ap.add_argument('--seconds', type=int, default=3600); ap.add_argument('--fix', default='')
ap.add_argument('--labels', default='M3,M4,M5,M6,B6,L1'); ap.add_argument('--mem', type=float, default=None)
ap.add_argument('--json', default='swarm/M293/out/sym_real_6.json')
ap.add_argument('--method', default='std')
a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
d = json.load(open(a.json))
VARS = ['R', 'W', 'A', 'y', 'P', 'g']
NAME = {'vR': 'R', 'vW': 'W', 'vA': 'A', 'vP': 'P', 'vg': 'g'}

def parse(s):
    out = {}
    for sign, body in re.findall(r'([+-]?)([^+-]+)', s.replace(' ', '')):
        c = Fraction(-1 if sign == '-' else 1)
        e = [0]*6
        for fac in body.split('*'):
            m = re.fullmatch(r'\(?(-?\d+)(?:/(\d+))?\)?', fac)
            if m:
                c *= Fraction(int(m.group(1)), int(m.group(2) or 1)); continue
            v, _, k = fac.partition('^')
            k = int(k or 1)
            if v == 'vnu':
                assert k % 4 == 0, fac
                e[3] += k//4
            else:
                e[VARS.index(NAME[v])] += k
        t = tuple(e)
        out[t] = out.get(t, 0) + c
    return {m: c for m, c in out.items() if c}

L1 = {(0, 1, 0, 0, 0, 2): 1152, (0, 1, 0, 0, 0, 1): 3240, (0, 1, 0, 0, 0, 0): 2088, (0, 0, 0, 0, 1, 3): 1896,
      (0, 0, 0, 0, 1, 2): 5550, (0, 0, 0, 0, 1, 1): 2031, (0, 0, 0, 0, 1, 0): -507, (0, 0, 0, 0, 0, 3): -180,
      (0, 0, 0, 0, 0, 2): -455, (0, 0, 0, 0, 0, 1): 1136, (0, 0, 0, 0, 0, 0): 667}
L1 = {m: Fraction(c) for m, c in L1.items()}
polys = [(L1 if k == 'L1' else parse(d['eqs'][k])) for k in a.labels.split(',')]
if a.fix:
    v, val = a.fix.split('=')
    f = Fraction(val)
    e1 = [0]*6; e1[VARS.index(v)] = 1
    polys.append({tuple(e1): Fraction(f.denominator), (0,)*6: Fraction(-f.numerator)})
guards = [parse(d['H']), parse(d['lam']), {(0, 0, 0, 1, 0, 0): Fraction(1)}]
allv = VARS + ['z0', 'z1', 'z2']
txt = [singular.poly(p, VARS, a.char or None) for p in polys]
txt += ['(%s)*z%d-1' % (singular.poly(gd, VARS, a.char or None), i) for i, gd in enumerate(guards)]
script = singular.ring(a.char, allv, 'dp') + '\nideal I = ' + ',\n'.join(txt) + ';\noption(redSB);\nideal G = %s(I);\n' % a.method
script += singular.emit('dim', 'dim(G)') + singular.emit('size', 'size(G)') + singular.emit('lead', 'lead(G)')
tag = 'c%d%s' % (a.char, '_fix' if a.fix else '')
t0 = time.time()
run = singular.run(script, timeout=a.seconds, max_rss_gb=a.mem, log_path=os.path.join(a.outdir, 'gb_%s.log' % tag),
                   script_path=os.path.join(a.outdir, 'gb_%s.sing' % tag))
print(run.summary(), flush=True)
if not run.ok:
    print('RESULT', tag, ': NO ANSWER | %.0f s' % (time.time() - t0)); sys.exit(3)
lead = run.values['lead']
print('dim', run.values['dim'], 'size', run.values['size'])
print('RESULT', tag, ':', 'UNIT [1]' if lead.strip() == '1' else 'NOT UNIT, leading terms: ' + lead[:2000], '| %.0f s' % (time.time() - t0), flush=True)
