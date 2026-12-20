"""M278. Meeting points of the two extremal normal lines along Gamma_3, restricted to A <= AMAX where RK4 with
STEPS steps resolves the frame (c + d = sqrt(2(A+1))/W stays below ~60). Same continuation as closure_scan.py;
the refinement evaluates z on batches of 33 curve points per bracket (3 rounds), all with the same step count.
Numerical (float64). Output: closure_scan2.txt / .json
"""
import sys, json
sys.path.insert(0, "swarm/M278/review/rerun")
import numpy as np
import closure_scan as CS

AMAX, STEPS = 14.0, 16000


def project(fn, jac, X, ch):
    for _ in range(12):
        Am, vm, ym = CS.fromX(X)
        val = np.array(fn(Am, vm, ym), dtype=float)
        J = np.array(jac(Am, vm, ym), dtype=float)*np.array([Am - 1, 1.0, ym])[None, :]
        X = X - np.linalg.solve(np.vstack([J, ch[None, :]]), np.concatenate([val, [0.0]]))
    return X


def main():
    fn, jac, prof = CS.setup()
    pts = json.load(open('swarm/M278/review/rerun/curve_points.json'))
    seeds = {'alpha': min(pts, key=lambda r: abs(r['A'] - 2.12) + abs(r['v'] + 0.6465)),
             'beta': min(pts, key=lambda r: abs(r['A'] - 2.26) + abs(r['v'] - 1.19))}
    out = {}
    for name, sd in seeds.items():
        seed = (sd['A'], sd['v'], sd['W']**2)
        lim = (-9.0, float(np.log(AMAX - 1)))
        segs = [CS.continuation(fn, jac, seed, +1, ds=0.01, nmax=6000, lim=lim),
                CS.continuation(fn, jac, seed, -1, ds=0.01, nmax=6000, lim=lim)]
        X = np.vstack([segs[1][::-1], segs[0][1:]])
        Av, vv, yy = 1 + np.exp(X[:, 0]), X[:, 1], np.exp(X[:, 2])
        Wv = np.sqrt(yy)
        cd = np.sqrt(2*(Av + 1))/Wv
        z, cs, nY = CS.frames(Av, vv, Wv, STEPS)
        j2 = prof['j2'](Av, vv, Wv); ppv = prof['pp'](Av, vv, Wv); bC = prof['bC'](Av, vv, Wv)
        print(f"component {name}: {len(X)} points; ends (A,v,W) = ({Av[0]:.6g},{vv[0]:.6g},{Wv[0]:.6g}), ({Av[-1]:.6g},{vv[-1]:.6g},{Wv[-1]:.6g}); "
              f"min A = {Av.min():.6f}; max c+d = {cd.max():.1f}")
        for label, arr in (('j2', j2), ('pp', ppv), ('bC', bC)):
            for i in np.where(np.sign(arr[:-1])*np.sign(arr[1:]) < 0)[0]:
                t = arr[i]/(arr[i] - arr[i + 1])
                print(f"   zero of {label}: A~{Av[i] + t*(Av[i+1]-Av[i]):.6f} v~{vv[i] + t*(vv[i+1]-vv[i]):.6f} W~{Wv[i] + t*(Wv[i+1]-Wv[i]):.6f}"
                      f"   (j2={j2[i]:.4g}, pp={ppv[i]:.4g}, bC={bC[i]:.4g}, z={z[i]:.4g})")
        idx = np.where(np.sign(z[:-1])*np.sign(z[1:]) < 0)[0]
        print(f"   sign changes of z: {len(idx)}")
        meets = []
        for i in idx:
            lo, hi = X[i].copy(), X[i + 1].copy()
            for _ in range(3):
                ch = (hi - lo)/np.linalg.norm(hi - lo)
                lam = np.linspace(0, 1, 33)
                P = np.array([project(fn, jac, lo + t*(hi - lo), ch) for t in lam])
                Ab, vb, yb = 1 + np.exp(P[:, 0]), P[:, 1], np.exp(P[:, 2])
                zb, csb, _ = CS.frames(Ab, vb, np.sqrt(yb), STEPS)
                j = np.where(np.sign(zb[:-1])*np.sign(zb[1:]) < 0)[0]
                if len(j) != 1:
                    print('      bracket with', len(j), 'sign changes; taking the first'); 
                    if len(j) == 0: break
                j = j[0]
                lo, hi = P[j], P[j + 1]
                zl, zh, cl, ch_ = zb[j], zb[j + 1], csb[j], csb[j + 1]
            t = zl/(zl - zh)
            Xm = lo + t*(hi - lo)
            Am, vm, ym = CS.fromX(Xm); Wm = np.sqrt(ym)
            ang = np.arccos(np.clip(cl + t*(ch_ - cl), -1, 1))/np.pi
            row = dict(A=float(Am), v=float(vm), W=float(Wm), j2=float(prof['j2'](Am, vm, Wm)), pp=float(prof['pp'](Am, vm, Wm)),
                       bC=float(prof['bC'](Am, vm, Wm)), angle_over_pi=float(ang), bracket_z=[float(zl), float(zh)])
            meets.append(row)
            print("   MEET " + ' '.join(f"{k}={row[k]:+.8f}" for k in ('A', 'v', 'W', 'j2', 'pp', 'bC', 'angle_over_pi'))
                  + f"  bracket z = ({zl:+.1e}, {zh:+.1e})", flush=True)
        out[name] = meets
    json.dump(out, open('swarm/M278/review/rerun/closure_scan2.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
