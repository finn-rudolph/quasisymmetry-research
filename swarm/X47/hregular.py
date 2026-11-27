# Last updated 2026-11-27 02:20 by X47
"""Exact order-three torsion test on the simple w-root of the finite h chart."""
import argparse
import pickle
from pathlib import Path
from hashlib import sha256
from flint import fmpq_mpoly_ctx
from hnormal import chart_rows
from implicit import split
from qslib import singular

P=65521

def main(path,outfile=None,stats=False):
    _,C,rows=chart_rows(path,'finite')
    R=fmpq_mpoly_ctx.get(('x','z','s','a'),ordering='degrevlex')
    def project(f):
        return {e:R.from_dict({(m[0],m[1],m[4],m[5]):c for m,c in p.terms()})
                for e,p in split(f,C).items() if e[0]<=3}
    G=list(map(project,rows));F=G[7];J=max(j for n,j in F)
    L=F[0,1]
    x,z,s,a=R.gens()
    assert L==z*(24*z-1)*(32*z-1)*s**4/16
    assert max(j for n,j in F if n==0)==1
    W=[-F[0,0]]
    cache={}
    Z=R.constant(0)
    def coeff_power(j,k):
        if (j,k) not in cache:
            cache[j,k]=R.constant(int(k==0)) if j==0 else sum(
                (W[n]*coeff_power(j-1,k-n) for n in range(min(k,len(W)-1)+1)),Z)
        return cache[j,k]
    def at(f,n,d,omit=False):
        return sum((c*L**(d+J*k-j)*coeff_power(j,n-k) for (k,j),c in f.items() if k<=n and not(omit and k==0)),Z)
    for k in (1,2,3):
        W.append(-at(F,k,0,True));cache.clear()
    ss=[]
    for j,f in enumerate(G):
        if j==7:continue
        d=max(m for n,m in f)
        f0,f1,f2,f3=[at(f,n,d) for n in range(4)]
        assert not f0 and not f1 and f2
        ss.append((j,f2,f3))
    _,B0,_=next(t for t in ss if t[0]==5)
    guards=[s,z,8*z-1,24*z-1,32*z-1]
    def unit_part(f):
        out=f
        for g in guards:
            while out and not out%g:out=out/g
        return out
    E=unit_part(B0)
    c=E.leading_coefficient()
    assert int(c.p)%P and int(c.q)%P
    E=E/c
    assert any(int(c.p)%P for c in E.coeffs()) and all(int(c.q)%P for c in E.coeffs())
    B=[]
    for i,f2,f3 in ss:
        q=f2/E
        assert all(int(c.q)%P for c in q.coeffs())
        assert int(unit_part(q).leading_coefficient().p)%P
        if i==5:
            assert unit_part(q).is_constant()
        B.append((i,q,f3))
    print('F2 hash',sha256(str(E).encode()).hexdigest(),'terms',len(E),'degree',E.degrees(),
          'x-coefficient factors',E.derivative(0).factor(),flush=True)
    print('pivot E multiplier (unit)',(B0/E).factor(),flush=True)
    _,c5,c3=next(t for t in B if t[0]==5)
    out=[E]
    for i,q,f3 in B:
        if i==5:continue
        f=unit_part(c5*f3-q*c3)
        if not f:continue
        c=f.leading_coefficient()
        if int(c.p)%P:f=f/c
        if f not in out:out.append(f)
    print('order-3 residual generators',len(out),'lengths',list(map(len,out)),flush=True)
    if outfile:
        Path(outfile).write_bytes(pickle.dumps((['x','z','s','a'],[
            {tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in out])))
    if not stats:
        return
    ns=['x','z','s','a','iv']
    sc=[singular.ring(P,ns),singular.ideal(out,char=P),
        'ideal S=I,iv*s*z*(8*z-1)*(24*z-1)*(32*z-1)-1;ideal B=std(S);',
        singular.emit('dim','dim(B)'),singular.emit('size','size(B)')]
    ans=singular.run('\n'.join(sc),timeout=75,max_rss_gb=2.6,cores='4-7')
    print(ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok:raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('hchart');p.add_argument('--write');p.add_argument('--stats',action='store_true');a=p.parse_args();main(a.hchart,a.write,a.stats)
