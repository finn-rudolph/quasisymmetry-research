"""Convert an M2 s-gauge chart jet to P1's adapted coordinates; report the normal-form checks, P1's six Ricci
numerators by degree, and the singular values of M_Nm (P1's operator) and |M v| for v = d_s(E, F).
usage: analyse.py file.npy N [nt=8] [Nm=6] [R=..]"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m9lib import convert, load_lin, wrap, build_matrix3, vhat, scale_matrix, Alg
from m2lib import make_chart
f, N = sys.argv[1], int(sys.argv[2])
kw = dict(a.split('=') for a in sys.argv[3:] if '=' in a)
nt, Nm = int(kw.get('nt', 8)), int(kw.get('Nm', 6))
Rs = [float(r) for r in kw.get('R', '1,0.5,0.3').split(',')]
path = f if os.path.exists(f) else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M2', f)
gauge = kw.get('gauge', 's')
free = kw.get('free', '0') == '1'
Sc = make_chart(N, gauge='s', free=free, sfix=True, es=None) if gauge == 's' else make_chart(N, gauge='e', free=free)
y = np.load(path, allow_pickle=True)
if y.dtype.kind in 'US':
    y = np.array([float(v) for v in y])
A, bg, info = convert(Sc, y, nt, uflow=(kw.get('uflow', '1' if gauge == 'e' else '0') == '1'))
print(f"== {f} (N={N}, nt={nt}) ==")
print("checks (lowest degree of the defect; None = none to degree nt):",
      {k: info[k] for k in ('det_minus_1', 'b_sdep', 'w_sdep', 'C_dep', 'P_dep', 'P_vs_1overm', 'C_vs_mC', 'b_vs_chart')})
print(f"base values: E0={info['E0']:.4f} F0={info['F0']:.4f} E_s0={info['Es0']:.4f} b_t0={info['b_t0']:.4f} C0={info['C0']:.4f} P0={info['P0']:.4f} det0={info['det0']:.6f}")
num_fun, _ = load_lin('num')
nums = num_fun(wrap(A, bg))
for lab, r in zip(['pp', 'ps', 'pt', 'ss', 'st', 'tt'], nums):
    mx = [np.max(np.abs(r.a[A.deg == d])) for d in range(nt - 2)]
    print(f"Ricci numerator {lab}: max|coef| by degree 0..{nt-3}: " + " ".join(f"{v:.0e}" for v in mx))
lin_fun, keys = load_lin('lin')
coefs = [c.a for c in lin_fun(wrap(A, bg))]
M, cols, dmax = build_matrix3(A, coefs, keys, Nm)
v = vhat(A, bg, Nm)
print(f"M_{Nm}: {M.shape}, |v|={np.linalg.norm(v):.3e}, |v_0|={np.linalg.norm(v[[0, len(cols)]]):.3e}")
for R in Rs:
    Ms, vs = scale_matrix(M, Nm, R)
    vv = v * vs
    sv = np.linalg.svd(Ms, compute_uv=False)
    nc = Ms.shape[1]
    Mv = Ms @ vv
    print(f" R={R}: sv[0]={sv[0]:.2e}; sv[{nc-10}:] / sv[0]: " + " ".join(f"{x/sv[0]:.1e}" for x in sv[nc-10:]) +
          f";  |M v|/(|M||v|) = {np.linalg.norm(Mv)/(sv[0]*np.linalg.norm(vv)):.1e}")
    # Mv by row degree
rdeg = np.array([sum(mono) for m in range(6) for mono in __import__('m9lib').monos_p1(dmax[m])])
req = np.array([m for m in range(6) for mono in __import__('m9lib').monos_p1(dmax[m])])
Mv = M @ v
print("|M v| by (eq, row degree): " + "; ".join(
    f"eq{m}: " + " ".join(f"{np.max(np.abs(Mv[(req == m) & (rdeg == d)])):.0e}" for d in range(dmax[m] + 1)) for m in range(6)))
