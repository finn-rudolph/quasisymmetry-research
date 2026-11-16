"""M27 copy of swarm/M22/point_s0.py (outputs in swarm/M27/runs): independent (chi, u) jet model (X29 exporter).
M22 side question: WITHOUT line conditions, does zero strain at the base point (plus W != 0) force the Killing
2-jet (alpha = 0) at stage L?  Fixed zero-strain second jet; ideal + <T*alpha_y - 1> + <T2*W - 1>, msolve mod p.
Usage: swarm/sw run M22 swarm/M22/point_s0.py <stage> a,h,k,r,t <prime> <seconds>"""
import sys, json, time
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_model import build, u2_coords, poly_str, write_ms, run_msolve
from sweep_line import answer
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3]); seconds = int(sys.argv[4])
ts = time.time()
M = build(L, pars, prime, line=False, verbose=False)
names = list(M.names); u2 = u2_coords(M); W = M.ranktwo()
eqs = [e for e in M.eqs if e]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
print('built', len(eqs), 'equations, active', [names[j] for j in active], round(time.time() - ts, 1), 's', flush=True)
print('alpha_y =', str(u2['ux_110'])[:200], '| alpha_z =', str(u2['ux_101'])[:200], '| W =', str(W)[:100], flush=True)
for k in ('ux_110', 'ux_101'):
    g = u2[k]
    used = set(active) | {j for j, d in enumerate(g.degrees()) if d > 0} | {j for j, d in enumerate(W.degrees()) if d > 0}
    vs = ['T', 'T2'] + [names[j] for j in sorted(used)][::-1]
    es = [poly_str(e, names) for e in eqs] + [poly_str(g, names, prefix='T') + '+' + str(prime - 1),
                                              poly_str(W, names, prefix='T2') + '+' + str(prime - 1)]
    src = f'swarm/M27/runs/xu_points0_{k}.ms'; write_ms(src, vs, prime, es)
    rc, sec, txt = run_msolve(src, src + '.out', seconds)
    a = answer(txt)
    print('TEST', k, json.dumps(dict(rc=rc, seconds=round(sec, 1), unit=(a in ('[1]:', '[1]')), leading=a[:300])), flush=True)
    Path(src).unlink(missing_ok=True); Path(src + '.out').unlink(missing_ok=True)
