"""M278. Closure test along Gamma_3 (numerical, float64).

Gamma_3: F_s(A,v,y) = G_s(A,v,y) = 0, y = W^2 (polynomials printed in curve.txt, regenerated here from conic_solve).
Pseudo-arclength continuation in X = (log(A-1), v, log y) from seed points of curve_points.json, both directions.
Along the curve: j2, pp, bC and the half-turn data of X151 periodic.md: z = Y(pi/2).(n0 x n1) (W times the
separation of the two extremal normal lines) and the angle between n0 = U(0) and n1 = -V(pi/2).
Sign changes of z are refined by bisection along the continuation chord; printed with the angle / pi there.
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun")
import numpy as np
import sympy as s
import conic_solve as CSV

A, v, W, y = s.symbols('A v W y')


def setup():
    f, out = CSV.main([1])
    F = s.expand(s.together(out[('Q3', -2, 0)]).as_numer_denom()[0].subs(W, s.sqrt(y))/y)
    G = s.expand(s.together(out[('Q4', -2, 0)]).as_numer_denom()[0].subs(W, s.sqrt(y))/y)
    fn = s.lambdify((A, v, y), [F, G], 'numpy')
    jac = s.lambdify((A, v, y), [[s.diff(e, t) for t in (A, v, y)] for e in (F, G)], 'numpy')
    prof = {k: s.lambdify((A, v, W), CSV.expr(f, f.sub[k]).subs(s.Symbol('c03'), 0), 'numpy') for k in ('j2', 'pp', 'bC', 'pp2')}
    return fn, jac, prof


def frames(Av, vv, Wv, steps=24000):
    """Batch RK4 of X158 sharpness (1) over arrays of points. Returns z, cos(angle), |Y|."""
    Av, vv, Wv = map(np.atleast_1d, (Av, vv, Wv))
    a, b = np.sqrt((Av + 1)/2), np.sqrt((Av - 1)/2)
    c, d = (a + b)/Wv, (a - b)/Wv
    n = len(Av)
    Fm = np.zeros((n, 4, 3)); Fm[:, 0, 0] = Fm[:, 1, 1] = Fm[:, 2, 2] = 1.0
    def rhs(t, Fm):
        T, U, V = Fm[:, 0], Fm[:, 1], Fm[:, 2]
        ct, st = np.cos(t), np.sin(t)
        out = np.empty_like(Fm)
        out[:, 0] = (c*ct)[:, None]*U - (d*st)[:, None]*V
        out[:, 1] = -(c*ct)[:, None]*T + vv[:, None]*V
        out[:, 2] = (d*st)[:, None]*T - vv[:, None]*U
        out[:, 3] = T
        return out
    h = (np.pi/2)/steps
    t = 0.0
    for _ in range(steps):
        k1 = rhs(t, Fm); k2 = rhs(t + h/2, Fm + h/2*k1); k3 = rhs(t + h/2, Fm + h/2*k2); k4 = rhs(t + h, Fm + h*k3)
        Fm = Fm + h/6*(k1 + 2*k2 + 2*k3 + k4); t += h
    n0 = np.array([0.0, 1.0, 0.0]); n1 = -Fm[:, 2]; Y = Fm[:, 3]
    z = np.einsum('ij,ij->i', Y, np.cross(n0[None, :], n1))
    return z, n1[:, 1], np.linalg.norm(Y, axis=1)


def toX(Av, vv, yy):
    return np.array([np.log(Av - 1), vv, np.log(yy)])


def fromX(X):
    return 1 + np.exp(X[0]), X[1], np.exp(X[2])


def continuation(fn, jac, seed, direction, ds=0.02, nmax=4000, lim=(-9.0, 7.0)):
    def Fx(X):
        Av, vv, yy = fromX(X)
        val = np.array(fn(Av, vv, yy), dtype=float)
        J = np.array(jac(Av, vv, yy), dtype=float)*np.array([Av - 1, 1.0, yy])[None, :]
        sc = np.linalg.norm(J, axis=1)
        return val/sc, J/sc[:, None]
    X = toX(*seed)
    for _ in range(30):
        val, J = Fx(X)
        X = X - np.linalg.lstsq(J, val, rcond=None)[0]
    val, J = Fx(X)
    tan = np.linalg.svd(J)[2][-1]*direction
    pts = [X.copy()]
    for _ in range(nmax):
        Xp = X + ds*tan
        ok = False
        for _ in range(25):
            val, J = Fx(Xp)
            M = np.vstack([J, tan[None, :]])
            rhs = np.concatenate([val, [tan @ (Xp - X) - ds]])
            dX = np.linalg.solve(M, rhs)
            Xp = Xp - dX
            if np.linalg.norm(dX) < 1e-12:
                ok = True
                break
        if not ok:
            print('   corrector failed at', fromX(X)); break
        val, J = Fx(Xp)
        t2 = np.linalg.svd(J)[2][-1]
        if t2 @ tan < 0: t2 = -t2
        X, tan = Xp, t2
        pts.append(X.copy())
        if not (lim[0] < X[0] < lim[1]) or abs(X[1]) > 400 or not (-30 < X[2] < 6):
            break
    return np.array(pts)


def main():
    fn, jac, prof = setup()
    pts = json.load(open('swarm/M278/review/rerun/curve_points.json'))
    seeds = {'alpha (v<0 at large A; reaches A->1 with large W)': min(pts, key=lambda r: abs(r['A'] - 2.12) + abs(r['v'] + 0.6465)),
             'beta (through X158 point j2=0 and the particular point bC=0)': min(pts, key=lambda r: abs(r['A'] - 2.26) + abs(r['v'] - 1.19))}
    allrows = {}
    for name, sd in seeds.items():
        seed = (sd['A'], sd['v'], sd['W']**2)
        segs = [continuation(fn, jac, seed, +1), continuation(fn, jac, seed, -1)]
        X = np.vstack([segs[1][::-1], segs[0][1:]])
        Av, vv, yy = 1 + np.exp(X[:, 0]), X[:, 1], np.exp(X[:, 2])
        Wv = np.sqrt(yy)
        z, cs, nY = frames(Av, vv, Wv)
        j2 = prof['j2'](Av, vv, Wv); ppv = prof['pp'](Av, vv, Wv); bC = prof['bC'](Av, vv, Wv)
        print(f"component {name}: {len(X)} points, A in [{Av.min():.6g}, {Av.max():.6g}], W in [{Wv.min():.4g}, {Wv.max():.4g}], "
              f"ends: (A,v,W)=({Av[0]:.5g},{vv[0]:.5g},{Wv[0]:.5g}) and ({Av[-1]:.5g},{vv[-1]:.5g},{Wv[-1]:.5g})")
        for label, arr in (('j2', j2), ('pp', ppv), ('bC', bC)):
            idx = np.where(np.sign(arr[:-1])*np.sign(arr[1:]) < 0)[0]
            for i in idx:
                print(f"   zero of {label} near A={Av[i]:.6f} v={vv[i]:.6f} W={Wv[i]:.6f}  (j2={j2[i]:.4g}, pp={ppv[i]:.4g}, bC={bC[i]:.4g})")
        idx = np.where(np.sign(z[:-1])*np.sign(z[1:]) < 0)[0]
        print(f"   sign changes of z (meeting points of the two normal lines): {len(idx)}")
        meet = []
        for i in idx:
            lo, hi = X[i].copy(), X[i + 1].copy()
            zlo = z[i]
            for _ in range(40):
                mid = (lo + hi)/2
                for _ in range(8):       # Newton back to the curve in the plane normal to the chord
                    Am, vm, ym = fromX(mid)
                    val = np.array(fn(Am, vm, ym), dtype=float)
                    J = np.array(jac(Am, vm, ym), dtype=float)*np.array([Am - 1, 1.0, ym])[None, :]
                    ch = (hi - lo)/np.linalg.norm(hi - lo)
                    dX = np.linalg.solve(np.vstack([J, ch[None, :]]), np.concatenate([val, [0.0]]))
                    mid = mid - dX
                Am, vm, ym = fromX(mid)
                zm, csm, _ = frames(Am, vm, np.sqrt(ym), steps=12000)
                if np.sign(zm[0]) == np.sign(zlo): lo, zlo = mid, zm[0]
                else: hi = mid
                if np.linalg.norm(hi - lo) < 1e-11: break
            Am, vm, ym = fromX((lo + hi)/2)
            Wm = np.sqrt(ym)
            zm, csm, nYm = frames(Am, vm, Wm, steps=48000)
            ang = np.arccos(np.clip(csm[0], -1, 1))/np.pi
            row = dict(A=float(Am), v=float(vm), W=float(Wm), j2=float(prof['j2'](Am, vm, Wm)), pp=float(prof['pp'](Am, vm, Wm)),
                       bC=float(prof['bC'](Am, vm, Wm)), z=float(zm[0]), angle_over_pi=float(ang), normY=float(nYm[0]))
            meet.append(row)
            print("   MEET " + ' '.join(f"{k}={row[k]:+.9g}" for k in ('A', 'v', 'W', 'j2', 'pp', 'bC', 'z', 'angle_over_pi', 'normY')), flush=True)
        allrows[name] = dict(points=len(X), meetings=meet)
    json.dump(allrows, open('swarm/M278/review/rerun/closure_scan.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
