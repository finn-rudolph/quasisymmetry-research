"""Squared amplitude c-k^2/4. Free polar angular jets."""
from top_inf import load
from speed import AxisRing,group
from reduced import lift
from flint import fmpq
from fractions import Fraction
from zero_norm import coeff,J,sy
from indicial import fac
from pathlib import Path
def ring():
    r=AxisRing("T m ki ni k nu c x p w w1 w2 w3 w4 w5 w6 d f".split())
    g=r.g
    T,m,ki,ni,k,n,c,x,p,w,D1,D2=(g[s] for s in "T m ki ni k nu c x p w w1 w2".split())
    K=k**2
    G=c-K/4
    r.rules=[T*T+p*p-G, ki*k-1, m*K-4*c*m+4,ni*n-1]
    r.k,r.ki,r.nu,r.ni=k,ki,n,ni
    L=p-x
    A=-m*K*L/4
    r.derivatives.update(k=k*L,ki=-ki*L,m=m*m*K*L/2,x=x*x+n*n*(1-ki**4)+2*n*ki**2*T,
                         p=A*p-w*T,T=A*T+w*p,w=D1,
                         **{f'w{i}':g[f'w{i+1}'] for i in range(1,6)})
    r.last_jets.append('w6')
    return r
def load_free(src=None):
    a,F=load(0) if src is None else src
    r=ring()
    p,T,w,k,m,c,n=(r.g[s] for s in "p T w k m c nu".split())
    g=r.g
    sub={'pp':2-4*g["b20"]+2*g["b02"]-g["d"],'b02':g['b20']+(g["d"]-g["f"]-3)/6}
    def simplify(h):
        # simultaneous substitution for pp, b02
        return h.subs({'pp':sub['pp']}).subs({'b02':sub['b02']})
    # subs poly via compose
    env=dict(g)
    env['b02']=sub['b02']
    env['pp']=2-4*g['b20']+2*env['b02']-g['d']
    out={name:r.red(lift(a,F[name],r,p,T,deg=3).compose(*[env[s] for s in r.names])) for name in ('Q','C','M')}
    return r,out
def angular(r,F):
    g=r.g
    w,k,m,c,ni=(g[s] for s in "w k m c ni".split())
    W=r.red(w+3*F['Q']*k**2*m*ni/4)
    assert W.degrees()[r.idx['w']]<=0
    return W
def main():
    r,F=load_free()
    print('Q',3*F['Q'],flush=True)
    W=angular(r,F)
    print('W',W,flush=True)
    for name in ('C','M'):
        f=F[name]
        print(name,len(f),flush=True)
        for j,h in group(r,f,w=1,w1=1,w2=1).items():
            print(j,len(h),str(h)[:1100],flush=True)
if __name__=='__main__':main()
