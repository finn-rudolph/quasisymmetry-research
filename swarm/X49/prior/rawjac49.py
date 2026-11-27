"""X49 prior-art check: the raw model-J system along its residue sheet at the (h, s) corner (g1 a unit), mod 65521.
Last updated 2026-11-27 12:06 by the prior-art check of X49 (Claude Opus 5.5)

usage: swarm/sw run X49 swarm/X49/prior/rawjac49.py [npoints]
rawcorner49.py found the raw residues at h = s = 0 (g1 a unit) to be the affine-linear sheet L: k3v0 = c g1, the
15 unknowns k3v1 k3v3 k4v1 k4v2 k4v4 k5v1 k5v2 k5v4 k6v1 k6v2 k6v5 k7v1 k7v2 k7v5 k8v6 zero, and g1, k4v0, k5v0, k6v0,
k7v0, k8v0, k8v1 free (k8v0, k8v1 occur only with a factor h or s). Here: j48.build_raw(10, 'sym', 'sym', p); at random points of L, the rank of the Jacobian of all raw
rows in the 18 normal coordinates (h, s, k3v0 - c g1 and the 15), and which normal directions the kernel contains.
Rank 18 would make L itself the raw zero set near the point; rank 17 with a kernel that has ds = 0 says that, to
first order, the zero set is a smooth germ with s cut out (the s = 0 family when it passes through L).
CLAIM level, random points only (a symbolic minor ideal on L would be needed for a statement).
"""
import os, sys, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M48'))
import j48
from flint import nmod_mat

p = 65521
npts = int(sys.argv[1]) if len(sys.argv) > 1 else 3
t0 = time.time()
C, names, eqs, par_idx, info = j48.build_raw(10, 'sym', 'sym', p, quiet=True)
print('raw (h, s symbolic): %d eqs, %d terms, %.0f s' % (len(eqs), sum(len(e) for e in eqs), time.time() - t0), flush=True)
ix = {n: i for i, n in enumerate(names)}
zero15 = 'k3v1 k3v3 k4v1 k4v2 k4v4 k5v1 k5v2 k5v4 k6v1 k6v2 k6v5 k7v1 k7v2 k7v5 k8v6'.split()
free = 'g1 k4v0 k5v0 k6v0 k7v0 k8v0 k8v1'.split()
c = (-60061) % p                                  # k3v0 + 60061 g1 = 0 on L (rawcorner.txt)
normal = ['h', 's', 'k3v0'] + zero15
for n in names:
    if n not in normal + free and any(m[ix[n]] for e in eqs for m in e.monoms()):
        print('WARNING: unknown %s neither normal nor free' % n)
rng = random.Random(49)
for t in range(npts):
    val = {n: rng.randrange(1, p) for n in free}
    pt = [0] * len(names)
    for n, v in val.items():
        pt[ix[n]] = v
    pt[ix['k3v0']] = c * val['g1'] % p
    J = []
    bad = 0
    for e in eqs:
        r0 = 0
        row = [0] * len(normal)
        for m, cc in zip(e.monoms(), e.coeffs()):
            cc = int(cc) % p
            # value and first derivatives at pt
            nz = [j for j, a in enumerate(m) if a]
            val0 = cc
            for j in nz:
                val0 = val0 * pow(pt[j], m[j], p) % p
            r0 = (r0 + val0) % p
            for k, n in enumerate(normal):
                j = ix[n]
                if m[j] == 0:
                    continue
                d = cc * m[j] % p
                for jj in nz:
                    e_ = m[jj] - (1 if jj == j else 0)
                    if e_:
                        d = d * pow(pt[jj], e_, p) % p
                    elif jj != j and pt[jj] == 0:
                        pass
                # zero coordinates kill the term unless their exponent is used up
                ok = all(pt[jj] != 0 or (m[jj] - (1 if jj == j else 0)) == 0 for jj in nz)
                if ok:
                    row[k] = (row[k] + d) % p
        if r0:
            bad += 1
        J.append(row)
    M = nmod_mat(len(J), len(normal), [x for r in J for x in r], p)
    rk = M.rank()
    # which single normal coordinates are NOT in the row space's 'pivot' sense: rank drop when that column is removed
    drop = []
    for k, n in enumerate(normal):
        cols = [kk for kk in range(len(normal)) if kk != k]
        Mk = nmod_mat(len(J), len(cols), [r[kk] for r in J for kk in cols], p)
        if Mk.rank() == rk:
            drop.append(n)
    K = M.nullspace()[0]
    kv = [[int(K[i, j]) for i in range(len(normal))] for j in range(K.ncols())]
    kv = [v for v in kv if any(v)]
    print('  kernel vectors (h, s components): %s' % [(v[0], v[1]) for v in kv])
    print('point %d: residual nonzero rows %d (0 = on L); Jacobian rank %d of %d normal coordinates; columns not needed '
          'for the rank (kernel meets them): %s' % (t, bad, rk, len(normal), drop), flush=True)
print('done %.0f s' % (time.time() - t0))
