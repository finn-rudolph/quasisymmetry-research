"""At X3's certified non-symmetric stage-9 jet in flow form (runs/x3_flow_w8.npy, dilated):
   (a) rank of the flow-form Jacobian at stages 4..9 (kernel should be dim Z_L + L: gauge t0(psi), Y_0(0) fixed);
   (b) kernel at FIXED F (only Y_0 varies): the jets with the same field-strength function F(psi,t); always contains the
       3 rotations; the strain direction dY_0 = Y_1 - Y_1(0) (shift along u) solves the stage-(L-1) system only;
   (c) least-squares obstruction of the weight-9 equations (stage 10) over the new unknowns."""
import numpy as np, sys
import jax.numpy as jnp
from flowjet import make
x8 = np.load('swarm/M20/runs/x3_flow_w8.npy')
S8 = make(8)
Y0, F = S8['unpack'](jnp.asarray(x8)); Y0 = [np.asarray(a) for a in Y0]; F = np.asarray(F)
mons8 = S8['mons']
def restrict(w):
    S = make(w)
    pos8 = S8['pos']
    Yw = [np.array([a[pos8[m]] for m in S['mons']]) for a in Y0]
    Fw = np.array([F[pos8[m]] if sum(m) <= w else 0.0 for m in S['mons']])
    return S, S['pack'](Yw, Fw)
def numrank(J, tol=1e-9):
    # column/row equilibration then SVD
    cs = np.linalg.norm(J, axis=0); cs[cs == 0] = 1; Js = J/cs
    rs = np.linalg.norm(Js, axis=1); rs[rs == 0] = 1; Js = Js/rs[:, None]
    sv = np.linalg.svd(Js, compute_uv=False); sv = sv/sv[0]
    r = int((sv > tol).sum())
    return r, sv
gen = {3: 20, 4: 28, 5: 35, 6: 40, 7: 42, 8: 40, 9: 33}
for w in range(3, 9):
    L = w + 1
    S, x = restrict(w)
    r0 = np.abs(np.asarray(S['resid'](jnp.asarray(x)))).max()
    J = S['jac'](x)
    r, sv = numrank(J)
    ny = S['ny']
    JY = J[:, :3*ny]
    rY, svY = numrank(JY)
    print('stage %d: |resid| %.1e; rank J = %d of %d eqs (gap %.1e|%.1e), kernel %d (expected dim Z_L + L = %d); fixed-F: rank %d of %d cols -> kernel %d (gap %.1e|%.1e)'
          % (L, r0, r, S['neq'], sv[r-1], sv[r] if r < len(sv) else 0, S['nx'] - r, gen[L] + L, rY, 3*ny, 3*ny - rY, svY[rY-1], svY[rY] if rY < len(svY) else 0), flush=True)
# (c) stage 10: weight-9 equations, new unknowns = Y_0 degree 10 (33) and F degree 9 (10)
S9 = make(9)
Y9 = [np.array([a[S8['pos'][m]] if m in S8['pos'] else 0.0 for m in S9['mons']]) for a in Y0]
F9 = np.array([F[S8['pos'][m]] if (m in S8['pos'] and sum(m) <= 8) else 0.0 for m in S9['mons']])
x9 = S9['pack'](Y9, F9)
r9 = np.asarray(S9['resid'](jnp.asarray(x9)))
J9 = S9['jac'](x9)
top_eq = np.array([k + S9['mons'][a][0] + S9['mons'][a][1] == 9 for k, a in S9['kk']])
ycols = np.array([sum(S9['mons'][a]) == 10 for a in S9['yidx']]); fcols = np.array([sum(S9['mons'][a]) == 9 for a in S9['fidx']])
newc = np.concatenate([ycols, ycols, ycols, fcols])
A = J9[np.ix_(top_eq, newc)]; b = -r9[top_eq]
sol, res, rk, sv = np.linalg.lstsq(A, b, rcond=1e-10)
rperp = A @ sol - b
print('stage 10 at X3 point: weight-9 equations %d, new unknowns %d, rank %d (expected 27), lower-weight residual %.1e;' % (top_eq.sum(), newc.sum(), rk, np.abs(r9[~top_eq]).max()))
print('   |r_9| before %.3e, least-squares obstruction |r_perp| = %.3e (relative %.2e)' % (np.linalg.norm(b), np.linalg.norm(rperp), np.linalg.norm(rperp)/np.linalg.norm(b)))
