"""M44 corner: exact (char 0) or modular Singular computations on the extremum slice, split by the parity in y.

At g' = 0 the condition E_k has parity (-1)^k under y -> -y (z-reversal), so E_odd = y * Et_odd(y^2) and E_even is a
polynomial in Y = y^2.  Two systems:
  case A (y != 0):  E_0, E_2, ..., Et_1, Et_3, ...  for k <= KA in (Y, P1, mu, kappa, a2, c2, P2)   -> expect 1
  case B (y  = 0):  E_0, E_2, ..., E_KB at y = 0    in (P1, mu, kappa, a2, c2, P2)                  -> expect 1
Both unit over Q  =>  the extremum ideal has no zero over Q-bar (exact).
usage: sing_split.py char min|max A|B K [timeout]"""
import sys, pickle, subprocess, time, os
import sympy as sp
from flint import fmpz_mpoly_ctx, Ordering

char = int(sys.argv[1]); mode = sys.argv[2]; case = sys.argv[3]; K = int(sys.argv[4])
timeout = int(sys.argv[5]) if len(sys.argv) > 5 else 900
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
sg = 1 if mode == 'min' else -1
keep = ['Y'] + names[4:] if case == 'A' else names[4:]
polys = []
for k, e in enumerate(E):
    dd = {}
    for m, c in e.to_dict().items():
        m = [int(x) for x in m]
        if m[1] != 0:
            continue                      # g1 = 0
        val = int(c) * sg ** m[2]         # g = 1, g2 = +-1
        ey = m[3]
        assert ey % 2 == k % 2, 'parity'
        if case == 'B':
            if ey != 0:
                continue
            key = tuple(m[4:])
        else:
            key = (ey // 2,) + tuple(m[4:])
        dd[key] = dd.get(key, 0) + val
    if case == 'B' and k % 2 == 1:
        assert not any(dd.values())
        continue
    terms = []
    for key, c in dd.items():
        if c == 0:
            continue
        mon = '*'.join(f'{n_}^{e_}' for n_, e_ in zip(keep, key) if e_)
        terms.append(f'{c}' + ('*' + mon if mon else ''))
    if terms:
        polys.append('+'.join(terms).replace('+-', '-'))
os.makedirs('swarm/M44/corner/runs', exist_ok=True)
path = f'swarm/M44/corner/runs/split_{mode}_{case}_K{K}_c{char}.sing'
with open(path, 'w') as fh:
    fh.write(f'ring r = {char},({",".join(keep)}),dp;\n')
    fh.write('ideal I =\n' + ',\n'.join(polys) + ';\n')
    fh.write('option(redSB);\nideal G = std(I);\nprint("size of std basis:"); size(G);\nprint("G[1]:"); G[1];\nquit;\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout)
    tail = out.stdout.strip().split('\n')[-4:]
    print(f'Singular split {mode} case {case} K={K} char={char} ({len(polys)} polys, {len(keep)} vars): '
          f'{time.time() - t0:.1f}s rc={out.returncode} | ' + ' '.join(t.strip()[:80] for t in tail))
except subprocess.TimeoutExpired:
    print(f'Singular split {mode} case {case} K={K} char={char}: TIMEOUT after {timeout}s (no answer)')
