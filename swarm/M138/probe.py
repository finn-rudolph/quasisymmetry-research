"""M138: X69's pure-degree probe (swarm/X69/brief/probe_core.py, M120's dense probe dixon_abcd.c in probe mode) with
the space K_D written out and read.  The construction of the Macaulay matrix, the parity split and the call of
dixon_abcd are probe_core.py's, line for line; added: (1) --work DIR for the binary and the temporary files (default
$X69_WORK, else /tmp); (2) --json FILE: K_D's reduced echelon basis over the target monomials (all parities probed);
(3) --lin A:B,C:D,..: membership in K_D of every product L1^a1 L2^a2 .. kappa^m of the linear forms Li = A t + B u
(for the plane 3:1:5:2:7:4: h0 = 3t+u, g0 = 5t+2u, s0 = 7t+4u), i.e. the restriction of a universal certificate form
h0^a g0^b s0^c kappa^m; (4) the gcd of K_D's basis and its factors, and the factors of each basis element (if few).
usage: probe.py CORE.pkl D [--w name=w,...] [--maxgb 2.5] [--sizes] [--threads 1] [--s32] [--parity both|0|1]
                [--work DIR] [--json FILE] [--lin 3:1,5:2,7:4]
"""
import sys, os, pickle, argparse, array, subprocess, time, json, itertools
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'M120' / 'lane'))
import maccert  # noqa
maccert.BITS = 7          # exponents up to 127 (kappa and the parameters reach D)
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('D', type=int)
ap.add_argument('--w', default='s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1,v=1')
ap.add_argument('--maxgb', type=float, default=2.5); ap.add_argument('--sizes', action='store_true')
ap.add_argument('--threads', type=int, default=1); ap.add_argument('--s32', action='store_true')
ap.add_argument('--parity', default='both'); ap.add_argument('--work', default=None)
ap.add_argument('--json', default=None); ap.add_argument('--lin', default=None)
ap.add_argument('--cols', default=None)   # PREFIX: pivot columns to PREFIX_p<parity>.txt for maccert --cols (as luprobe.py)
a = ap.parse_args()
t0 = time.time()
def say(m): print('[%6.0f s] %s' % (time.time() - t0, m), flush=True)
C = pickle.load(open(a.core, 'rb'))
P = C['p']; names0 = C['names']; params = C['params']
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
names = list(names0) + ['k']
w = [W[x] for x in names0] + [1]
n = len(names)
gens = []
for poly in C['polys']:
    ds = {e: sum(x * y for x, y in zip(e, w)) for e in poly}
    top = max(ds.values())
    gens.append({tuple(e) + (top - ds[e],): c % P for e, c in poly.items() if c % P})
red = []
for g in gens:
    ex = list(g); e0 = ex[0]
    for e in ex[1:]:
        v = 0
        for x, y in zip(e, e0):
            v = (v << 1) | ((x - y) & 1)
        for b in red:
            v = min(v, v ^ b)
        if v:
            red.append(v); red.sort(reverse=True)
odd = [0] * n
nullv = []
for cand in range(1, 1 << n):
    if all(bin(cand & b).count('1') % 2 == 0 for b in red):
        nullv.append(cand)
        if len(nullv) > 4: break
if nullv:
    c = nullv[0]
    odd = [(c >> (n - 1 - i)) & 1 for i in range(n)]
say('variables %s, weights %s, %d generators, prime %d; Z/2 gradings found %d; odd %s' % (names, w, len(gens), P, len(nullv), [x for x, o in zip(names, odd) if o]))
par = [x for x in ('t', 'u', 'v') if x in names] + ['k']
pidx = [names.index(x) for x in par]
work = Path(a.work or os.environ.get('X69_WORK', '/tmp')); work.mkdir(parents=True, exist_ok=True)
exe = work / 'dixon_abcd_x69'
if not exe.exists():
    subprocess.run(['cc', '-O3', '-march=native', '-fopenmp', str(Path(__file__).resolve().parents[1] / 'M120' / 'lane' / 'dixon_abcd.c'), '-o', str(exe)], check=True)
