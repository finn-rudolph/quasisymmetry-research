"""Generic finite-t, infinite-s face for a surface whose centre x is algebraic over t."""
from functools import lru_cache
from super_faces import polys,NAMES,R
from flint import fmpq_mpoly_ctx
from qslib import singular
K=fmpq_mpoly_ctx.get(('r','i','u','v','z'))
r,inv,u,v,z=K.gens()
zero,one=K.constant(0),K.constant(1)

@lru_cache(None)
def pieces(key):
    f=polys()[key]
    pieces=[]
    for e,co in f.terms():
        term={k:int(n) for k,n in zip(NAMES,e) if n}
        ss=[term.pop('s' if j==0 else 's'+str(j),0) for j in range(11)]
        yy=[term.pop('y' if j==0 else 'y'+str(j),0) for j in range(11)]
        h=sum((j+1)*(p+q) for j,(p,q) in enumerate(zip(ss,yy)))
        pieces.append((h,term,ss,yy,co))
    high=max(p[0] for p in pieces)
    pp=[(term,ss,yy,co) for h,term,ss,yy,co in pieces if h==high]
    power=pp[0][0].get('t',0)
    assert all(term=={'t':power} for term,ss,yy,co in pp),(key,[x[0] for x in pp[:5]])
    return pp

class Model:
    def __init__(self):
        self.field=[v-r*u,2*r*(v-r*u)*inv**2,-2*u*u,z-2*u*v,-3*u*z]
        self.field[2]-=self.row('C3')/4
        self.field[4]-=self.row('L4_W11')*inv/8
        assert not self.row('C3')
        assert not self.reduce(self.row('L4_W11'))
        self.field=[self.reduce(f) for f in self.field]
    def reduce(self,f):
        # r^2*i = i-1. The resulting polynomial has at most one r in every
        # monomial involving the inverse.
        rem=zero
        while f:
            d={}
            for e,cf in f.terms():
                if e[0]>=2 and e[1]:
                    q=list(e);q[0]-=2
                    q=tuple(q);d[q]=d.get(q,0)+cf
                    q=list(q);q[1]-=1;q=tuple(q);d[q]=d.get(q,0)-cf
                else:rem+=K.term(cf,e)
            f=K.from_dict(d)
        return rem
    def E(self,f):
        return self.reduce(sum((f.derivative(i)*v0 for i,v0 in enumerate(self.field)),zero))
    def jets(self):
        s=[one];y=[r]
        for j in range(6):
            s.append(self.reduce(self.E(s[-1])+(j+1)*u*s[-1]))
            y.append(self.reduce(self.E(y[-1])+(j+1)*u*y[-1]))
        return s,y
    def row(self,k):
        S,Y=self.jets();tot=zero
        for term,ss,yy,co in pieces(k):
            f=K.constant(co)
            for j,n in enumerate(ss):
                if n:f*=S[j]**n
            for j,n in enumerate(yy):
                if n:f*=Y[j]**n
            tot+=f
        return self.reduce(tot)

def evaluate(prime,dep,sample=None):
    m=Model();keys=('H30','W30','W31','H40','H41','H42','H43','H44')
    pp=[m.row(k) for k in keys]
    base=pp.copy()
    for i in range(dep):
        base=[m.E(f) for f in base];pp+=base
    print('face term counts',[(k,len(f)) for k,f in zip(keys,pp)],flush=True)
    body=f'ring R={prime},(r,i,u,v,z),dp; short=0;\n'
    body+='ideal I='+','.join(map(str,pp))+';\n'
    if sample is None:
        body+=f'ring K=({prime},r),(u,v,z),dp; short=0; map e=R,r,1/(1-r^2),u,v,z;\n'
    else:
        from fractions import Fraction
        inverse_value=Fraction(1,1-sample**2)
        body+=f'ring K={prime},(u,v,z),dp; short=0; map e=R,{sample},{inverse_value},u,v,z;\n'
    body+='option(redSB); ideal G=std(e(I));\n'+singular.emit('dimension','dim(G)')+'\n'+singular.emit('size','size(G)')+'\n'
    body+='int j; for(j=1;j<=size(G);j++){print("BASIS "+string(G[j]));}\n'
    out=singular.run(body,timeout=105,max_rss_gb=2)
    if not out.ok:print(out.summary(),out.error_lines[:4]);raise SystemExit(3)
    print(out.values,flush=True)
    for line in out.output.splitlines():
        if line.startswith('BASIS '):print(line,flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    evaluate(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else None)
