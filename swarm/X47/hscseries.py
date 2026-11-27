# Last updated 2026-11-27 02:15 by X47
"""Eliminate the unit w-pivot in the rescaled h,s-corner by exact truncated series."""
import argparse
from flint import fmpq,fmpq_mpoly_ctx
from qslib import singular
from edgeforms import build
from hscorner import clean

P=65521

def transform(core,c):
    _,R,original=build(core)
    x,A,w,H,s,Z=R.gens()
    replacement=(x,c+s*Z,w,s*H,s,H*A+(2-32*c)*Z-16*s*Z**2)
    return R,[clean(R,f.compose(*replacement)) for f in original]

def solve(rows,mode,depth):
    K=fmpq_mpoly_ctx.get(('x','A','Z','r'),ordering='degrevlex')
    def data(f):
        terms={}
        for (x,a,w,h,s,z),c in f.terms():
            n=int(h+s)
            if n<=depth:
                terms.setdefault((n,int(w)),{})[(x,a,z,h if mode=='s' else s)]=c
        return {e:K.from_dict(d) for e,d in terms.items()}
    fs=list(map(data,rows)); pivot=fs[7];L=pivot[0,1]
    assert max(j for k,j in pivot if k==0)==1
    assert len(L)==1 and all(not d or n=='Z' for d,n in zip(L.degrees(),('x','A','Z','r')))
    # Set W=L*w and express the anchor as L**nmax times the series variable. Both are unit changes.
    nmax=max(j for k,j in pivot)
    assert int(L.leading_coefficient().p)%P
    W=[-pivot[0,0]]
    zero=K.constant(0)
    cache={}
    def power(j,n):
        key=(j,n)
        if key not in cache:
            if not j:cache[key]=K.constant(int(not n))
            else:cache[key]=sum((W[k]*power(j-1,n-k) for k in range(min(n,len(W)-1)+1)),zero)
        return cache[key]
    def cf(f,n,fac,omit=False):
        return sum((v*L**(fac+nmax*k-j)*power(j,n-k) for (k,j),v in f.items() if k<=n and not (omit and k==0)),zero)
    # In the pivot at order n the k=0 part is exactly W[n].
    for n in range(1,depth+1):
        W.append(-cf(pivot,n,0,True))
        cache.clear()
    S=[(i,[cf(f,n,max(j for _,j in f)) for n in range(depth+1)]) for i,f in enumerate(fs) if f and i!=7]
    Z=K.gen(2)
    def mon_cont(f):
        mon=f.term_content().monoms()[0]
        return Z**int(mon[2])
    def primitive(f):
        if not f:return f
        f=f/mon_cont(f)
        lc=f.leading_coefficient()
        assert int(lc.q)%P
        return f/lc if int(lc.p)%P else f
    # Cancel polynomial leading coefficients exactly. The final depth bound is tracked after every division.
    out=[];used=[]
    while S:
        available=[]
        for i,C in S:
            order=next((k for k,v in enumerate(C) if v),None)
            if order is not None:available.append((order,len(primitive(C[order])),i,C))
        if not available:break
        n,_,i,C=min(available,key=lambda v:v[:3])
        S=[(j,D) for j,D in S if j!=i]
        C=C[n:]
        B=primitive(C[0])
        for old,q in zip(used,out):
            if not B%q:
                d=C[0].gcd(old[0])
                M,N=old[0]/d,C[0]/d
                coeff=[M*u-N*v for u,v in zip(C,old)]
                assert not coeff[0]
                S.append((i,[zero]*n+coeff))
                break
        else:
            out.append(B);used.append(C)
    return K,out,L

def check(K,rows):
    names=['x','A','Z','r','iv']
    sc=[singular.ring(P,names,name='ring0'),singular.ideal(rows,char=P),'ideal J=I,iv*Z-1; ideal G=std(J);',
        singular.emit('dim','dim(G)'),singular.emit('size','size(G)'),singular.emit('basis','string(G)')]
    for name,extra in [('ratio_zero','r'),('ratio_unit','q*r-1')]:
        if name=='ratio_unit':
            sc += [
                'ring rr='+str(P)+',(x,A,Z,r,iv,q),dp;ideal J=imap(ring0,J);']
        sc += [f'ideal T=J,{extra}; ideal PP=std(T);',singular.emit(name,'dim(PP)')]
    return singular.run('\n'.join(sc),timeout=90,max_rss_gb=2.5,cores='4-7')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('--depth',type=int,default=4);a=ap.parse_args()
    for root in ('0','1/8'):
        R,rows=transform(a.core,fmpq(root))
        for chart in ('s','H'):
            K,res,L=solve(rows,chart,a.depth)
            print('centre',root,'anchor',chart,'pivot',L,'necessary lengths',list(map(len,res)),flush=True)
            ans=check(K,res)
            print(ans.summary(),{k:v[:1100] for k,v in ans.values.items()} if ans.ok else ans.reason,flush=True)
