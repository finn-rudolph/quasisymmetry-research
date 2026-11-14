"""Check the series residual of chart_jets.Chart against the pointwise residual of chart_check (degree 0, 1, 2)."""
import sys, numpy as np, jax, jax.numpy as jnp
sys.path.insert(0, 'swarm/L5')
from chart_jets import Chart
from chart_check import chart_fields
N = 5
S = Chart(N)
rng = np.random.default_rng(3)
y = S.random_start(rng, scale=0.5)
X, be, C, D = (np.asarray(v) for v in [jnp.stack(S.unpack(jnp.asarray(y))[0]), *S.unpack(jnp.asarray(y))[1:]])
m = S.A.monos
def ser(c, q):
    xi = q - jnp.array([0.0, 1.0, 1.0])
    P = [[1.0] for _ in range(3)]
    for k in range(3):
        for j in range(N + 1):
            P[k].append(P[k][-1] * xi[k])
    return sum(float(c[i]) * P[0][m[i, 0]] * P[1][m[i, 1]] * P[2][m[i, 2]] for i in range(len(c)) if c[i] != 0)
Xf = lambda q: jnp.array([ser(X[k], q) for k in range(3)])
bf = lambda p, b: ser(be, jnp.array([p, b, 1.0]))
Cf = lambda p: ser(C, jnp.array([p, 1.0, 1.0]))
Df = lambda p: ser(D, jnp.array([p, 1.0, 1.0]))
basic, resid = chart_fields(Xf, bf, Cf, Df)
q0 = jnp.array([0.0, 1.0, 1.0])
R0 = np.asarray(resid(q0))
G0 = np.asarray(jax.jacfwd(resid)(q0))
H0 = np.asarray(jax.jacfwd(jax.jacfwd(resid))(q0))
Fs = np.asarray(S.F(jnp.asarray(y)))
n1, n2 = S.n1, S.n2
blocks = [Fs[:n1], Fs[n1:2 * n1], Fs[2 * n1:2 * n1 + n2], Fs[2 * n1 + n2:2 * n1 + 2 * n2], Fs[2 * n1 + 2 * n2:]]
idx = S.A.index
for r in range(5):
    e0 = abs(blocks[r][0] - R0[r])
    e1 = max(abs(blocks[r][idx[tuple(np.eye(3, dtype=int)[a])]] - G0[r, a]) for a in range(3))
    e2 = max(abs(blocks[r][idx[(1, 1, 0)]] - H0[r, 0, 1]), abs(blocks[r][idx[(0, 0, 2)]] - H0[r, 2, 2] / 2))
    print(f"residual {r}: deg0 {e0:.1e}  deg1 {e1:.1e}  deg2 {e2:.1e}   (values {R0[r]:+.3f})")
d = S.parts(jnp.asarray(y))
print("Xq(0) rows (d_p, d_b, d_e):", [[round(float(d['Xq'][i][k][0]), 3) for k in range(3)] for i in range(3)])
print("beta0, C0, nu0, mu0, Delta0:", float(d['beta'][0]), float(d['C'][0]), float(d['nu'][0]), float(d['mu'][0]), float(d['Delta'][0]))
print("B(0):", [float(d['B'][k][0]) for k in range(3)])
