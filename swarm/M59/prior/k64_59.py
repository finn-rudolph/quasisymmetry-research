import sys, os
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import cert_line as cl
from flint import nmod_poly
P = cl.PRIMES[1]
def D(sysf, o, N):
    tmp = os.path.dirname(os.path.abspath(sysf)) + '/oprobe'
    st = sysf.replace('.json', '.%s.struct.json' % o)
    pre = '%s/%s_%s' % (tmp, os.path.basename(sysf), o); fn = '%s_%d.npz' % (pre, P)
    cl.series(sysf, st, pre, 1, 2, N); Pp, Dc, Cm, degs = cl.per_prime(fn, 12); os.remove(fn)
    return nmod_poly(Dc, P)
S = sys.argv[1]
e9 = D(S + '/line9A.json', 'degasc_rev', 1200).gcd(D(S + '/line9A.json', 'rev', 1200))
lin = [nmod_poly([(-(-3) * pow(2, -1, P)) % P, 1], P), nmod_poly([(-7 * pow(5, -1, P)) % P, 1], P)]
for f in lin:
    while (e9 % f).is_zero(): e9 = e9 // f
print('stage-9 common part (degasc_rev, rev) off guard roots: degree', e9.degree())
for o in ('degasc_rev', 'degasc_r1', 'degasc_r3', 'rev'):
    print('stage-10', o, ': gcd with the stage-9 common part: degree', D(S + '/lineA.json', o, 1500).gcd(e9).degree())
