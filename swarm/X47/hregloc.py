# Last updated 2026-11-27 02:20 by X47
"""Resolve the exact order-three obstruction by the linear x-pivot of E."""
import argparse
from collections import Counter
from pathlib import Path
from qslib import msolve,singular
from structure import polynomials

P=65521

def run(a):
    names,R,forms=polynomials(a.forms)
    x,z,s,k=R.gens()
    E=forms[0]
    xcoef=E.derivative(0)
    xconst=E-xcoef*x
    assert not xcoef.degrees()[0] and not xconst.degrees()[0]
    guards=[s,z,8*z-1,24*z-1,32*z-1]
    def remove(f,gs=guards):
        for g in gs:
            while f and not f%g:f=f/g
        return f
    pivot=remove(xcoef)
    print('primitive x pivot',len(pivot),'terms; order 2 x-constant',len(xconst),flush=True)
    guard=s*z*(8*z-1)*(24*z-1)*(32*z-1)
    for label in ('regular','pivot_zero'):
        if label=='regular':
            rows=[]
            for f in forms[1:]:
                d=int(f.degrees()[0]);p=R.constant(0)
                for i in range(d+1):
                    c=R.from_dict({(0,)+m[1:]:q for m,q in f.terms() if m[0]==i})
                    p+=c*(-xconst)**i*xcoef**(d-i)
                p=remove(p,guards+[pivot])
                if p:rows.append(p)
            gf=guard*pivot
            ii=[1,2,3];weights=(1,2,2)
        else:
            rows=forms[1:]+[pivot,xconst]
            gf=guard
            ii=[0,1,2,3];weights=(4,1,2,2)
        vs=[names[i] for i in ii]+['iv']
        def mod(c):return int(c.p)*pow(int(c.q),-1,P)%P
        def data(f,iv=0):return {tuple(int(m[i])*w for i,w in zip(ii,weights))+(iv,):mod(c) for m,c in f.terms()}
        pars=[data(f) for f in rows if f];g=data(gf,4)
        g[(0,)*len(vs)]=-1;pars.append(g)
        dest=Path(a.out).with_suffix('.'+label+'.ms')
        info=msolve.write_input(dest,pars,P,vs,keep_unused=True)
        print(label,'necessary row lengths',list(map(len,rows)),info.sha256,flush=True)
        ans=msolve.run_msolve(dest,mode='g2',linalg=2,threads=4,max_pairs=300,timeout=85,max_rss_gb=2.6)
        print(label,ans.summary(),flush=True)
        if ans.answer.ok:
            sc=[singular.ring(P,vs),'ideal G='+',\n'.join(ans.answer.basis)+';', 'attrib(G,"isSB",1);',
                singular.emit('dim','dim(G)'),singular.emit('vdim','vdim(G)')]
            ck=singular.run('\n'.join(sc),timeout=25,max_rss_gb=2.4)
            print(label,ck.summary(),ck.values if ck.ok else ck.reason,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('forms');p.add_argument('out');a=p.parse_args();run(a)
