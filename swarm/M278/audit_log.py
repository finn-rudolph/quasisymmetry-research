"""M278. Where does the shear j2 enter X158 Lemma L's logarithmic faces? Uses X158/logarithmic.py rows() unchanged
(X151/pole7 reduced rows Q, C, M, N, A' with weights k:1, T-jets:1). Reports the j2-degree of the top-weight layer and
of the next layer of each row, then reruns the leading identities (3), (4) with j2 symbolic."""
import sys
sys.path.insert(0, "swarm/X158"); sys.path.insert(0, "swarm/X151")
import sympy as sy
import logarithmic as L
from pole7 import coeff, J, n, t, r, b20, b02, c30, c03, c21, B, fac, rat

a, F = L.rows()
ij = a.names.index('j2')
for label, (top, low) in F.items():
    print(label, 'top layer: terms', len(top), 'max j2 degree', top.degrees()[ij] if top else 0,
          '| next layer: terms', len(low), 'max j2 degree', low.degrees()[ij] if low else 0)
# leading identities with j2 symbolic
j2 = sy.Symbol('j2')
env = dict(nu=n, ni=1/n, k=1, ki=1, x=J*n, j2=j2)
for i in range(9):
    env['P'+str(i)] = J*n*(1+r) if i == 0 else 0
    env['T'+str(i)] = t*(J*n*r)**i
out = {}
for lab, (f, _) in F.items():
    y = coeff(a, f, env)
    out[lab] = fac(y.subs(b02, b20+J*B+r+rat(1, 2)+t*t*(1+4*r)))
    print('leading', lab, 'depends on j2:', out[lab].has(j2))
