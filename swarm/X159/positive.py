"""Positive directions for the seven-variable section in tilt.py."""
import sys
from tilt import boundary,points,linear,sp,fmpq
from end_fast import Fast,defaultdict,fmpq_mpoly_ctx

def qq(z):
    r=sp.Rational(z)
    return fmpq(int(r.p),int(r.q))

class Positive(Fast):
    def __init__(self,q,tag,depth,second='H'):
        self.q=q; self.N=depth; self.tag=tag
        self.names='Y B T A V W'.split()
        self.ctx=c=fmpq_mpoly_ctx.get(self.names)
        self.g=dict(zip(self.names,c.gens()))
        self.zero,self.one=c.constant(0),c.constant(1)
        self.vars=q.vars
        self.xs={j:[self.zero]*(depth+1) for j in self.vars}
        Y,B,T,A,V,W=c.gens()
        self.free={'P':{1:[('y',Y),('s',B)],2:[('v',T),('a',A)],3:[('z',V)]},
                   'B2':{1:[('z',V)]},
                   'B3':{1:[('y',Y)],2:[('z',V)],3:[('v',T)]}}[tag]
        self.rate=1 if tag=='B2' else 2
        self.data={}
        pt=points(q)[tag]
        mp={k:q.g[k]+qq(pt[k]) for k in self.vars}
        rows={**q.FF,'R':q.R0,'N':q.N0,'H':q.H0}
        for nm,f in rows.items():
            tab=defaultdict(lambda:self.zero)
            f=q.map(f,**mp)
            for mon,c in f.to_dict().items():
                w={j:i for j,i in zip(q.names,mon) if i}
                key=tuple(j for j in self.vars for _ in range(w.pop(j,0)))
                assert not w and key
                tab[key]+=c
            self.data[nm]=tab
        self.eqs=self.vars+['R']+([second] if second else [])
        self.memo={}
        self.M=sp.Matrix([[sp.Rational(str(self.data[nm].get((k,),self.zero))) for k in self.vars] for nm in self.eqs])

    def solve(self,verbose=False):
        self.rows=[];self.by=[]
        for i in range(1,self.N+1):
            rhs=[-self.coeff(nm,i,2) for nm in self.eqs]
            M=self.M-sp.eye(len(self.eqs),7)*self.rate*i
            slots=self.free.get(i,[])
            for nm,h in slots:
                M=M.col_join(sp.Matrix([[int(k==nm) for k in self.vars]]))
                rhs.append(h)
            ind=M.T.rref()[1]
            assert len(ind)==7
            inv=M[ind,:].inv()
            def dot(co,V):return sum((qq(e)*f for e,f in zip(co,V) if e),self.zero)
            result=[dot(row,[rhs[j] for j in ind]) for row in inv.tolist()]
            defects=[]
            for l,(row,h) in enumerate(zip(M.tolist(),rhs)):
                f=dot(row,result)-h
                if f:
                    assert l<len(self.eqs)
                    defects.append(f)
                    self.rows.append(f)
                    if verbose:print('order',i,self.eqs[l],len(f),f.factor() if len(f)<12 else '-',flush=True)
            self.by.append(defects)
            for k,h in zip(self.vars,result):self.xs[k][i]=h
            for k in self.vars:
                assert (self.coeff(k,i)-self.rate*i*self.xs[k][i]) in defects+[self.zero]
        return self

