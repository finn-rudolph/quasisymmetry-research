from transfer import *
from modes import more
import sympy as sy
class Sign(Meridian):
    def __init__(self):
        super().__init__(pairs+' X J s m A D Z G v t Y U V W '+' '.join(s+str(i) for s in 'PQ' for i in range(10)))
        self.J,self.G=self.get('J G')
        self.rules.insert(0,self.J*self.J+1)
    def change(self,r,f):
        d={}
        for i in range(10):d['T'+str(i)]=self.J*(self.g['Q'+str(i)]-self.g['P'+str(i)])
        return self.red(f.compose(*(d.get(s,self.g.get(s,self.z)) for s in r.names)))
    def leading(self,f,k):
        env=dict(X=self.one,pp=2+2*self.g['b02']-4*self.g['b20']-self.g['D'])
        U=self.one;V=self.G/2
        wt=weights(1,1,0)
        for i in range(10):
            wt['Q'+str(i)]=i-1
            env['P'+str(i)]=U
            env['Q'+str(i)]=V
            U*=i+1;V*=i-1
        h=group(self,f,wt)
        b=max(h)
        a=self.sub(h[b],**env)
        print(k,b,len(h[b]),str(a)[:420],flush=True)
        return a

def edge(s,f,k,d):
    def wt(a,b):
        u=weights(a,a,b)
        for i in range(10):u['Q'+str(i)]=2*b-a+i*a
        return u
    # Both signs of k weight. Endpoints certify affine inequalities.
    z=s.sub(f,I2=s.z,b11=s.z)
    for p,a,b in [(f,1,0),(f,1,1),(z,2,-1)]:
        assert max(group(s,p,wt(a,b)))<=a*d+2*b
    g=group(s,f,wt(2,1))[2*d+2]
    assert g==group(s,z,wt(3,-1))[3*d-2]
    assert not delta(s,g)
    m,G,Z,D=s.get('m G Z D')
    env=dict(k=s.one,L=s.one,X=m,pp=2+2*s.g['b02']-4*s.g['b20']-D)
    U=1+m
    V=G*Z/2
    for i in range(10):
        env['P'+str(i)]=U
        env['Q'+str(i)]=V
        U*=m*(1+i)
        V*=2-m+i*m
    p=s.sub(g,**env)
    m=sy.Symbol('m')
    print(k,'common terms',len(g))
    return sy.factor(sy.sympify(str(p).replace('^','**'),locals={'J':sy.I,'Z':1/(1+m)}))


def finite(s,ff):
    J,K,G,D,T=s.get('J k G D A')
    p=[]
    for k,v in ff.items():
        h=s.leading(v,k)
        z=s.red(h*dict(Q=s.one,C=J,M=s.g['k']**2,N=s.one,A=s.n,B=s.n**2)[k])
        d=s.sub(z,a=J*s.n*T,b11=J*s.g['W']/3,I2=s.z,k=s.one,L=s.one)
        p.append(sy.sympify(str(d).replace('^','**'),locals={'J':sy.I}))
    mat,b=sy.linear_eq_to_matrix(p,sy.symbols('G D W A'))
    y=mat.row_join(b)
    print('finite augmented matrix',y,'rank',y.rank())
    print('coefficient rank',mat.rank(),'rref',y.rref())
    assert mat.rank()==4 and mat.gauss_jordan_solve(b)[0]==sy.Matrix([0,3,sy.Rational(1,4),-4])


def go():
    from rates import build
    p,_=build()
    extra=delta(p,p.d['W1'],'a b c d')
    print('change in angular acceleration',extra)
    for i,h in ((0,1),(1,0)):
        d=max(group(p,extra,dict(p=i,Y=i,A=i+h,W=i+h,W1=2*(i+h),G=-h,Gi=h)))
        assert d<=2*(i+h),d
    r,F=more()
    s=Sign()
    ff={k:s.change(r,v) for k,v in F.items()}
    finite(s,ff)
    from tuned import go as test
    test(s,ff)
    q=[edge(s,ff[k],k,d) for k,d in zip('QCB',(2,3,8))]
    m,G,D,h=sy.symbols('m G D h')
    mat,b=sy.linear_eq_to_matrix(q,[G,D])
    z=sy.factor(mat.row_join(b).det())
    print('steep determinant',z)
    assert z== -6*sy.I*h**2*m**7*(m+1)*(3*m+2)*(5*m+2)*(7*m+4)*(11*m**2+28*m+8)/5


if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)

