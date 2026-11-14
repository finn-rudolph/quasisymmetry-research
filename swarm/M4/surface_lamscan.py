"""Scan lam over all of F_p: per-surface, per-mode t-jet rank (surface_modes.py) at a seed; report the lam with
a kernel vector of low t-degree (exceptional modes).  usage: P1_PRIME=101 surface_lamscan.py seed Nt"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, rref_mod_p, SEEDS
from seed import solovev_seed
from surface_modes import surface_ops, jet_matrix
seed, Nt = sys.argv[1], int(sys.argv[2])
n = Nt + 4
bg = solovev_seed(n + 2, *SEEDS[seed], verbose=False)
lin_fun, keys = load_lin()
hist = {}
for lam in range(P):
    surf, names = surface_ops(bg, lin_fun, keys, lam, n)
    M = jet_matrix(surf, Nt, n)
    deg = np.array(list(range(Nt + 1)) * 4)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(M.shape[1])) - set(piv))
    fd = deg[order][free]
    proj = tuple(int(np.sum(fd <= K)) for K in range(Nt + 1))
    hist.setdefault((r, proj), []).append(lam)
for k, v in sorted(hist.items(), key=lambda kv: -len(kv[1])):
    print('rank', k[0], 'proj', k[1], ':', len(v), 'values', v if len(v) < 12 else '')
