"""Analysis at a point of pi_6(Z_10) (stage-11 layout file at rho): obj, 1-jet data, coefficient sizes, rank of the
projection of T pi_6(Z_10) to the K-jet (K = 1..6), singular values of the level-11 conditions on the base.
usage: anal.py file.npy rho [free=0] [C0=.7] [Xe0=1]"""
import sys, numpy as np, jax.numpy as jnp
from m15lib import mk, load_vec, Stage, Blocks, structure, coef_by_deg
f, rho = sys.argv[1], float(sys.argv[2])
kw = dict(a.split('=') for a in sys.argv[3:] if '=' in a)
free = kw.get('free', '0') == '1'
S = mk(11, rho, free=free, C0=float(kw.get('C0', .7)), Xe0=float(kw.get('Xe0', 1.0))); S.chunk = 64
y = load_vec(f)
St = Stage(S); Bk = Blocks(St)
D = structure(Bk, y, base_dim=8 if free else 6)
d = S.parts(jnp.asarray(y))
print(f"obj={D['obj']:.5e} |c|={np.hypot(np.linalg.norm(D['c_lo']), np.linalg.norm(D['c_hi'])):.1e} beta0={float(d['beta'][0]):+.4f} "
      f"D0={float(d['D'][0]):+.4f} C0={float(d['C'][0]):+.4f} |u0|={np.linalg.norm([float(d['Xq'][2][k][0]) for k in range(3)])/rho:.4f}")
print("coef max by degree (rho units): " + " ".join(f"{x:.1e}" for x in coef_by_deg(S, y)))
g = D['gaps']
print(f"gaps: low {g['lo'][1]:.1f} dec, M10 {g['m10'][1]:.1f} dec (s/s1 {g['m10'][2]:.1e}), s46 {g['cond'][2]:.1e}, Af {g['f'][1]:.1f} dec")
B6 = D['B6']
degL = S.degy[Bk.cL]
for K in range(1, 7):
    sv = np.linalg.svd(B6[degL <= K], compute_uv=False)
    print(f"  projection of T pi_6(Z_10) to the {K}-jet: sv " + " ".join(f"{x:.1e}" for x in sv))
sa = np.linalg.svd(D['Abt'], compute_uv=False)
print("conditions on the base (P_perp Ab) sv: " + " ".join(f"{x:.2e}" for x in sa) + f"; |bt| = {np.linalg.norm(D['bt']):.3e}")
u, s, vt = np.linalg.svd(D['Abt'], full_matrices=False)
print(f"GN floor {np.linalg.norm(D['bt'] - u @ (u.T @ D['bt'])):.3e}; |grad| = {np.linalg.norm(D['Abt'].T @ D['bt']):.3e}")
