"""Verify an individual etale point, independently of the GB dimension claim."""
import argparse
from flint import nmod_poly
from fibre_ideal import prefix, sample, fibre, determinant, HERE, NAMES
from qslib import msolve
from slice_psi import psi


def evaluate(f, coords, phi):
    p=phi.modulus()
    total=nmod_poly([],p)
    for mon,co in f.to_dict().items():
        val=nmod_poly([int(co)],p)
        for z,e in zip(coords,mon): val=val*(z**e)%phi
        total=(total+val)%phi
    return total


def cert(p,seed=None):
    lower,pos=sample(seed)
    print('prime',p,'seed',seed,'lower',lower,'positions',pos,flush=True)
    file=HERE/'scratch'/(prefix(p,seed)+'_G_w1.solve.out')
    an=msolve.read_answer(file,'solve')
    assert an.ok,(file,an.reason)
    par=an.parametrization()
    w=nmod_poly(list(par.eliminant),p)
    print('p',p,'length',par.degree,'eliminant degree',w.degree(),'squarefree',w.gcd(w.derivative()).is_one(),flush=True)
    # Prefer a residue field of smallest degree. Only factor the first
    # nonempty product of equal-degree factors for degrees 1 through 5.
    x=nmod_poly([0,1],p)
    xq=x
    for j in range(1,6):
        xq=xq.pow_mod(p,w)
        g=w.gcd(xq-x)
        if g.degree(): break
    else: g=w
    phi=min((h for h,e in g.factor()[1]),key=lambda h:(h.degree(),tuple(int(x) for x in h.coeffs())))
    polys=par.coordinates()
    points={}
    for k in NAMES:
        num,den=polys[k]
        gcd,i,_=nmod_poly(list(den),p).xgcd(phi)
        assert gcd.is_one()
        points[k]=nmod_poly(list(num),p)*i%phi
    print('extension polynomial',phi,'point',points,flush=True)
    P=[points[k] for k in NAMES]
    f=fibre(p,pos,lower)
    evalpt=lambda v:evaluate(v,P,phi)
    guard=evalpt(f['guard'])
    assert guard
    vals=[evalpt(v) for v in f['rawG']]
    assert not any(vals)
    J=determinant([[v.derivative(k) for k in range(4)] for v in f['rawG']])
    jac=evalpt(J)
    num,den=psi(f,f['positions'],f['lower'])
    pv=evalpt(num); pd=evalpt(den)
    print('G',vals,'guard',guard,'Jacobian determinant',jac,'Psi numerator',pv,'denominator',pd,flush=True)
    assert jac and pv and pd


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--seed',type=int)
    args=ap.parse_args()
    cert(args.prime,args.seed)
