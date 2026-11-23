"""Referee of M79: independent re-tracking of M79's discovery edges, in M56's raw 56 x 56 system 'ET' (ref_et56.py),
with my own tracker (RK4 predictor on the Davidenko equation, Newton corrector, tight step control), not M79's
kernel form, evaluator or tracker.

An edge of an M79 run: point K[parent] --loop l (loops.json of the run, a polygon in the h-plane based at h = 1)-->
K[child] (known_meta.json: origin 'loop').  I track K[parent] (lifted to the 56-system) along the same polygon and
compare the endpoint (polished at h = 1) with K[child] in the coordinates (e3_1, e3_2, e3_3, e4_2, e4_4, g, s);
if it lands elsewhere, I look it up in the union.  Chains: the whole parent chain of a point back to M65's jet,
re-tracked forward from the jet (conjugation steps by conjugation).

Step control: RK4 predictor (4 tangent solves); Newton corrector at the new h with column scaling (scale max(|z|, 1));
accept when the first scaled Newton update is <= max(TOL, 30 NF) (TOL = 1e-6; NF = max(1e-9, 4e-15 cond), the float64
noise floor of the scaled update; M79 used 1e-4 target, 1e-3 cap), the second is <= max(0.05 times the first, NF),
and the corrected residual is at the noise floor; step factor min(2, 0.8 (TOL / d1)^(1/5)).  A
segment whose step collapses (below 1e-10) re-chooses the column set I at the last accepted point and goes on (a
singularity of C_I is not one of E_T); if that does not help, the segment is replaced by M79's detour (midpoint
displaced by +-0.25 i (b - a)), up to depth 2.
usage: ref_track.py edges NEDGES SEED WORKERS OUT.jsonl  |  ref_track.py chain RUNDIR INDEX OUT.jsonl
"""
import sys, os, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ref_et56 import Model56, Fast56

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SCR = os.path.join(ROOT, 'swarm', 'M79', 'scratch')
RUNS = ['bfs_t1', 'bfsB', 'bfsC', 'bfsD', 'bfsE', 'cl/bfs_s11', 'cl/bfs_s12', 'cl/bfs_s13', 'cl/bfs_s14']
CORE_IDX = [0, 1, 2, 3, 4, 9, 10]
M = None


def init():
    global M
    if M is None:
        import warnings
        warnings.simplefilter('ignore')
        M = Model56(evencore=os.path.join(SCR, 'tmp', 'evencore_q.pkl'))
        M.system = Fast56(M).system      # same system, faster (ref_et56.selftest_fast)


def to56(X, h=1.0):
    y = M.lift(X, h)
    I, _, _ = M.choose_I(y, h, X[9], X[10])
    w = M.init_w(y, h, X[9], X[10], I)
    z = np.concatenate([y, w, [X[9], X[10]]])
    z, res, last, cond = M.newton64(z, h, I, its=6)
    return z, I, res


def to7(z):
    ycore = [M.U.index(i) for i in M.core]
    return np.array([z[k] for k in ycore] + [z[54], z[55]])


