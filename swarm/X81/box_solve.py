"""Unimodular support changes on the physical torus and full modular elimination."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import numpy as np
from round_shear import HERE
from qslib import msolve
from even_exponent import build
from pure_resultant import norm

def optimizer(fs,idx,units,controls):
    rng=np.random.default_rng(3610)
    n=len(idx);nu=len(units);basis=np.eye(n,dtype=np.int64)
    U=[idx[k] for k in units];C=[idx[k] for k in controls]
    raw=[np.asarray(f.monoms(),dtype=np.int64) for f in fs]
    dirs=rng.integers(-8,9,(n,160))
    slim=[]
    for a in raw:
        proj=a@dirs
        take=np.unique(np.r_[np.argmax(proj,axis=0),np.argmin(proj,axis=0)])
        slim.append(a[take])
    def score(M,ss):
        dd=[]
        for a in ss:
            z=a@M.T
            dd.append(int((z.sum(axis=1)+a[:,C].sum(axis=1)).max()-z.min(axis=0).sum()))
        return max(dd),sum(dd)
    best=None
    for attempt in range(8):
        M=basis[U].copy()
        if attempt:
            for _ in range(attempt):M[rng.integers(nu)]*=-1
        prior=score(M,slim)
        for _ in range(45):
            answer=(prior,M)
            for i in range(nu):
                for v in [*M[:i],*M[i+1:],*basis[C]]:
                    for sign in (-1,1):
                        T=M.copy();T[i]+=sign*v
                        q=score(T,slim)
                        if q<answer[0]:answer=(q,T)
                T=M.copy();T[i]*=-1
                q=score(T,slim)
                if q<answer[0]:answer=(q,T)
            if answer[0]==prior:break
            prior,M=answer
        actual=score(M,raw)
        if best is None or actual<best[0]:best=actual,M
    return best

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=8);ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--fixed',default='');ap.add_argument('--opt',action='store_true')
    ap.add_argument('--pure',choices=['diag','shear']);ap.add_argument('--ell',type=Q)
    ap.add_argument('--map',default='');ap.add_argument('--weight',type=int,default=4)
    ap.add_argument('--run',action='store_true');ap.add_argument('--exact',action='store_true')
    ap.add_argument('--threads',type=int,default=4);ap.add_argument('--timeout',type=int,default=40);ap.add_argument('--memory',type=float,default=1.4)
    a=ap.parse_args()
    fixed={k:Q(v) for k,v in (z.split('=') for z in a.fixed.split(',') if z)}
    if a.pure:
        from even_exp_pure import build as pure_build
        from pure_resultant import clean
        assert not fixed
        names,rows,extra=pure_build(a.n,a.prime,a.pure=='diag',a.ell)
        ctx=rows[0][-1].context()
        ds=dict(zip(names,ctx.gens()))
        pressure=ds['v']
        unit=[ds['g'],ds['x'],ds['x']-1,pressure]+([ds['ell']] if 'ell' in ds else [])+extra
        fs=[clean(f,unit,a.prime) for _,_,_,f in rows]
    else:
        assert a.ell is None
        names,rows,fields=build(a.n,a.prime,fixed,verify=False)
        fs=[f for _,_,_,f in rows];pressure=fields[-1][0].f;extra=[]
    ctx=fs[0].context();idx={k:i for i,k in enumerate(names)}
    units=[k for k in ['ell','g','v','x'] if k in idx];controls=[k for k in names if k not in units]
    U=[idx[k] for k in units];C=[idx[k] for k in controls]
    if a.opt:
        cost,M=optimizer(fs,idx,units,controls)
        print('cost',cost,flush=True)
    elif a.map:
        M=np.array([list(map(int,line.split(','))) for line in a.map.split('/')],dtype=np.int64)
    else:M=np.eye(len(names),dtype=np.int64)[U]
    assert M.shape==(len(U),len(names))
    from sympy import Matrix
    assert abs(Matrix(M[:,U].tolist()).det())==1
    print('names',names,'unit-map','/'.join(','.join(map(str,row)) for row in M),flush=True)
    def convert(f):
        terms=f.terms();es=[];cs=[]
        for e,c in terms:es.append(e);cs.append(c)
        mat=np.array(es,dtype=np.int64);u=mat@M.T
        u-=u.min(axis=0)
        mat[:,U]=u
        return ctx.from_dict({tuple(map(int,e)):v for e,v in zip(mat,cs)})
    pol=[convert(f) for f in fs]
    guard=convert(pressure) if not a.pure else ctx.constant(1)
    for z in extra:guard*=convert(z)
    for i in U:guard*=ctx.gen(i)
    if 'x' in idx:guard*=convert(ctx.gen(idx['x'])-1)
    elif fixed.get('x')==1:raise ValueError('zero frequency')
    print('degrees',[int(f.total_degree()) for f in pol],'guard',int(guard.total_degree()),flush=True)
    scratch=HERE/'scratch';scratch.mkdir(exist_ok=True)
    label='evenexp' if not a.pure else 'evenexp_'+a.pure+'_'+str(a.ell).replace('/','over')
    inp=scratch/f'{label}_{a.n}_{a.prime}_{a.fixed}_{a.weight}.in'
    msolve.write_input(inp,pol,a.prime,variables=names,guards=[guard],guard_weight=a.weight)
    print(inp.name,'sha256',sha256(inp.read_bytes()).hexdigest(),flush=True)
    if a.run:
        la=2 if a.exact else 44;out=inp.with_suffix(f'.l{la}.out')
        rr=msolve.run_msolve(inp,out,threads=a.threads,timeout=a.timeout,max_rss_gb=a.memory,linalg=la,mode='g1',verbose=2,log_path=out.with_suffix('.log'))
        print(rr.summary(),flush=True)
        if not rr.answer.ok or (not rr.answer.is_unit and not a.exact):
            print('UNFINISHED: incomplete or nonunit probabilistic pass');raise SystemExit(3)
        print('UNIT' if rr.answer.is_unit else 'NONUNIT','modulo',a.prime)
    print('PASS')
if __name__=='__main__':main()
