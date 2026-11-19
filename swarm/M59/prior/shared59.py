"""roots of gcd(D_o1, D_o2) on a line h = h0 + a t, s = s0 + b t: rational reconstruction of s/h, h^2, s^2, h*s"""
import sys, os, time
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
from flint import nmod_poly, fmpz, fmpq
from fractions import Fraction
sysf, supp, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
h0, a, s0, b = (Fraction(x) for x in sys.argv[4:8])
orders = sys.argv[8:]
P = cl.PRIMES[1]
tmp = os.path.dirname(os.path.abspath(sysf)) + '/oprobe'
Ds = []
for o in orders:
    st = sysf.replace('.json', '.%s.struct.json' % o)
    if not os.path.exists(st):
        cl.struct(sysf, supp, st, o)
    pre = '%s/%s_%s' % (tmp, os.path.basename(sysf), o)
    fn = '%s_%d.npz' % (pre, P)
    cl.series(sysf, st, pre, 1, 2, N)
    Pp, Dc, Cm, degs = cl.per_prime(fn, 12)
    os.remove(fn)
    Ds.append(nmod_poly(Dc, P))
g = Ds[0]
for D in Ds[1:]:
    g = g.gcd(D)
def m(x): return x.numerator % P * pow(x.denominator, -1, P) % P
def rr(x):
    # rational reconstruction mod P
    from cert_line import ratrec_int
    return ratrec_int(x, P)
for f, e in g.factor()[1]:
    if f.degree() == 1:
        t = (-int(f.coeffs()[0])) * pow(int(f.coeffs()[1]), -1, P) % P
        h = (m(h0) + m(a) * t) % P; s = (m(s0) + m(b) * t) % P
        print('root: h', rr(h), 's', rr(s), 's/h', rr(s * pow(h, -1, P) % P), 'mult', e)
    else:
        print('factor of degree', f.degree(), 'mult', e, 'coeffs', [int(c) for c in f.coeffs()])
