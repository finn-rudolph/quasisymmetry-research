"""M38 v2: the certified stage-9 jets of X3 (certcenter) and X12 (optimized centre) in this lane's engine.
 (1) M36's JetSys residual of the jets (all 765 stage-9 equations);
 (2) rotation / dilation to this lane's normal form (B0 = e_z, u0 = (a, 0, 1)) if needed; params_of -> build reproduces
     the jet; q_4..q_9 = 0;
 (3) q_10 = coefficients of [Laplace(u.grad F)]_6: max |coefficient| to compare with X13's direct cubic evaluation
     (2244.73059 for X3's centre, 3.3557324e-6 for X12's centre: swarm/X13/result.md).
Usage: sw run M38 v2_known_jets.py
"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, os, json
import numpy as np
from gen import Gen
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M16'))
import vj

G = Gen(10, unit=False)
S = G.S
st = vj.Stage(9)
for name, fn in (('X3 certcenter', 'swarm/X3/runs/certcenter_decimal.json'), ('X12 optimized centre', 'swarm/X12/runs/optimized_certificate_center.json')):
    d = json.load(open(fn))
    Xv = np.array([float(c) for c in d['coefficients']])
    chi, u = st.fields(Xv)
    mons = st.R.mons
    Xj = np.zeros(S.n)
    for i, m in enumerate(mons):
        if sum(m) >= 1 and m in S.ic and sum(m) <= 9:
            Xj[S.ic[m]] = chi[i]
        for c in range(3):
            if sum(m) <= 8:
                Xj[S.iu[c][m]] = u[c][i]
    R = S.residual(Xj)
    B0 = np.array([Xj[S.ic[(1, 0, 0)]], Xj[S.ic[(0, 1, 0)]], Xj[S.ic[(0, 0, 1)]]])
    u0 = np.array([Xj[S.iu[c][(0, 0, 0)]] for c in range(3)])
    print('%s: B0 = %s, u0 = %s; max |R_M36| over the %d equations of levels <= 9: %.2e'
          % (name, np.round(B0, 6), np.round(u0, 6), int((S.rowlev <= 9).sum()), np.abs(R[S.rowlev <= 9]).max()))
    # direct polynomial arithmetic with M16's ring: Phi = Laplace(u . grad |grad chi|^2), degree-6 part
    Rg = st.R
    gch = [Rg.d(chi, k) for k in range(3)]
    F = sum(Rg.mul(g, g) for g in gch)
    uF = sum(Rg.mul(u[k], Rg.d(F, k)) for k in range(3))
    Phi = sum(Rg.d(Rg.d(uF, k), k) for k in range(3))
    phi6 = {m: Phi[i] for i, m in enumerate(mons) if sum(m) == 6}
    print('   direct (M16 ring): max |coefficient of [Laplace(u.grad F)]_6| = %.9g; lower degrees: %.1e'
          % (max(abs(v) for v in phi6.values()), max(abs(Phi[i]) for i, m in enumerate(mons) if sum(m) <= 5)))
    X = G.from_jetsys(Xj)
    if abs(B0[0]) + abs(B0[1]) + abs(B0[2] - 1) + abs(u0[1]) + abs(u0[2] - 1) > 1e-12:
        print('   not in normal form: skipped'); continue
    p = G.params_of(X, 9)
    Xb, q = G.build(p)
    inv = G.invariants(Xb)
    print('   params_of -> build reproduces the jet: max |dX| = %.1e; max |q_n|, n = 4..9: %.1e'
          % (np.abs(Xb - X).max(), max(np.abs(q[n - 4]).max() for n in range(4, 10))))
    print('   a = %.6f, G0 = %.6f, W0 = %.6f, |S(0)| = %.6f, |H|_F = %.6f, |Q| = %.4f'
          % (inv['a'], inv['G0'], inv['W0'], np.hypot(inv['s'], inv['t']), inv['hnorm'], abs(inv['Q'])))
    from jetsys import monomials
    tm = monomials(6, 6)
    print('   engine: max |coefficient of [Laplace(u.grad F)]_6| = %.9g; max |q_10 - direct| = %.1e'
          % (np.abs(q[6]).max(), max(abs(q[6][i] - phi6[m]) for i, m in enumerate(tm))))
