"""Direct squarefree quotient certificate for every point in a guarded fibre."""
import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import permutations

from flint import nmod_poly
from fibre_ideal import prefix, sample, HERE, NAMES, fibre
from qslib import msolve
from slice_psi import psi


def cert(p,seed=None):
    lower,pos=sample(seed)
    print('prime',p,'seed',seed,'lower',lower,'positions',pos,flush=True)
    source=HERE/'scratch'/(prefix(p,seed)+'_G_w1.solve.out')
    an=msolve.read_answer(source,'solve')
    assert an.ok,an.reason
    par=an.parametrization()
    w=nmod_poly(list(par.eliminant),p)
    assert w.degree()==par.degree and w.gcd(w.derivative()).is_one()
    coords=par.coordinates()
    assert par.variables[-1]=='e' and par.linear_form==tuple([0]*(len(par.variables)-1)+[1])
    y=[]
    for name in NAMES:
        n,d=coords[name]
        g,s,_=nmod_poly(list(d),p).xgcd(w)
        assert g.is_one()
        y.append(nmod_poly(list(n),p)*s%w)
    assert y[-1]==nmod_poly([0,1],p)
    one=nmod_poly([1],p)
    zero=nmod_poly([],p)
    @lru_cache(None)
    def value(m):
        if not any(m): return one
        r=next(j for j,k in enumerate(m) if k)
        prev=list(m); prev[r]-=1
        return y[r]*value(tuple(prev))%w
    def ev(f):
        return sum((int(k)*value(e) for e,k in f.terms()),zero)
    f=fibre(p,pos,lower)
    num,den=psi(f,f['positions'],f['lower'])
    G=f['rawG']
    assert not any(ev(g) for g in G)
    diffs=[[ev(g.derivative(k)) for k in range(4)] for g in G]
    J=zero
    for perm in permutations(range(4)):
        d=one
        for j,k in enumerate(perm): d=d*diffs[j][k]%w
        J+=(-1)**sum(perm[j]>perm[k] for j in range(4) for k in range(j))*d
    for name,z in [('guard',ev(f['guard'])),('jacobian',J),('psi_numerator',ev(num)),('psi_denominator',ev(den))]:
        g=z.gcd(w)
        print(name,'gcd with w',g,flush=True)
        assert g.is_one()
    print('p',p,'scheme length',par.degree,'distinct smooth points with Psi nonzero',w.degree(),
          'solve_sha256',sha256(source.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--seed',type=int)
    args=ap.parse_args()
    cert(args.prime,args.seed)
