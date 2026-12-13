"""Referee check from the Cartesian exporter. Substitute *ordinary* jets
on the open tilt chart. Independently polarize the moment equations.
No signed jet lifting or X159 row reduction is used in the checks."""
import sys
from collections import defaultdict
from functools import lru_cache
import sympy as sp
from hfull import setup
from swarm.X152.review import disk

def rows():
    # disk.derive() builds the Cartesian curl, determinant and dot products
    # before comparing with the meridian method, including all subtractions.
    r,raw=disk.derive()
    disk.polar(r,raw)
    from transfer import reduced,lower
    x,p=r.get('X P0')
    raw['H']=r.red(raw['Q3']+2*x*r.h*(r.D(raw['C32'])-2*p*raw['C32']))
    F=reduced(r,raw)
    F['N']=lower(r,F,raw['C43'])
    for name,f in F.items():
        inc=f-r.sub(f,c=r.z,d=r.z)
        assert inc==r.sub(inc,a=r.z,b=r.z)
        for var in ('c','d'):
            for var2 in ('c','d'):
                assert not r.diff(r.diff(f,var),var2)
    assert 5*r.diff(F['N'],'c3')==3 and 5*r.diff(F['N'],'a3')==-1
    return r,{k:r.sub(h,**dict.fromkeys('a b a3 b3 c3 d3'.split(),r.z)) for k,h in F.items()}

def terms(r,f):
    for m,b in f.to_dict().items():
        yield {k:int(i) for k,i in zip(r.names,m) if i}, b

def moments(r,F):
    # Polarization on two arbitrary independent Euler powers suffices
    # for the symbol of every bilinear differential polynomial.
    A,B,L,R,k,n,s,t=sp.symbols('A B L R k n s t')
    I=sp.I
    p,tau={},{}
    for i in range(6):
        p[i]=(L*sp.rf(A,i)+R*sp.rf(B,i))/2
        tau[i]=(L*sp.rf(A,i)-R*sp.rf(B,i))/(2*I)
    env={f'P{i}':p[i] for i in p}
    env.update({f'T{i}':tau[i] for i in tau})
    env.update(k=k,L=1/k,h=1/n,n=n,X=1,c=I*t,d=t)
    d=2-4*sp.Symbol('b20')+2*sp.Symbol('b02')-sp.Symbol('pp')
    D=A+B
    W=(A-B)*L*R/(2*I)
    P=26*D**4+277*D**3+1276*D**2+3782*D+5250
    expected=[
        (2*D*(2*D+1)*L*R+d*k*k)/3,
        -(D+2)*(D+sp.Rational(7,2))*W-t/2,
        ((D+3)*(2*D+7)*A*B-15*D*(D+2)/2)*L*R/k**2+2*t*(p[0]/n-I),
        (2*(D+5)*(2*D+7)*(3*D+16)*A*B/15-D*P/180)*L*R+
        11*d*k*k/12+4*t*p[1]*k*k/(15*n)]
    for wt,name in enumerate('QCMN',2):
        out=0
        for m,cf in terms(r,F[name]):
            val=sum((int(j[1:]) if j[0] in 'PT' else {'X':1,'c':3,'d':3}.get(j,0))*i for j,i in m.items())
            assert val<=wt
            if val!=wt:continue
            assert sum(i for j,i in m.items() if j[0] in 'PT')<=2
            out+=sp.Rational(str(cf))*sp.prod(env.get(j,sp.Symbol(j))**i for j,i in m.items())
        assert sp.expand(out-expected[wt-2])==0,name
        print('Euler symbol',name,'PASS')

def open_chart(r,F):
    q=setup()
    g=q.g
    u,v,a,b,c,y,m,j,x,z,n,ni,K,Pi=[g[k] for k in 'u v a b c y m J x z n ni K Pi'.split()]
    rule=c**2-m*y*(u**2+v**2)
    def red(h):
        return divmod(q.red(h),rule)[1]
    vf=q.FF
    lam=1+2*n*c*m*v+n**2*c**2*(1-m**2)
    assert not red(q.D(rule,vf))
    assert not red(vf['u']-(a-lam)*u+b*v)
    assert not red(vf['v']-(a-lam)*v-b*u)
    assert not red(vf['b']-g['s']+lam*b)
    assert not red(vf['m']-2*(1-u)*m)
    assert not red(vf['y']-2*(u-1-a)*y)
    assert not red(vf['c']+lam*c)
    assert not red(vf['K']-(4*u-4-2*a-lam)*K)
    assert not red(vf['z']-(2*u-2-2*a-2*lam)*z-2*j*n*c*x)
    assert not red(vf['x']-(2*u-2-2*a-2*lam)*x-2*j*n*c*z)
    env=dict(g)
    env.update(q.pdict)
    env.update(X=q.one,h=ni,c=j*n*x,d=n*z,c03=q.zero,j2=q.zero,j4=q.zero)
    for key,p in [('P',u),('T',v)]:
        for i in range(6):
            env[key+str(i)]=p
            if i<5:p=red(q.D(p,vf)+(i+1)*lam*p)
            assert not p.derivative('K')
    @lru_cache(None)
    def prod(keys):
        if not keys:return q.one
        return red(prod(keys[:-1])*env[keys[-1]])
    # Common clearing factor c^2 m^2, no specialization of the two phases.
    for wt,name,target in zip(range(2,6),'QCMN',[q.zero,q.zero,q.R0,q.N0]):
        buckets=defaultdict(lambda:q.zero)
        for tab,coef in terms(r,F[name]):
            dk=tab.pop('k',0)-tab.pop('L',0)
            assert dk%2==0
            na=tab.get('c',0)+tab.get('d',0)
            jets=tuple(t for t in tab if t[0] in 'PT' for _ in range(tab[t]))
            power=wt+2-2*na-tab.get('X',0)-sum(1+int(t[1:]) for t in jets)
            em=3-dk//2-int(name=='M')
            assert min(power,em,1-na)>=0
            t=c**power*m**em*y**(1-na)*coef
            for key,i in tab.items():
                if key[0] not in 'PT':t*=env[key]**i
            buckets[jets]+=t
        res=sum((v0*prod(jj) for jj,v0 in buckets.items()),q.zero)
        target=q.map(target,c03=q.zero,j2=q.zero,j4=q.zero)
        dK=target.derivative('K')
        assert not dK.derivative('K')
        res=red(res.subs(dict(c03=0,j2=0,j4=0))-c**2*m*(m*target.subs(dict(K=0))+dK*Pi*ni*c*y))
        assert not res,(name,len(res),str(res)[:240])
        print('ordinary jets in X chart',name,'PASS',len(buckets),'jet monomials')
    # e*w after the subtraction, denominator 1+C cleared.
    C=j*n*c
    Lam=4*u-4-2*a-lam
    zeta=2*u-2-2*a-2*lam+2*C
    e=(1+C)*(Lam-zeta+lam-2*u+C)+lam*C
    assert not red(e-((2+3*C)*(lam-1)-C*C))
    assert not red(q.map(q.D((1+C)*z*(u-C),vf),x=z)-Lam*(1+C)*z*(u-C)
                   -(1+C)*z*(a*u-b*v-(2*u-C)*(u-C))+e*z*(u-C))
    print('reciprocal cancellation with denominator cleared PASS')

if __name__=='__main__':
    try:
        r,F=rows()
        moments(r,F)
        open_chart(r,F)
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
