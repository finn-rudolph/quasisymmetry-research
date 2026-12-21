"""M293 cluster job. msolve unit test of the symbolic-g local system (ratio -1 divergent-spin place, third harmonic,
shear): generators M3 M4 M5 M6 B6 and L1 (the relation from B5 + 2/5 M3) in (R, W, A, y = nu^4, P, g), guards
H != 0, y != 0 and the product of the g-factors inverted in the series (swarm/M293/out/sym_real_6.json).
Expected answer [1]: no such place for any g off the listed exceptional values.

usage (repository root): python -u swarm/M293/cluster/unit_job.py <outdir> --prime P [--threads T] [--seconds S]
                               [--guard-weight W] [--fix g=1/3] [--exe /usr/bin/msolve] [--labels M3,M4,M5,M6,B6,L1]
Exit 0 with an answer (UNIT or NOT UNIT is printed), 3 without.
"""
import argparse, json, os, re, sys, time
from fractions import Fraction
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('outdir'); ap.add_argument('--prime', type=int, required=True)
ap.add_argument('--threads', type=int, default=1); ap.add_argument('--seconds', type=int, default=3600)
ap.add_argument('--guard-weight', type=int, default=4); ap.add_argument('--fix', default='')
ap.add_argument('--exe', default=None); ap.add_argument('--labels', default='M3,M4,M5,M6,B6,L1')
ap.add_argument('--json', default='swarm/M293/out/sym_real_6.json')
ap.add_argument('--mem', type=float, default=None)
a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
d = json.load(open(a.json))
VARS = ['R', 'W', 'A', 'y', 'P', 'g']
NAME = {'vR': 'R', 'vW': 'W', 'vA': 'A', 'vP': 'P', 'vg': 'g'}

def parse(s):
    """Singular text (qslib.singular.poly) -> {exponents: Fraction}; nu^4 -> y."""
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
polys = [(L1 if k == 'L1' else parse(d['eqs'][k])) for k in a.labels.split(',')]
if a.fix:
    v, val = a.fix.split('=')
    f = Fraction(val)
    e1 = [0]*6; e1[VARS.index(v)] = 1
    polys.append({tuple(e1): f.denominator, (0,)*6: -f.numerator})
guards = [parse(d['H']), parse(d['lam']), {(0, 0, 0, 1, 0, 0): 1}]
tag = 'p%d_w%d%s' % (a.prime, a.guard_weight, '_fix' if a.fix else '')
path = os.path.join(a.outdir, 'unit_%s.ms' % tag)
info = msolve.write_input(path, polys, a.prime, variables=VARS, guards=guards, guard_weight=a.guard_weight)
print('input', path, 'variables', info.variables, 'polys', info.n_polys, 'sha256', info.sha256, flush=True)
print('lint', msolve.lint_file(path).summary(), flush=True)
kw = dict(timeout=a.seconds, mode='g2', threads=a.threads, linalg=44, log_path=os.path.join(a.outdir, 'unit_%s.log' % tag))
if a.exe:
    kw['executable'] = a.exe
if a.mem:
    kw['max_rss_gb'] = a.mem
t0 = time.time()
run = msolve.run_msolve(info.path, os.path.join(a.outdir, 'unit_%s.answer' % tag), **kw)
print(run.summary(), flush=True)
ans = run.answer
print('RESULT', tag, ':', 'NO ANSWER (%s)' % ans.reason if not ans.ok else 'UNIT [1]' if ans.is_unit else 'NOT UNIT',
      '| %.0f s' % (time.time() - t0), flush=True)
sys.exit(0 if ans.ok else 3)
