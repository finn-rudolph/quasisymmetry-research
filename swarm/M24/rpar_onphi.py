"""R*(9) at a = 1 on the helical hypersurface Phi = h^2 + h - r = 0 (r = s + omega), exact over Q.
Substitute omega = h^2 + h - s in the core (rpar_core.py output), check that every equation is divisible by z = k3v3
(the helicoid value is z = 0), divide, and analyse the cofactor system in (h, s; z, k3v1, k4v2, k5v1)."""
import sys, time, json
sys.path.insert(0, 'swarm/M24')
from rlib import Core
K = Core(sys.argv[1]); C = K.C
h, s, w, z = K.g('h'), K.g('s'), K.g('omega'), K.g('k3v3')
sub = list(C.gens()); sub[K.names.index('omega')] = h * h + h - s
eqs = K.distinct(K.eqs)
red = []
for e in eqs:
    f = e.compose(*sub)
    q, r = divmod(f, z)
    assert not r, 'not divisible by z'
    red.append(q)
red = sorted(K.distinct([f for f in red if f]), key=lambda e: (K.deg(e, 'k5v1'), K.deg(e, 'k4v2'), e.total_degree()))
print('on Phi = 0: every core equation is divisible by z = k3v3;', len(red), 'distinct cofactors')
tgt = K.chi_xxy.compose(*sub) - 2 * h * (h * h + 1)
print('target k*chi_xxy - 2h(h^2+1) on Phi = 0:', tgt)
out = []
for f in red:
    d5, d4, d1, dz = (K.deg(f, v) for v in ('k5v1', 'k4v2', 'k3v1', 'k3v3'))
    line = f'deg {f.total_degree()} terms {len(f)} deg(k5v1,k4v2,k3v1,z) = ({d5},{d4},{d1},{dz})'
    lead = None
    for v, d in (('k5v1', d5), ('k4v2', d4), ('k3v1', d1)):
        if d == 1:
            lead = K.coeffs_in(f, v)[1]; line += f' | coeff of {v}: {K.show(lead, cap=30)}'; break
    print(line[:600])
    out.append(str(f))
json.dump(dict(names=K.names, cofactors=out), open('swarm/M24/runs/onphi_a1_cofactors.json', 'w'))
