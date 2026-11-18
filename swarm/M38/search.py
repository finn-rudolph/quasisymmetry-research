"""M38 search: multistart VP-LM for real (or complex) stage-Lq jets with |S(0)| = 1 at a generic point.
Objective: scale-invariant residuals  q_n / N^(n-2),  N = |W0|^(beta/3) |G0|^(gamma/2) |H|^(1-beta-gamma)   (solve.Solver).
Each start: random second jet (a log-normal, H ~ hs N(0,1), theta uniform, omega ~ N(0,1)), random kernel coordinates of
levels 3..5 (amp^(n-2) N(0,1)), linear levels 6..Lq-1 by projection; blocks of VP-LM with re-charting.
Output: npz with one row per start (status, f, iterations, invariants, final parameters in the structural chart
if a < 1.2, else QR chart at the final a: column 'aref').
Usage: sw run M38 search.py --n 200 --seed 1 --proc 4 --out runs/s1.npz [--beta .5 --gamma .5 --hs 1 --amp .5 --Lq 10
       --maxit 1500 --staged 0 --cplx 0 --alog 0.7]
"""
import argparse, os, sys, time
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'                 # before numpy: one BLAS thread per worker process
import numpy as np
# NOTE: --n is the number of starts PER WORKER; --tmax stops the workers from starting new runs after that many seconds.


