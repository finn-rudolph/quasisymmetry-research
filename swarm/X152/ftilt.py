"""Ordinary tilt poles, allowing every oscillator. See firstplaces.md."""
import sympy as sy
from transfer import raw,weights,group,delta
from ordinary import Lift,Q,more


def precursor():
    r,F=raw()
    print('raw finite k, changes')
    for k,v in F.items():
        print(k,max(group(r,delta(r,v),weights(1,0,0)),default=-1))


def bounds(src):
    r,F=src
    for k,v in F.items():
        x=delta(r,v)
        z=[max(group(r,x,weights(i,j,1))) for i,j in [(0,0),(0,1),(1,0),(1,1)]]
        f=group(r,x,weights(1,0,1,x=0))
        print('change',k,z,'fast',max(f))
        if k in 'MN':
            q=r.sub(f[max(f)],**{'T'+str(i):r.z for i in range(1,10)})
            print('fast frozen spin at top',q)
            assert not q
        y=v-r.sub(v,a3=r.z,b3=r.z,c3=r.z,d3=r.z)
        print('third change weight',max(group(r,y,weights(1,1,1)),default=-1))
        if k=='B':
            assert z[-1]<9


def lead(src):
    # B1 includes the full free c30 profile in this test.
    for case in [0,1,2]:
        a=Lift(case,1,src,True,True)
        f=a.step(0)
        if case==2:
            v=a.solve(f['M'],'a')
            a.replace(a=v)
        else:
            v=a.solve(f['M'],'c30')
            a.replace(c30=v)
        y=a.step(1)['B']
        if case==2:y=a.coeff(y,S=0)
        p=a.red(a.n*y)
        print('B1 real part',case,p)
        assert a.diff(p,'b11').is_constant() and p and p==a.g['b11']*a.diff(p,'b11')


def lift_fast(src):
    a=Lift(3,4,src,True)
    a.replace(b11=a.z)
    E,t,W,b,c,A,n=a.get('E t W b20 c12 A n')
    Z=n*t
    for j in range(5):
        f=a.step(j)
        if j:
            vals=dict(X=A,U=t,V=a.z) if j==1 else {s:a.g[s+str(j)] for s in 'UV'}
            f={k:a.sub(v,**vals) for k,v in f.items()}
            a.replace(**vals)
        if j==3:
            assert f['C']==n*(56*E**2-838*E+18*Z-54*b-72*c-487)/36
            assert f['M']==-n**2*(614*E**2+872*E+269)/9
        if j==4:
            assert f['C']==-A*n*(128*E**2-24*E*Z-24*E*W+138*E-20*Z-22*W-6*b-8*c+39)/2
    print('fast ordinary orders three and four unchanged')


def solve(a,f,k,s):
    z=a.solve(f[k],s)
    a.replace(**{s:z})
    print('solved',k,s,'terms',len(z))
    return {j:a.sub(v,**{s:z}) for j,v in f.items()}


def divergent(src):
    a=Lift(2,4,src,True)
    a.replace(b11=a.z)
    f0=solve(a,a.step(0),'M','a')
    assert not any(f0.values())
    f1=solve(a,a.step(1),'B','c12')
    f1=solve(a,f1,'M','b20')
    assert not any(f1.values())
    f2=solve(a,a.step(2),'M','I4')
    f3=a.step(3)
    f4=a.step(4)
    y=a.red(f3['N']-Q(463232,11133)*f3['M']+a.n*f3['A']/3)
    assert a.coeff(y,S=0)==-Q(57904,3711)*a.h*a.g['e13']
    assert not a.coeff(f3['B'],S=0)
    terms=[f2['B'],a.coeff(a.red(y*a.h),S=1),a.coeff(a.red(a.n*f3['B']),S=1),a.red(a.h**2*f4['B'])]
    E,W,H=sy.symbols('E W H')
    p=[]
    for z in terms:
        v=0
        for m,c in z.to_dict().items():
            assert all(x in ('h','E','W') or not d for x,d in zip(a.names,m))
            e=m[a.idx['h']]
            assert not e%4
            v+=sy.Rational(str(c))*E**int(m[a.idx['E']])*W**int(m[a.idx['W']])*H**int(e//4)
        p.append(v)
    g=sy.groebner(p,E,W,H,order='grevlex',domain=sy.QQ)
    print('divergent spin polynomials',list(map(len,terms)),g)
    assert list(g)==[1]


def go():
    precursor()
    src=more()
    bounds(src)
    lead(src)
    lift_fast(src)
    divergent(src)


if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
