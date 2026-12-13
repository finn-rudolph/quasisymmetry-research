from transfer import *
import sympy as sy

class Signed(Meridian):
    def __init__(self):
        super().__init__(pairs+' X J s m A D Z '+' '.join(s+str(i) for s in 'PQ' for i in range(10)))
        self.J,self.s,self.m,self.A,self.Z=self.get('J s m A Z')
        self.rules.insert(0,self.J*self.J+1)
    def change(self,r,f):
        d={'X':self.s+self.J*self.n*self.L**2}
        for i in range(10):d['T'+str(i)]=self.J*(self.g['Q'+str(i)]-self.g['P'+str(i)])
        return self.red(f.compose(*(d.get(s,self.g.get(s,self.z)) for s in r.names)))
    def test(self,name,f):
        J,s,n,m,A,Z,D=self.get('J s n m A Z D')
        wt=weights(2,2,-1)
        wt.update(s=2)
        for i in range(10):wt['Q'+str(i)]=2+2*i
        qwt={'Q'+str(i):1 for i in range(10)}
        h=group(self,f,wt)
        b=max(h)
        print(name,'max',b,[(i,len(t),len(delta(self,t))) for i,t in sorted(h.items(),reverse=True)][:5])
        P=J*n*(m+1)
        Q=J*n*Z
        env=dict(s=2*m*J*n,a=J*n*A,k=self.one,L=self.one,b11=self.z,I2=self.z,pp=2*self.g['b02']-4*self.g['b20']-D)
        for i in range(10):
            env['P'+str(i)]=P
            env['Q'+str(i)]=Q
            P*=J*n*m*(2+2*i)
            Q*=J*n*m*(2*i-4)
        t=self.z
        for i in range(0,8,2):
            z=group(self,h.get(b-i,self.z),qwt)
            if i+6<=6:t+=self.sub(z.get(1,self.z),**env)
            u=self.sub(z.get(0,self.z),**env)
            if i<6:
                # vanishing is required identically on normalized jets, not only leading
                q0=self.sub(z.get(0,self.z),I2=self.z,b11=self.z)
                assert not q0
            else:t+=u
        assert max(group(self,delta(self,f),wt))<=b-6
        z=sy.sympify(str(t).replace('^','**'),locals={'J':sy.I,'I2':sy.Symbol('I2')})
        out=sy.factor(z)
        print(name,'test',str(out)[:360],flush=True)
        return out

def second(r,F):
    s=Signed()
    t=[s.test(k,s.change(r,F[k])) for k in ['Q2','Q3','C32','C42']]
    A,D,Z,n,m=sy.symbols('A D Z n m')
    M,b=sy.linear_eq_to_matrix(t,[A,D,Z])
    h=sy.factor(M.row_join(b).det())
    print('ordinary second residue augmented determinant',h,flush=True)
    assert sy.cancel(h/(m**11*n**16*(m+1)**4))==196608


def small(r,F):
    s=Signed()
    J,n,D,A,Z,m=s.get('J n D A Z m')
    t=s.s
    s0=-2*J*n*s.L**2
    h=[]
    row=[]
    for k,b in zip(['Q2','C32','Q3','C42','C43'],[8,10,14,16,14]):
        if k not in F:continue
        v=s.change(r,F[k])
        # u=-1, x=-J n h+t; L~J n h. q~Jn Z k^4.
        # R~Jn k^-m. t~2 R/m. p~R/2
        v=s.sub(v,s=s0+t,I2=s.z,b11=s.z)
        wt=weights(2,0,-1)
        polys=[]
        for a in (0,1,2):
            w=wt.copy()
            w['s']=a
            for i in range(10):
                w['Q'+str(i)]=-4+2*i
                w['P'+str(i)]=a+2*i
            z=group(s,v,w)
            d=max(z)
            assert d<=b-8+a,(k,a,d)
            polys.append(z.get(b-8+a,s.z))
        P=J*n/2;Q=J*n*Z
        env=dict(a=J*n*A,k=s.one,L=s.one,pp=2*s.g['b02']-4*s.g['b20']-D)
        # X is used as a placeholder for 1/m here
        env['s']=2*J*n*s.g['X']
        for i in range(10):
            env['P'+str(i)]=P
            env['Q'+str(i)]=Q
            P*=-J*n*(m+2*i)
            Q*=J*n*(4-2*i)
        v=s.sub(polys[1],**env)
        val=sy.factor(sy.sympify(str(v).replace('^','**'),locals={'J':sy.I,'X':1/sy.Symbol('m')}))
        print(k,str(val)[:290],flush=True)
        row.append(val)
    A,D,Z,n,m=sy.symbols('A D Z n m')
    M,b=sy.linear_eq_to_matrix(row,[A,D,Z])
    print('det',sy.factor(M[:3,:].det()))
    y=M.row_join(b)
    d=sy.factor(y[[0,1,2,3],:].det())
    print('augmented determinant',d)
    assert {v for v in sy.Poly(d.as_numer_denom()[0].subs(n,1),m).ground_roots() if 0<v<2}=={1}
    d1=sy.factor(y[[0,1,3,4],:].det().subs(m,1))
    print('m=1 alternate determinant',d1)
    assert d1 and sy.cancel(d1/n**17).free_symbols==set()


if __name__=='__main__':
    try:
        r,F=raw()
        second(r,F)
        small(r,F)
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
