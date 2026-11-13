import sys, numpy as np, jax.numpy as jnp
from jets3d import J3
f, K, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); cls = int(sys.argv[4]) if len(sys.argv) > 4 else 1
S = J3(K, n, True, cls); th = np.load(f); co, X, Xw, Xr, Xv = [np.asarray(v) for v in S.fields(jnp.asarray(th))]
np.set_printoptions(precision=4, suppress=True, linewidth=160)
Xt = Xv if cls == 1 else Xw
print("res", float(np.linalg.norm(S.res(jnp.asarray(th)))))
for name, V in (("x_t", Xt), ("x_s", Xw if cls == 1 else Xv), ("x_r", Xr), ("x", X)):
    M = V.transpose(0, 2, 3, 1).reshape(-1, 3); print(f"sv of span of all jet coefficients of {name}:", np.linalg.svd(M, compute_uv=False))
u, s, vt = np.linalg.svd(Xt.transpose(0, 2, 3, 1).reshape(-1, 3)); nrm = vt[-1]; print("normal direction n:", nrm)
c = co[:, :, 0, 0]
for k in range(0, K + 1):
    if k == 0: print("c0(0,0)", c[:, 0], " along n:", c[:, 0] @ nrm)
    else:
        cc, cs = c[:, 2 * k - 1], c[:, 2 * k]
        print(f"k={k}: cos {cc} sin {cs} | along n: {cc @ nrm:.4f} {cs @ nrm:.4f} | perp norms {np.linalg.norm(cc - (cc @ nrm) * nrm):.4f} {np.linalg.norm(cs - (cs @ nrm) * nrm):.4f}")