D = a.D
pieces = (0, 1) if (nullv and a.parity == 'both') else ((int(a.parity),) if nullv else (0,))
allfound = []
KD = {}          # parity -> (target exponent tuples over par, reduced basis rows)
for parity in pieces:
    cols = maccert.monomials(w, odd, D, parity) if nullv else maccert.monomials(w, [0] * n, D, 0)
    tgt = []
    for m in cols:
        e = maccert.unpack(m, n)
        if all(e[i] == 0 for i in range(n) if i not in pidx):
            tgt.append(m)
    tset = set(tgt)
    order = sorted((m for m in cols if m not in tset), key=lambda m: maccert.lead_key(m, n)) + tgt
    cpos = {m: i for i, m in enumerate(order)}
    rows, row = maccert.rows_of(names, w, odd if nullv else [0] * n, gens, D, parity if nullv else 0)
    piv = {}
    for i in range(len(rows)):
        lead = min(cpos[m] for m, c in row(i))
        if lead not in piv:
            piv[lead] = i
    nr, nc = len(rows) - len(piv), len(order) - len(piv)
    gb = (4 if a.s32 else 8) * nr * nc / 2**30
    say('D %d parity %d: %d rows, %d columns (%d target), %d triangular pivot rows; dense block %d x %d = %.2f GB' % (D, parity, len(rows), len(order), len(tgt), len(piv), nr, nc, gb))
    if a.sizes or gb > a.maxgb:
        if gb > a.maxgb: say('  over %.1f GB: not run' % a.maxgb)
        continue
    data = array.array('q')
    for i in range(len(rows)):
        ent = [(cpos[m], c) for m, c in row(i)]
        data.append(len(ent))
        for j, c in ent:
            data.append(j); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
    pl = sorted(piv.items())
    ntg = len(tgt)
    tri_k = []
    for lead, i in pl:
        if lead >= len(order) - ntg:
            v = [0] * ntg
            for m, c in row(i):
                v[cpos[m] - (len(order) - ntg)] = c % P
            tri_k.append(v)
    del cpos, piv
    fin, fout = work / ('m138_probe_D%d_p%d.in' % (D, parity)), work / ('m138_probe_D%d_p%d.out' % (D, parity))
    with open(fin, 'wb') as fh:
        array.array('q', [len(rows), len(order), len(pl), P, 1, 0, 1]).tofile(fh)
        array.array('q', [x for pr in pl for x in pr]).tofile(fh)
        data.tofile(fh)
    del data, rows, pl
    say('input written: %s (%.2f GB)' % (fin, fin.stat().st_size / 2**30))
    env = dict(os.environ)
    if a.s32: env['ABCD_S32'] = '1'
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(a.threads), 'probe', str(ntg)], stdout=subprocess.PIPE, text=True, env=env)
    last = ''
    for ln in proc.stdout:
        last = ln.strip()
        if last.startswith(('READ', 'SCHUR', 'PROBE pivot')) and ('pivot' not in last or last.split()[2].endswith('0000')):
            say('  dixon: ' + last)
    if proc.wait() != 0 or not last.startswith('PROBE rank'):
        say('probe failed: %s' % last); sys.exit(3)
    say('  dixon: ' + last)
    with open(fout, 'rb') as fh:
        head = array.array('q'); head.fromfile(fh, 4)
        rank, r1, rank2, nk = head
        pc = array.array('q'); pc.fromfile(fh, rank)
        kk = array.array('q'); kk.fromfile(fh, nk * ntg)
    fin.unlink(); fout.unlink()
    if a.cols:
        fc = Path('%s_p%d.txt' % (a.cols, parity))
        fc.write_text("\n".join(",".join(map(str, maccert.unpack(order[j], n))) for j in sorted(pc)) + "\n")
        say('pivot columns (maccert --cols) written to %s' % fc)
    M = tri_k + [list(kk[i * ntg:(i + 1) * ntg]) for i in range(nk)]
    redm, pcs = [], []
    for v in M:
        for rv, c in zip(redm, pcs):
            if v[c]:
                f = v[c]; v = [(x - f * y) % P for x, y in zip(v, rv)]
        c = next((j for j, x in enumerate(v) if x), None)
        if c is None: continue
        inv = pow(v[c], -1, P); v = [x * inv % P for x in v]
        redm = [[(x - rv[c] * y) % P for x, y in zip(rv, v)] if rv[c] else rv for rv in redm]
        redm.append(v); pcs.append(c)
    def txt(m):
        e = maccert.unpack(m, n)
        return '*'.join('%s^%d' % (names[i], e[i]) for i in pidx if e[i]) or '1'
    inside = [txt(tgt[c]) for v, c in zip(redm, pcs) if sum(1 for x in v if x) == 1]
    say('RESULT D %d parity %d: %d monomials, dim I_D = %d (triangular %d); K_D dimension %d of %d target monomials; pure monomials in I_D: %s' % (D, parity, len(order), rank, r1, len(redm), ntg, ', '.join(inside) or 'none'))
    allfound += inside
    KD[parity] = ([[maccert.unpack(m, n)[i] for i in pidx] for m in tgt], redm)
