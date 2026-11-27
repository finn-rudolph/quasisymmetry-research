# Last updated 2026-11-27 08:36 by X47
"""Relative T1 probes at the two pivot walls after introducing the integral ratio r=P/h."""
import argparse
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
from hcjets import P as PRIME, residue
from qslib import msolve, singular
from structure import polynomials

def first_rows(path,depth):
    _,R,fs=polynomials(path)
    x,z,w,h,s,a=R.gens()
    P=768*z**3*s+64*z*s**2*a-256*z*w*s+16*z**2*a-2*s**2*a+3*s*a**2+8*w*s-2*z*a
    U=[f.subs({'h':0})/P for f in fs]
    V=[R.from_dict({(m[0],m[1],m[2],m[3]-1,m[4],m[5]):c for m,c in f.terms() if 0<m[3]<=depth+1})
       for f in fs]
    return R,P,U,V

def at24(src,depth,relative=True):
    R,P,U,V=first_rows(src,depth)
    T=fmpq_mpoly_ctx.get(('x','z','s','a','r','h'),ordering='degrevlex')
    x,z,s,a,r,h=T.gens()
    L=8*s*(1-32*z)
    C=768*z**3*s+64*z*s**2*a+16*z**2*a-2*s**2*a+3*s*a**2-2*z*a
    output=[]
    zero=T.constant(0)
    for u,v in zip(U,V):
        d=max(u.degrees()[2],v.degrees()[2])
        poly=zero
        for f,lead in ((u,r),(v,T.constant(1))):
            by={}
            for (ix,iz,iw,k,is_,ia),c in f.terms():
                by.setdefault((int(iw),int(k)),{})[(ix,iz,is_,ia,0,0)]=c
            for (w,k),terms in by.items():
                coeff=T.from_dict(terms)*lead*L**(d-w)
                for j in range(min(w,depth-k)+1):
                    q=coeff*comb(w,j)*r**j*(-C)**(w-j)
                    if relative and j+k==depth:q=q.subs({'z':fmpq(1,24)})
                    poly+=q*h**(j+k)
        if poly:output.append(poly)
    return T,output,(s,z,8*z-1,32*z-1)

def at32(src,depth):
    R,P,U,V=first_rows(src,depth)
    x,z,w,h,s,a=R.gens()
    T=fmpq_mpoly_ctx.get(('x','z','w','s','a','h'),ordering='degrevlex')
    ps=[U[0]*P+h*V[0]]+[U[0]*V[i]-U[i]*V[0] for i in range(1,len(U))]
    out=[]
    for f in ps:
        g0=T.from_dict({(x,z,w,s,a,k):c for (x,z,w,k,s,a),c in f.terms() if k<depth})
        top=R.from_dict({(x,z,w,k,s,a):c for (x,z,w,k,s,a),c in f.terms() if k==depth}).subs({'z':fmpq(1,32)})
        g1=T.from_dict({(x,z,w,s,a,k):c for (x,z,w,k,s,a),c in top.terms()})
        if g0+g1:out.append(g0+g1)
    x,z,w,s,a,h=T.gens()
    return T,out,(s,z,8*z-1,24*z-1)

def run(a):
    select={'24':at24,'32':at32}
    failed=False
    for label in a.wall:
        T,rows,guards=select[label](a.normal,a.depth)
        h=T.gens()[-1];z=T.gens()[1]
        names=[str(v) for v in T.gens()]+['iv']
        guard=T.constant(1)
        for f in guards:guard*=f
        # Any divided factor is a listed unit even if z remains a genuine variable.
        weights={'x':3,'w':4,'s':1,'a':2,'r':4,'h':1,'z':1}
        def encode(f,iv=0):
            return {tuple(int(e)*weights[n] for e,n in zip(m,names))+(iv,):residue(c) for m,c in f.terms()}
        ps=[encode(f) for f in rows]
        g=encode(guard,a.guard_weight);g[(0,)*len(names)]=-1
        ps.extend((g,encode(h**(a.depth+1)),encode((int(label)*z-1)*h**a.depth)))
        work=Path(a.out+f'_{label}_order{a.depth}.ms')
        desc=msolve.write_input(work,ps,PRIME,names,keep_unused=True)
        print('wall',label,'target',a.depth,'rows',len(ps),'sizes',list(map(len,ps)),
              'input',desc.sha256,flush=True)
        if a.write_only:continue
        run=msolve.run_msolve(work,mode='g2',linalg=2,max_pairs=300,threads=a.threads,timeout=a.seconds,max_rss_gb=a.gb)
        print(label,run.summary(),flush=True)
        if not run.answer.ok:
            failed=True
            continue
        sc=[singular.ring(PRIME,names,name='wall_ring'),'ideal B='+',\n'.join(run.answer.basis)+';', 'attrib(B,"isSB",1);',
            singular.emit('relative_T1',f'reduce(h^{a.depth},B)==0'),singular.emit('dim','dim(B)')]
        r=singular.run('\n'.join(sc),timeout=min(a.seconds,120),max_rss_gb=a.gb)
        print(label,r.summary(),r.values if r.ok else r.reason,flush=True)
        failed=failed or not r.ok
    if failed:raise SystemExit(3)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('normal');p.add_argument('out')
    p.add_argument('--wall',choices=('24','32'),nargs='+',default=['24','32'])
    p.add_argument('--depth',type=int,default=1);p.add_argument('--guard-weight',type=int,default=4)
    p.add_argument('--threads',type=int,default=4);p.add_argument('--seconds',type=int,default=100);p.add_argument('--gb',type=float,default=2.7)
    p.add_argument('--write-only',action='store_true')
    run(p.parse_args())
