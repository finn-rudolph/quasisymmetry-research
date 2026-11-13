"""For seeds with a massive kernel over a small field: which positive-definite quantity vanishes mod p?"""
import sys
from serp import P, inv_mod
from seed import solovev_seed
par = sys.argv[1:8]
bg = solovev_seed(10, *par, verbose=False)
g = lambda k: int(bg[k].a[0, 0])
E, F, b, w, C, Pp, bt, bp = g('E'), g('F'), g('b'), g('w'), g('C'), g('P'), g('b_t'), g('b_p')
ib, iE = inv_mod(b) if b else None, inv_mod(E) if E else None
if ib and iE:
    H = (b + F * F) * iE % P
    e1 = (Pp + bp * inv_mod(2) - bt * inv_mod(2) * w * ib) % P      # eta_psi * b
    e2 = (-bt * inv_mod(2) * C * ib) % P                              # eta_s * b
    k2 = (E * e1 * e1 + 2 * F * e1 * e2 + H * e2 * e2) % P            # |grad_perp P|^2 = kappa^2 b^2
    print(f'p={P}: E={E} b={b} kappa^2*b^2={k2}  (0 means a positive quantity vanishes mod p)')
else:
    print(f'p={P}: E={E} b={b}')
