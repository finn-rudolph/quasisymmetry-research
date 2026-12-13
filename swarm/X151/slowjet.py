"""Obstructions in the half-speed bounded expansion for common profile tests."""
from bmix import *
import sys
from flint import fmpq_mpoly
from pathlib import Path
cache=Path(__file__).parent/'scratch'
def fq(a,u):
    return fmpq_mpoly(str(sy.factor(u)).replace("**","^"),a.ctx) if u else a.zero
def get(src,j,Nmax=4,save=False,lower=False):
    sl={k:f for k,f in src[1].items() if k in ['C','Q','M','C43']}
    ps,extras=partners((src[0],sl),j)
    a=Slow(1,src if not lower else (src[0],{k:f for k,f in sl.items() if k!='C43'}),Nmax)
    g=a.g
    h=a.evaluate(0)
    h=a.solve(h,'M','c30',0)
    h=a.solve(h,'C','H',0)
    assert not any(h.values())
    # Absorb imaginary signs into e13, e31
    a.replace(dict(c12=(g["C"]-3*g["b20"])/4,I4=g["F"]*g["ni"],e31=g["S"]*g["e31"],e13=g["S"]*g["e13"],c21=g["S"]*g["c21"]))
    a.replace({str(k):fq(a,u) for k,u in ps.items() if k in (d,W,C)})
    objs=[]
    for key,t0 in enumerate(extras):
        objs.append(('J'+str(key),fq(a,t0.subs(N,n**4))))
    print('begin',j,flush=True)
    for o in range(1,Nmax+1):
        a.extend()
        h=a.evaluate(o)
        for k,t0 in [('Ric','X'),('Q','V'),('C','U')]:
            if h[k].derivative(a.idx[t0]):h=a.solve(h,k,t0,0,False)
        if o in (2,3):
            l='X' if o==2 else 'V'
            u='A' if o==2 else 'P'
            val=g[u] if o==2 else g[u]*g['ni']**2
            a.replace({l:val})
            h=a.plug(h,{l:val})
        for k,t0 in h.items():
            if not t0:continue
            deg=t0.degrees()[a.idx['S']]
            if deg==1:t0=a.red(-g['S']*t0)
            assert not t0.derivative(a.idx['S'])
            print(o,k,len(t0),' '.join(j+str(int(e)) for j,e in zip(a.names,t0.degrees()) if e>0),flush=True)
            objs.append((k+str(o),t0))
    pol={}
    names='A P e31 e13 e40 e22 e04 pp2 c21 F b20 N L Z'.split()
    ctx=fmpq_mpoly_ctx.get(names)
    for key,t0 in objs:
        data={}
        r0=e0=None
        for m,v in t0.to_dict().items():
            vs={k:int(i) for k,i in zip(a.names,m) if i}
            e,r=divmod(vs.pop('nu',0)-vs.pop('ni',0),4)
            if r0 is None:r0=r
            assert r==r0,(r,r0,key,vs)
            assert set(vs)<=set(names)
            vs['N']=e
            if e0 is None or e<e0:e0=e
            m=tuple(vs.get(k,0) for k in names)
            assert m not in data
            data[m]=v
        def shift(m):
            return tuple(i-e0*(k=='N') for k,i in zip(names,m))
        pol[key]=ctx.from_dict({shift(m):v for m,v in data.items()})
    if save:
        (cache/f"slow{j}_{Nmax}.txt").write_text(' '.join(names)+'\n'+''.join(f'{k} {v}\n' for k,v in pol.items()))
    return ctx,pol
def own(j=3,depth=4,refresh=False):
    file=cache/f"slow{j}_{depth}.txt"
    if not refresh and file.is_file():
        names,*rows=file.read_text().splitlines()
        ctx=fmpq_mpoly_ctx.get(names.split())
        return ctx,{k:fmpq_mpoly(u,ctx) for k,u in (s.split(' ',1) for s in rows)}
    return get(load(3),j,depth,True)
if __name__=='__main__':
    own(*map(int,sys.argv[1:]))
