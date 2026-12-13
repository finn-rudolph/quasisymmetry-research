"""Signed boundary with inverse unscaled tilt. Coordinates x,t,a,b,s,Y,W,U."""
from section import Lift,expr,sp
from positive import Fast,qq,fmpq_mpoly_ctx,defaultdict
import sys

def wide():
    q=Lift('u')
    q.lift()
    x,t,a,b,s,y,w,U=[q.g[k] for k in 'x v a b s y K u'.split()]
    lam=a-b*t
    q.vars.append('u')
    q.FF['u']=(2-x-2*a-3*lam)*U
    q.R0+=2*U
    q.N0+=4*(lam-2)*U/15
    q.H0=q.D(q.N0,q.FF)+(2*a+5*lam)*q.N0
    return q

def points(q):
    vals=[(0,1,2),(0,sp.I,0),(-4,1,1),(-4,1,2),(-4,1,3)]
    return dict(zip(('P','D','B1','B2','B3'),[dict(q.point(*v),u=0) for v in vals]))

def linear(q,pt,second='N',show=True):
    keys=q.vars
    rows=[q.FF[k] for k in keys]+[q.R0]+([getattr(q,second+'0')] if second else [])
    for f in rows:assert not sp.expand(expr(q,f,pt))
    L=sp.Matrix([[sp.expand(expr(q,f.derivative(q.idx[k]),pt)) for k in keys] for f in rows])
    m=len(keys)
    M=L[:m,:]; LL=L[m:,:]
    J=sp.Matrix.vstack(*[LL*M**i for i in range(m)])
    kernel=J.nullspace()
    N=sp.Matrix.hstack(*kernel) if kernel else sp.zeros(m,0)
    s=N.T.rref()[1]
    p=(N[s,:].inv()*(M*N)[s,:]).charpoly().as_expr() if s else 1
    if show:print(second,'spec',sp.factor(M.charpoly().as_expr()),'on kernel',sp.factor(p),flush=True)
    if show:
        for ev in M.eigenvals():
            if ev.is_Rational and ev>0:
                ker=(M-ev*sp.eye(m)).col_join(LL).nullspace()
                if ker:print('    ',ev,[list(v) for v in ker])
    return L

class Recurrence(Fast):
    def __init__(self,q,pt,depth,rate,free,second='N',names='X Y T A B C U W d h'):
        self.q=q; self.N=depth
        self.names=names.split()
        self.idx={k:i for i,k in enumerate(self.names)}
        self.ctx=c=fmpq_mpoly_ctx.get(self.names)
        self.g=dict(zip(self.names,c.gens()))
        self.zero,self.one=c.constant(0),c.constant(1)
        self.vars=q.vars
        self.xs={j:[self.zero]*(depth+1) for j in self.vars}
        self.free={i:[(k,self.g[v]) for k,v in L] for i,L in free.items()}
        self.rate=rate
        self.data={}
        mp={k:q.g[k]+qq(pt[k]) for k in self.vars}
        rows={**q.FF,'R':q.R0}
        if second:rows[second]=getattr(q,second+'0')
        d,h=self.g['d'],self.g['h']
        for nm,f in rows.items():
            tab=defaultdict(lambda:self.zero)
            f=q.map(f,**mp)
            for mon,coef in f.to_dict().items():
                w={j:i for j,i in zip(q.names,mon) if i}
                val=coef*d**w.pop('d',0)*h**w.pop('H',0)
                key=tuple(j for j in self.vars for _ in range(w.pop(j,0)))
                assert not w and key,(nm,w,key)
                tab[key]+=val
            self.data[nm]=tab
        self.eqs=list(rows)
        self.memo={}
        self.M=sp.Matrix([[sp.Rational(str(self.data[nm].get((k,),self.zero))) for k in self.vars] for nm in self.eqs])

    def solve(self,verbose=False):
        self.rows=[];self.by=[];self.labels=[]
        m=len(self.vars)
        for i in range(1,self.N+1):
            rhs=[-self.coeff(nm,i,2) for nm in self.eqs]
            M=self.M-sp.eye(len(self.eqs),m)*self.rate*i
            slots=self.free.get(i,[])
            for nm,h in slots:
                M=M.col_join(sp.Matrix([[int(k==nm) for k in self.vars]]))
                rhs.append(h)
            ind=M.T.rref()[1]
            assert len(ind)==m,(i,slots,M.nullspace())
            inv=M[ind,:].inv()
            def dot(co,V):return sum((qq(e)*f for e,f in zip(co,V) if e),self.zero)
            result=[dot(row,[rhs[j] for j in ind]) for row in inv.tolist()]
            defects=[]
            for l,(row,h) in enumerate(zip(M.tolist(),rhs)):
                f=dot(row,result)-h
                if f:
                    assert l<len(self.eqs),(i,l,f)
                    defects.append(f)
                    self.rows.append(f)
                    self.labels.append((i,self.eqs[l]))
                    if verbose:print('order',i,self.eqs[l],len(f),f.factor() if len(f)<12 else '-',flush=True)
            self.by.append(defects)
            for k,h in zip(self.vars,result):self.xs[k][i]=h
            for k in self.vars:
                assert (self.coeff(k,i)-qq(self.rate*i)*self.xs[k][i]) in defects+[self.zero]
        return self

def main():
    q=wide()
    for name,pt in points(q).items():
        print(name)
        linear(q,pt,'H' if name=='D' else 'N')

if __name__=='__main__':
    try:main()
    except Exception:
        import traceback; traceback.print_exc(); raise SystemExit(3)