class Tracker:
    def __init__(self, tol=1e-6, contr=0.05, dtmin=1e-10, maxsteps=6000):
        self.tol, self.contr, self.dtmin, self.maxsteps = tol, contr, dtmin, maxsteps
        self.steps = 0; self.evals = 0

    def tangent(self, z, h, dh, I):
        R, J, Rh = M.system(z, h, I, need_h=True)
        self.evals += 1
        cs = np.maximum(np.abs(z), 1.0)
        d = np.linalg.solve(J * cs[None, :], -Rh * dh)
        return d * cs, R, J

    def correct(self, z, h, I):
        """Newton at h: returns z, the scaled updates, the final relative residual and the noise floor
        NF = max(1e-9, 4e-15 cond) of the scaled Newton update (float64; cond of the scaled Jacobian)"""
        ds = []
        nf = 1e-9
        for it in range(4):
            R, J, sc = M.system(z, h, I, need_scale=True)
            self.evals += 1
            cs = np.maximum(np.abs(z), 1.0)
            A = (J * cs[None, :]) / sc[:, None]
            if it == 0:
                try:
                    nf = max(1e-9, 4e-15 * np.linalg.cond(A))
                except np.linalg.LinAlgError:
                    return z, [np.inf], np.inf, nf
            d = np.linalg.solve(A, -R / sc)
            ds.append(float(np.max(np.abs(d))))
            z = z + d * cs
            if it == 0 and ds[0] > max(self.tol, 30 * nf):
                return z, ds, np.inf, nf
            if ds[-1] <= nf or (it >= 1 and ds[-1] > self.contr * ds[-2]):
                break
        R, J, sc = M.system(z, h, I, need_scale=True)
        self.evals += 1
        return z, ds, float(np.max(np.abs(R) / sc)), nf

    def segment(self, z, a, b, I, log=None):
        """track from h = a to h = b; when the step size collapses, re-choose the column set I at the last accepted
        point (a singularity of the column choice is not one of E_T) and go on, at most 6 times per segment"""
        dh = b - a
        t, dt = 0.0, 0.02
        k1, _, _ = self.tangent(z, a, dh, I)
        nst = 0
        rechoose = 0
        while t < 1.0:
            dt = min(dt, 1.0 - t)
            if dt < self.dtmin or not np.all(np.isfinite(z)):
                if rechoose >= 6:
                    return None, I
                h = a + t * dh
                I2, _, _ = M.choose_I(z[:28], h, z[54], z[55])
                if I2 == I:
                    return None, I
                w2 = M.init_w(z[:28], h, z[54], z[55], I2)
                z2 = np.concatenate([z[:28], w2, z[54:]])
                z2, r2, _, _ = M.newton64(z2, h, I2, its=4)
                if not (r2 < 1e-10 and np.max(np.abs((z2 - z)[:28]) / np.maximum(np.abs(z[:28]), 1)) < 1e-6):
                    return None, I
                I, z, dt = I2, z2, 1e-4
                rechoose += 1
                if log is not None:
                    log.append('reI@%.3f' % t)
                k1, _, _ = self.tangent(z, h, dh, I)
                continue
            if nst > self.maxsteps or np.max(np.abs(z)) > 1e14:
                return None, I
            nst += 1
            h2, h1 = a + (t + dt / 2) * dh, a + (t + dt) * dh
            k2, _, _ = self.tangent(z + dt / 2 * k1, h2, dh, I)
            k3, _, _ = self.tangent(z + dt / 2 * k2, h2, dh, I)
            k4, _, _ = self.tangent(z + dt * k3, h1, dh, I)
            zp = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            zc, ds, res, nf = self.correct(zp, h1, I)
            tl = max(self.tol, 30 * nf)       # the predictor tolerance, never below the float64 noise floor
            ok = (ds[0] <= tl and (len(ds) == 1 or ds[1] <= max(self.contr * ds[0], nf))
                  and ds[-1] <= 10 * nf and res < 1e-10 and np.all(np.isfinite(zc)))
            if not ok:
                dt *= 0.5
                continue
            z = zc; t += dt; self.steps += 1
            dt *= min(2.0, 0.8 * (tl / max(ds[0], nf)) ** 0.2)
            k1, _, _ = self.tangent(z, a + t * dh, dh, I)
        return z, I

    def path(self, z, verts, I, depth=0, log=None):
        for a, b in zip(verts[:-1], verts[1:]):
            zn, In = self.segment(z, a, b, I, log)
            if zn is None and depth < 2:
                m = (a + b) / 2; n = 1j * (b - a)
                for sg in (1, -1):
                    zn = self.path(z, [a, m + sg * 0.25 * n, b], I, depth + 1, log)
                    if zn is not None:
                        if log is not None:
                            log.append('detour%+d@%d' % (sg, depth))
                        break
                In = None
            if zn is None:
                return None
            z = zn
            if In is not None:
                I = In
            else:
                I, _, _ = M.choose_I(z[:28], b, z[54], z[55])
                w2 = M.init_w(z[:28], b, z[54], z[55], I)
                z = np.concatenate([z[:28], w2, z[54:]])
                z, _, _, _ = M.newton64(z, b, I, its=4)
        return z


def detour_variants(verts):
    """the polygons M79's track_path can have run instead of verts: one edge replaced by its detour through the
    midpoint displaced by +-0.25 i (b - a), and one sub-edge of that detour replaced again (depth 2)"""
    out = []
    for e in range(len(verts) - 1):
        a, b = verts[e], verts[e + 1]
        m = (a + b) / 2; n = 1j * (b - a)
        for sg in (1, -1):
            sub = [a, m + sg * 0.25 * n, b]
            out.append(('edge %d detour %+d' % (e, sg), verts[:e] + sub + verts[e + 2:]))
            for e2 in range(2):
                a2, b2 = sub[e2], sub[e2 + 1]
                m2 = (a2 + b2) / 2; n2 = 1j * (b2 - a2)
                for sg2 in (1, -1):
                    sub2 = sub[:e2 + 1] + [m2 + sg2 * 0.25 * n2] + sub[e2 + 1:]
                    out.append(('edge %d detour %+d, sub-edge %d detour %+d' % (e, sg, e2, sg2),
                                verts[:e] + sub2 + verts[e + 2:]))
    return out


