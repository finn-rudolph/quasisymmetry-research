"""Export P1-normal-form jets (series in (psi, s, t), Taylor coefficients, monomials listed) of a chart jet, plus the
Cartesian embedding x(psi, s, t) and v = d_s(E, F): a non-symmetric jet in Z (det O_2 = 0) for testing O_2 (M8).
usage: export_jets.py chart_file N nt out.npz"""
import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
from m9lib import convert
from m2lib import make_chart
f, N, nt, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
path = f if os.path.exists(f) else os.path.join(HERE, '..', 'M2', f)
y = np.load(path, allow_pickle=True)
if y.dtype.kind in 'US':
    y = np.array([float(v) for v in y])
A, bg, info = convert(make_chart(N, gauge='s', free=False, sfix=True, es=None), y, nt)
np.savez(out, monos=A.monos, valid_degree=nt - 1, E=bg['E'], F=bg['F'], b=bg['b'], w=bg['w'], C=bg['C'], P=bg['P'],
         E_s=bg['E_s'], F_s=bg['F_s'], x=np.array(info['x']), note=np.array(
         "P1 normal form: u=d_s, B=d_t, lam=0; E=|grad psi|^2, F=grad psi.grad s, b=|B|^2, w=g_psi t, C=u.B, P=p'(psi); "
         "coefficients of psi^i s^j t^k (monos rows); x = Cartesian embedding (3 series); valid to total degree valid_degree"))
print('saved', out, 'E_s(0)=%.3f F_s(0)=%.3f' % (bg['E_s'][0], bg['F_s'][0]))
