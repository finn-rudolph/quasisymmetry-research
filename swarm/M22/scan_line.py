"""M22: exhaustive scan of a line of second jets over a SMALL prime field.
Build the parametric line model once (one free low parameter, protected), then for EVERY value v in F_p of that
parameter specialise the equations and test with msolve whether  ideal + <T*(alpha_y + c*alpha_z) - 1>  is the unit
ideal (c a fixed random element).  Reports every value where it is not (or where msolve fails).
Usage: swarm/sw run M22 swarm/M22/scan_line.py <stage> a,h,k,r,t <free: a|h|omega> <prime> [start stop]
"""
import sys, json, time, random, subprocess
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_param import build, answer
from line_model import u2_coords, poly_str, write_ms

L = int(sys.argv[1]); pars = sys.argv[2].split(','); free = sys.argv[3]; prime = int(sys.argv[4])
start = int(sys.argv[5]) if len(sys.argv) > 5 else 0
stop = int(sys.argv[6]) if len(sys.argv) > 6 else prime
ts = time.time()
M = build(L, pars, [free], prime, (), False, False, verbose=False)
C = M.ctx; names = list(M.names)
u2 = u2_coords(M)
rng = random.Random(11)
cc = rng.randrange(2, prime)
target = u2['ux_110'] + cc * u2['ux_101']
jp = names.index(free)
pairs = [(a, b) for a, b in M.pairs]
eqs = [e for e in M.eqs if e]
print('built', len(eqs), 'equations', round(time.time() - ts, 1), 's; target', str(target)[:80], 'pairs', pairs, flush=True)
bad = []; fails = []; tag = f'swarm/M22/runs/scan_{free}_{prime}_{start}'
t0 = time.time()
for v in range(start, stop):
    if pairs and v == 0:
        continue                                  # chart a != 0
    sub = list(C.gens()); sub[jp] = C.constant(v)
    for a, b in pairs:
        if a == jp:
            sub[b] = C.constant(pow(v, -1, prime))
    es = [e.compose(*sub) for e in eqs]
    es = [e for e in es if e]
    g = target.compose(*sub)
    if any(e.is_constant() for e in es):
        continue                                  # inconsistent: unit
    used = sorted({j for e in es + [g] for j, d in enumerate(e.degrees()) if d > 0})
    vs = ['T'] + [names[j] for j in used][::-1]
    write_ms(tag + '.ms', vs, prime, [poly_str(e, names) for e in es] + [poly_str(g, names, prefix='T') + '+' + str(prime - 1)])
    r = subprocess.run(['taskset', '-c', '12-15', 'timeout', '60', 'msolve', '-f', tag + '.ms', '-o', tag + '.out', '-t', '2', '-g', '1'],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    a_ = answer(Path(tag + '.out').read_text()) if Path(tag + '.out').exists() else ''
    Path(tag + '.out').unlink(missing_ok=True)
    if r.returncode != 0:
        fails.append(v)
    elif a_ not in ('[1]:', '[1]'):
        bad.append(v); print('NOT UNIT at', free, '=', v, a_[:120], flush=True)
    if (v - start) % 200 == 199:
        print('progress', v + 1, 'bad', bad, 'fails', fails, round(time.time() - t0), 's', flush=True)
Path(tag + '.ms').unlink(missing_ok=True)
print('SCAN DONE stage', L, 'pars', pars, 'free', free, 'prime', prime, 'range', start, stop, 'NOT UNIT at', bad,
      'msolve failures at', fails, 'seconds', round(time.time() - t0))
