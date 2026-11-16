"""which of the stage-L equations are needed?  Test subsets (by total degree, by index) for the unit property of
<subset> + <T*alpha - 1> on a fixed slice (msolve mod p)."""
import sys, json
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_model import build, u2_coords, poly_str, write_ms, run_msolve
from sweep_line import answer
L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3])
M = build(L, pars, prime, verbose=False)
names = list(M.names); u2 = u2_coords(M)
eqs = [e for e in M.eqs if e]
degs = [int(e.total_degree()) for e in eqs]
print('degrees', degs)
print('terms', [len(e) for e in eqs])


def test(sub, g, tag='sub'):
    used = set(j for e in sub for j, d in enumerate(e.degrees()) if d > 0) | set(j for j, d in enumerate(g.degrees()) if d > 0)
    vs = ['T'] + [names[j] for j in sorted(used)][::-1]
    es = [poly_str(e, names) for e in sub] + [poly_str(g, names, prefix='T') + '+' + str(prime - 1)]
    src = f'swarm/M22/runs/{tag}.ms'
    write_ms(src, vs, prime, es)
    rc, sec, txt = run_msolve(src, f'swarm/M22/runs/{tag}.answer.txt', 60)
    a = answer(txt)
    Path(src).unlink(missing_ok=True); Path(f'swarm/M22/runs/{tag}.answer.txt').unlink(missing_ok=True)
    return a in ('[1]:', '[1]'), rc, round(sec, 2)


for D in sorted(set(degs)):
    sub = [e for e, d in zip(eqs, degs) if d <= D]
    print('degree <=', D, 'equations', len(sub), 'alpha_y unit:', test(sub, u2['ux_110']), 'alpha_z unit:', test(sub, u2['ux_101']), flush=True)
# prefix subsets in the order of generation (the order follows the stages)
for n in range(5, len(eqs) + 1, 4):
    sub = eqs[:n]
    print('first', n, 'equations: alpha_y unit:', test(sub, u2['ux_110']), flush=True)
