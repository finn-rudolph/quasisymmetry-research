"""Third-order vacuum system reduced to a flow on the 7-dim state (k0, k1, P0, P1, P2, T0, T1) and one constraint.

  T''  from Q2        (coefficient (8/3) T)
  P''' from C3-hat    (coefficient 2 Theta / T,  2 Theta = P^2 + T^2)
  Xi   = Q3-hat - 2 sigma D(C3-hat)  (P-order <= 3), then Xi-hat = prem(Xi, C3-hat; P3).
Saves the polynomials (as strings) in runs/xi_polys.txt.
"""
import time, sys
from flint import fmpq
from engine3 import Engine3

t0 = time.time()
E = Engine3()
g = E.g
E.setB(); E.first_order()
E.level(2)
c3, Q3 = E.level(3)
C3 = c3[2]
iP3, iP4 = E.idx['P3'], E.idx['P4']
S = C3.derivative(iP3)                       # 2 Theta Ti
print('C3 separant:', S)
DC3 = E.dphi(C3)
sig = E.sig
Xi = E.red(Q3 - 2 * sig * DC3)
print('Xi: P-order', E.porder(Xi), 'terms', len(Xi), 'deg P3:', Xi.degrees()[iP3], 'time %.1f' % (time.time() - t0))
# pseudo-remainder w.r.t. P3
def coeffs_in(p, i):
    out = {}
    for m, c in p.to_dict().items():
        e = m[i]
        mm = list(m); mm[i] = 0
        out.setdefault(e, {})[tuple(mm)] = c
    return {e: E.ctx.from_dict(d) for e, d in out.items()}
cC = coeffs_in(C3, iP3)
Cb = cC.get(0, E.zero)
assert set(cC) <= {0, 1}
cX = coeffs_in(Xi, iP3)
deg = max(cX)
print('Xi degree in P3:', deg)
# Xi-hat = sum_e cX[e] * (-Cb)^e * S^(deg-e)
Xh = E.zero
for e, ce in cX.items():
    term = ce
    for _ in range(e):
        term = E.red(term * (-Cb))
    for _ in range(deg - e):
        term = E.red(term * S)
    Xh = Xh + term
Xh = E.red(Xh)
print('Xi-hat: P-order', E.porder(Xh), 'terms', len(Xh), 'degrees:', {n: d for n, d in zip(E.names, Xh.degrees()) if d}, 'time %.1f' % (time.time() - t0))
with open('swarm/M23/runs/xi_polys.txt', 'w') as fh:
    fh.write('# generators: ' + ' '.join(E.names) + '\n')
    fh.write('# relations: L*k0=1, nui*nu=1, Ti*T0=1\n')
    fh.write('T2expr = ' + str(E.T2expr) + '\n')
    fh.write('C3hat = ' + str(C3) + '\n')
    fh.write('Xi = ' + str(Xi) + '\n')
    fh.write('Xihat = ' + str(Xh) + '\n')
print('saved')
