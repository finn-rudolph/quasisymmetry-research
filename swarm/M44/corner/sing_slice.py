"""M44 corner: Singular cross-check of the extremum-slice ideal (second Groebner engine; over Q exact).
usage: sing_slice.py K char min|max [timeout] [lift]
Writes runs/sing_<mode>_K<K>_c<char>.sing and runs Singular; with 'lift' also the cofactors of 1 (certificate)."""
import sys, pickle, subprocess, time, os
import sympy as sp
from fractions import Fraction
from flint import fmpz_mpoly_ctx, Ordering

K = int(sys.argv[1]); char = int(sys.argv[2]); mode = sys.argv[3]
timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 600
lift = len(sys.argv) > 5 and sys.argv[5] == 'lift'
d = pickle.load(open('swarm/M44/corner/gy.pkl', 'rb'))
Rt = sp.sympify(d['Rt'])
names = ['g', 'g1', 'g2', 'y', 'P1', 'mu', 'kappa', 'a2', 'c2', 'P2']
ctx = fmpz_mpoly_ctx.get(names, Ordering.degrevlex)
gens = dict(zip(names, ctx.gens()))
P = sp.Poly(sp.expand(Rt), *[sp.Symbol(n) for n in names])
R = ctx.from_dict({tuple(m): int(c) for m, c in zip(P.monoms(), P.coeffs())})
g, g1, g2, y, P1, mu, kap = [gens[n] for n in names[:7]]
comp = [4 * g ** 2 * g1, 4 * g ** 2 * g2, 4 * (-2 * g2 * y - g1 ** 3 + 2 * P1 * g ** 4 * g1 + 2 * mu * g1),
        g ** 2 * (2 * g * g2 + 6 * g1 ** 2 + P1 * g ** 4 - 4 * kap)]
E = [R]
for k in range(K):
    E.append(sum(E[-1].derivative(i) * comp[i] for i in range(4)))
point = {'g': 1, 'g1': 0, 'g2': 1 if mode == 'min' else -1}
keep = names[3:]
polys = []
for e in E:
    dd = {}
    for m, c in e.to_dict().items():
        val = int(c)
        for n_, v in point.items():
            ex = int(m[names.index(n_)])
            if ex:
                val *= v ** ex
        if val:
            key = tuple(int(x) for x in m[3:])
            dd[key] = dd.get(key, 0) + val
    terms = []
    for key, c in dd.items():
        if c == 0:
            continue
        mon = '*'.join(f'{n_}^{e_}' for n_, e_ in zip(keep, key) if e_)
        terms.append(f'{c}' + ('*' + mon if mon else ''))
    if terms:
        polys.append('+'.join(terms).replace('+-', '-'))
os.makedirs('swarm/M44/corner/runs', exist_ok=True)
path = f'swarm/M44/corner/runs/sing_{mode}_K{K}_c{char}.sing'
with open(path, 'w') as fh:
    fh.write(f'ring r = {char},({",".join(keep)}),dp;\n')
    fh.write('ideal I =\n' + ',\n'.join(polys) + ';\n')
    fh.write('option(redSB);\nint t = timer;\nideal G = std(I);\nprint("size of std basis:"); size(G);\nprint("G[1]:"); G[1];\n')
    if lift:
        fh.write('matrix T = lift(I, ideal(1));\nprint("lift done; number of non-zero cofactors:"); int n = 0; int i;\n'
                 'for (i = 1; i <= ncols(I); i++) { if (T[i,1] != 0) { n++; } }\nn;\n'
                 f'write(":w swarm/M44/corner/runs/cert_{mode}_K{K}_c{char}.txt", T);\n')
    fh.write('quit;\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout)
    print(f'Singular {mode} K={K} char={char}: {time.time() - t0:.1f}s rc={out.returncode}')
    print(out.stdout[-600:])
    if out.stderr.strip():
        print('stderr:', out.stderr[-300:])
except subprocess.TimeoutExpired:
    print(f'Singular {mode} K={K} char={char}: TIMEOUT after {timeout}s (no answer)')
