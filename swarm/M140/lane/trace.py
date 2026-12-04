"""M140: pseudo-arclength continuation along the real curve Z_3 (13 equations, 14 unknowns) from a found point.
Records D^2 k, D^3 k, |Da|, det of the cubic system, symmetric distance, |z| along the branch, both directions.
Usage: trace.py <runs json> <index among J=3 rows> [steps] [h0]
"""
import sys, json, time
import numpy as np
import zj

SYM = [1, 2, 5, 6, 10, 12]


def scaled(z, J):
    F, Jm = zj.jacobian(z[None, :], J)
    F, Jm = F[0], Jm[0]
    rn = np.linalg.norm(Jm, axis=1) + 1e-300
    return F / rn, Jm / rn[:, None]


def tangent(Js, prev=None):
    _, _, Vt = np.linalg.svd(Js)
    t = Vt[-1]
    if prev is not None and t @ prev < 0:
        t = -t
    return t


def correct(z, J, t, iters=12, tol=1e-12):
    for _ in range(iters):
        Fs, Js = scaled(z, J)
        r = np.linalg.norm(Fs)
        if not np.isfinite(r):
            return z, np.inf
        if r < tol:
            return z, r
        A = np.vstack([Js, t[None, :]])
        step = np.linalg.solve(A, -np.concatenate([Fs, [0.0]]))
        z = z + step
    Fs, Js = scaled(z, J)
    return z, np.linalg.norm(Fs)


def trace(z0, J=3, steps=300, h0=0.02, direction=1, log=None):
    z = z0.copy()
    Fs, Js = scaled(z, J)
    t = direction * tangent(Js)
    h = h0
    pts = []
    for n in range(steps):
        zp = z + h * t
        zc, r = correct(zp, J, t)
        if not np.isfinite(r) or r > 1e-10:
            h /= 2
            if h < 1e-6:
                print('  stop: corrector fails at h < 1e-6', flush=True)
                break
            continue
        z = zc
        Fs, Js = scaled(z, J)
        sv = np.linalg.svd(Js, compute_uv=False)
        t = tangent(Js, t)
        F, dg = zj.residuals(z[None, :], J, full=True)
        rec = dict(n=n, h=h, z=z.tolist(), D2k=float(dg['D2k'][0]), D3k=float(dg['D3k'][0]), k=float(dg['k'][0]),
                   hF=float(dg['hF'][0]), Da=float(dg['Da'][0]), det=float(dg['detA0'][0]),
                   sym=float(np.abs(z[SYM]).max()), norm=float(np.linalg.norm(z)), smin=float(sv[-1]))
        pts.append(rec)
        if n % 10 == 0:
            print('  n %3d h %.3f D2k %+.4e D3k %+.3e k %.3f hF %+.4f |Da| %.2e det %.1e sym %.2e |z| %.1f smin %.1e' % (
                n, h, rec['D2k'], rec['D3k'], rec['k'], rec['hF'], rec['Da'], rec['det'], rec['sym'], rec['norm'],
                rec['smin']), flush=True)
        if rec['norm'] > 200:
            print('  stop: |z| > 200', flush=True)
            break
        h = min(h * 1.3, 0.3)
    return pts


if __name__ == '__main__':
    rows = [r for r in json.load(open(sys.argv[1])) if r['J'] == 3]
    i = int(sys.argv[2])
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    h0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
    z0 = np.array(rows[i]['z'])
    out = {}
    for direction in (1, -1):
        print('branch from point %d, direction %+d, D2k at start %+.4e' % (i, direction, rows[i]['D2k']), flush=True)
        t0 = time.time()
        out[direction] = trace(z0, steps=steps, h0=h0, direction=direction)
        d2 = [p['D2k'] for p in out[direction]]
        print('  %d steps (%.0f s); D2k range [%.4e, %.4e]; sign changes %d' % (
            len(d2), time.time() - t0, min(d2) if d2 else np.nan, max(d2) if d2 else np.nan,
            int(np.sum(np.diff(np.sign(d2)) != 0)) if d2 else 0), flush=True)
    json.dump({str(k): v for k, v in out.items()},
              open(sys.argv[1].replace('.json', '_trace%d.json' % i), 'w'))
