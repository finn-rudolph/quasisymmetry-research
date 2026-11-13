import sys, numpy as np, jax.numpy as jnp
from surf_jets import Surf
cls, K, n, f = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
S = Surf(cls, K, n, True); th = np.load(f); C, chat = S.coef(jnp.asarray(th)); C = np.asarray(C)
np.set_printoptions(precision=4, suppress=True, linewidth=150)
print("res", float(jnp.linalg.norm(S.res(jnp.asarray(th)))), "chat", float(chat), "kill", S.killing(th))
for k in range(0, K + 1):
    for i in range(0, 3):
        v = C[k + K, i]; print(f"k={k} order {i}: {v}   v.v={np.sum(v*v):.4f} |v|^2={np.sum(abs(v)**2):.4f}")
# rank of the real span of all coefficient vectors (planarity etc.)
M = np.concatenate([C[K:, :, :].reshape(-1, 3).real, C[K:, :, :].reshape(-1, 3).imag]); print("sv of span of all coefs:", np.linalg.svd(M, compute_uv=False))
D1 = C[K:, 1, :]; M1 = np.concatenate([D1.real, D1.imag]); print("sv of span of first derivatives:", np.linalg.svd(M1, compute_uv=False))
for k in range(1, K + 1):
    for l in range(k, K + 1):
        print(f"c{k}.c{l} (order 0) = {np.sum(C[k+K,0]*C[l+K,0]):.4f}, c{k}'.c{l}' = {np.sum(C[k+K,1]*C[l+K,1]):.4f}, c{k}.c{l}' = {np.sum(C[k+K,0]*C[l+K,1]):.4f}")
