"""M60: Singular std of a core in a weighted degree ordering (wp), mod p, with the parameter guard as a Rabinowitsch
equation.  A second engine for the unit tests of ms60.py (text written here from the flint dicts, not by qslib).
usage: sing60.py CORE.pkl TAG "s1v=2,nr3=3,..." [--alg std|slimgb] [--timeout S] [--plant SEED]
Weights default to 1; the guard variable zg gets weight 1."""
import sys, os, time, pickle, argparse, subprocess, random
import sympy
ap = argparse.ArgumentParser()
ap.add_argument('core'); ap.add_argument('tag'); ap.add_argument('w')
ap.add_argument('--alg', default='std'); ap.add_argument('--timeout', type=float, default=840)
ap.add_argument('--plant', type=int, default=0)
A = ap.parse_args()
D = pickle.load(open(A.core, 'rb'))
names, pars, p = D['names'], D['params'], D['p']
w = {n: 1 for n in names}
if A.w:
    for it in A.w.split(','):
        v, x = it.split('='); w[v] = int(x)


def ptext(d):
    terms = []
    for m, c in d.items():
        mon = '*'.join('%s^%d' % (names[i], e) if e > 1 else names[i] for i, e in enumerate(m) if e)
        terms.append('%d%s' % (c, ('*' + mon) if mon else ''))
    return '+'.join(terms) if terms else '0'


polys = [dict(P) for P in D['polys']]
# guard: product of the parameter expressions' polynomials and the stored guards (parameter-only here)
syms = {q: sympy.Symbol(q) for q in pars}
gpolys = []
for e in D['meta']['exprs']:
    if e == '-':
        continue
    P = sympy.Poly(sympy.sympify(e, locals=syms), *[syms[q] for q in pars])
    if P.total_degree() > 0:
        gpolys.append(str(P.as_expr()).replace('**', '^'))
gpolys += ['(%s)' % ptext(g) for g in D['guards']]
if A.plant:
    rnd = random.Random(A.plant)
    pt = [rnd.randrange(1, p) for _ in names]
    def ev(d):
        s = 0
        for m, c in d.items():
            t = c
            for i, e in enumerate(m):
                t = t * pow(pt[i], e, p) % p
            s = (s + t) % p
        return s
    for P in polys:
        z = tuple([0] * len(names))
        P[z] = (P.get(z, 0) - ev(P)) % p
SCR = os.environ.get('M60_SCR', '.')
path = os.path.join(SCR, A.tag + '.sing')
with open(path, 'w') as fh:
    fh.write('ring r = %d, (%s, zg), wp(%s, 1);\n' % (p, ', '.join(names), ', '.join(str(w[n]) for n in names)))
    fh.write('option(redSB);\n')
    fh.write('ideal I =\n')
    fh.write(',\n'.join(ptext(P) for P in polys))
    fh.write(',\nzg*' + '*'.join('(%s)' % g for g in gpolys) + '-1;\n')
    fh.write('int t0 = timer;\nideal G = %s(I);\n' % A.alg)
    fh.write('print("RESULT size " + string(size(G)) + " first " + string(G[1]) + " dim " + string(dim(G)));\nquit;\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', '--no-warn', path], capture_output=True, text=True, timeout=A.timeout)
    res = [l for l in out.stdout.splitlines() if 'RESULT' in l]
    status = res[-1][:120] if res else 'no answer (rc %d) %s' % (out.returncode, out.stderr[-200:])
except subprocess.TimeoutExpired:
    status = 'timeout'
print('SING %s alg=%s w=%s: %s (%.1fs)' % (A.tag, A.alg, A.w, status, time.time() - t0), flush=True)
