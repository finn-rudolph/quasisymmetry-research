"""route 4: structure of the W-line variety on an exceptional slice (a h^2 = k (r - h)).
Build the stage-L model with all levels kept, compute the reduced GB (msolve mod p), pick random points of the
variety (when the GB is triangular/linear in its leading variables), reconstruct chi and u as polynomials mod p and
report: the lowest degree at which the Taylor series of G = B.grad F (and of W) is non-zero, the strain at the base
point, and the residuals of the witness equations (sanity).
Usage: swarm/sw run M22 swarm/M22/wline_family.py <stage> a,h,k,r,t <prime> [npoints]"""
import sys, subprocess, random, json, re
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel
from model import constant_eliminate
from wline_model import chi_coeffs, dyG_series
from line_model import poly_str, write_ms
from flint import nmod_mpoly_ctx

L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3])
npts = int(sys.argv[4]) if len(sys.argv) > 4 else 3
M = InvariantModel(L, pars, prime=prime)
C = M.ctx; names = list(M.names)
for lev in range(3, L + 1):
    M.step(lev, False)
    M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
    M.eqs, M.X, _ = constant_eliminate(M.eqs, M.X, C, [], [], [])
eqs = [e for e in M.eqs if e]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
vs = [names[j] for j in active][::-1]
src = 'swarm/M22/runs/wfam_tmp.ms'
write_ms(src, vs, prime, [poly_str(e, names) for e in eqs])
subprocess.run(['taskset', '-c', '12-15', 'timeout', '200', 'msolve', '-f', src, '-o', src + '.out', '-t', '4', '-g', '2'],
               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
body = ''.join(l for l in Path(src + '.out').read_text().splitlines() if not l.startswith('#')).strip()
Path(src).unlink(); Path(src + '.out').unlink()
polys = [q.strip() for q in body.lstrip('[').rstrip(':').rstrip(']').split(',') if q.strip()]
print('stage', L, 'pars', pars, 'active', vs[::-1], 'GB elements', len(polys))
if polys == ['1']:
    print('UNIT ideal: no jets'); sys.exit()


def parse(q):
    """msolve polynomial string -> list of (coeff, {var: exp})"""
    out = []
    for term in q.replace('-', '+-').split('+'):
        if not term:
            continue
        fs = term.split('*'); c = 1; mon = {}
        for f in fs:
            if re.fullmatch(r'-?\d+', f):
                c = c * int(f) % prime
            else:
                v, e = f.split('^'); mon[v] = int(e)
        out.append((c, mon))
    return out


gb = [parse(q) for q in polys]
lin = []
for q, terms in zip(polys, gb):
    lead = terms[0]
    print('   GB:', q[:160])
    lin.append((lead, terms))
ok_linear = all(sum(l[1].values()) == 1 for l, _ in lin)
print('GB leading terms all linear:', ok_linear)
if not ok_linear:
    sys.exit()
lead_vars = [list(l[1])[0] for l, _ in lin]
rng = random.Random(7)
P3 = nmod_mpoly_ctx.get(['x', 'y', 'z'], prime, 'degrevlex')
x, y, z = P3.gens()


def trunc(f, n):
    return P3.from_dict({m: c for m, c in f.to_dict().items() if sum(m) <= n})


for trial in range(npts):
    val = {n: rng.randrange(1, prime) for n in names}
    # solve leading variables (GB is reduced: other leading variables do not occur in the tails)
    for (lc, lmon), terms in lin:
        v = list(lmon)[0]; s = 0
        for c, mon in terms[1:]:
            t = c
            for w, e in mon.items():
                t = t * pow(val[w], e, prime) % prime
            s = (s + t) % prime
        val[v] = (-s) * pow(lc, -1, prime) % prime
    point = [val[n] for n in names]
    assert all(int(e(*point)) == 0 for e in eqs), 'point not on the variety'
    Xv = [int(f(*point)) if f else 0 for f in M.X]
    S = M.S; R = S.R

    class Num:                      # minimal stand-in so chi_coeffs can be reused with numbers
        pass
    N = Num(); N.S = S; N.X = [P3.constant(v) for v in Xv]; N.ctx = P3; N.scalar = M.scalar
    chi = chi_coeffs(N, L)
    chip = P3.constant(0)
    for m, c in chi.items():
        chip += c * x**m[0] * y**m[1] * z**m[2]
    u = [P3.constant(0)] * 3
    for j, col in enumerate(S.cols):
        if col[0] == 'u' and Xv[j]:
            m = R.mons[col[3]]
            u[col[2]] = u[col[2]] + Xv[j] * x**m[0] * y**m[1] * z**m[2]
    X3 = (x, y, z)
    B = [chip.derivative(i) for i in range(3)]
    F = trunc(sum((b * b for b in B), P3.constant(0)), L - 1)
    G = trunc(sum((B[i] * F.derivative(i) for i in range(3)), P3.constant(0)), L - 2)
    dF = [F.derivative(i) for i in range(3)]; dG = [G.derivative(i) for i in range(3)]
    W = trunc(dF[0] * (dG[1] * B[2] - dG[2] * B[1]) - dF[1] * (dG[0] * B[2] - dG[2] * B[0])
              + dF[2] * (dG[0] * B[1] - dG[1] * B[0]), L - 3)
    uB = trunc(sum((u[i] * B[i] for i in range(3)), P3.constant(0)), L - 1)
    divu = trunc(sum((u[i].derivative(i) for i in range(3)), P3.constant(0)), L - 2)
    lap = sum((chip.derivative(i).derivative(i) for i in range(3)), P3.constant(0))

    def lowdeg(f):
        return min((sum(m) for m in f.to_dict()), default=None)

    def maxzero(f, cap):
        ld = lowdeg(f)
        return cap if ld is None else ld - 1
    strain = (int(u[0].derivative(1)(0, 0, 0)) + int(u[1].derivative(0)(0, 0, 0))) % prime
    print(f'point {trial}: lap chi = 0: {not lap}; u.B - 1 lowest degree: {lowdeg(uB - 1)} (exact through {L-1});'
          f' div u lowest: {lowdeg(divu)}; 2*strain S_xy(0) = {strain};'
          f' G vanishes through degree {maxzero(G, L-2)} (computed to {L-2}); W through {maxzero(W, L-3)} (to {L-3})')
