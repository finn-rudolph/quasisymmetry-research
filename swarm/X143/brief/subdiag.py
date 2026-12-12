# X143 brief, first test (brief writer, 12 Dec 2026). Run from the repository root: swarm/sw run X143 swarm/X143/brief/subdiag.py <args>
import sys, numpy as np
sys.path.insert(0, 'swarm/X143/brief')
import dls_lin as L
kap, D = int(sys.argv[1]), int(sys.argv[2])
harm = [(N, s) for N in range(2, D + 1) for s in (1, -1)]
F, p, Xs, checks, res, nt = L.response(kap, D, [], harm)
print('kappa', kap, 'residuals', ["%.1e" % x for x in res])
# coefficient of poloidal row n at degree d for column (N, s): T[(N,s)][(n,d)]
T = {}
for (t, k, d), a in F.items():
    if t == 0 or k != kap: continue
    N, s = harm[t - 1]
    for j in range(d + 1):
        n = 2 * j - d
        if abs(a[j]) > 1e-13:
            T.setdefault((N, s), {})[(n, d)] = a[j]
for s in (1, -1):
    print(f"sign {s:+d}: diagonal (row s*N, degree N), first sub-diagonal (row s*(N+1), degree N+1), "
          f"(row s*(N-1), degree N+1), (row s*(N+2), degree N+2)")
    for N in range(2, D - 1):
        c = T[(N, s)]
        g = lambda n, d: abs(c.get((s * n, d), 0))
        print(f"  N={N:2d}: diag {g(N, N):.3f}  sub1 {g(N+1, N+1):8.3f}  back1 {g(N-1, N+1):8.3f}  sub2 {g(N+2, N+2):9.3f}"
              f"  ratio sub1/diag/N {g(N+1,N+1)/g(N,N)/N:.3f}")
