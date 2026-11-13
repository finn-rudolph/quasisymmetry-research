"""Kernel of M_N at a purely poloidal Solov'ev seed (C = 0, D = 0, J.B = 0) and at extra generic seeds."""
import sys
import numpy as np
from rigid_rank import load_lin, build_matrix, rref_mod_p
from seed import solovev_seed

lin_fun, keys = load_lin()
SE = {
    'Pol1': ('13/10', '0', '-9/20', '11/100', '0', '21/20', '3/10'),
    'Pol2': ('-3/5', '0', '4/5', '-7/50', '0', '6/5', '-2/5'),
    'E': ('7/3', '-5/4', '1/9', '2/11', '3/2', '8/7', '5/13'),
    'F': ('-1/2', '3/7', '5/6', '-1/15', '9/4', '4/3', '-1/6'),
    'G(c2=0)': ('13/10', '0', '-9/20', '11/100', '19/10', '21/20', '3/10'),
}
Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
for nm, par in SE.items():
    bg = solovev_seed(Nmax + 4, *par, verbose=False)
    print(nm, 'C0 =', int(bg['C'].a[0, 0]), ' b_t0 =', int(bg['b_t'].a[0, 0]))
    for NN in range(5, Nmax + 1):
        M, cols = build_matrix(bg, NN, lin_fun, keys)
        nc = len(cols)
        deg = np.array([sum(c) for c in cols] * 2)
        order = np.argsort(-deg, kind='stable')
        r, piv, _ = rref_mod_p(M[:, order].copy())
        free = sorted(set(range(2 * nc)) - set(piv))
        fd = deg[order][free]
        comp = (order[free] >= nc).astype(int)
        print(f'   N={NN}: kernel dim {2*nc - r}; projection dims K=0..N: ', [int(np.sum(fd <= K)) for K in range(NN + 1)],
              ' free low-degree cols (E/F): ', int(np.sum((comp == 0) & (fd < NN))), int(np.sum((comp == 1) & (fd < NN))))
