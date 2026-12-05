"""Transverse equations for each exact candidate for an algebraic centre.

Work at a regular rational value of j. Taylor expand its coefficient functions
through degree 12 (only six j derivatives are needed). Keep all linear terms in
the actual 1/s and the velocity displacement. The first layer is linear in the
three scalar parameters, kept as indeterminates.
"""
from functools import lru_cache
from super_faces import polys,NAMES
from flint import fmpq as Q, fmpq_mpoly_ctx
import sympy as sp

names=('e','n','sigma','k','bC','G','i')
K=fmpq_mpoly_ctx.get(names)
e,n,S,k,bC,g0,I=K.gens()
zero,one=K.constant(0),K.constant(1)
DEG=12
def red(f):
    d={}
    for ex,co in f.terms():
        if ex[0]>DEG or ex[1]+ex[2]>1:continue
        a=list(ex)
        if a[6]//2%2:co=-co
        a[6]%=2
        key=tuple(a);d[key]=d.get(key,0)+co
    return K.from_dict(d)
def rev(f):
    f=red(f)
    lead=f.subs({'e':0,'n':0,'sigma':0})
    assert lead.is_constant() and lead
    h=red(one-f/lead);total=one;term=one
    for j in range(DEG+2):
        term=red(term*h);total+=term
    assert red(total*f/lead-one)==zero
    return red(total/lead)
@lru_cache(None)
def pieces(key):
    pp=[]
    for ex,co in polys()[key].terms():
        term={k0:int(m) for k0,m in zip(NAMES,ex) if m}
        ss=[term.pop('s' if j==0 else 's'+str(j),0) for j in range(11)]
        yy=[term.pop('y' if j==0 else 'y'+str(j),0) for j in range(11)]
        weight=sum((j+1)*(p+q) for j,(p,q) in enumerate(zip(ss,yy)))
        pp.append((weight,term,ss,yy,co))
    high=max(p[0] for p in pp)
    i0=next(term['t'] for h,term,*_ in pp if h==high)
    out=[]
    for h,term,ss,yy,co in pp:
        j=high-h
        if j>1:continue
        i=term.pop('t',0)-i0;b=term.pop('b',0);xx=term.pop('x',0)
        assert not term and i==b and b+xx==j,(key,i,b,xx,j,term)
        out.append((j,b,xx,ss,yy,co))
    return out
class Local:
    def __init__(self,kind,j0):
        j=K.constant(j0)+e
        if kind=='moving':
            ij=rev(j);ij2=rev(j*j-2)
            T=red(j+2+2*ij);Z=red(j-2*ij)
            r=red((j*j+2)*ij2)
            rate=red(2*(j*j+2*j+2)*ij2)
            u0=red(r*rate);delta=red(j*rate)
            x=red(k+bC*Z);g=red(g0*rev(T)-2*k*(T+2)*rev(T*Z))
        else:
            T=j;r=I;u0=zero;delta=2*j
            x=red(k+bC*r*j);g=red(g0*rev(j)+bC*j)
        self.x=x; self.bt=red(bC*T);self.u=red(u0+n)
        self.yy=red(r+S*g)
        self.field=[red(delta*(one-S*x)),zero,red(-self.u*S)]
        # C3 is affine in E(n), coefficient 4(1-r*Y0).
        defect=self.row('C3',2)
        self.field[1]=red(-defect*rev(4*(one-r*self.yy)))
        assert not self.val(self.row('C3',2))
        assert not self.val(self.field[1]).subs({'n':0,'sigma':0})
    def val(self,f):
        return f.subs({'e':0})
    def E(self,f):
        return red(sum((f.derivative(i)*v for i,v in enumerate(self.field)),zero))
    def row(self,key,mx=6):
        s=[one];y=[self.yy]
        for j in range(mx):
            s.append(red(self.E(s[-1])+(j+1)*self.u*s[-1]))
            y.append(red(self.E(y[-1])+(j+1)*self.u*y[-1]))
        out=zero
        for j,b,xx,ss,yy,co in pieces(key):
            term=co*S**j*self.x**xx*self.bt**b
            for idx,degree in enumerate(ss):
                if degree:term=red(term*s[idx]**degree)
            for idx,degree in enumerate(yy):
                if degree:term=red(term*y[idx]**degree)
            out+=term
        return red(out)
def line(kind,j0):
    m=Local(kind,j0)
    rows={}
    for key in ('L4_W11','H30','W30','W31','H40','H41','H42','H43','H44'):
        f=m.val(m.row(key))
        assert f==n*f.derivative(1)+S*f.derivative(2)
        rows[key]=(f.derivative(1),f.derivative(2))
    piv=next(((key,p,q) for key,(p,q) in rows.items() if p),None)
    # Coefficients in Q(i); i is a fixed square root of -1.
    if not piv:
        print('no normal pivot',kind,j0)
        return []
    key0,p0,q0=piv
    vec=[]; labels=[]
    for key,(p,q) in rows.items():
        cond=red(p0*q-p*q0)
        assert cond==sum((v*cond.derivative(j) for j,v in enumerate((k,bC,g0),3)),zero)
        row=[sp.sympify(str(cond.derivative(j)).replace('^','**'),locals={'i':sp.I}) for j in range(3,6)]
        if any(row):vec.append(row);labels.append(key)
    if vec:
        selected=sp.Matrix(vec).T.rref()[1]
        minor=sp.Matrix([vec[j] for j in selected])
        print(kind,j0,'normal pivot',key0,p0,'independent rows',[labels[j] for j in selected],flush=True)
        if len(selected)==3:
            print('cleared row determinant',sp.factor(minor.det()),flush=True)
    return vec
def main():
    for kind in ('moving','constant'):
        allrows=[]
        for j0 in (1,3,4,5):
            rows=line(kind,j0);allrows+=rows
            mat=sp.Matrix(allrows) if allrows else sp.zeros(0,3)
            rr,piv=mat.rref()
            print(kind,j0,'independent parameter constraints',list(rr[:len(piv),:].tolist()),flush=True)
            if len(piv)==3:break
        assert len(piv)==3,kind
    print('complete')
if __name__=='__main__':main()
