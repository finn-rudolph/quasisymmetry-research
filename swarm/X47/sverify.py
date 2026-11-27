# Last updated 2026-11-26 23:55 by X47
"""Check s^4-boundary hypotheses separately. Remove terms in known monomial generators before rational division."""
import argparse,hashlib,pickle
from pathlib import Path
from fractions import Fraction
from qslib import singular,msolve

def load(path):
    data=Path(path).read_bytes()
    print(path,hashlib.sha256(data).hexdigest(),flush=True)
    return pickle.loads(data)

def run(a):
    d=load(a.core); b=load(a.basis)
    ns=b['vars']
    assert ns==['k3v1','k3v3','k4v4','h','g1','zg','s'] and d['names']==['k3v1','k3v3','k4v4','h','s','g1']
    assert b['args']['wk']=='3,2,4' and b['args']['k']==4 and b['args']['gw']==4
    G=[{tuple(map(int,m)):Fraction(*v) for m,v in f.items()} for f in b['basis']]
    assert all(v.denominator%65521 for f in G for v in f.values())
    lm=lambda f:max(f,key=lambda m:(sum(m),tuple(-i for i in reversed(m))))
    assert all(f[lm(f)]==1 for f in G)
    pure=[next(iter(f)) for f in G if len(f)==1]
    assert (0,0,0,0,0,0,4) in pure
    J=[]
    for f in d['polys']:
        J.append({(3*int(x),2*int(y),4*int(w),int(h),int(g),0,int(s)):Fraction(*c)
                  for (x,y,w,h,s,g),c in f.items() if s<5})
    J+=[{(0,0,0,1,1,4,0):1,(0,)*7:-1},{(0,0,0,0,0,0,5):1}]
    if a.test=='mod':
        path=Path(a.work)/'sunit_trunc.ms'
        info=msolve.write_input(path,J,65521,ns,keep_unused=True)
        rr=msolve.run_msolve(path,mode='g2',threads=4,timeout=a.timeout,max_rss_gb=a.mem)
        print(info.sha256,rr.summary(),flush=True)
        if not rr.answer.ok: raise SystemExit(3)
        H=[msolve.parse_polynomial(f,ns) for f in rr.answer.basis]
        canon=lambda h: {tuple(sorted((m,int(c)%65521) for m,c in f.items() if int(c)%65521)) for f in h}
        red=[{m:c.numerator*pow(c.denominator,-1,65521)%65521 for m,c in f.items()} for f in G]
        ok=canon(red)==canon(H)
        print('coefficient equality of both reduced bases at p, including s^4:',ok,flush=True)
        if not ok: raise SystemExit(3)
        return
    if a.test=='inc':
        J=[{m:c for m,c in f.items() if not any(all(i>=j for i,j in zip(m,b)) for b in pure)} for f in J]
    sc=[singular.ring(0,ns),singular.ideal(G,ns,name='GG')]
    if a.test=='gb':
        if a.fault:
            sc += ['GG[1]=GG[1]+1;']
        sc+=[singular.emit('ok','system("verifyGB",GG)')]
    else:
        sc+=['attrib(GG,"isSB",1);',singular.ideal(J,ns),singular.emit('ok','size(reduce(I,GG))==0')]
    ans=singular.run('\n'.join(sc),timeout=a.timeout,max_rss_gb=a.mem,cores=a.cores)
    print(a.test,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok or ans.values['ok']!=('0' if a.fault else '1'): raise SystemExit(3)

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('test',choices=['gb','inc','mod'])
    cli.add_argument('core'); cli.add_argument('basis')
    cli.add_argument('--timeout',type=int,default=100); cli.add_argument('--mem',type=float,default=2.5)
    cli.add_argument('--fault',action='store_true')
    cli.add_argument('--cores',default=None); cli.add_argument('--work',default='swarm/X47/scratch')
    run(cli.parse_args())
