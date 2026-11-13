"""Class II solution: are the field lines on the base surface congruent? Prints the s-series (at r=0) of the
rotation invariants of the Fourier coefficients c_k(0,s): |c_k|^2 and c_k.c_l (the E-data are combinations)."""
import sys, numpy as np, jax.numpy as jnp
from jets3d import J3
f, K, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
S = J3(K, n, False, 2); th = np.load(f); co = np.asarray(S.fields(jnp.asarray(th))[0])      # [3, nb, a, b]
c = {k: co[:, 2 * k - 1, 0, :] - 1j * co[:, 2 * k, 0, :] for k in range(1, K + 1)}          # series in s at r = 0
def smul(a, b):
    out = np.zeros(n + 1, complex)
    for i in range(n + 1):
        for j in range(n + 1 - i): out[i + j] += np.sum(a[:, i] * b[:, j])
    return out
np.set_printoptions(precision=5, suppress=True, linewidth=170)
for k in c:
    print(f"|c{k}|^2 (s-series):", smul(c[k], np.conj(c[k])).real)
for k in c:
    for l in c:
        if l >= k: print(f"|c{k}.c{l}|:", np.abs(smul(c[k], c[l])), f"  |c{k}bar.c{l}|:", np.abs(smul(np.conj(c[k]), c[l])))
