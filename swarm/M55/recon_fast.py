# Last updated 2026-11-19 11:12 by M55 (Claude Opus 5.5)
"""Central step of L1CERT: from the per-prime reconstructions OUTDIR/pp_<P>.npz (pp_task.py) to the certificate over Q,
in the format of cert_line.recon (same content hash for the same certificate).  For large links (millions of
coefficients) where cert_line.recon (pure-Python CRT on Python lists) is too slow:
  - primes whose deg D is below the maximum are dropped (bad primes), as in cert_line.recon;
  - Chinese remaindering over all primes but the last by Garner's algorithm, vectorised in numpy (int64), then the
    integers assembled from two-prime blocks with Python integers in numpy object arrays;
  - rational reconstruction: D's coefficients by cert_line.ratrec_int, L = lcm of their denominators; every other
    coefficient x first as y = L x mod M (symmetric), accepted as y / L when |y| < M / 2^64 (a wrong acceptance needs a
    2^-63 coincidence and is caught by the check prime and the exact verification), otherwise by ratrec_int (and L is
    updated);
  - every coefficient is checked against the last prime.
Nothing here needs to be trusted: the certificate is checked exactly afterwards (cert_line.py verify, verify2).
usage: recon_fast.py SYS STRUCT OUTDIR CERT [--maxprimes K]"""
import sys, os, glob, json, time
from math import gcd, isqrt
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cert_line as cl

T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


argv = sys.argv[1:]
maxp = cl.opt(argv, '--maxprimes', 0, int)
sysf, structf, outdir, certf = argv[:4]
S, polys, st, piv_unk, ent, one, n = cl.load_struct(sysf, structf)
files = glob.glob(os.path.join(outdir, 'pp_*.npz'))
recs = []
for f in files:
    Z = np.load(f)
    recs.append(dict(P=int(Z['P']), D=[int(x) for x in Z['D']], cols=Z['cols'].astype(np.int64), C=Z['C']))
recs.sort(key=lambda r: cl.PRIMES.index(r['P']))
if maxp:
    recs = recs[:maxp]
assert len(recs) >= 3, 'need at least 3 primes'
dD = max(len(r['D']) - 1 for r in recs)
bad = [r['P'] for r in recs if len(r['D']) - 1 != dD]
recs = [r for r in recs if len(r['D']) - 1 == dD]
dN = max(r['C'].shape[0] - 1 for r in recs)
cols = np.unique(np.concatenate([r['cols'] for r in recs]))
log('%d primes (dropped, other deg D: %s); deg D = %d, numerator degree <= %d, non-zero unknowns %d' % (
    len(recs), bad, dD, dN, len(cols)))
pos = {c: a for a, c in enumerate(cols.tolist())}
K = len(recs)
nslot = (dD + 1) + (dN + 1) * len(cols)
R = np.zeros((K, nslot), dtype=np.int64)
for k, r in enumerate(recs):
    R[k, :dD + 1] = r['D']
    blk = np.zeros((dN + 1, len(cols)), dtype=np.int64)
    idx = np.array([pos[c] for c in r['cols'].tolist()], dtype=np.int64)
    blk[:r['C'].shape[0], idx] = r['C']
    R[k, dD + 1:] = blk.T.reshape(-1)                  # column-major: unknown a, coefficients k = 0..dN
    r['C'] = None
nz = np.nonzero(R.any(axis=0))[0]
nz = np.union1d(nz, np.arange(dD + 1))                  # D's slots always reconstructed (zeros included, as cert_line)
log('slots %d, non-zero at some prime %d' % (nslot, len(nz)))
Rn = R[:, nz]
del R
primes = [r['P'] for r in recs]
use, chk = primes[:-1], primes[-1]
Ku = len(use)
# ---- Garner: mixed-radix digits v_k, x = v_0 + p_0 (v_1 + p_1 (v_2 + ...))
V = np.zeros((Ku, len(nz)), dtype=np.int64)
V[0] = Rn[0] % use[0]
for k in range(1, Ku):
    pk = use[k]
    acc = V[k - 1].copy() % pk
    for j in range(k - 2, -1, -1):
        acc = (acc * (use[j] % pk) + V[j]) % pk
    prod = 1
    for j in range(k):
        prod = prod * use[j] % pk
    V[k] = (Rn[k] - acc) % pk * pow(prod, -1, pk) % pk
