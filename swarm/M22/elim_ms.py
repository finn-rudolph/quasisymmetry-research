"""stage-L line ideal over a fixed slice: msolve elimination of all variables of level >= 4 (block order),
print the Groebner basis of the elimination ideal in the level-3 kernel coordinates.
Usage: swarm/sw run M22 swarm/M22/elim_ms.py <stage> a,h,k,r,t <prime> [seconds]"""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_model import build, poly_str
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3])
seconds = int(sys.argv[4]) if len(sys.argv) > 4 else 100
keep = sys.argv[5].split(',') if len(sys.argv) > 5 else None
M = build(L, pars, prime, verbose=False)
names = list(M.names)
active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
if keep is None:
    lo = [names[j] for j in active if names[j].startswith('k3')]
else:
    lo = [n for n in keep if n in [names[j] for j in active]]
hi = [names[j] for j in active if names[j] not in lo]
eqs = [poly_str(e, names) for e in M.eqs]
tag = 'swarm/M22/runs/elim_tmp_%s_L%d' % ('_'.join(pars).replace('/', 'o').replace('-', 'm'), L)
Path(tag + '.ms').write_text(','.join(hi + lo) + '\n' + str(prime) + '\n' + ',\n'.join(eqs) + '\n')
ts = time.time()
r = subprocess.run(['taskset', '-c', '12-15', 'timeout', str(seconds), 'msolve', '-f', tag + '.ms', '-o', tag + '.out',
                    '-t', '4', '-e', str(len(hi)), '-g', '2'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
print('msolve rc', r.returncode, 'seconds', round(time.time() - ts, 1), 'eliminated', hi, 'kept', lo)
txt = Path(tag + '.out').read_text() if Path(tag + '.out').exists() else ''
body = ''.join(l for l in txt.splitlines() if not l.startswith('#'))
polys = [q.strip() for q in body.strip().lstrip('[').rstrip(':').rstrip(']').split(',') if q.strip()]
sel = [q for q in polys if not any(h in q for h in hi)]
print('basis elements', len(polys), 'in kept variables only', len(sel))
for q in sel:
    print('  ', q[:600])
Path(tag + '.ms').unlink(missing_ok=True); Path(tag + '.out').unlink(missing_ok=True)
