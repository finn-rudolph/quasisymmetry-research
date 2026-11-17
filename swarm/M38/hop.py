"""M38 hop: monotone basin hopping from the best local minima of search.py (intensification).
From a minimum p: perturb the 5-jet parameters (relative size amp), re-minimise with VP-LM, keep the result if lower.
Usage: sw run M38 hop.py --src runs/A2_w*.npz --top 6 --nhop 40 --amp 0.1 --seed 1 --out runs/hopA.npz
       [--beta .75 --gamma .25 --sig 0.1 --maxit 600 --proc 2 --tmax 3000]
"""
import gen  # noqa
import argparse, glob, os, time
import numpy as np


def worker(args):
    a, wid, starts = args
    from gen import Gen
    from solve import Solver
    from vp import VP
    G = Gen(10); sv = Solver(G, inv=(a.beta, a.gamma), sig=a.sig, amax=a.amax); vp = VP(sv, 10)
    rng = np.random.default_rng([a.seed, wid])
    out = []
    t_end = time.time() + a.tmax
    for (f0, p0, aref, tag) in starts:
        G.set_chart(aref if aref > 0 else None)
        p = np.array(p0, dtype=float)
        r = vp.lm(p[:vp.nlow], p[vp.nlow:], maxit=a.maxit, stall=80, stall_tol=1e-3, gtol=1e-6)
        p, f = r['p'], r['f']
        hist = [f]; nacc = 0
        for h in range(a.nhop):
            if time.time() > t_end:
                break
            # re-chart if needed
            an = abs(p[0]); ar = G.aref if G.aref is not None else 0.7
            if an > 1.5 * ar or an < ar / 1.5 or (G.aref is None and an > 1.2):
                X, _ = G.build(p); G.set_chart(float(an) if an > 1.2 else None); p = G.params_of(X, 9)
            q = p.copy()
            lo = q[:vp.nlow]
            amp = a.amp * float(np.exp(rng.uniform(np.log(0.2), np.log(2.0))))
            lo[0] *= np.exp(amp * rng.normal())
            sc = np.abs(lo[1:]) + np.median(np.abs(lo[1:]))
            lo[1:] += amp * sc * rng.normal(size=len(lo) - 1)
            try:
                r = vp.lm(lo, q[vp.nlow:], maxit=a.maxit, stall=80, stall_tol=1e-3, gtol=1e-6)
            except Exception:
                continue
            if r['f'] < f and np.all(np.isfinite(r['p'])):
                p, f = r['p'], r['f']; nacc += 1
            hist.append(f)
            if f < 1e-11:
                break
        X, _ = G.build(p); inv = G.invariants(X)
        print('w%d %s: f %.3e -> %.3e after %d hops (%d accepted) | a %.3f G0 %+.3f W0 %+.3g |H| %.2f |p| %.0f'
              % (wid, tag, f0, f, len(hist) - 1, nacc, inv['a'], inv['G0'], inv['W0'], inv['hnorm'], np.abs(p).max()), flush=True)
        out.append(dict(f0=f0, f=f, p=p, aref=(G.aref if G.aref is not None else 0.0), hist=hist, tag=tag))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', nargs='+'); ap.add_argument('--top', type=int, default=6); ap.add_argument('--nhop', type=int, default=40)
    ap.add_argument('--amp', type=float, default=0.1); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--out', default='')
    ap.add_argument('--beta', type=float, default=0.75); ap.add_argument('--gamma', type=float, default=0.25); ap.add_argument('--sig', type=float, default=0.1); ap.add_argument('--amax', type=float, default=4.0)
    ap.add_argument('--maxit', type=int, default=600); ap.add_argument('--proc', type=int, default=2); ap.add_argument('--tmax', type=float, default=1e9)
    ap.add_argument('--smin', type=float, default=0.12, help='only minima with relative strain above this (off the wall)')
    a = ap.parse_args()
    rows = []
    for fn in a.src:
        d = np.load(fn, allow_pickle=True)
        for i in range(len(d['f'])):
            if str(d['status'][i]) in ('locmin', 'stall', 'nostep', 'maxit') and np.isfinite(d['f'][i]) and float(d['sigma'][i]) > a.smin:
                rows.append((float(d['f'][i]), np.real(d['P'][i]), float(d['aref'][i]), '%s#%d' % (os.path.basename(fn), i)))
    rows.sort(key=lambda r: r[0])
    rows = rows[:a.top]
    print('%d start minima, f = %s' % (len(rows), ' '.join('%.2e' % r[0] for r in rows)), flush=True)
    parts = [rows[w::a.proc] for w in range(a.proc)]
    if a.proc > 1:
        import multiprocessing as mp
        with mp.Pool(a.proc) as pool:
            res = pool.map(worker, [(a, w, parts[w]) for w in range(a.proc)])
    else:
        res = [worker((a, 0, parts[0]))]
    out = [r for rr in res for r in rr]
    if a.out and out:
        np.savez_compressed(a.out, f0=np.array([r['f0'] for r in out]), f=np.array([r['f'] for r in out]), P=np.array([r['p'] for r in out]),
                            aref=np.array([r['aref'] for r in out]), tag=np.array([r['tag'] for r in out]),
                            hist=np.array([np.pad(r['hist'], (0, a.nhop + 1 - len(r['hist'])), constant_values=np.nan) for r in out]))
    print('best after hopping: %s' % ' '.join('%.2e' % r['f'] for r in sorted(out, key=lambda r: r['f'])))


if __name__ == '__main__':
    main()