BFS = None


def explain_with_m79(Xp, Xc, verts):
    """which detour variant takes Xp to Xc under M79's own tracker (kernel form, no further detours)"""
    global BFS
    if BFS is None:
        sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79'))
        import bfs
        bfs.init(os.path.join(SCR, 'tmp'))
        BFS = bfs
    from trk import ylift
    for name, vv in detour_variants(verts):
        Y = BFS.track_path(BFS.T, ylift(Xp), vv, depth=2)
        if Y is None:
            continue
        ok, Yp, _ = BFS.verify(Y)
        d = float(np.max(np.abs(Yp[:11][CORE_IDX] - Xc[CORE_IDX]) / np.maximum(np.abs(Xc[CORE_IDX]), 1.0)))
        if ok and d < 1e-6:
            return name, vv
    return None, None


def loops_of(run):
    L = json.load(open(os.path.join(SCR, run, 'loops.json')))
    return [[complex(*v) for v in lp] for lp in L['loops']]


def track_edge(args):
    init()
    run, parent, loop, child, Xp, Xc = args
    t0 = time.time()
    verts = loops_of(run)[loop]
    z, I, res0 = to56(Xp, 1.0)
    T = Tracker()
    log = []
    zf = T.path(z, verts, I, 0, log)
    out = dict(run=run, parent=parent, loop=loop, child=child, start_res=res0, notes=log)
    if zf is None:
        out.update(cls='fail')
    else:
        I1, _, _ = M.choose_I(zf[:28], 1.0, zf[54], zf[55])
        w1 = M.init_w(zf[:28], 1.0, zf[54], zf[55], I1)
        zf = np.concatenate([zf[:28], w1, zf[54:]])
        zf, res, last, cond = M.newton64(zf, 1.0, I1, its=6)
        e7 = to7(zf)
        d_child = float(np.max(np.abs(e7 - Xc[CORE_IDX]) / np.maximum(np.abs(Xc[CORE_IDX]), 1.0)))
        d_parent = float(np.max(np.abs(e7 - Xp[CORE_IDX]) / np.maximum(np.abs(Xp[CORE_IDX]), 1.0)))
        out.update(res=res, cond=cond, d_child=d_child, d_parent=d_parent, end=[[x.real, x.imag] for x in e7],
                   cls='same' if d_child < 1e-6 else ('stay' if d_parent < 1e-6 else 'other'))
    out.update(steps=T.steps, evals=T.evals, time=time.time() - t0)
    return out


def sample_edges(n, seed):
    rng = np.random.default_rng(seed)
    pool = []
    for run in RUNS:
        meta = json.load(open(os.path.join(SCR, run, 'known_meta.json')))
        K = np.load(os.path.join(SCR, run, 'known.npy'))
        det = {}
        fe = os.path.join(SCR, run, 'edges.jsonl')
        if os.path.exists(fe):
            for line in open(fe):
                r = json.loads(line)
                if r.get('cls') == 'new':
                    det[r['j']] = r.get('det', 0)
        for k, m in enumerate(meta[:len(K)]):
            if m['origin'] == 'loop' and not np.any(K[k] == 0) and not np.any(K[m['parent']] == 0):
                pool.append((run, m['parent'], m['loop'], k, det.get(k)))
    pick = rng.choice(len(pool), n, replace=False)
    out = []
    for p in pick:
        run, par, lp, ch, dt = pool[p]
        K = np.load(os.path.join(SCR, run, 'known.npy'), mmap_mode='r')
        out.append((run, int(par), int(lp), int(ch), np.array(K[par]), np.array(K[ch]), dt))
    return out, len(pool)


