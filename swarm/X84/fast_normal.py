"""First normal equations in the fast chart on the unforced conic.
Use e as a formal constant in all differentiations, then evaluate e=t^p.
"""
from functools import lru_cache
from collections import defaultdict
from flint import fmpq as Q, fmpq_mpoly_ctx
from fast_chart import chart,NAMES

names=('c','ic','d','id','u','s','n','L','A','F')
K=fmpq_mpoly_ctx.get(names)
c,ic,d,id_,u,s,n,L,A,F=K.gens()
zero,one=K.constant(0),K.constant(1)
def red(f):
    terms=defaultdict(lambda:Q(0))
    for e,val in f.terms():
        if sum(e[6:])>1:continue
        k=list(e)
        for i in (0,2):
            v=min(k[i],k[i+1]);k[i]-=v;k[i+1]-=v
        terms[tuple(k)]+=val
    return K.from_dict(terms)
def clean(f):
    return red(f*c**int(f.degrees()[1])*d**int(f.degrees()[3])) if f else f

class Chart:
    def __init__(self):
        self.v=s-u
        self.field=[c*u,-ic*u,d*self.v,-id_*self.v,n,zero,zero,zero,zero,zero]
        # n=e^2 D^2c/c-u^2, the frozen-speed derivative of u.
        self.field[5]=red(-self.row('C3')*ic*id_/8)
        self.field[6]=red(-self.row('L4_W11')*ic*id_/32)
        assert self.row('C3')==self.row('L4_W11')==zero,(self.row('C3'),self.row('L4_W11'))
    def E(self,f):
        return red(sum((f.derivative(i)*v for i,v in enumerate(self.field) if v),zero))
    def row(self,name):
        jets={}
        for z,sgn in [('s',1),('y',-1)]:
            p=c+sgn*d
            jets[z]=p
            for j in range(1,7):
                p=self.E(p)
                jets[z+str(j)]=p
        out=zero
        for (h,l,a),poly in chart(name).items():
            if h<0:
                if name=='C3':out+=F
                # H30's L*A*chi is second order if chi tends to zero. It is not used on the o=4 cone.
                continue
            if h or l+a>1:continue
            mon=L**l*A**a
            for ex,co in poly.terms():
                p=K.constant(co)
                for var,i in zip(NAMES,ex):
                    if i:
                        assert var in jets,(var,name,h,l,a)
                        p=red(p*jets[var]**i)
                out+=p*mon
        return red(out)
    def columns(self,name):
        row=self.row(name)
        assert row==sum((v*row.derivative(i) for i,v in enumerate(K.gens()[6:],6)),zero)
        return [row.derivative(i) for i in range(6,10)]

def main():
    from itertools import combinations
    m=Chart()
    print('E(s)',m.field[5],'E(n)',m.field[6],flush=True)
    rows={}
    for key in ('H30','W30','W31','H41','H42'):
        f=m.columns(key)
        rows[key]=f
        print(key, [str(p.factor()) for p in f],flush=True)
    pivot=rows['W31']
    for key,cols in rows.items():
        print('remove n',key,[str(red(pivot[0]*v-cols[0]*p).factor()) for v,p in zip(cols[1:],pivot[1:])],flush=True)
    print('complete')
if __name__=='__main__':main()
