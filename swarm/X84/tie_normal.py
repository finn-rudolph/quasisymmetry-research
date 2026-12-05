"""First transverse rows at each forced supercritical residue configuration."""
from functools import lru_cache
from collections import defaultdict
from itertools import combinations
from flint import fmpq as Q, fmpq_mpoly_ctx
from fast_chart import chart,NAMES
names=('c','ic','d','id','u','iu','F','n','z','L','A')
K=fmpq_mpoly_ctx.get(names)
c,ic,d,id_,u,iu,F,n,z,L,A=K.gens()
zero,one=K.constant(0),K.constant(1)

def red(f):
    terms=defaultdict(lambda:Q(0))
    for e,val in f.terms():
        if sum(e[7:])>1:continue
        k=list(e)
        for i in (0,2,4):
            v=min(k[i],k[i+1]);k[i]-=v;k[i+1]-=v
        terms[tuple(k)]+=val
    return K.from_dict(terms)

def clean(f):
    if not f:return f
    df=f.degrees()
    return red(f*c**int(df[1])*d**int(df[3])*u**int(df[5]))
class Chart:
    def __init__(self,shape):
        self.shape=shape
        if shape=='affine':
            dc,dd,du,dn=u,-F*iu/16+n,z,zero
            idx=7
        elif shape=='quadratic':
            dc,dd,du,dn=n,u,zero,z
            idx=4
        else:raise ValueError(shape)
        self.field=[dc,red(-ic**2*dc),dd,red(-id_**2*dd),du,red(-iu**2*du),zero,dn,zero,zero,zero]
        self.field[idx]=red(-self.row('C3')*ic/8)
        self.field[5]=red(-iu**2*self.field[4])
        self.field[8]=red(-self.row('L4_W11')*id_/32)
        assert self.row('C3')==self.row('L4_W11')==zero,(self.row('C3'),self.row('L4_W11'))
    def E(self,f):
        return red(sum((f.derivative(i)*v for i,v in enumerate(self.field) if v),zero))
    def row(self,name):
        jets={}
        for sg,sign in [('s',1),('y',-1)]:
            p=c+sign*d
            jets[sg]=p
            for j in range(1,7):
                p=self.E(p)
                jets[sg+str(j)]=p
        out=zero
        for (h,l,a),pp in chart(name).items():
            if h<0:
                if name=='C3':out+=F
                elif name=='H32':out+=2*F*jets['s1']
                # remaining H30,H40 terms have l+a-2>=2.
                else:assert l+a+2*h>=2
                continue
            if h or l+a>1:continue
            mon=L**l*A**a
            for ex,co in pp.terms():
                p=K.constant(co)
                for var,i in zip(NAMES,ex):
                    if i:
                        assert var in jets,(var,name,h,l,a)
                        p=red(p*jets[var]**i)
                out+=p*mon
        return red(out)
    def cols(self,key,depth=0):
        f=self.row(key)
        for _ in range(depth):f=self.E(f)
        assert f==sum((v*f.derivative(i) for i,v in enumerate(K.gens()[7:],7)),zero)
        return [f.derivative(i) for i in range(7,11)]

def det(mat):
    if len(mat)==1:return mat[0][0]
    return red(sum(((-1)**i*v*det([r[:i]+r[i+1:] for r in mat[1:]]) for i,v in enumerate(mat[0])),zero))

def main(shape):
    m=Chart(shape)
    rows={k:m.cols(k) for k in ['H30','W30','W31','H40','H41','H42']}
    for k in ('H30','W30','W31'):rows['D'+k]=m.cols(k,1)
    div=zero
    for ks in combinations(rows,4):
        f=clean(det([rows[k] for k in ks]))
        if f:
            f=f//f.term_content()
            div=f if not div else div.gcd(f)
            if len(f)<28:print('minor',ks,f.factor(),flush=True)
            if len(div)==1:break
    print('four-column gcd after removing torus units',div.factor(),flush=True)
    for k,row in rows.items():
        print(k,[str(v.factor()) if len(v)<16 else str(len(v))+' terms' for v in row],flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main(sys.argv[1])