log('Garner digits over %d primes done' % Ku)
# ---- integers: two-digit blocks w = v_{2i} + p_{2i} v_{2i+1} (< 2^62), radix q_i = p_{2i} p_{2i+1}
blocks, radix = [], []
for k in range(0, Ku, 2):
    if k + 1 < Ku:
        blocks.append(V[k] + use[k] * V[k + 1]); radix.append(use[k] * use[k + 1])
    else:
        blocks.append(V[k].copy()); radix.append(use[k])
del V
X = np.array(blocks[-1].tolist(), dtype=object)
for b in range(len(blocks) - 2, -1, -1):
    X = X * radix[b] + np.array(blocks[b].tolist(), dtype=object)
M = 1
for p in use:
    M *= p
log('integers assembled: modulus %d bits' % M.bit_length())
# ---- rational reconstruction
half = M // 2
out = [None] * len(nz)
fail = 0
L = 1
for a in range(dD + 1):
    q = cl.ratrec_int(int(X[a]), M)
    if q is None:
        fail += 1
    else:
        out[a] = q
        L = L * q[1] // gcd(L, q[1])
thr = M >> 64
nfall = 0
Y = (X[dD + 1:] * L) % M
for a in range(dD + 1, len(nz)):
    y = int(Y[a - dD - 1])
    if y > half:
        y -= M
    if abs(y) < thr:
        g = gcd(abs(y), L)
        out[a] = (y // g, L // g)
        continue
    nfall += 1
    q = cl.ratrec_int(int(X[a]), M)
    if q is None:
        fail += 1
        continue
    out[a] = q
    if L % q[1]:
        # ORCH 19 Nov (memory fix, after OOM at 48 and 128 GB on order rev): enlarge the common denominator only
        # while it stays small; otherwise keep L and reconstruct further new denominators entry by entry (ratrec).
        # Identical output whenever L stays below the cap (e.g. M53's link: L 639 bits); the certificate is
        # verified exactly downstream in any case.
        Lnew = L * q[1] // gcd(L, q[1])
        if Lnew.bit_length() <= M.bit_length() // 4:
            L = Lnew
            Y = (X[dD + 1:] * L) % M                   # rare: a new denominator
log('rational reconstruction: %d by the common denominator (L %d bits), %d by ratrec, %d failed' % (
    len(nz) - (dD + 1) - nfall, L.bit_length(), nfall, fail))
# ---- check against the last prime
lastrow = Rn[-1]
bad_chk = 0
hb = 0
for a, q in enumerate(out):
    if q is None:
        continue
    if q[1] % chk == 0 or (q[0] * pow(q[1], -1, chk) - int(lastrow[a])) % chk != 0:
        bad_chk += 1
        out[a] = None
    else:
        hb = max(hb, abs(q[0]).bit_length() + q[1].bit_length())
fail += bad_chk
log('check at %d: %d mismatches; max bits(num)+bits(den) = %d' % (chk, bad_chk, hb))
if fail:
    print('RESULT: MORE PRIMES NEEDED (%d of %d coefficients not reconstructed or not checked)' % (fail, len(nz)))
    sys.exit(3)
# ---- certificate in cert_line.recon's format (all slots, zeros as 0/1)
full = {int(s): q for s, q in zip(nz.tolist(), out)}
Dq = ['%d/%d' % full[a] for a in range(dD + 1)]
cof = []
for a, c in enumerate(cols.tolist()):
    i, m = piv_unk[c]
    base = dD + 1 + a * (dN + 1)
    tp = [[k, '%d/%d' % full[base + k]] for k in range(dN + 1) if (base + k) in full and full[base + k][0] != 0]
    if tp:
        cof.append([i, list(m), tp])
cert = dict(system_sha256=st['system_sha256'], struct_order=st['order'], param=S['param'], vars=S['vars'],
            labels=[p['label'] for p in S['polys']], D=Dq, cofactors=cof, primes=primes,
            stats=dict(deg_D=dD, deg_num_max=dN, nonzero_unknowns=len(cof), coefficients=nslot, max_bits=hb,
                       modulus_bits=M.bit_length(), recon='recon_fast'))
cert['content_sha256'] = cl.content_hash(cert)
with open(certf, 'w') as f:
    json.dump(cert, f, separators=(',', ':'))
log('RESULT: certificate written: %s (%d bytes, content sha256 %s)' % (certf, os.path.getsize(certf),
                                                                       cert['content_sha256']))
