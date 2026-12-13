"""Vertical pole over generic k,x. See vertical.md."""
from transfer import group, weights, delta
from full import build as raw
from rates import build
import sympy as sy


def first():
    r,F = raw()
    w = weights(1,1,0,x=0)
    w.update(a=3,b=3,c=5,d=5)
    vals = {}
    for s,h in zip('QCM',(4,5,6)):
        face = group(r,F[s],w)
        assert max(face)==h
        vals[s] = r.sub(face[h],**{'P'+str(i):r.z for i in range(10)})
        print('initial',s,vals[s])
    y,v,u,s,a,d = r.get('T0 T1 T2 T3 a d')
    assert vals['Q']==8*(y*u+v**2)/3
    assert vals['C']==4*y*(y*u+v**2)-3*a*v/4-d/2
    assert r.sub(vals['M'],a=r.z,b=r.z,d=r.z)==r.L**2*(124*y**3*u+188*y**2*v**2+4*v*s+4*u**2)
    assert r.sub(vals['M'],T1=r.z,T2=r.z,T3=r.z,d=r.z)==a**2*r.L**2/2
    for tag in 'QCM':
        q = F[tag]
        assert not r.diff(r.diff(q,'d'),'a') and not r.diff(r.diff(q,'d'),'b')
        assert not r.diff(r.diff(q,'c'),'a') and not r.diff(r.diff(q,'c'),'b')
        assert not delta(r,q,'a3 b3 c3 d3')


def dot(r, f, flow):
    return sum((v*r.diff(f,k) for k,v in flow.items()),r.z)


def jets():
    r,q=build()
    t,z,u,h,b,s,j,d,R = r.get('W5 A5 p A W W1 a d X')
    gi = r.g['Gi']
    f=r.red(q*r.k**2*gi)
    v=r.red((r.D(q)+6*h*q)*r.k**2*gi)
    r.rules = r.rules[:2]
    w0=dict(Y=1,p=1,A=1,W=1,W1=2,G=2,Gi=-2,a=3,b=3,c=5,d=5)
    w1=dict(p=1,A=1,W=2,W1=3,X=-1,a=1,b=1,c=2,d=2)

    def shift(f,degree,lo):
        ans=r.z
        for g,part in group(r,f,w0).items():
            for a,val in group(r,part,w1).items():
                i=2*(degree-g)+a
                assert i>=lo and degree>=g
                ans+=val*t**(i-lo)*(z*r.k**2*r.h)**(degree-g)
        ans=r.sub(ans,Y=r.one,X=r.n*r.L**2*R,G=1+t**2*u**2)
        print('scaled',degree,lo,len(ans))
        return ans

    Q,C,F,V = (shift(a,g,l) for a,g,l in
               [(r.d['A'],2,2),(r.d['W1'],3,2),(f,4,2),(v,5,3)])
    def lead(a):
        return r.sub(a,W5=r.z,Gi=r.one)
    H=lead(Q)-h**2
    G=lead(C)
    assert H==R*z*(u+h)/2+2*u*h-3*h**2+3*z/2-j*u/4
    assert G==-5*z-5*R**2*z**2/2-13*R*h*z/2-3*h*j/4-d/2
    assert r.diff(lead(F),'W')==8 and not r.diff(lead(F),'W1')
    assert r.diff(lead(V),'W1')==8
    B=b-lead(F)/8
    S=r.sub(s-lead(V)/8,W=B)
    print('leading B',B)
    print('pivots F,V',8,8)
    assert not r.sub(S,p=r.z,A=r.z,A5=r.z,a=r.z,d=r.z)
    # Degree-one term in t in the acceleration is divisible by Z times the sine.
    assert r.coeff(C,W5=1)==gi*z*r.g['b']*r.k**2/4
    off = dict(A5=r.z,a=r.z,b=r.z,c=r.z,d=r.z,Gi=r.one)
    B0,S0 = r.sub(B,**off),r.sub(S,**off)
    assert -B0==4*u**2-7*u*h+8*h**2
    base=dict(p=-B0,A=2*u*h-3*h**2)
    assert S0==dot(r,B0,base)+h*B0
    c4=r.sub(r.coeff(C,W5=2),W=B0,W1=S0,**off)
    quartic=c4-2*h*S0-dot(r,S0,base)
    print('quartic',quartic)
    assert quartic==480*u**4-1680*u**3*h+3548*u**2*h**2-3529*u*h**3+1688*h**4
    # Unit tests on the Z=1 section. Variable names here are those of rates.py.
    flow=dict(p=-B,A=H,X=2+2*R*u-R**2*z,A5=z*(2*R*z-2*u-h),a=-3*h*j,d=-5*h*d)
    p,A,a,d1 = sy.symbols('p A a d')
    eq=[]
    for i in range(4):
        y=r.sub(G,A5=r.one,X=r.z)
        eq.append(sy.sympify(str(y), locals=dict(p=p,A=A,a=a,d=d1)))
        G=dot(r,G,flow)
    for zero,var in [(a,d1),(d1,a)]:
        basis=sy.groebner([q.subs(zero,0) for q in eq],p,A,var,order='grevlex')
        print('Z=1 zero',zero,'basis',basis)
        assert list(basis)==[1]


def comparison():
    u,h,z,j,d,R,m,e,c = names = sy.symbols('u h z j d R m e c')
    q=480*u**4-1680*u**3*h+3548*u**2*h**2-3529*u*h**3+1688*h**4
    f=-(5+13*R*h/2)*z-3*h*j/4-d/2+m*q
    flow=[4*u**2-7*u*h+8*h**2, 2*u*h-3*h**2,-(2*u+h)*z,-3*h*j,-5*h*d,2+2*u*R,0,2*u*e-u*c/4,0]

    def matrix(f,cols,sub,n):
        rows=[]
        for _ in range(n):
            rows.append([f.coeff(t).subs(sub) for t in cols])
            f=sy.expand(sum(y*sy.diff(f,x) for x,y in zip(names,flow)))
        return sy.Matrix(rows)

    a=matrix(f,[z,j,d,m],{R:0,h:1},5)
    vals=[a[[0,1,2,i],:].det(method='domain-ge') for i in (3,4)]
    g=sy.gcd_list(vals)
    print('nonzero A, determinant degrees',*[sy.degree(x,u) for x in vals],'gcd',g)
    assert g and not g.free_symbols
    a=matrix(f.subs(h*j,e),[z,e,c,d,m],{R:0,h:0,u:1},4)
    for col in (2,3):
        det=a[:,[i for i in range(5) if i!=col]].det()
        print('A=0, omit',('Z','AJ','J^2','D','m')[col],'det',det)
        assert det


if __name__=='__main__':
    try:
        first()
        jets()
        comparison()
        print('Vertical exclusions checked.')
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)

