"""R*(9), a = 1: branch II (L1 = 0).  Substitute z = k3v3 = -L1(0)/(8h) into every core equation (multiply by (8h)^deg),
make distinct, factor the parameter-only ones, and show the structure of the rest."""
import sys, time
sys.path.insert(0, 'swarm/M24')
from rlib import Core
K = Core(sys.argv[1]); C = K.C
h, s, w = K.g('h'), K.g('s'), K.g('omega')
z = K.g('k3v3')
r = s + w
Phi = h * h + h - r
L1 = 8 * h * z + Phi * (4 * r + 4 * h * h - 1)
iz = K.names.index('k3v3')
def subz(e):
    # e(z) with z = -c0/(8h):  sum e_i (-c0)^i (8h)^(d-i)
    cz = K.coeffs_in(e, 'k3v3'); d = max(cz)
    c0 = Phi * (4 * r + 4 * h * h - 1)
    out = C.constant(0)
    for i, ci in cz.items():
        out += ci * (-c0) ** i * (8 * h) ** (d - i)
    return out
ts = time.time()
eqs = sorted(K.distinct(K.eqs), key=lambda e: (K.deg(e, 'k5v1'), K.deg(e, 'k4v2'), e.total_degree()))
red = []
for e in eqs:
    f = subz(e)
    # strip powers of h
    while f:
        q, rem = divmod(f, h)
        if rem:
            break
        f = q
    red.append(f)
    print('eq deg', e.total_degree(), '-> terms', len(f), 'deg', f.total_degree() if f else None,
          'degs k3v1,k4v2,k5v1:', (K.deg(f, 'k3v1'), K.deg(f, 'k4v2'), K.deg(f, 'k5v1')) if f else None, round(time.time() - ts, 1))
    if f and K.deg(f, 'k3v1') <= 0 and K.deg(f, 'k4v2') <= 0 and K.deg(f, 'k5v1') <= 0:
        print('    factors:', K.show(f, cap=60))
