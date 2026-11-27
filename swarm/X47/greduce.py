# Last updated 2026-11-27 00:30 by X47
"""Eliminate the shared x coefficient and use the monic quadratic in w on g=0,zhs != 0."""
import sys
from functools import reduce
from pathlib import Path
from flint import fmpq_mpoly_ctx
from qslib import msolve,singular
from edgeforms import build

def run(src,out):
    names,C,fs=build(src)
    x,z,w,h,s,g=C.gens()
    fs=[f.subs({'g':0}) for f in fs]
    A=[f.derivative('x') for f in fs]
    div=reduce(lambda a,b:a.gcd(b),A)
    B=[f-u*x for f,u in zip(fs,A)]
    A=[f/div if f else f for f in A]
    R=fmpq_mpoly_ctx.get(('z','h','s'),ordering='degrevlex')
    zero=R.constant(0);one=R.constant(1)
    def split(f):
        ds={}
        for m,c in f.terms():
            assert not (m[0] or m[5])
            ds.setdefault(int(m[2]),{})[m[1],m[3],m[4]]=c
        return {e:R.from_dict(d) for e,d in ds.items()}
    Cw=split(B[7]);L=Cw[2];u=Cw[1];v=L*Cw[0]
    # Y=L*w obeys Y²+uY+v=0. L=3*h^4*s is invertible.
    def evaluate(ds,n):
        P=zero;Q=zero
        for k in reversed(range(n+1)):
            P,Q=ds.get(k,zero)*L**(n-k)-v*Q,P-u*Q
        return P,Q
    def mul(a,b):
        p,q=a;c,d=b
        return p*c-v*q*d,p*d+q*c-u*q*d
    def primitive(P,Q):
        T=Q if Q else P
        es=[f.term_content().monoms()[0] for f in (P,Q) if f]
        content=R.from_dict({tuple(map(min,zip(*es))):T.leading_coefficient()})
        assert all(int(q.q)%65521 for q in content.coeffs()) and int(T.leading_coefficient().p)%65521
        return P/content,Q/content
    US=[];VS=[]
    for f,b in zip(A,B):
        a,b=split(f),split(b);n=max(set(a)|set(b)|{0})
        US.append(evaluate(a,n));VS.append(evaluate(b,n))
    forms={}
    for i in range(len(fs)):
        for j in (5,6,0):
            if i==j:continue
            A0,A1=mul(US[i],VS[j]);B0,B1=mul(US[j],VS[i])
            P,Q=A0-B0,A1-B1
            if P or Q:
                P,Q=primitive(P,Q);forms[str((P,Q))]=P,Q
    print('quadratic and',len(forms),'remainders linear in Y; smallest',sorted(len(P)+len(Q) for P,Q in forms.values())[:7],flush=True)
    # Work in (Y,z,h,s,iv), with the existing Q normalization and only unit content removed.
    p=65521
    def mod(c):return int(c.p)*pow(int(c.q),-1,p)%p
    def pair(P,Q,left=0):
        d={}
        for j,f in enumerate((P,Q)):
            for m,c in f.terms():
                d[(j*4,2*int(m[0]),int(m[1]),int(m[2]),0)]=mod(c)
        if left:d[(8,0,0,0,0)]=1
        return d
    rows=[pair(v,u,1)]+[pair(P,Q) for P,Q in forms.values()]
    rows.append({(0,2,1,1,4):1,(0,0,0,0,0):-1})
    vs=['Y','z','h','s','iv']
    info=msolve.write_input(out,rows,p,vs,keep_unused=True)
    ans=msolve.run_msolve(out,mode='g2',linalg=2,threads=4,timeout=80,max_rss_gb=2.6,max_pairs=300)
    print(info.sha256,ans.summary(),flush=True)
    if not ans.answer.ok:raise SystemExit(3)
    if not ans.answer.is_unit:
        sc=[singular.ring(p,vs),'ideal B='+','.join(ans.answer.basis)+';', 'attrib(B,"isSB",1);',
            singular.emit('dim','dim(B)'),singular.emit('vdim','vdim(B)')]
        check=singular.run('\n'.join(sc),timeout=45,max_rss_gb=2.4,cores='4-7')
        print(check.summary(),check.values if check.ok else check.reason,flush=True)
if __name__=='__main__':run(sys.argv[1],sys.argv[2])
