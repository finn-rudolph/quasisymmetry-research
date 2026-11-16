"""R*(9), a = 1, branch L1 = 0 (z = -Phi (4r + 4h^2 - 1)/(8h)), mod p: substitute z in every core equation, then
msolve on the result with the single guard T * s * Phi * h * piv [* (4h^2+1)] - 1.  Variables (T, k5v1, k4v2, k3v1, omega, s, h).
Usage: swarm/sw run M24 swarm/M24/rpar_branch2.py swarm/M24/runs/core_hsw_p32003_L9.json 32003 [c] [g]"""
import json, subprocess, sys, time
from pathlib import Path
from flint import nmod_mpoly_ctx
path, p = sys.argv[1], int(sys.argv[2]); cguard = len(sys.argv) > 3 and sys.argv[3] == 'c'
gmode = sys.argv[4] if len(sys.argv) > 4 else '1'
d = json.load(open(path)); names = d['names']
C = nmod_mpoly_ctx.get(names, p, 'degrevlex'); env = {n: C.gen(i) for i, n in enumerate(names)}
eqs = [eval(s.replace('^', '**'), {}, env) for s in d['equations']]
idx = {n: names.index(n) for n in names}
h, s, w, z = (env[n] for n in ('h', 's', 'omega', 'k3v3'))
r = s + w; Phi = h * h + h - r; half = pow(2, -1, p)
piv = h * h - half * h * s - half * h + half * s + half * w
c0 = Phi * (4 * r + 4 * h * h - 1)
def coeffs_in(e, n):
    j = idx[n]; out = {}
    for m, c in e.to_dict().items():
        mm = list(m); i = mm[j]; mm[j] = 0
        out.setdefault(i, {})[tuple(mm)] = c
    return {i: C.from_dict(dd) for i, dd in out.items()}
red = []
for e in eqs:
    cz = coeffs_in(e, 'k3v3'); dd = max(cz)
    f = C.constant(0)
    for i, ci in cz.items():
        f += ci * (-c0) ** i * (8 * h) ** (dd - i)
    while f:
        q, rem = divmod(f, h)
        if rem:
            break
        f = q
    if f:
        f = f * pow(int(f.leading_coefficient()), -1, p)
        if not any(f == g for g in red):
            red.append(f)
print('branch L1 = 0:', len(red), 'distinct reduced equations; terms', [len(f) for f in red])
guard = s * Phi * h * piv * ((4 * h * h + 1) if cguard else 1)
def pstr(f, prefix=''):
    terms = []
    for m, c in f.to_dict().items():
        t = [str(int(c))] + ([prefix] if prefix else [])
        for n, e in zip(names, m):
            if e == 1: t.append(n)
            elif e > 1: t.append(f'{n}^{e}')
        terms.append('*'.join(t))
    return '+'.join(terms) if terms else '0'
vs = ['T', 'k5v1', 'k4v2', 'k3v1', 'omega', 's', 'h']
src = f'swarm/M24/runs/branch2_a1_p{p}.ms'
Path(src).write_text(','.join(vs) + '\n' + str(p) + '\n' + ',\n'.join([pstr(f) for f in red] + [pstr(guard, 'T') + '+' + str(p - 1)]) + '\n')
t0 = time.time()
rr = subprocess.run(['taskset', '-c', '16-19', 'timeout', '900', 'msolve', '-f', src, '-o', src + '.ans', '-t', '2', '-g', gmode],
                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
txt = ''.join(l for l in Path(src + '.ans').read_text().splitlines() if not l.startswith('#')) if Path(src + '.ans').exists() else ''
print('cguard', cguard, 'msolve rc', rr.returncode, 'sec', round(time.time() - t0, 1), 'answer', txt[:1800])
