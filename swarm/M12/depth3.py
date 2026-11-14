"""Depth-3 elements (general form): leading (degree N-2) parts of ker of the top three blocks, at seed A.
Composition by unknown, t-dependence, and comparison with Theorem A's symbol kernel g_{N-2}.
usage: depth3.py N [sol]"""
import sys
import numpy as np
from m12lib import build, rank, kernel, rref, jets_from, seed_background, P

N = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'seed'
U = ('E', 'F', 'L', 'c')
if mode == 'sol':
    from soljets import background
    jets = jets_from(background(2, N, np.random.default_rng(5), form='c')[0])
else:
    jets = jets_from(seed_background(N, 'A'))
M, meta, rowmeta = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta]); comp = np.array([m[0] for m in meta]); tdeg = np.array([m[1][2] for m in meta])
top3 = np.where(deg >= N - 2)[0]; lev0 = np.where(deg == N - 2)[0]
K3 = kernel(M[:, top3])
pos = {c: i for i, c in enumerate(top3)}
lead = K3[:, [pos[c] for c in lev0]] % P
r = rank(lead)
print(f'{mode}: dim ker T3 {K3.shape[0]}, leading parts at degree N-2: {r}')
for cmp in U:
    sel = [i for i, c in enumerate(lev0) if comp[c] == cmp]
    print(f'  rank on {cmp}: {rank(lead[:, sel])}')
selLc = [i for i, c in enumerate(lev0) if comp[c] in ('L', 'c')]
Y = kernel(lead[:, selLc].T.copy())
print('  leading parts with L = c = 0:', rank((Y @ lead) % P) if Y.shape[0] else 0)
selt = [i for i, c in enumerate(lev0) if tdeg[c] > 0]
Y2 = kernel(lead[:, selt].T.copy())
print('  leading parts that are t-independent:', rank((Y2 @ lead) % P) if Y2.shape[0] else 0)
# Theorem A symbol kernel at degree N-2 (E,F only): rows of level 0 (2nd order deg N-4, Ray deg N-3)
r0 = [i for i, (m, mo) in enumerate(rowmeta) if (m < 5 and sum(mo) == N - 4) or (m == 5 and sum(mo) == N - 3)]
ef = [i for i, c in enumerate(lev0) if comp[c] in ('E', 'F')]
G = kernel(M[np.ix_(r0, lev0[ef])])
print('  dim g_{N-2} (E,F symbol kernel):', G.shape[0])
Gfull = np.zeros((G.shape[0], len(lev0)), dtype=np.int64); Gfull[:, ef] = G
print('  rank [lead; g_{N-2}] =', rank(np.concatenate([lead, Gfull])), ' (= rank lead iff g_{N-2} inside)')
# potentials: (dLambda, dc) of the leading parts should be (phi_p, phi_s) for a phi of degree N-1 in (psi, s)
iL = {c: i for i, c in enumerate(lev0)}
Lcols = {meta[c][1][:2]: i for i, c in enumerate(lev0) if comp[c] == 'L'}
Ccols = {meta[c][1][:2]: i for i, c in enumerate(lev0) if comp[c] == 'c'}
r_, piv_, R_ = rref(lead.copy())
for a in range(r_):
    row = R_[a]
    dL = {k: int(row[i]) for k, i in Lcols.items() if row[i]}
    dc = {k: int(row[i]) for k, i in Ccols.items() if row[i]}
    # phi coefficients: phi = sum p_{ij} psi^i s^j (i+j = N-1); phi_p coefficient at psi^(i-1) s^j = i p_ij
    ok = True; phi = {}
    for (i, j), v in dL.items():
        phi[(i + 1, j)] = v * pow(i + 1, P - 2, P) % P
    for (i, j), v in dc.items():
        val = v * pow(j + 1, P - 2, P) % P
        if phi.get((i, j + 1), val) != val:
            ok = False
        phi[(i, j + 1)] = val
    print(f'  lead {a}: (dL, dc) a gradient: {ok}; phi monomials (psi,s): {sorted(phi)}')
# the annihilator of the 6 potentials inside the (N)-dim space of degree-(N-1) polynomials in (psi, s)
monos_phi = [(i, N - 1 - i) for i in range(N)]
Phi = np.zeros((r_, N), dtype=np.int64)
for a in range(r_):
    row = R_[a]
    for (i, j), idx in Lcols.items():
        if row[idx]:
            Phi[a, i + 1] = row[idx] * pow(i + 1, P - 2, P) % P
    for (i, j), idx in Ccols.items():
        if row[idx] and i == 0:
            Phi[a, 0] = row[idx] * pow(j + 1, P - 2, P) % P
ann = kernel(Phi.copy())
sym = lambda v: [int(x) if x < P // 2 else int(x) - P for x in v]
print('  annihilator of the potentials (coefficients of psi^i s^(N-1-i), i = 0..N-1):', [sym(a) for a in ann])
# express in rational form: normalise
if ann.shape[0] == 1:
    v = ann[0] % P
    k = next(i for i in range(N) if v[i])
    v = v * pow(int(v[k]), P - 2, P) % P
    from fractions import Fraction
    def ratrec(x):
        # rational reconstruction mod P
        a0, a1, b0, b1 = P, int(x), 0, 1
        while a1 * a1 * 2 > P:
            q = a0 // a1; a0, a1 = a1, a0 - q * a1; b0, b1 = b1, b0 - q * b1
        return Fraction(a1, b1) if b1 else None
    print('  normalised annihilator (rational reconstruction):', [str(ratrec(x)) for x in v])
