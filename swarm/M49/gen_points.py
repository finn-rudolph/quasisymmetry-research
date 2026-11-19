"""M49 generator, step G1: values of the 5-variable kernel basis K5 (lex order; 38 functionals Lam_s = lam_s o rho on
the 792 monomials of degree <= 7 in (sig, y1, y2, y3, y4) at O*(p)) at random parameter points modulo a prime P < 2^31.
usage: gen_points.py P seed npts name [nproc=1] [--line vh,vg,vs]
  --line: the points are p0 + t v with random t (test mode of the pipeline on a line; t is stored too).
writes runs/<name>.npz.out: P, pts (npts x 3 residues of h0, g0, s0), vals (npts x E uint32; E = the entries listed in
runs/k5lex_meta.json, in that order), stray (number of non-zero values outside those entries; must be 0),
chk (violations of the certificate conditions (b), (a), (n) of m49lib.check_k5 at the first 3 points; must be 0)."""
import sys, os, json, time, random
import numpy as np
from multiprocessing import Pool
import m49lib

argv = sys.argv[1:]
LINE = None
if '--line' in argv:
    i = argv.index('--line')
    LINE = tuple(int(x) for x in argv[i + 1].split(','))
    del argv[i:i + 2]
P = int(argv[0]); seed = int(argv[1]); npts = int(argv[2]); name = argv[3]
nproc = int(argv[4]) if len(argv) > 4 else 1
meta = json.load(open(os.path.join(m49lib.RUNS, 'k5lex_meta.json')))
keys = list(meta['entries'])
rows = np.array([int(k.split(',')[0]) for k in keys]); cols = np.array([int(k.split(',')[1]) for k in keys])
E = None


def work(arg):
    global E
    idx, (h, g, s) = arg
    if E is None:
        E = m49lib.Engine(p=P)
    K5, free, Phi = m49lib.k5_at(E, h, g, s, order='lex')
    vals = K5[rows, cols].astype(np.uint32)
    stray = int((K5 != 0).sum()) - int((vals != 0).sum())
    chk = m49lib.check_k5(E, K5, free, Phi) if idx < 3 else (0, 0, 0)
    return vals, stray, chk, [''.join(map(str, E.M3[f])) for f in free] == meta['free']


if __name__ == '__main__':
    from flint import fmpz
    assert fmpz(P).is_prime() and P < 2 ** 31
    t0 = time.time()
    rnd = random.Random(seed)
    ts = [rnd.randrange(1, P) for _ in range(npts)] if LINE else []
    pts = [m49lib.line_point(LINE, t, p=P) for t in ts] if LINE else [tuple(rnd.randrange(1, P) for _ in range(3)) for _ in range(npts)]
    with Pool(nproc) as pool:
        res = pool.map(work, list(enumerate(pts)), chunksize=16)
    vals = np.array([r[0] for r in res], dtype=np.uint32)
    stray = sum(r[1] for r in res)
    chk = [sum(r[2][i] for r in res) for i in range(3)]
    assert all(r[3] for r in res), 'free monomials differ from the meta file'
    with open(os.path.join(m49lib.RUNS, name + '.npz.out'), 'wb') as fh:
        np.savez(fh, P=P, pts=np.array(pts, dtype=np.int64), vals=vals, stray=stray, chk=np.array(chk),
                 t=np.array(ts, dtype=np.int64), v=np.array(LINE if LINE else [], dtype=np.int64))
    print('P = %d, seed %d: %d points, %d entries each; stray non-zero values %d; violations (b),(a),(n) at 3 points: %s; %.0fs'
          % (P, seed, npts, len(keys), stray, chk, time.time() - t0))
