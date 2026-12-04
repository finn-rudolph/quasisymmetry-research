"""Guarded full test of the reflected horizontal Jordan equations."""
import argparse
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
from round_shear import HERE
from reflected_jordan import build
from higher import setup
from qslib import msolve

def convert(f,ctx,idx,transform,shift):
    # The exponent columns of g,k change by GL(2,Z); h,s can be rescaled by units.
    terms={}
    for e,c in f.terms():
        z=list(e);a,b=e[idx['g']],e[idx['k']]
        h=e[idx['h']] if 'h' in idx else 0
        s=e[idx['s']] if 's' in idx else 0
        z[idx['g']]=transform[0]*a+transform[1]*b+shift[0]*h+shift[1]*s
        z[idx['k']]=transform[2]*a+transform[3]*b+shift[2]*h+shift[3]*s
        terms[tuple(z)]=c
    lo=[min(e[i] for e in terms) if i in (idx['g'],idx['k']) else 0 for i in range(len(idx))]
    return ctx.from_dict({tuple(a-b for a,b in zip(e,lo)):c for e,c in terms.items()})

def search(fs,names):
    import numpy as np
    from itertools import product
    idx={k:i for i,k in enumerate(names)}
    # The maximum total degrees can be optimized on the Newton supports, using their exponents only.
    raw=[np.array(f.monoms(),dtype=int) for f in fs]
    samples=[r[::max(1,len(r)//140)] for r in raw]
    def score(T,P,rows,limit=1000):
        high=0;total=0
        for ar in reversed(rows):
            r=ar.T
            a,b=r[idx['g']],r[idx['k']]
            h=r[idx['h']] if 'h' in idx else 0
            s=r[idx['s']] if 's' in idx else 0
            l=T[0]*a+T[1]*b+P[0]*h+P[1]*s
            q=T[2]*a+T[3]*b+P[2]*h+P[3]*s
            cost=int((ar.sum(axis=1)-a-b+l+q).max()-l.min()-q.min())
            high=max(high,cost);total+=cost
            if high>limit:break
        return high,total
    trans=[t for t in product(range(-2,3),repeat=4) if abs(t[0]*t[3]-t[1]*t[2])==1]
    trans=sorted(trans,key=lambda t:score(t,(0,0,0,0),samples))[:12]
    opt=None
    for t in trans:
        s=(0,0,0,0);best=score(t,s,raw)
        for _ in range(3):
            prev=s
            for j in range(4):
                alts=[tuple(v if i==j else s[i] for i in range(4)) for v in range(-5,6)]
                best,s=min((score(t,h,raw,best[0]),h) for h in alts)
            if prev==s:break
        if opt is None or best<opt[0]:opt=(best,t,s)
    return opt

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=8)
    ap.add_argument('--prime',type=int,default=40009);ap.add_argument('--weight',type=int,default=4)
    ap.add_argument('--fixed',default='');ap.add_argument('--opt',action='store_true')
    ap.add_argument('--map',default='1,0,0,1,0,0,0,0')
    ap.add_argument('--run',action='store_true');ap.add_argument('--exact',action='store_true')
    ap.add_argument('--threads',type=int,default=4);ap.add_argument('--memory',type=float,default=1.4)
    ap.add_argument('--timeout',type=int,default=40)
    a=ap.parse_args()
    fixed={k:Q(v) for k,v in (z.split('=') for z in a.fixed.split(',') if z)}
    names,rows,fields=build(a.n,a.prime,fixed)
    fs=[f for m,k,j,f in rows];pressure=fields[-1][0].f
    if a.opt:
        score,T,P=search(fs,names)
        print('optimized max and sum',score,'map',T+P,flush=True)
    else:
        vals=tuple(map(int,a.map.split(',')));T,P=vals[:4],vals[4:]
    assert len(P)==4 and abs(T[0]*T[3]-T[1]*T[2])==1
    idx={k:i for i,k in enumerate(names)};ctx=fs[0].context()
    pol=[convert(f,ctx,idx,T,P) for f in fs]
    guard=convert(pressure,ctx,idx,T,P)*ctx.gen(idx['g'])*ctx.gen(idx['k'])
    if 'ell' in idx:guard*=ctx.gen(idx['ell'])
    print('degrees',[int(f.total_degree()) for f in pol],'pressure guard terms',len(pressure),flush=True)
    inp=HERE/'scratch'/f'reflect_{a.n}_{a.prime}_{a.fixed}_{a.weight}.in'
    msolve.write_input(inp,pol,a.prime,variables=names,guards=[guard],guard_weight=a.weight)
    print(inp.name,'sha256',sha256(inp.read_bytes()).hexdigest(),flush=True)
    if a.run:
        la=2 if a.exact else 44
        out=inp.with_suffix(f'.l{la}.out')
        result=msolve.run_msolve(inp,out,timeout=a.timeout,threads=a.threads,max_rss_gb=a.memory,linalg=la,mode='g1',verbose=2,log_path=out.with_suffix('.log'))
        print(result.summary(),flush=True)
        if not result.answer.ok or (not result.answer.is_unit and not a.exact):
            print('UNFINISHED: incomplete or nonunit probabilistic pass');raise SystemExit(3)
        print('UNIT' if result.answer.is_unit else 'NONUNIT','modulo',a.prime,flush=True)
    print('PASS')
if __name__=='__main__':main()
