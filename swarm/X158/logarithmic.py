"""Exact top faces and the first correction at divergent logarithmic poles.

Regenerates the rows from the Cartesian disk via X151/pole7.py.
Use h=1/k and z=t/(nk).  The weight-j row is divided by k^j.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X151'))
from pole7 import build, wg, coeff, J, n, t, r, b20, b02, c30, c03, c21, B, fac, rat, sy, group

R,X,V,U,P,pp,d,c12=sy.symbols('R X V U P pp d c12')
weights={'Q':2,'C':3,'M':2,'N':4,'A':4}

def rows():
    a,F=build(True)
    k,N,T=[a.g[i] for i in ['k','nu','T0']]
    F['A']=a.red(F['A']+2*k**4*N**3*F['Q']-k**2*N**2*(16*F['C']/5+77*T*F['Q']/10))
    del F['B']
    parts={}
    for label,f in F.items():
        layers=group(a,f,**wg(0,1))
        w=weights[label]
        assert max(layers)==w
        parts[label]=[layers[w],layers.get(w-1,a.zero)]
    print('new weights',weights,flush=True)
    return a,parts

def leading(a,F):
    env=dict(nu=n,ni=1/n,k=1,ki=1,x=J*n,j2=0)
    for i in range(9):
        env['P'+str(i)]=J*n*(1+r) if i==0 else 0
        env['T'+str(i)]=t*(J*n*r)**i
    out={}
    for j,(f,_) in F.items():
        y=coeff(a,f,env)
        out[j]=fac(y.subs(b02,b20+J*B+r+rat(1,2)+t*t*(1+4*r)))
    assert out['Q']==0
    assert sy.expand(out['C']+n**2*t*(r+1)*(9*r-2*t**2+4)/4)==0
    val=fac(c30-out['M']/(12*n**2))
    assert not val.has(c30)
    print('c30',val)
    for key in ('N','A'):
        out[key]=fac(out[key].subs(c30,val))
    diff=fac(out['A']+3*J*out['N'])
    print('A+3iN',diff)
    assert sy.expand(diff-2*n*t*(21*r**2+48*r-44)*out['C']/5)==0
    for sol,expected in [
          ({t:0},-4*J*n**3*(r+1)**2*(2*r+1)/15),
          ({t**2:(9*r+4)/2},2*J*n**3*(r+1)**2*(3*r+2)*(16*r+7)/5),
          ({r:-1},0)]:
        y=fac(out['N'].subs(sol))
        assert sy.expand(y-expected)==0
        print('case',sol,'N',y,flush=True)
    return val

def pair(a,f,env,variation):
    # Constant term and coefficient linear in the simultaneous variations.
    base,linear=[],[]
    for mon,c in f.to_dict().items():
        y=sy.Rational(int(c.p),int(c.q))
        b=sy.S.Zero
        for i,e in enumerate(mon):
            if not e: continue
            name=a.names[i]
            u=env.get(name,sy.Symbol(name))
            v=variation.get(name,0)
            b=b*u**e+y*e*v*u**(e-1)
            y*=u**e
            if y==0 and b==0:break
        if y!=0:base.append(y)
        if b!=0:linear.append(b)
    return sy.Add(*base),sy.Add(*linear)

def lift(a,F,val,rho):
    # Linearized jets for X/nJ, p/nJ, T/(kt), with exponent R in z.
    # The forced part at order 1 uses z/h=t/n. For lower weight contribute n/t.
    r0=rho
    root=rat(-11,8) if rho!=-1 else t*t
    def canonical(f):
        if rho==-1:return fac(f)
        # Use both signs by reducing t^2=-11/8, including negative powers.
        terms=[]
        for h in sy.Add.make_args(sy.expand(f)):
            i=int(h.as_powers_dict().get(t,0))
            z=h/t**i
            assert not z.has(t)
            terms.append(z*root**(i//2)*t**(i%2))
        return fac(sy.Add(*terms))
    b=0 if rho!=-1 else B
    b2=b20+J*b+r0+rat(1,2)+root*(1+4*r0)
    c=c21 if rho!=-1 else c03
    c3=canonical(val.subs({c03:c,r:r0}))
    print('ratio',r0,'t^2',root,'c30',c3,flush=True)
    env=dict(nu=n,ni=1/n,k=1,ki=1,x=J*n,j2=0,b11=b,b02=b2,
             c03=c,c30=c3,pp=2-4*b20+2*b2-d)
    var=dict(x=J*n*X)
    for name,w,h,dh in [('P',0,J*n*(1+r0),J*n*V),('T',1,t,t*U)]:
        for i in range(9):
            env[name+str(i)]=h
            var[name+str(i)]=dh
            h,dh=J*n*r0*w*h,J*n*(r0*(w-R)*dh+w*(V-X)*h)
    ind={}
    out={}
    for j,(f,k) in F.items():
        if j=='A' and r0==-1:continue
        y,dy=pair(a,f,env,var)
        if j in ('Q','C','M'):assert canonical(y)==0,(j,canonical(y))
        low,_=pair(a,k,env,{})
        if r0!=-1 and j in ('Q','C'):ind[j]=canonical(dy.subs(X,0))
        a1=dy.subs({X:2/(2+r0),R:1})
        if r0==-1:a1=a1.subs({V:P,U:P})
        out[j]=canonical(a1+low*n/t)
    if r0!=-1:
        q,c=(ind[j] for j in ('Q','C'))
        det=canonical(q.diff(U)*c.diff(V)-q.diff(V)*c.diff(U))
        print('Q,C determinant',det)
        assert canonical(det+9*t*n**4*(R-4)*(21*R**2-28*R-33)/128)==0
        assert canonical(c3-c12-rat(277,32))==0
        pivots=[('Q',V),('C',U),('M',b20)]
    else:pivots=[('Q',d),('M',b20)]
    for j,v in pivots:
        z=out[j]
        w=canonical(z.diff(v))
        assert not w.has(v) and w!=0
        print('pivot',j,v,w,flush=True)
        expected={rat(-3,4):{'Q':-27*n**2/4,'C':-5*n**2*t/4,'M':-65*n**2/4},
                  sy.Integer(-1):{'Q':-8*n**2/3,'M':-18*n**2}}
        assert canonical(w-expected[r0][j])==0
        sol=canonical(v-z/w)
        assert not sol.has(v)
        out={i:canonical(f.subs(v,sol)) for i,f in out.items()}
        assert out[j]==0
    if r0!=-1:
        z=canonical(out['A']+3*J*out['N'])
        print('order one A+3iN',z,flush=True)
        assert canonical(z-rat(93,320)*n**3)==0
    else:
        assert out['C']!=0
        ratio=fac(sy.cancel(out['N']/out['C']))
        print('order one C',out['C'],'N/C',ratio,flush=True)
        assert sy.expand(out['C']-n**2*(2*t**2+1)*(2*P*t**2-P-t**2+1)/(8*t))==0
        assert sy.expand(out['N']-12*J*n*t*out['C']/5)==0
    return out

def main():
    a,F=rows()
    val=leading(a,F)
    lift(a,F,val,rat(-3,4))
    lift(a,F,val,sy.Integer(-1))
    print('PASS LOGARITHMIC FACES AND LIFTS')
if __name__=='__main__':main()
