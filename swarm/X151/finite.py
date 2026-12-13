"""Pole over a finite nonzero k where x has a pole.
Normalize the leading p and x to 1 and D x/x^2 to u.
"""
from speed import raw,Geometry,Sources,group,fmpq
import sympy as sp

def weights(a):
    return dict(x=1,pi=-1,**{f"P{i}":i+1 for i in range(13)},**{f"T{i}":i+a for i in range(13)})

def sub(r,f,a,u):
    A=sp.Symbol('A')
    n,k=sp.symbols("n k")
    env=dict(nu=n,ni=1/n,k=k,ki=1/k,pi=1,x=1)
    for i in range(13):
        env[f'P{i}']=sp.factorial(i)*u**i
        env[f'T{i}']=sp.rf(a,i)*u**i*A
    total=0
    for mon,c in f.to_dict().items():
        z=sp.Rational(int(c.p),int(c.q))
        for i,e in enumerate(mon):
            if e:z*=env.get(r.names[i],sp.Symbol(r.names[i]))**e
        total+=z
    return sp.factor(total)

def top(r,f,a,u):
    parts=group(r,f,**weights(a))
    wt=max(parts)
    return wt,sub(r,parts[wt],a,u)

def reduced_low(r,rows):
    g=r.g
    r.derivatives['P1']=F=r.red(g["P2"]-fmpq(3,8)*g["pi"]*rows["Q2"])
    geo=Geometry(r,Sources(r))
    assert not geo.level(2)["Q2"]
    C=geo.level(3)['C32']
    return F,C

def reduced_high(r,rows,F):
    g=r.g
    pi,k,n,T,I=(g[s] for s in 'pi k nu T0 I2'.split())
    parts=group(r,F,**weights(0))
    assert max(parts)==3 and 2 not in parts
    r.derivatives['P1']=parts[3]
    x=g["x"]
    W=r.derivatives['x']-x**2
    r.derivatives['x']=x**2
    def d1(f):
        return r.red(f.derivative(r.idx["x"])*W+f.derivative(r.idx["P1"])*parts[1])
    f=g["P1"]
    h=r.zero
    order=[f'P{i}' for i in range(2,13)]
    fields=dict(g)
    corr={}
    q=rows['Q4']
    for name in order:
        if q.degrees()[r.idx[name]]<=0:break
        f,h=r.D(f),r.red(r.D(h)+d1(f))
        fields[name]=f
        corr[name]=h
    assert all(s in corr or q.degrees()[r.idx[s]]<=0 for s in order)
    send=[fields[s] for s in r.names]
    def image(poly):
        return r.red(poly.compose(*send))
    parts=group(r,q,**weights(0))
    print("Q4",[(key,len(e)) for key,e in parts.items()],flush=True)
    assert max(parts)==12
    for i in (12,11):
        assert not image(parts.get(i,r.zero))
    top=image(parts[10])
    for name,val in corr.items():
        top=r.red(top+image(parts[12].derivative(r.idx[name]))*val)
    out=r.red(top*5*n**3/108)
    print("weight 10",len(out),"normalized",sub(r,out,0,1),flush=True)
    out=r.red(out.compose(*[r.one if name in ["P0","x","P1","pi"] else r.zero if name.startswith("T") and name!="T0" else g[name] for name in r.names]))
    assert out==98*k**2*T-91*k**2*I-61*n

def main(mmax=4):
    r,rows=raw(mmax=mmax)
    u,A,a=sp.symbols("u A a")
    k,n,I=sp.symbols("k n I2")
    wt,q=top(r,rows['Q2'],2,u)
    assert wt==6
    v=(u-1)*k**2/(2*n)
    q=sp.factor((q*3/(2*A**2)).subs(A,v))
    assert q==40*u**2-23*u+1
    wt,c=top(r,rows['C32'],2,u)
    assert wt==8
    c=sp.factor((c*6*n/(k**2*A**2)).subs(A,v))
    print("T of order x^2, Q2",q,"C32",c,"remainder",sp.rem(c,q,u))
    assert sp.gcd(c,q)==1
    F,C=reduced_low(r,rows)
    print("reduced",len(F),len(C),flush=True)
    for b in (0,1):
        print("T of order x^",b,top(r,C,b,1),flush=True)
    assert top(r,C,1,1)==(5,-9*A*(A**2+1))
    assert top(r,C,0,1)==(4,(14*A*k**2-13*I*k**2+37*n)/k**2)
    a0=group(r,C,**weights(0))
    a1=group(r,C,**weights(1))
    edge=group(r,a0[max(a0)],**weights(1))[max(a1)]
    print("T of order x^a",max(a0),max(a1),sub(r,edge,a,1),flush=True)
    assert sp.factor(sub(r,edge,a,1)+A*(2*a+7)*(a**2+5*a-4)/2)==0
    if mmax>=4:reduced_high(r,rows,F)
    print("EXACT_FINITE_POLE_FACES_PASS")
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
