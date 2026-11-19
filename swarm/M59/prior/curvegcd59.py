import sys, os
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
from flint import nmod_poly
sysf, supp, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
P = cl.PRIMES[1]; tmp = os.path.dirname(os.path.abspath(sysf)) + '/oprobe'
Ds = []
for o in sys.argv[4:]:
    st = sysf.replace('.json', '.%s.struct.json' % o)
    pre = '%s/%s_%s' % (tmp, os.path.basename(sysf), o); fn = '%s_%d.npz' % (pre, P)
    cl.series(sysf, st, pre, 1, 2, N); Pp, Dc, Cm, degs = cl.per_prime(fn, 12); os.remove(fn)
    Ds.append(nmod_poly(Dc, P))
g = Ds[0]
for D in Ds[1:]: g = g.gcd(D)
t = nmod_poly([0, 1], P); a = nmod_poly([1, 0, 1], P); b = nmod_poly([1, 0, 16], P)
for name, f in (('t', t), ('t^2+1', a), ('16t^2+1', b)):
    k = 0
    while (g % f).is_zero(): g = g // f; k += 1
    print(name, k)
print('rest of gcd: degree', g.degree())
from cert_line import ratrec_int
if g.degree() == 2:
    c = [int(x) for x in g.coeffs()]
    inv = pow(c[2], -1, P)
    print('monic quadratic: t^2 + (%s) t + (%s)' % (ratrec_int(c[1] * inv % P, P), ratrec_int(c[0] * inv % P, P)))
