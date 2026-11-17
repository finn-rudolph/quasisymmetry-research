"""M38 rho: M36's relative extension defect in this lane's engine.
rho_L(J) = min_x |M_J x + b_J| / |b_J|: the 6-jet J of a jet frozen, x = all coefficients of levels 7..L (the equations of
levels 7..L are linear in x; M36 Lemma 1), rows weighted by lam^-(level-1), lam = the dilation of the jet (slope of the
level profile, as in M36 jetlib.Solver.dilation).  rho_L = 0 iff the 6-jet extends to stage L.
Usage: sw run M38 rho.py stage9 [n] [seed]      random stage-9 jets (staged): rho_9 (check), rho_10
       sw run M38 rho.py x12                     X12's optimised stage-9 centre
       sw run M38 rho.py npz files... [--top k]  the k runs with the smallest f of search.py outputs
"""
import gen  # noqa
import sys, os, json
import numpy as np
from gen import Gen
from solve import Solver


def dilation(G, X, Lmax):
    prof = np.array([np.abs(X[G.lev == n]).max() for n in range(2, Lmax + 1)])
    return float(np.exp(np.polyfit(np.arange(2, Lmax + 1) - 1, np.log(prof + 1e-300), 1)[0]))


def rho(G, X, L, lam=None, m=7):
    """X: jet in internal order (levels <= L-1 at least); returns rho_L of its (m-1)-jet"""
    if lam is None:
        lam = dilation(G, X, 9)
    Z = X.copy(); Z[G.lev >= m] = 0
    rows = np.nonzero((G.rlev >= m) & (G.rlev <= L))[0]; cols = np.nonzero((G.lev >= m) & (G.lev <= L))[0]
    rs = lam ** (-(G.rlev[rows] - 1.0)); cs = lam ** (G.lev[cols] - 1.0)
    b = G.residual(Z)[rows] * rs
    M = rs[:, None] * G.jac_full(Z)[np.ix_(rows, cols)] * cs[None, :]
    x, *_ = np.linalg.lstsq(M, -b, rcond=1e-11)
    return np.linalg.norm(M @ x + b) / np.linalg.norm(b)


if __name__ == '__main__':
    G = Gen(10, unit=False)
    mode = sys.argv[1]
    if mode == 'stage9':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        G1 = Gen(10); sv = Solver(G1); rng = np.random.default_rng(seed)
        out = []
        while len(out) < n:
            p, f, log, ok = sv.staged(rng, 9, maxit=500, vp=0)
            if not ok:
                continue
            X, _ = G1.build(np.concatenate([p, np.zeros(14)]))
            inv = G1.invariants(X)
            r9, r10 = rho(G1, X, 9), rho(G1, X, 10)
            out.append(r10)
            print('stage-9 jet: a %.3f G0 %+.3f W0 %+.3g |H| %.2f lam %.2f | rho_9 %.1e rho_10 %.3e' % (inv['a'], inv['G0'], inv['W0'], inv['hnorm'], dilation(G1, X, 9), r9, r10), flush=True)
        print('rho_10 over %d random stage-9 jets: min %.2e median %.2e max %.2e' % (n, min(out), np.median(out), max(out)))
    elif mode == 'x12':
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M16'))
        import vj
        st = vj.Stage(9); S = G.S
        d = json.load(open('swarm/X12/runs/optimized_certificate_center.json'))
        chi, u = st.fields(np.array([float(c) for c in d['coefficients']]))
        Xj = np.zeros(S.n)
        for i, mm in enumerate(st.R.mons):
            if 1 <= sum(mm) <= 9:
                Xj[S.ic[mm]] = chi[i]
            if sum(mm) <= 8:
                for c in range(3):
                    Xj[S.iu[c][mm]] = u[c][i]
        X = G.from_jetsys(Xj)
        print('X12 optimised centre: lam %.2f rho_9 %.1e rho_10 %.3e' % (dilation(G, X, 9), rho(G, X, 9), rho(G, X, 10)))
    else:
        files = [f for f in sys.argv[1:] if f.endswith('.npz')]
        top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 10
        G1 = Gen(10); rows = []
        for fn in files:
            d = np.load(fn, allow_pickle=True)
            for i in range(len(d['f'])):
                rows.append((float(d['f'][i]), fn, i, d['P'][i], float(d['aref'][i]), str(d['status'][i])))
        rows.sort(key=lambda r: r[0])
        for f, fn, i, p, aref, stt in rows[:top]:
            G1.set_chart(aref if aref > 0 else None)
            X, q = G1.build(np.real(p))
            inv = G1.invariants(X)
            print('f^ %.3e %-6s | a %.3f G0 %+.3f W0 %+.3g |H| %.2f lam %.2f | rho_9 %.2e rho_10 %.3e | %s #%d'
                  % (f, stt, inv['a'], inv['G0'], inv['W0'], inv['hnorm'], dilation(G1, X, 9), rho(G1, X, 9), rho(G1, X, 10), os.path.basename(fn), i), flush=True)