def main():
    mode = sys.argv[1]
    if mode == 'edges':
        n, seed, workers, outp = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        edges, npool = sample_edges(n, seed)
        print('# ref_track edges: %d of %d loop edges (seed %d), %d workers; %s' % (
            n, npool, seed, workers, time.strftime('%Y-%m-%d %H:%M')), flush=True)
        from concurrent.futures import ProcessPoolExecutor
        fo = open(outp, 'a')
        cnt = {}
        with ProcessPoolExecutor(max_workers=workers) as ex:
            futs = [(e, ex.submit(track_edge, e[:6])) for e in edges]
            for e, f in futs:
                o = f.result()
                o['M79_detours'] = e[6]
                cnt[o['cls']] = cnt.get(o['cls'], 0) + 1
                fo.write(json.dumps(o) + '\n'); fo.flush()
                print('%-11s parent %6d loop %2d child %6d (M79 detours %s): %-5s d_child %s steps %d (%.0fs) %s' % (
                    o['run'], o['parent'], o['loop'], o['child'], e[6], o['cls'],
                    '%.1e' % o['d_child'] if 'd_child' in o else '-', o['steps'], o['time'], ' '.join(o['notes'])),
                      flush=True)
        print('summary:', json.dumps(cnt), flush=True)
    elif mode == 'chain':
        run, idx, outp = sys.argv[2], int(sys.argv[3]), sys.argv[4]
        init()
        meta = json.load(open(os.path.join(SCR, run, 'known_meta.json')))
        K = np.load(os.path.join(SCR, run, 'known.npy'))
        loops = loops_of(run)
        chain = []
        k = idx
        while meta[k]['origin'] != 'start':
            chain.append(k); k = meta[k]['parent']
        chain.append(k)
        chain = chain[::-1]
        print('# ref_track chain %s %d: %s; %s' % (run, idx, ' -> '.join(
            '%d%s' % (c, '' if meta[c]['origin'] == 'start' else ('(c)' if meta[c]['origin'] == 'conj' else
                                                                    '(l%d)' % meta[c]['loop'])) for c in chain),
            time.strftime('%Y-%m-%d %H:%M')), flush=True)
        X0 = np.load(os.path.join(SCR, 'tmp', 'start_ET1.npy'))
        z, I, _ = to56(X0, 1.0)
        res = []
        t0 = time.time()
        for c in chain[1:]:
            m = meta[c]
            if m['origin'] == 'conj':
                z = np.conj(z)
                note = 'conj'
            else:
                T = Tracker(); log = []
                I, _, _ = M.choose_I(z[:28], 1.0, z[54], z[55])
                w = M.init_w(z[:28], 1.0, z[54], z[55], I)
                z = np.concatenate([z[:28], w, z[54:]])
                z = T.path(z, loops[m['loop']], I, 0, log)
                note = 'loop %d, %d steps %s' % (m['loop'], T.steps, ' '.join(log))
            if z is None:
                d, r = float('inf'), float('nan')
                note += ': my tracker fails on the straight polygon'
            else:
                I1, _, _ = M.choose_I(z[:28], 1.0, z[54], z[55])
                w1 = M.init_w(z[:28], 1.0, z[54], z[55], I1)
                z = np.concatenate([z[:28], w1, z[54:]])
                z, r, _, cond = M.newton64(z, 1.0, I1, its=6)
                d = float(np.max(np.abs(to7(z) - K[c][CORE_IDX]) / np.maximum(np.abs(K[c][CORE_IDX]), 1.0)))
            print('  -> %6d (%s): distance to M79\'s stored point %.1e, residual %.1e (%.0fs)' % (
                c, note, d, r, time.time() - t0), flush=True)
            res.append(dict(k=c, note=note, d=d, res=r))
            if d > 1e-6:
                # the cluster runs do not record detours: find the variant M79's tracker takes to the stored point,
                # then re-track that variant with my tracker
                name, vv = explain_with_m79(K[chain[chain.index(c) - 1]], K[c], loops[m['loop']])
                if name is None:
                    print('  chain leaves M79\'s path here; no detour variant of M79\'s tracker reaches the stored '
                          'point', flush=True)
                    break
                zp, Ip, _ = to56(K[chain[chain.index(c) - 1]], 1.0)
                T = Tracker(); log = []
                z = T.path(zp, vv, Ip, 2, log)
                if z is None:
                    print('  M79\'s variant "%s" reaches the stored point; my tracker fails on it' % name, flush=True)
                    break
                I1, _, _ = M.choose_I(z[:28], 1.0, z[54], z[55])
                w1 = M.init_w(z[:28], 1.0, z[54], z[55], I1)
                z = np.concatenate([z[:28], w1, z[54:]])
                z, r, _, cond = M.newton64(z, 1.0, I1, its=6)
                d = float(np.max(np.abs(to7(z) - K[c][CORE_IDX]) / np.maximum(np.abs(K[c][CORE_IDX]), 1.0)))
                print('     straight polygon lands elsewhere; M79\'s tracker reaches the stored point by "%s"; my '
                      'tracker on that polygon: distance %.1e (%d steps)' % (name, d, T.steps), flush=True)
                res[-1]['variant'] = name; res[-1]['d_variant'] = d
                if d > 1e-6:
                    break
                # continue the chain from the stored point (my endpoint equals it to d)
        with open(outp, 'a') as fo:
            fo.write(json.dumps(dict(run=run, idx=idx, chain=chain, steps=res)) + '\n')


if __name__ == '__main__':
    main()
