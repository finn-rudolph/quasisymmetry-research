"""M68: which roots of the reconstructed trace denominator on the line (line_trace_p65521.json) are the six known
planes of the escape cone, and with which pole order; recomputes the denominator from the stored samples.
usage: python swarm/M68/prior/line_trace_planes.py
Last updated 2026-11-22 11:10 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'line_trace_p65521.json')))
p = d['p']
sys.argv = ['x', str(p), '3', '10', '1', '/tmp', '/dev/null', 'trace']
spec = importlib.util.spec_from_file_location('ld', os.path.join(HERE, 'line_degree.py'))
ld = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ld)
vals = d['values']
fit, chk = vals[:-40], vals[-40:]
num, den = ld.reconstruct([v[0] for v in fit], [v[1] for v in fit], [(v[0], v[1]) for v in chk])
print('trace on the line: deg num %d, deg den %d (checked at %d held-out samples)' % (num.degree(), den.degree(), len(chk)))
fac = den.factor()[1]
rad = sum(f.degree() for f, e in fac)
print('distinct poles (degree of the radical of den): %d; F_p-rational: %d' % (rad, sum(1 for f, e in fac if f.degree() == 1)))
P0, D = d['P0'], d['d']
inv = lambda x: pow(x % p, p - 2, p)
planes = {'h0 = s0': (1, 0, -1), '4h0 + 5g0 = 0': (4, 5, 0), 'g0 = 2h0': (-2, 1, 0), '2h0 + s0 = 0': (2, 0, 1),
          '5g0 = 12h0': (-12, 5, 0), '5g0 = 12s0': (0, 5, -12)}
roots = {int(f.coeffs()[0]) * inv(-int(f.coeffs()[1])) % p if f.degree() == 1 else None: e for f, e in fac}
for name, (a, b, c) in planes.items():
    t = -(a * P0[0] + b * P0[1] + c * P0[2]) * inv(a * D[0] + b * D[1] + c * D[2]) % p
    print('  %-14s meets the line at t = %5d: pole order %s' % (name, t, roots.get(t, 'not a pole')))
