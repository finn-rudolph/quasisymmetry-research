"""Exact generic shape exclusion with all reflected horizontal strain ratios and profiles free."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx
from reflected_jordan import build
from pure_resultant import clean,norm,necessary_res
from higher import setup

def restrict(f,ix,ctx):
    gone=set(range(len(f.degrees())))-set(ix)
    assert all(not f.degrees()[i] for i in gone)
    return ctx.from_dict({tuple(e[i] for i in ix):v for e,v in f.terms()})

def emit(n,p,branch):
    names,rows,_=build(n,p)
    es=rows[0][-1].context().gens();ell,g,k,h,s=es
    units=[ell,g,k]
    pivot=ell+k-1
    dst=['ell','g','k','h'] if branch=='generic' else ['ell','g','h','s']
    ids=[names.index(v) for v in dst];raw,vs=setup(dst,p);ctx=vs[0].context()
    if branch=='generic':
        f=rows[0][-1];den=f.derivative('s');num=den*s-f
        assert den and not num.derivative('s')
        assert clean(den,units+[pivot],p).is_constant()
        def sub(F):
            i=names.index('s');M=int(F.degrees()[i])
            cc=[{} for _ in range(M+1)]
            for e,c in F.terms():cc[e[i]][e[:i]+(0,)]=c
            R=F.context()
            return sum((R.from_dict(dd)*num**j*den**(M-j) for j,dd in enumerate(cc) if dd),R.constant(0))
        units.append(pivot)
    else:
        args=list(es);args[2]=1-ell
        def sub(F):return F.compose(*args)
        units=[ell,g,ell-1]
    results=[]
    for m,t,j,F in rows:
        z=clean(sub(F),units,p)
        if z:results.append((m,t,j,restrict(z,ids,ctx)))
    print('chart',branch,'dimensions',[tuple(map(int,f.degrees())) for _,_,_,f in results],flush=True)
    return dst,results

def generic(p,ell0,g0,count=5,n=7):
    names,rows=emit(n,p,'generic');fs=[f for _,_,_,f in rows]
    ell,g,k,h=fs[0].context().gens()
    units=[ell,g,k,ell+k-1]
    raw,ks=setup(['k'],p);ctx=ks[0].context()
    degs=[]
    out=None
    # All projected resultants below are formed before specializing ell or g.
    for i,j in combinations(range(len(fs)),2):
        if i:break
        R=clean(necessary_res(fs[i],fs[j],3),units,p)
        if not R:continue
        e0=R.context().constant(ell0);g1=R.context().constant(g0)
        spec=restrict(R.compose(e0,g1,k,h),[2],ctx)
        degree=int(R.degrees()[2]);actual=int(spec.degrees()[0])
        degs.append((degree,actual))
        print('project',i,j,'terms',len(R),'geometry degrees',R.degrees()[:3],'k endpoint',actual,flush=True)
        if not spec:continue
        out=spec if out is None else norm(out.gcd(spec),p)
        print('specialization gcd degree',out.degrees()[0],flush=True)
        if out.is_constant() and any(d==a and d>=0 for d,a in degs):
            print('PASS generic shape: one fixed k degree and coprime affine specializations');return True
        if len(degs)>=count:break
    print('UNFINISHED remaining factor',out.factor() if out is not None and out.degrees()[0]<60 else 'large',flush=True);return False

def resonance(p,ell0,g0,n):
    names,rows=emit(n,p,'resonant')
    F=[f for _,_,_,f in rows];e,g,h,s=F[0].context().gens()
    # Construct a matrix with weight (1,2) in h,s. Geometry remains entirely free.
    # Using the actual universal polynomials here captures identically vanishing highest slots.
    e0=e.context().constant(ell0);g1=g.context().constant(g0)
    from flint import nmod_mat,fmpq_mat
    for D in range(5,13):
        mons=[(a,b) for b in range(D//2+1) for a in range(D-2*b+1)]
        idx={v:i for i,v in enumerate(mons)}
        allrows=[]
        for f in F:
            bound=max(a+2*b for _,_,a,b in f.monoms())
            at=f.compose(e0,g1,h,s)
            for i,j in mons:
                if i+2*j>D-bound:continue
                rr=[0]*len(mons)
                for (_,_,a,b),c in at.terms():rr[idx[(i+a,j+b)]]=int(c) if p else c
                allrows.append(rr)
        if len(allrows)<len(mons):continue
        M=nmod_mat(allrows,p) if p else fmpq_mat(allrows)
        print('resonance matrix',D,len(allrows),len(mons),'rank',M.rank(),flush=True)
        if M.rank()==len(mons):
            print('PASS generic shape on the resonant profile pivot');return True
    print('UNFINISHED at highest cutoff');return False

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('branch',choices=['generic','resonant']);ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--ell',type=int,default=2);ap.add_argument('--g',type=int,default=3);ap.add_argument('--n',type=int,default=7)
    ap.add_argument('--count',type=int,default=5);a=ap.parse_args()
    ok=generic(a.prime,a.ell,a.g,a.count,a.n) if a.branch=='generic' else resonance(a.prime,a.ell,a.g,a.n)
    if not ok:raise SystemExit(3)