def worker(args):
    a, wid = args
    from gen import Gen
    from solve import Solver
    from vp import VP
    G = Gen(a.Lq, cplx=bool(a.cplx)); sv0 = Solver(G); sv = Solver(G, inv=(a.beta, a.gamma), sig=a.sig, amax=a.amax, umb=a.umb)
    vp = VP(sv, a.Lq, Llin=min(6, a.Lq))
    vp9 = VP(sv, a.Lq - 1, Llin=min(6, a.Lq - 1)) if a.pre else None       # first phase: a jet of stage Lq - 1
    rng = np.random.default_rng([a.seed, wid])
    low = G.lev <= 5
    Xstar = None
    Vst = None
    ntry = ndrop = nhit = 0
    pst = None
    if a.plant:                              # planted zero: subtract F(p*) so that p* is an exact (regular) zero
        if a.plant.endswith('.json'):        # cluster/plants.json: plant number --pidx, given in its own chart
            import json
            pl = json.load(open(a.plant))['plants'][a.pidx]
            pst = np.array(pl['P']); G.set_chart(pl['aref'] if pl['aref'] > 0 else None)
            assert not (a.pdim and pl['aref'] > 0), 'a planted plane needs a plant in the structural chart (aref = 0)'
        else:
            pst = np.load(a.plant)
        Xstar, _ = G.build(pst)
        if a.pdim:                           # planted zero SET of dimension pdim (random affine plane through p*)
            prng = np.random.default_rng([a.pdim, a.pidx]) if a.plant.endswith('.json') else np.random.default_rng(a.pdim)
            sc = np.abs(pst[:vp.nlow]) + np.median(np.abs(pst[:vp.nlow]))
            Vst, _ = np.linalg.qr(sc[:, None] * prng.normal(size=(vp.nlow, a.pdim)))
            vp.plantA = (pst[:vp.nlow].copy(), Vst)
        else:
            vp.shiftF = sv.fun(pst, a.Lq, jac=False)[0]          # a function of the jet: the same in every chart
        Xsc = np.array([np.abs(Xstar[G.lev == n]).max() for n in range(1, 6)])[G.lev[low] - 1]
        pst_chart = G.aref
        G.set_chart(None)
    rows = []; nchunk = 0
    t_end = time.time() + a.tmax
    for k in range(a.n):
        if time.time() > t_end:
            break
        t0 = time.time()
        ntry += 1
        G.set_chart(None)
        hs = a.hs if a.hs > 0 else float(np.exp(rng.uniform(np.log(0.25), np.log(4.0))))
        amp = a.amp if a.amp > 0 else float(rng.uniform(0.25, 1.0))
        if a.staged:
            p, f, log, ok = sv0.staged(rng, a.staged, amp=amp, hs=hs, alog=a.alog, maxit=400, vp=0)
            if not ok:
                continue
            p = np.concatenate([p, np.zeros(G.npar(a.Lq - 1) - len(p), dtype=G.dt)])
        else:
            p2 = sv0.random_p2(rng, hs, a.alog)
            if a.umb:
                p2[1] = p2[0] * p2[3] / 2; p2[2] = 0
            p = np.concatenate([p2] + [sv0.rand_c(rng, n, amp) for n in range(3, min(6, a.Lq))]
                               + [np.zeros(G.npar(a.Lq - 1) - G.npar(min(5, a.Lq - 1)), dtype=G.dt)])
        if a.near and pst is not None:           # sanity mode: start next to the planted point (hits expected)
            G.set_chart(pst_chart)
            p = pst * (1 + a.near * rng.normal(size=len(pst)))
            if pst_chart is not None:
                Xn, _ = G.build(p); G.set_chart(None)
                if abs(p[0]) <= 1.2:
                    p = G.params_of(Xn, a.Lq - 1)
                else:
                    G.set_chart(float(abs(p[0]))); p = G.params_of(Xn, a.Lq - 1)
        a0 = abs(p[0])
        if a.pdim or (a.near and pst is not None):
            pass                                 # planted plane lives in the structural chart: no re-charting
        elif a0 > 1.2 or a.cplx:
            X, _ = G.build(p); G.set_chart(complex(p[0]) if a.cplx else float(a0)); p = G.params_of(X, a.Lq - 1)
        status = 'maxit'; it = 0; f = np.inf; f0 = None; mu = None; grel = np.inf; smin = 0.0
        if vp9 is not None:
            try:
                n9 = G.npar(a.Lq - 2)
                r9 = vp9.lm(p[:vp9.nlow], p[vp9.nlow:n9], maxit=400, stall=80, stall_tol=1e-3, gtol=a.gtol)
                if r9['f'] > 1e-8:
                    ndrop += 1; continue
                p = np.concatenate([r9['p'], np.zeros(len(p) - n9, dtype=G.dt)])
            except Exception:
                ndrop += 1; continue
        try:
            for b in range(max(1, a.maxit // a.block)):
                r = vp.lm(p[:vp.nlow], p[vp.nlow:], maxit=a.block, stall=a.stall, stall_tol=a.stall_tol, mu=mu, gtol=a.gtol)
                if f0 is None:
                    f0 = r['hist'][0]
                p = r['p']; it += r['it']; f = r['f']; status = r['status']; mu = r['mu']; grel = r['grel']; smin = r['smin']
                if status != 'maxit':
                    break
                an = abs(p[0]); ar = G.aref if G.aref is not None else 0.7
                if a.pdim:
                    pass
                elif a.cplx:
                    if abs(p[0] - ar) > 0.4 * abs(ar):
                        X, _ = G.build(p); G.set_chart(complex(p[0])); p = G.params_of(X, a.Lq - 1); mu = None
                elif an > 1.5 * ar or an < ar / 1.5:
                    X, _ = G.build(p)
                    G.set_chart(float(an) if an > 1.2 else None)
                    p = G.params_of(X, a.Lq - 1); mu = None
        except Exception as e:
            status = 'error'
        if not np.all(np.isfinite(p)):
            continue
        X, q = G.build(p)
        inv = G.invariants(X)
        if status == 'nostep' and grel < 1e-5:
            status = 'locmin'
        dstar = float(np.abs(X[low] - Xstar[low]).max()) if Xstar is not None else -1.0
        drel = float(np.max(np.abs(X[low] - Xstar[low]) / Xsc)) if Xstar is not None else -1.0   # level-wise relative
        if Vst is not None:                      # distance of the 5-jet parameters from the planted plane
            dl = p[:vp.nlow] - vp.plantA[0]
            dstar = float(np.linalg.norm(dl - Vst @ (Vst.T @ dl)))
            drel = dstar / float(np.linalg.norm(vp.plantA[0]))
        if Xstar is not None and f < 1e-9 and drel < 1e-4:
            status = 'hit'; nhit += 1
            print('w%d #%d HIT of the planted %s: f %.2e, relative distance %.1e, it %d' % (wid, k, 'plane' if Vst is not None else 'zero', f, drel, it), flush=True)
        gu = float(np.sqrt(2 + 2 * abs(inv['om']) ** 2 + 2 * abs(inv['a'] * inv['H11'] + inv['H13']) ** 2 + 2 * abs(inv['a'] * inv['H12'] + inv['H23']) ** 2))
        qn = [float(np.linalg.norm(sv0.w[n] * q[n - 4])) for n in range(4, a.Lq + 1)]
        # unnormalised relative check: max |q_n| / max |X_(n-1)| (a zero must have this at round-off)
        qrel = max(float(np.abs(q[n - 4]).max() / max(np.abs(X[G.lev == n - 1]).max(), 1e-300)) for n in range(4, a.Lq + 1))
        if status == 'zero' and qrel > 1e-8:
            status = 'fake0'
        rows.append(dict(status=status, f=f, f0=f0, it=it, t=time.time() - t0, a=inv['a'], G0=inv['G0'], W0=inv['W0'],
                         H=inv['hnorm'], Q=abs(inv['Q']), grel=grel, smin=smin, dstar=dstar, drel=drel, qrel=qrel, sigma=np.sqrt(2) / gu, x5=X[low], s=inv['s'], t_=inv['t'], om=inv['om'], H13=inv['H13'], H23=inv['H23'],
                         pmax=float(np.abs(p).max()), aref=(abs(G.aref) if G.aref is not None else 0.0), arefc=(complex(G.aref) if G.aref is not None else 0j), p=p, qn=qn, hs=hs, amp=amp, wid=wid, k=k))
        if a.chunk and a.out and len(rows) >= a.chunk:
            save(a.out.replace('.npz', '_w%d_%03d.npz' % (wid, nchunk)), rows, a); rows = []; nchunk += 1
        if a.verbose:
            print('w%d #%d %s it %d f %.2e | a %.3f G0 %+.3f W0 %+.3g |H| %.2f |Q| %.2f sig %.3f |p| %.0f (%.1f s)'
                  % (wid, k, status, it, f, abs(inv['a']), np.real(inv['G0']), np.real(inv['W0']), inv['hnorm'], abs(inv['Q']), np.sqrt(2) / gu, np.abs(p).max(),
                     time.time() - t0), flush=True)
    print('worker %d: starts tried %d, dropped in the stage-%d phase %d, rows %d%s'
          % (wid, ntry, a.Lq - 1, ndrop, ntry - ndrop, (', hits of the planted set %d' % nhit) if a.plant else ''), flush=True)
    if a.chunk and a.out:
        if rows:
            save(a.out.replace('.npz', '_w%d_%03d.npz' % (wid, nchunk)), rows, a)
        return []
    return rows


def save(fn, rows, a):
    keys = [k for k in rows[0] if k not in ('p', 'qn', 'status', 'x5')]
    np.savez_compressed(fn, status=np.array([r['status'] for r in rows]), P=np.array([r['p'] for r in rows]),
                        qn=np.array([r['qn'] for r in rows]), X5=np.array([r['x5'] for r in rows]),
                        args=str(vars(a)), **{k: np.array([r[k] for r in rows]) for k in keys})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=20); ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--proc', type=int, default=4); ap.add_argument('--out', default='')
    ap.add_argument('--beta', type=float, default=0.5); ap.add_argument('--gamma', type=float, default=0.5)
    ap.add_argument('--hs', type=float, default=1.0); ap.add_argument('--amp', type=float, default=0.5)
    ap.add_argument('--alog', type=float, default=0.7)
    ap.add_argument('--Lq', type=int, default=10); ap.add_argument('--maxit', type=int, default=1500)
    ap.add_argument('--block', type=int, default=300); ap.add_argument('--stall', type=int, default=80)
    ap.add_argument('--stall_tol', type=float, default=1e-3)
    ap.add_argument('--staged', type=int, default=0); ap.add_argument('--cplx', type=int, default=0)
    ap.add_argument('--verbose', type=int, default=0); ap.add_argument('--tmax', type=float, default=1e9)
    ap.add_argument('--gtol', type=float, default=1e-6); ap.add_argument('--plant', default='')
    ap.add_argument('--chunk', type=int, default=0); ap.add_argument('--sig', type=float, default=0.0); ap.add_argument('--amax', type=float, default=0.0); ap.add_argument('--umb', type=float, default=0.0); ap.add_argument('--pre', type=int, default=0); ap.add_argument('--pdim', type=int, default=0)
    ap.add_argument('--pidx', type=int, default=0); ap.add_argument('--near', type=float, default=0.0)
    a = ap.parse_args()
    rc = int(os.environ.get('SLURM_RESTART_COUNT', '0') or 0)   # ORCH 17 Nov: a requeued (preempted) cluster job
    if rc > 0 and a.near == 0:                                    # gets NEW starts and keeps the earlier chunk files
        a.seed += 1000003 * rc
        if a.out:
            a.out = a.out.replace('.npz', '_r%d.npz' % rc)
        print('SLURM restart %d: seed %d, out %s' % (rc, a.seed, a.out), flush=True)
    t0 = time.time()
    if a.proc > 1:
        import multiprocessing as mp
        with mp.Pool(a.proc) as pool:
            res = pool.map(worker, [(a, w) for w in range(a.proc)])
    else:
        res = [worker((a, 0))]
    rows = [r for rr in res for r in rr]
    if a.chunk:
        print('chunked run finished in %.0f s' % (time.time() - t0)); return
    st = np.array([r['status'] for r in rows]); f = np.array([r['f'] for r in rows])
    print('%d runs in %.0f s; status: %s' % (len(rows), time.time() - t0, {str(s): int((st == s).sum()) for s in np.unique(st)}))
    if a.plant:
        ds = np.array([r['dstar'] for r in rows])
        print('planted zero: %d runs with f < 1e-9, of these %d hits (status hit: relative distance < 1e-4)' % ((f < 1e-9).sum(), (st == 'hit').sum()))
    if len(rows):
        o = np.argsort(f)
        print('smallest f: ' + ' '.join('%.2e' % f[i] for i in o[:10]))
        for i in o[:8]:
            r = rows[i]
            print('   f %.3e %s it %d | a %.3f G0 %+.3f W0 %+.3g |H| %.2f |Q| %.2f om %+.2f |p| %.0f'
                  % (r['f'], r['status'], r['it'], abs(r['a']), np.real(r['G0']), np.real(r['W0']), r['H'], r['Q'], np.real(r['om']), r['pmax']))
    if a.out:
        save(a.out, rows, a)


if __name__ == '__main__':
    main()
