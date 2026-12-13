"""Second resonance test, using the X153 referee's factor inversion method.
Take the four disk-certified reduced polynomials directly in a rational ring,
with independent pressure and zero-frequency Riccati, no Laurent solver imports.
"""
from flint import fmpq_mpoly_ctx,fmpq
from functools import lru_cache
from vrows import source

src,F=source()
names='A t R H Z d w'.split()+src.names[src.idx['b20']:]
C=fmpq_mpoly_ctx.get(names)
o,C1=C.constant(0),C.constant(1)
g=dict(zip(names,C.gens()))
A,t,R,H,Z,d,w=C.gens()[:7]
P,I,c,D4=[g[k] for k in ['pp','I2','c30','j4']]

def subst(p,**replacements):
    return p.compose(*[replacements.get(k,v) for k,v in g.items()])

def series(groups):
    tab={}
    for row,scale in zip('QCMN',[4,5,5,7]):
        coefficients={}
        for m,v in groups[row].to_dict().items():
            order=scale
            term=C1*v
            part=[]
            for name,degree in zip(src.names,m):
                if not degree: continue
                degree=int(degree)
                if name in ('k','ki'):
                    a=degree if name=='k' else -degree
                    assert a%2==0
                    order-=a
                    term*=fmpq(-4)**(a//2)
                elif name=='x' or name[0] in 'PT' and name[1:].isdigit():
                    order-=degree*(1 if name=='x' else 1+int(name[1:]))
                    part.extend([name]*degree)
                else:
                    term*=((2-d)/4 if name=='b20' else g[name])**degree
            assert order>=0
            key=(order,tuple(part))
            coefficients[key]=coefficients.get(key,o)+term
        tab[row]=coefficients
    return tab

rows=series(F)

def invert(p,c):
    if c==0:return p.integral('w')
    y=o
    while p:
        y+=p/c
        p=-p.derivative('w')/c
    return y

def solve(A,D4val,limit):
    X,V,U=[o,A],[C1,o],[o,t]
    def res(wanted):
        n=len(X)-1
        Y={'x':X}
        def mul(f,g,l):return sum((a*b for a,b in zip(f,reversed(g[:l+1]))),o)
        shift=lambda a,r:(r*a-a.derivative('w'))
        for tag,f in (('P',[a+b for a,b in zip(X,V)]),('T',U)):
            for j in range(6):
                Y[tag+str(j)]=f
                v=[shift(a,j+1-m) for m,a in enumerate(f)]
                f=[mul(v,V,r) for r in range(n+1)]
        @lru_cache(None)
        def coeff(mon,j):
            if not mon:return C1 if j==0 else o
            return sum((f*coeff(mon[1:],j-r) for r,f in enumerate(Y[mon[0]][:j+1]) if f),o)
        ans={key:subst(sum((factor*coeff(mon,n-j) for (j,mon),factor in rows[key].items() if j<=n),o),j4=D4val) for key in wanted}
        ans['ric']=mul(V,[shift(a,1-j) for j,a in enumerate(X)],n)-mul(X,X,n)
        if n==6:ans['ric']+=C1/16
        if n>=3:ans['ric']+=U[n-3]/2
        return ans
    vals={}
    for n in range(2,limit+1):
        for v in [X,V,U]:v.append(o)
        rhs=res('QC')
        X[n]=invert(rhs['ric'],n-1)
        r=X[n]
        for _ in range(2):r=(n-1)*r+r.derivative('w')
        V[n]=invert(invert(-3*rhs['Q']/8-r,n-2),n-1)+(Z if n==2 else o)
        r=-rhs['C']
        for j in (1,3,4):r=invert(r,n-j)
        U[n]=r+{3:R,4:H}.get(n,o)
        v=res('QCMN')
        assert not any(v[j] for j in ['ric','Q','C'])
        vals[n]=v
    return vals

small=solve(A,D4,3)
assert small[2]['N']==16*d*A**2/5
assert small[3]['N'].derivative('w')==16*(d+4)*A**3/3
assert small[3]['M'].subs({'A':0})==-24*D4
print('A and D4 forced zero')
high=solve(o,o,9)
m=lambda n:high[n]['M']
q=lambda n:high[n]['N']
u=m(7)-8*Z*m(5)/3
v=q(6)-32*m(7)/15-16*Z*m(5)/15
a=(4-9*d-24*c)/8
assert q(4)-16*m(5)/15==32*a*(9*I-3*P+t)/15
assert m(5).derivative('w')==12*a*(3*I-P+t)
assert u.derivative('w')==a*(34*d+48*c+16)
assert subst(v,pp=3*I,t=o,c30=-(34*d+16)/48)*75==512*d*d+1415*d+1008
assert subst(v,c30=C1/6-3*d/8)*15==d*(8*d+7)
print('log elimination checked')
for val,det in [(fmpq(0),fmpq(1410461,302400)),(-fmpq(7,8),fmpq(80846528573,241920000))]:
    def case(p):return subst(p,d=C1*val,c30=C1*(fmpq(1,6)-3*val/8))
    def weight(mon):return mon[1]+2*mon[4]-mon[3]
    rs=R-case(u)/(16*val+24)
    zs=Z**2-subst(case(m(5)),R=rs)/24
    assert max(map(weight,rs.monoms()))<=3 and max(map(weight,zs.monoms()))<=4
    for p in (rs,zs):
        assert all(not p.derivative(k) for k in ['A','w','H','R'])
    assert zs.degrees()[4]<2
    assert case(m(6)).derivative('H')==12*(7*I-2*P+4*t)
    assert all(not case(m(6)).subs({'H':0}).derivative(k) for k in ['A','t','Z','R','w'])
    top=[]
    for p in (q(8),m(9)):
        f=subst(case(p),R=rs)
        # Form Z^j mod its monic quadratic using the linear recurrence.
        rem={0:C1,1:Z}
        z0,z1=zs.subs({'Z':0}),zs.derivative('Z')
        for j in range(2,f.degrees()[4]+1):
            rem[j]=z1*rem[j-1]+z0*rem[j-2]
        f=sum((C.from_dict({a[:4]+(0,)+a[5:]:v})*rem[a[4]] for a,v in f.to_dict().items()),o)
        assert max(map(weight,f.monoms()))==5
        u5=C.from_dict({m:v for m,v in f.to_dict().items() if weight(m)==5})
        assert len(u5)==2 and u5==u5.subs({k:1 for k in names if k not in ['Z','t']})
        top.append(u5)
    a1,a2=top
    assert a1*a2.derivative('Z')-a2*a1.derivative('Z')==det*t**8
    print('d',val,'determinant',det)
