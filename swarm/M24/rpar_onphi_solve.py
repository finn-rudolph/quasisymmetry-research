"""msolve on the cofactor system of rpar_onphi.py (a = 1, on Phi = 0), over F_p or Q (prime 0).
Guards: T1*s - 1 (strain), Tz*z - 1 (z != 0: a violation of the helicoid value), optional G*h - 1, G2*(3h - s) - 1."""
import sys, json, re, subprocess, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
d = json.load(open('swarm/M24/runs/onphi_a1_cofactors.json'))
names = d['names']; prime = int(sys.argv[1]); guards = sys.argv[2].split(',') if len(sys.argv) > 2 else ['s', 'z']
gmode = sys.argv[3] if len(sys.argv) > 3 else '1'
C = fmpq_mpoly_ctx.get(names, 'degrevlex')
env = {n: C.gen(i) for i, n in enumerate(names)}
parse = lambda s: eval(re.sub(r'(\d+)/(\d+)', r'C.constant(Q(\1,\2))', s.replace('^', '**')), {'C': C, 'Q': fmpq}, env)
eqs = [parse(s) for s in d['cofactors']]
# clear denominators
def intpoly(e):
    den = 1
    for c in e.to_dict().values():
        den = den * int(c.q) // __import__('math').gcd(den, int(c.q))
    return {m: int(c.p) * (den // int(c.q)) for m, c in e.to_dict().items()}
def pstr(dct, prefix=''):
    terms = []
    for m, c in dct.items():
        if prime:
            c %= prime
            if not c:
                continue
        t = [str(c)] + ([prefix] if prefix else [])
        for n, e in zip(names, m):
            if e == 1: t.append(n)
            elif e > 1: t.append(f'{n}^{e}')
        terms.append('*'.join(t))
    return '+'.join(terms).replace('+-', '-') if terms else '0'
act = sorted({j for e in eqs for j, dd in enumerate(e.degrees()) if dd > 0})
lines = [pstr(intpoly(e)) for e in eqs]
vs = []
G = dict(s=env['s'], z=env['k3v3'], h=env['h'], piv=3 * env['h'] - env['s'], c=4 * env['h']**2 + 1)
for g in guards:
    if g:
        lines.append(pstr(intpoly(G[g]), prefix='T' + g) + '-1'); vs.append('T' + g)
vs += [names[j] for j in act][::-1]
src = f'swarm/M24/runs/onphi_a1_p{prime}.ms'
Path(src).write_text(','.join(vs) + '\n' + str(prime) + '\n' + ',\n'.join(lines) + '\n')
t0 = time.time()
r = subprocess.run(['taskset', '-c', '16-19', 'timeout', '900', 'msolve', '-f', src, '-o', src + '.ans', '-t', '4', '-g', gmode],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
txt = ''.join(l for l in Path(src + '.ans').read_text().splitlines() if not l.startswith('#')) if Path(src + '.ans').exists() else ''
print('prime', prime, 'guards', guards, 'vars', vs, 'rc', r.returncode, 'sec', round(time.time() - t0, 1), 'answer', txt[:1500])