dims = {p_: len(KD[p_][1]) for p_ in KD}
say('DONE D %d: K_D dimensions by parity %s; pure monomials %s' % (D, dims, allfound or 'none'))
if a.json:
    json.dump({'core': a.core, 'D': D, 'prime': P, 'params': par, 'weights': dict(zip(names, w)),
               'K_D': {str(p_): {'targets': KD[p_][0], 'basis': KD[p_][1]} for p_ in KD}}, open(a.json, 'w'))
    say('K_D written to %s' % a.json)
if not any(dims.values()):
    sys.exit(0)
# --- reading K_D: products of linear forms, gcd, factors ---------------------------------------------------------
import numpy as np
from flint import nmod_mpoly_ctx
R = nmod_mpoly_ctx.get(par, P, 'degrevlex')
gR = R.gens()
polys = []
for p_ in KD:
    T, B = KD[p_]
    for v in B:
        polys.append(R.from_dict({tuple(e): x for e, x in zip(T, v) if x}))
g = polys[0]
for f in polys[1:]:
    g = g.gcd(f)
say('gcd of the %d basis forms: degree %d, factors %s' % (len(polys), g.total_degree(), [(str(f), e) for f, e in g.factor()[1]]))
if len(polys) <= 40:
    for f in polys:
        fac = f.factor()[1]
        say('  basis form (%d terms): factors %s' % (len(f), [(str(q) if q.total_degree() <= 2 else 'deg %d (%d terms)' % (q.total_degree(), len(q)), e) for q, e in fac]))
if a.lin:
    L = [tuple(int(x) for x in s.split(':')) for s in a.lin.split(',')]
    assert par[:2] == ['t', 'u'] and len(par) == 3
    Lf = [A_ * gR[0] + B_ * gR[1] for A_, B_ in L]
    for p_ in KD:
        T, B = KD[p_]
        if not B:
            continue
        idx = {tuple(e): j for j, e in enumerate(T)}
        # annihilator of K_D (orthogonal complement in the target space) mod P
        Bm = np.array(B, dtype=np.int64) % P
        pc_ = [next(j for j, x in enumerate(r) if x) for r in B]       # reduced echelon: pivot columns
        free = [j for j in range(len(T)) if j not in set(pc_)]
        # v in K_D iff v[free] - sum_r v[pc_r] * B[r][free] == 0
        hits = []
        for m in range(D, -1, -1):
            for ex in itertools.product(range(D - m + 1), repeat=len(L)):
                if sum(ex) != D - m:
                    continue
                f = gR[2] ** m
                for q, e in zip(Lf, ex):
                    if e: f *= q ** e
                d = f.to_dict()
                if any(tuple(e) not in idx for e in d):
                    continue          # other parity
                v = np.zeros(len(T), dtype=np.int64)
                for e, x in d.items():
                    v[idx[tuple(e)]] = int(x)
                res = (v[free] - (v[pc_] @ Bm[:, free]) % P) % P
                if not res.any():
                    hits.append((ex, m))
        say('parity %d: products L^a kappa^m in K_D: %d; %s' % (p_, len(hits), ', '.join('(%s) k^%d' % (','.join(map(str, ex)), m) for ex, m in hits[:60])))
