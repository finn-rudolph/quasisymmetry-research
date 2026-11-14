"""P1's kernel tower at a converted chart jet: for Nm = 3..Nmax, rank of M_Nm (float, gap), dims of the projections of
ker M_Nm on the columns of degree <= K, and |M_Nm v| (v = d_s(E,F)).  Compare swarm/P1/theoremA.md Remark 3 (seed A:
[2,6,7,7,12] at N=4, [2,2,2,2,2,7] at N=5, 0 below top for N>=6; ranks 105/163/235 at N=5/6/7).
usage: tower.py file.npy N nt Nmax [R]"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
from m9lib import convert, load_lin, wrap, build_matrix3, vhat, scale_matrix, monos_p1
from m2lib import make_chart
f, N, nt, Nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
R = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3
path = f if os.path.exists(f) else os.path.join(HERE, '..', 'M2', f)
y = np.load(path, allow_pickle=True)
if y.dtype.kind in 'US':
    y = np.array([float(v) for v in y])
Sc = make_chart(N, gauge='s', free=False, sfix=True, es=None)
A, bg, info = convert(Sc, y, nt)
lin_fun, keys = load_lin('lin')
coefs = [c.a for c in lin_fun(wrap(A, bg))]
print(f"== {f} (chart N={N}, nt={nt}, R={R})")
for Nm in range(3, Nmax + 1):
    M, cols, dmax = build_matrix3(A, coefs, keys, Nm)
    Ms, vs = scale_matrix(M, Nm, R)
    U, sv, Vt = np.linalg.svd(Ms)
    nc = Ms.shape[1]
    rel = sv / sv[0]
    # rank: largest relative gap among the last 40 singular values
    tail = np.log10(np.maximum(rel[-40:], 1e-30))
    gaps = tail[:-1] - tail[1:]
    j = int(np.argmax(gaps)); rank = nc - 40 + j + 1
    ker = Vt[rank:].T
    cdeg = np.array([sum(m) for m in cols] * 2)
    proj = [int(np.linalg.matrix_rank(ker[cdeg <= K], tol=1e-6)) for K in range(Nm + 1)]
    v = vhat(A, bg, Nm) * vs
    print(f"M_{Nm}: {M.shape} rank {rank} (kernel {nc - rank}; gap {rel[rank-1]:.1e} | {rel[rank] if rank < nc else 0:.1e}); "
          f"ker projections on degree <= K: {proj}; |Mv|/(|M||v|) = {np.linalg.norm(Ms @ v)/(sv[0]*np.linalg.norm(v)):.1e}", flush=True)
