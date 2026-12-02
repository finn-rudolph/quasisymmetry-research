"""X69 brief first test: M120's pure-degree probe (luprobe.py's construction, dixon_abcd.c in probe mode) applied to
a core60 pickle (mod p): is a monomial mu(kappa, params) in the degree-D piece I_D of the kappa-homogenised ideal?
Adapter only: generators come from the pickle (14 unknowns + parameters t = g0, u = s0 on the plane h0 = 0), homogenised
with kappa (weight 1) to their top weighted degree; columns = all monomials of weighted degree D (one Z/2 parity at a
time, if the homogenised system has a grading), target columns last = monomials in (kappa, params); mult = 1.
Prints dim I_D, K_D = {forms phi(kappa, params): phi in I_D} and the monomials in it.
usage: probe_core.py CORE.pkl D [--w name=w,...] [--maxgb 2.5] [--sizes] [--threads 1] [--s32]
"""
import sys, os, pickle, argparse, array, subprocess, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'M120' / 'lane'))
import maccert  # noqa
maccert.BITS = 7          # exponents up to 127 (kappa and the parameters reach D)
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('D', type=int)
ap.add_argument('--w', default='s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1,v=1')
ap.add_argument('--maxgb', type=float, default=2.5); ap.add_argument('--sizes', action='store_true')
ap.add_argument('--threads', type=int, default=1); ap.add_argument('--s32', action='store_true')
ap.add_argument('--parity', default='both')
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
# Z/2 grading of the homogenised system (exponent differences mod 2)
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
# null space mod 2: brute force over 2^n is too big for n=17? n=17 -> 131072, fine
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
exe = Path(os.environ.get('X69_WORK', '/tmp')) / 'dixon_abcd_x69'
if not exe.exists():
    subprocess.run(['cc', '-O3', '-march=native', '-fopenmp', str(Path(__file__).resolve().parents[2] / 'M120' / 'lane' / 'dixon_abcd.c'), '-o', str(exe)], check=True)
D = a.D
pieces = (0, 1) if (nullv and a.parity == 'both') else ((int(a.parity),) if nullv else (0,))
allfound = []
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
    work = Path(os.environ.get('X69_WORK', '/tmp'))
    fin, fout = work / ('x69_probe_p%d.in' % parity), work / ('x69_probe_p%d.out' % parity)
    with open(fin, 'wb') as fh:
        array.array('q', [len(rows), len(order), len(pl), P, 1, 0, 1]).tofile(fh)
        array.array('q', [x for pr in pl for x in pr]).tofile(fh)
        data.tofile(fh)
    del data
    env = dict(os.environ)
    if a.s32: env['ABCD_S32'] = '1'
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(a.threads), 'probe', str(ntg)], stdout=subprocess.PIPE, text=True, env=env)
    last = ''
    for ln in proc.stdout:
        last = ln.strip()
    if proc.wait() != 0 or not last.startswith('PROBE rank'):
        say('probe failed: %s' % last); sys.exit(3)
    with open(fout, 'rb') as fh:
        head = array.array('q'); head.fromfile(fh, 4)
        rank, r1, rank2, nk = head
        pc = array.array('q'); pc.fromfile(fh, rank)
        kk = array.array('q'); kk.fromfile(fh, nk * ntg)
    fin.unlink(); fout.unlink()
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
say('DONE D %d: pure monomials %s' % (D, allfound or 'none'))
