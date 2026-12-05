"""Effective third-order affine equations with exact rational coefficient arithmetic.
Pure A in the F=0 intermediate curve. Project the raw table to the curve only
after taking all derivatives. Denominators remain in the rational coefficient field.
"""
from functools import lru_cache
from itertools import product
from math import comb
from flint import fmpq_mpoly_ctx,fmpq
from affine_vanish import Free

class Rat:
    def __init__(self,n,d):
        if not n:self.n,self.d=n,n.context().constant(1);return
        g=n.gcd(d)
        self.n=n//g;self.d=d//g
        lc=self.d.leading_coefficient()
        self.n=self.n/lc;self.d=self.d/lc
    def __add__(self,b):return Rat(self.n*b.d+self.d*b.n,self.d*b.d)
    def __neg__(self):return Rat(-self.n,self.d)
    def __sub__(self,b):return self+-b
    def __mul__(self,b):return Rat(self.n*b.n,self.d*b.d)
    def __truediv__(self,b):return Rat(self.n*b.d,self.d*b.n)
    def __pow__(self,k):return Rat(self.n**k,self.d**k)
    def __str__(self):return '('+str(self.n)+')/('+str(self.d)+')'

def project(ch,o4):
    r=ch.r
    extra=['c','d','r','ir','ic','id']+[p for p in r.names if p in ch.profile and p!='omF']
    if not o4:extra.append('omF')
    K=fmpq_mpoly_ctx.get(tuple(extra));g=dict(zip(extra,K.gens()));one=K.constant(1);zero=K.constant(0)
    proj=dict(g);proj.update({'L':one,'U':(1+g['r'])/16,'V':(1+g['ir'])/16})
    if o4:proj['omF']=one*4;proj['lFG']=-2*g['omG']
    subs=[proj.get(v,zero) for v in r.names]
    def convert(v):
        p=v.compose(*subs,ctx=K)
        if not p:return Rat(zero,one)
        # Rational canonical monomials; denominators are powers of c,d,r.
        shift=[max(0,p.degrees()[extra.index('i'+u)]) for u in ['c','d','r']]
        den=one
        for u,power in zip(['c','d','r'],shift):den*=g[u]**power
        data={}
        for e,cf in p.terms():
            ee=list(e)
            for u,degree in zip(['c','d','r'],shift):
                ii,inv=extra.index(u),extra.index('i'+u)
                ee[ii]+=degree-ee[inv];ee[inv]=0
            ee=tuple(ee);data[ee]=data.get(ee,fmpq(0))+cf
        return Rat(K.from_dict(data),den)
    return K,convert

def check(engine):
    ch=Free(engine,3,pure=True);r=ch.r
    keys=['W30','W31','H41','H42']
    rows={k:ch.row(k) for k in keys}
    for k in keys:rows['D'+k]=ch.E(rows[k])
    K,to=project(ch,True);one=Rat(K.constant(1),K.constant(1));zero=0*one.n
    Z=Rat(zero,one.n)
    idn,idz,ida=(r.names.index(k) for k in ['n','z','A'])
    coeff={}
    for key,p in rows.items():
        tab={}
        for ex,v in p.terms():
            ee=list(ex);mon=tuple(ee[i] for i in (idn,idz,ida))
            for i in (idn,idz,ida):ee[i]=0
            tab.setdefault(mon,{})[tuple(ee)]=v
        coeff[key]={mon:to(r.K.from_dict(v)) for mon,v in tab.items()}
    def val(k,mon):return coeff[k].get(mon,Z)
    u,v='W30','W31'
    nn,zz=(1,0,0),(0,1,0)
    det=val(u,nn)*val(v,zz)-val(u,zz)*val(v,nn)
    n1=None;z1=None
    def normals(y):
        return ((val(u,zz)*y[v]-val(v,zz)*y[u])/det,(val(v,nn)*y[u]-val(u,nn)*y[v])/det)
    def reduce(y):
        dn,dz=normals(y)
        return dn,dz,{k:t+val(k,nn)*dn+val(k,zz)*dz for k,t in y.items()}
    n1,z1,q=reduce({k:val(k,(0,0,1)) for k in rows})
    assert all(not t.n for t in q.values())
    def mon2(k,h):
        tot=Z
        for (i,j,b),v0 in coeff[k].items():
            if i+j+b==h:tot=tot+v0*(n1**i)*(z1**j)
        return tot
    n2,z2,rr2=reduce({k:mon2(k,2) for k in rows})
    assert all(not v.n for v in rr2.values())
    rr3={}
    for k in rows:
        t=mon2(k,3)
        for (i,j,b),v0 in coeff[k].items():
            if i+j+b!=2:continue
            if i:t=t+Rat(v0.n*i,v0.d)*(n1**(i-1))*(z1**j)*n2
            if j:t=t+Rat(v0.n*j,v0.d)*(n1**i)*(z1**(j-1))*z2
        rr3[k]=t
    _,_,rr3=reduce(rr3)
    import sympy as sy
    c,d,rr=sy.symbols('c d r')
    coeffs=[]; diagonal=[]
    for k,y in rr3.items():
        if y.n:
            print(k,'num',y.n.factor(),'den',y.d.factor(),flush=True)
            expr=sy.sympify(str(y.n).replace('^','**'),locals={'c':c,'d':d,'r':rr})
            pol=sy.Poly(expr,c,d)
            print(k,'position degrees',{sum(e) for e,_ in pol.terms()},'extra symbols',sorted(map(str,expr.free_symbols-{c,d,rr})),flush=True)
            if expr.free_symbols<={c,d,rr} and len({sum(e) for e,_ in pol.terms()})==1:
                coeffs+=pol.coeffs(); diagonal.append(sy.cancel(expr.subs({c:1,d:1/rr})).as_numer_denom()[0])
    if coeffs:print('common rate factors',sy.factor(sy.gcd_list(coeffs)),sy.factor(sy.gcd_list(diagonal)),flush=True)
    print('complete',flush=True)
    return rr3
if __name__=='__main__':
    import sys
    check(sys.argv[1])
