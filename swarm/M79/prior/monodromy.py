"""M79 prior-art check: numerical monodromy of the projection E_T -> h-line, from M65's certified real E_T jet.

Tracks the square system of etsys.py (M70's kernel form) along random triangle loops 1 -> p1 -> p2 -> 1 in the complex
h-plane (adaptive RK4 predictor, Newton corrector with a contraction test against path jumping), classifies each
endpoint (same as its start / another known point / new / failed) and keeps the known set of the fibre over h = 1.
Capture-recapture: if loop endpoints were uniform on the D_h points of the fibre (of the component through the start),
an endpoint that moved lands on another known point with probability (k - 1)/(D_h - 1); the estimate is
D_h - 1 ~ sum (k_i - 1) / hits. Loops prefer nearby sheets, so this estimate is biased low.
usage: monodromy.py TMP START.npy OUT.jsonl minutes [workers] [seed]
"""
import sys, os, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from etsys import ETSystem

S = None


def init(tmp):
    global S
    S = ETSystem(tmp)


def wnorm(v, X):
    return np.max(np.abs(v) / np.maximum(np.abs(X), 1.0))


def lsolve(JX, b, X=None, want_cond=False):
    c = np.ones(JX.shape[1]) if X is None else np.maximum(np.abs(X), 1.0)
    A = JX * c[None, :]
    r = np.max(np.abs(A), axis=1)
    A = A / r[:, None]
    x = c * np.linalg.solve(A, b / r)
    if want_cond:
        return x, np.linalg.cond(A)
    return x


def newton(X, h, its=3, tol=1e-9):
    """Newton with a tolerance raised to the float64 noise floor (1e-15 x condition of the scaled Jacobian), capped at
    1e-6; returns (X, first update, converged, effective tolerance)"""
    d1 = None
    for k in range(its):
        F, JX, _ = S.F(X, h)
        dX, cnd = lsolve(JX, -F, X, want_cond=True)
        te = min(max(tol, 1e-15 * cnd), 1e-6)
        nd = wnorm(dX, X)
        X = X + dX
        if d1 is None:
            d1 = nd
        elif nd > 0.25 * prev and nd > te:
            return X, d1, False, te
        prev = nd
        if nd < te:
            return X, d1, True, te
    return X, d1, prev < te, te


def segment(X, ha, hb, maxsteps=6000):
    dh = hb - ha
    tau, dt = 0.0, 0.05
    steps = 0
    while tau < 1.0:
        if steps > maxsteps or dt < 1e-10 or not np.all(np.isfinite(X)) or np.max(np.abs(X)) > 1e9:
            return None, steps
        dt = min(dt, 1.0 - tau)

        def tang(Y, t):
            _, JX, Fh = S.F(Y, ha + t * dh)
            return lsolve(JX, -Fh * dh, Y)
        try:
            k1 = tang(X, tau)
            k2 = tang(X + 0.5 * dt * k1, tau + 0.5 * dt)
            k3 = tang(X + 0.5 * dt * k2, tau + 0.5 * dt)
            k4 = tang(X + dt * k3, tau + dt)
            Xp = X + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Xc, d1, ok, te = newton(Xp, ha + (tau + dt) * dh)
        except np.linalg.LinAlgError:
            ok, d1, te = False, 1.0, 1e-6
        steps += 1
        if ok and d1 < 1e-4:
            X = Xc
            tau += dt
            if d1 < max(1e-5, 10 * te):
                dt *= 1.6
        else:
            dt *= 0.5
    return X, steps


def loop(args):
    X0, verts, tag = args
    X = X0.copy()
    t0 = time.time()
    nst = 0
    for ha, hb in zip(verts[:-1], verts[1:]):
        X, st = segment(X, ha, hb)
        nst += st
        if X is None:
            return dict(tag=tag, ok=False, steps=nst, time=time.time() - t0)
    X, d1, ok, te = newton(X, verts[-1], its=4, tol=1e-9)
    F, _, _, sc = S.F(X, verts[-1], need_abs=True)
    res = float(np.max(np.abs(F) / sc))
    return dict(tag=tag, ok=bool(res < 1e-12), newton_ok=bool(ok), X=X, steps=nst, time=time.time() - t0, res=res)


def main():
    tmp, start, out, minutes = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    rng = np.random.default_rng(seed)
    X0 = np.load(start)
    h0 = 1.0 + 0j
    known = [X0]
    stats = dict(tracks=0, fail=0, stay=0, hit=0, new=0, sumk=0)
    fo = open(out, 'w')
    t0 = time.time()
    tagc = 0

    def find(X):
        for i, Y in enumerate(known):
            if wnorm(X - Y, Y) < 1e-6:
                return i
        return -1
    with Pool(workers, initializer=init, initargs=(tmp,)) as pool:
        while time.time() - t0 < 60 * minutes:
            tasks = []
            for _ in range(2 * workers):
                i = int(rng.integers(len(known)))
                verts = [h0]
                for _ in range(2):
                    r = np.exp(rng.uniform(np.log(0.2), np.log(2.0)))
                    verts.append(1.0 + r * np.exp(2j * np.pi * rng.uniform()))
                verts.append(h0)
                tasks.append((known[i], verts, (tagc, i, [complex(v) for v in verts])))
                tagc += 1
            for r in pool.imap_unordered(loop, tasks):
                stats['tracks'] += 1
                tag, i, verts = r['tag']
                rec = dict(tag=tag, start=i, steps=r['steps'], time=round(r['time'], 2),
                           verts=[[v.real, v.imag] for v in verts])
                if not r['ok'] or r.get('res', 1) > 1e-10:
                    stats['fail'] += 1
                    rec['cls'] = 'fail'
                    rec['res'] = r.get('res')
                else:
                    j = find(r['X'])
                    if j == i:
                        stats['stay'] += 1; rec['cls'] = 'stay'
                    else:
                        stats['sumk'] += len(known) - 1
                        if j >= 0:
                            stats['hit'] += 1; rec['cls'] = 'hit'; rec['end'] = j
                        else:
                            known.append(r['X']); stats['new'] += 1; rec['cls'] = 'new'; rec['end'] = len(known) - 1
                            rec['gs'] = [[complex(r['X'][9]).real, complex(r['X'][9]).imag],
                                         [complex(r['X'][10]).real, complex(r['X'][10]).imag]]
                fo.write(json.dumps(rec) + '\n'); fo.flush()
            est = (stats['sumk'] / stats['hit'] + 1) if stats['hit'] else float('inf')
            print('%6.1f min: tracks %d (fail %d, stay %d, hit %d, new %d), known %d, capture-recapture D_h ~ %s' % (
                (time.time() - t0) / 60, stats['tracks'], stats['fail'], stats['stay'], stats['hit'], stats['new'],
                len(known), '%.0f' % est if np.isfinite(est) else 'inf (no hit)'), flush=True)
    np.save(out.replace('.jsonl', '_known.npy'), np.array(known))
    print('final', json.dumps(stats))


if __name__ == '__main__':
    main()
