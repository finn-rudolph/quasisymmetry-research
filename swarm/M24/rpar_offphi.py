"""M24: (R*) at a = 1, off the helical hypersurface, by structured elimination mod p.

Input: the pseudo-eliminated core mod p (rpar_core.py --prime p): 24 equations in (h, s, omega; z = k3v3, k3v1, k4v2, k5v1).
Structure used (exact; see result.md):
   E_A = alpha * k3v1 + B1(z),  alpha = h L1 L2              (the level-7 relation)
   E_j = P_j * k4v2 + R_j(k3v1, z)   for the equations without k5v1  (P_j in F_p[h,s,omega,z])
Elimination, with polynomial multipliers only (every result lies in the ideal):
   Gamma_ij = P_i R_j - P_j R_i  (after removing the common factor of P_i, P_j)      [k4v2 eliminated]
   N_ij     = Res_{k3v1}(E_A, Gamma_ij) = sum_k Gamma^(k) (-B1)^k alpha^(d-k)          [k3v1 eliminated]
Then msolve on  {N_ij} + <T * s * Phi * (4h^2+1) * h * piv - 1>  in the variables (T, z, omega, s, h).
The factor L1 is removed from every N_ij (N_ij = L1^e M_ij) and L1 is added to the guard: a unit ideal proves (mod p) that
for all (h, s, omega) with s, Phi, 4h^2+1, h, piv != 0 there is NO stage-9 jet with W = 0 along the line and L1 != 0
(the M_ij vanish on every such solution). The branch L1 = 0 is rpar_branch2.py.
Usage: swarm/sw run M24 swarm/M24/rpar_offphi.py swarm/M24/runs/core_hsw_p32003_L9.json 32003 [npairs]
"""
import json, re, subprocess, sys, time
from pathlib import Path
from flint import nmod_mpoly_ctx

path, p = sys.argv[1], int(sys.argv[2]); npairs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
d = json.load(open(path)); names = d['names']
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')
env = {n: C.gen(i) for i, n in enumerate(names)}
parse = lambda s: eval(s.replace('^', '**'), {}, env)
eqs = [parse(s) for s in d['equations']]
idx = {n: names.index(n) for n in names}
h, s, w, z, k1, k4, k5 = (env[n] for n in ('h', 's', 'omega', 'k3v3', 'k3v1', 'k4v2', 'k5v1'))
r = s + w; Phi = h * h + h - r
half = pow(2, -1, p)
piv = h * h - half * h * s - half * h + half * s + half * w          # (2h^2 - hs - h + s + omega)/2


def deg(e, n):
    return int(e.degrees()[idx[n]]) if e else -1


def coeffs_in(e, n):
    j = idx[n]; out = {}
    for m, c in e.to_dict().items():
        mm = list(m); i = mm[j]; mm[j] = 0
        out.setdefault(i, {})[tuple(mm)] = c
    return {i: C.from_dict(dd) for i, dd in out.items()}


def monic(e):
    return e * pow(int(e.leading_coefficient()), -1, p)


uniq = []
for e in eqs:
    en = monic(e)
    if not any(en == u for u in uniq):
        uniq.append(en)
low = sorted([e for e in uniq if deg(e, 'k4v2') == 0 and deg(e, 'k5v1') == 0], key=lambda e: e.total_degree())
EA = low[0]
ca = coeffs_in(EA, 'k3v1'); alpha, B1 = ca[1], ca[0]
K4 = sorted([e for e in uniq if deg(e, 'k4v2') == 1 and deg(e, 'k5v1') == 0], key=lambda e: (e.total_degree(), len(e)))
print('E_A: deg', EA.total_degree(), 'terms', len(EA), '; equations linear in k4v2 without k5v1:', len(K4))
PR = []
for e in K4:
    c = coeffs_in(e, 'k4v2'); PR.append((c[1], c[0]))
ts = time.time()
Ns = []
base = PR[0]
for (Pj, Rj) in PR[1:]:
    if len(Ns) >= npairs:
        break
    Pi, Ri = base
    g = Pi.gcd(Pj)
    pi, pj = divmod(Pi, g)[0], divmod(Pj, g)[0]
    Gam = pi * Rj - pj * Ri
    cg = coeffs_in(Gam, 'k3v1'); dd = max(cg)
    N = C.constant(0)
    for kk, ck in cg.items():
        N += ck * (-B1) ** kk * alpha ** (dd - kk)
    if not N:
        print('  N = 0 (this pair is dependent modulo E_A)'); continue
    # strip the obvious guard factors
    stripped = {}
    L1 = 8 * h * z + Phi * (4 * r + 4 * h * h - 1)
    for nm, f in (('h', h), ('s', s), ('Phi', Phi), ('piv', piv), ('L1', L1)):
        cnt = 0
        while True:
            q, rem = divmod(N, f)
            if rem:
                break
            N = q; cnt += 1
        stripped[nm] = cnt
    N = N * pow(int(N.leading_coefficient()), -1, p)
    if any(N == M0 for M0 in Ns):
        print('  (duplicate)'); continue
    Ns.append(N)
    print('  N: deg', N.total_degree(), 'terms', len(N), 'deg in z', deg(N, 'k3v3'), 'removed factors', stripped,
          round(time.time() - ts, 1), 's', flush=True)
Ns.append(monic(EA) * 0 + B1 * 0)   # placeholder (ignored below)
Ns = [N for N in Ns if N]
guard = s * Phi * (4 * h * h + 1) * h * piv * (8 * h * z + Phi * (4 * r + 4 * h * h - 1))
vs = ['T', 'k3v3', 'omega', 's', 'h']


def pstr(f, prefix=''):
    terms = []
    for m, c in f.to_dict().items():
        t = [str(int(c))] + ([prefix] if prefix else [])
        for n, e in zip(names, m):
            if e == 1: t.append(n)
            elif e > 1: t.append(f'{n}^{e}')
        terms.append('*'.join(t))
    return '+'.join(terms) if terms else '0'


src = f'swarm/M24/runs/offphi_a1_p{p}.ms'
Path(src).write_text(','.join(vs) + '\n' + str(p) + '\n' + ',\n'.join([pstr(N) for N in Ns] + [pstr(guard, 'T') + '+' + str(p - 1)]) + '\n')
print('written', src, Path(src).stat().st_size, 'bytes;', len(Ns), 'polynomials in (z, omega, s, h)')
t0 = time.time()
rr = subprocess.run(['taskset', '-c', '16-19', 'timeout', '1500', 'msolve', '-f', src, '-o', src + '.ans', '-t', '4', '-g', '1'],
                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
txt = ''.join(l for l in Path(src + '.ans').read_text().splitlines() if not l.startswith('#')) if Path(src + '.ans').exists() else ''
print('msolve rc', rr.returncode, 'sec', round(time.time() - t0, 1), 'answer', txt[:600])
