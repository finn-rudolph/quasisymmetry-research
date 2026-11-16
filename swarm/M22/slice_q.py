"""M22: fixed-slice tests in CHARACTERISTIC 0 with msolve (multi-modular Groebner basis over Q; msolve's rational
reconstruction is checked probabilistically, so this is evidence 'over Q, probabilistic', not a certificate).
Base case: ideal + T*alpha_y - 1, ideal + T*alpha_z - 1.  Route 4 (--wline): ideal with W = 0 along the line.
Usage: swarm/sw run M22 swarm/M22/slice_q.py <stage> a,h,k,r,t [--wline]"""
import sys, json, time, subprocess
from fractions import Fraction
from math import lcm
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_model import build as build_line, u2_coords
from wline_model import build as build_w

L = int(sys.argv[1]); pars = sys.argv[2].split(','); wline = '--wline' in sys.argv


def ipoly(f, names, prefix=''):
    d = {m: Fraction(int(c.numerator), int(c.denominator)) for m, c in f.to_dict().items()}
    den = 1
    for c in d.values():
        den = lcm(den, c.denominator)
    terms = []
    for m, c in d.items():
        t = [str(int(c * den))] + ([prefix] if prefix else [])
        for n, e in zip(names, m):
            if e == 1:
                t.append(n)
            elif e > 1:
                t.append(f'{n}^{e}')
        terms.append('*'.join(t))
    return '+'.join(terms).replace('+-', '-'), den


def run(tag, vs, eqs, seconds=600):
    src = f'swarm/M22/runs/{tag}.ms'
    Path(src).write_text(','.join(vs) + '\n0\n' + ',\n'.join(eqs) + '\n')
    ts = time.time()
    r = subprocess.run(['taskset', '-c', '12-15', 'timeout', str(seconds), 'msolve', '-f', src, '-o', src + '.out',
                        '-t', '4', '-g', '1'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    txt = Path(src + '.out').read_text() if Path(src + '.out').exists() else ''
    a = ''.join(l for l in txt.splitlines() if not l.startswith('#')).replace(' ', '')
    Path(src).unlink(missing_ok=True); Path(src + '.out').unlink(missing_ok=True)
    return dict(rc=r.returncode, seconds=round(time.time() - ts, 1), unit=(a in ('[1]:', '[1]')), leading=a[:200])


if wline:
    M = build_w(L, pars, 0, 'all', False, verbose=False)
else:
    M = build_line(L, pars, 0, verbose=False)
names = list(M.names)
eqs = [e for e in M.eqs if e]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
base = [ipoly(e, names)[0] for e in eqs]
res = dict(stage=L, pars=pars, wline=wline, equations=len(eqs), active=[names[j] for j in active], tests={})
if wline:
    if any(e.is_constant() for e in eqs):
        res['tests']['base'] = dict(unit=True, note='non-zero constant equation over Q')
    else:
        res['tests']['base'] = run(f'q_w_{L}', [names[j] for j in active][::-1] or ['dummy'], base)
else:
    u2 = u2_coords(M)
    for k in ('ux_110', 'ux_101'):
        g = u2[k]
        s, den = ipoly(g, names, prefix='T')
        used = set(active) | {j for j, d in enumerate(g.degrees()) if d > 0}
        res['tests'][k] = run(f'q_b_{L}_{k}', ['T'] + [names[j] for j in sorted(used)][::-1], base + [s + f'-{den}'])
print(json.dumps(res))
out = Path('swarm/M22/runs/slice_q.jsonl')
with out.open('a') as fh:
    fh.write(json.dumps(res) + '\n')
