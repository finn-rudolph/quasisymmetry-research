"""Independent lift of the extra signed top rows on X153's boundary field."""
from p_rows import *
from hnormal import expr
from jet import group
import time
saved=Path(__file__).parent/'scratch'
def prepared(src=None):
    q=End('u');q.extend()
    if src is None and all((saved/f'P_{key}.txt').is_file() for key in 'NAB'):
        H={key:fmpq_mpoly((saved/f'P_{key}.txt').read_text(),q.ctx) for key in 'NAB'}
    else:
        cache=src is None
        if cache:src=raw()
        r,F=src
        H={}
        for key,degree,power in zip('NAB',[5,6,8],[0,1,2]):
            h=liftN(q,r,F[key],degree)
            h=q.red(h*q.g['n']**power)
            assert h.degrees()[q.idx['n']]<=0 and h.degrees()[q.idx['ni']]<=0
            H[key]=h
            if cache:(saved/f'P_{key}.txt').write_text(str(h))
    g=q.g
    j,x,v,a,b,s,y,w=(g[i] for i in 'J x v a b s y K'.split())
    mp=dict(v=-j*(1+v),b=j*(2+b),s=j*(s-4))
    q.vars='x v a b s y K'.split()
    q.wt={k:1 for k in q.vars}
    # convert full scaled field at c=m=0
    q.field['K']+=3*w*(x-a+b*v)
    q.ff={}
    for k,h in q.field.items():
        f=q.map(h,**mp)
        if k=='v':f=q.red(j*f)
        if k in ('b','s'):f=q.red(-j*f)
        q.ff[k]=f
    q.R=q.map(q.R.subs(dict(K=0))-3*w/4,**mp)
    q.M=sy.Matrix([[expr(q,h.derivative(q.idx[k]).subs({j:0 for j in q.vars})) for k in q.vars] for h in [q.ff[nm] for nm in q.vars]])
    assert set(q.ff.keys())==set(q.vars)
    return q,{key:q.map(h,**mp) for key,h in H.items()}
def series(q,H,N=8):
    G=Fast(q,N)
    G.free[6]=G.free.pop(3)
    G.solve(False)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    rows={'R':G.red}
    for key,r0 in H.items():
        q.R=r0
        T=Fast(q,N);T.xs=G.xs
        rows[key]=[G.zero]+[T.coeff('R',i).compose(X,Y,B,V,A,G.C0,W,d,h) for i in range(1,N+1)]
    return G,rows
def info(G,rows):
    print("C",G.C0,flush=True)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    for j in range(1,G.N+1):
        print("order",j,flush=True)
        vs={k:a[j] for k,a in rows.items()}
        for k,z in vs.items():
            if z:print(k,len(z),z.factor() if len(z)<43 else list(z.degrees()),flush=True)
        if vs['R']:
            for k,z in vs.items():
                if k=='R':continue
                q,r=divmod(z,vs['R'])
                print(k,'remainder',len(r),str(q)[:120],flush=True)
def main(n=8):
    G,rows=series(*prepared(),n)
    info(G,rows)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
