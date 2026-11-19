# Last updated 2026-11-19 10:12 by M53
"""Line system (cert_line.py format) from an X37 chart build (swarm/X37/generate.py build(line, 10, 0, form) over Q):
rows times the lcm of their denominators (as X37 lift.py), guard as in X37 write_case/lift.generators, then the line
substitution {param name: (c0, c1)} and guard * tt - 1 appended.
usage: mkline_x37.py OUT.json LINE FORM 'name=c0,c1;...'
  e.g. mkline_x37.py runs/h0first.json hzero chart 'g0=0,1'      (first chart r2 != 0 on h0 = 0, t = g0)"""
import sys, os, json, math, contextlib, io, time
from fractions import Fraction
sys.path.insert(0, 'swarm/X37'); sys.path.insert(0, 'swarm/M31'); sys.path.insert(0, 'swarm/M53')
from generate import build, parameters
from cert_line import poly_to_line, write_system, sha256_file

out, line, form, spec = sys.argv[1:5]
t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()) as buf:
    raw, names, rows, system = build(line, 10, 0, form)
jets = dict(zip(names, raw.gens()))
h, g = parameters(line, raw, jets)
imag = form.startswith('imag')
guard = jets['s1v'] * (16 * h + g) if imag else jets['nr2']
if line == 'diag' or form.endswith('_h'):
    guard *= jets['h0']
if line in ('plane', 'hzero'):
    guard *= jets['g0']
used = [n for i, n in enumerate(names) if guard.degrees()[i] or any(f.degrees()[i] for _, _, f in rows)]
lmap = {}
for item in spec.split(';'):
    n, cs = item.split('=')
    c0, c1 = cs.split(',')
    lmap[n] = (Fraction(c0), Fraction(c1))
def todict(f):
    d = {}
    for e, c in f.to_dict().items():
        ee = tuple(int(e[names.index(n)]) for n in used)
        d[ee] = Fraction(int(c.p), int(c.q))
    return d
polys, labels = [], []
for st, lab, f in rows:
    den = math.lcm(*(int(c.q) for c in f.coeffs()))
    jet, F = poly_to_line(todict(f * den), used, lmap)
    polys.append({(k, e + (0,)): c for (k, e), c in F.items()}); labels.append(lab)
jet, G = poly_to_line(todict(guard), used, lmap)
Gt = {(k, e + (1,)): c for (k, e), c in G.items()}
Gt[(0, (0,) * (len(jet) + 1))] = Fraction(-1)
polys.append(Gt); labels.append('guard*tt-1')
sha = write_system(out, 't', jet + ['tt'], polys, labels, dict(x37_build=[line, 10, 0, form], line=spec,
                   guard=str(guard), pivots=[str(names[i]) + ' <- ' + str(c) for i, n, c in system.pivots], npivots=len(system.pivots)))
print('build %.1f s; vars %s; %d polys; terms %s; max t-degree %d; guard %s; sha256 %s' % (
    time.time() - t0, jet + ['tt'], len(polys), [len(F) for F in polys], max(k for F in polys for (k, e) in F), guard, sha))
