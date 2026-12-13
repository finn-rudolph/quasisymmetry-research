"""Reciprocal t chart on the exceptional angular branch kappa^2=4."""
from first_p import First,sp,expr,Expansion


class Far(First):
    def point(self,*args):
        return dict(v=1,b=-2,y=0,a=0,s=8,u=0,z=0)

    def far(self,quad=False):
        self.vars='y v a b s u z'.split()
        Z,q,A,l,F,D,B=[self.g[k] for k in self.vars]
        self.FF=dict(y=2*(1+q)*Z, v=2*q*q+l, a=2*(1+q)*A,
            b=2*q*q+(3*q-2)*l+(q-2)*Z,
            s=2*(1-q)*F,u=(2+q)*D,z=3*q*B)
        self.R0=-8*q-32+F*(q*q+2*q-l+q*Z/4-A*A-B/4)+2*D
        self.N0=B if quad else D
        for f in [*self.FF.values(),self.R0,self.N0]:
            assert not f.subs(self.point())


def check():
    q=Far('u')
    for quadratic in (True,False):
        print('quadratic',quadratic,flush=True)
        q.far(quadratic)
        q.spec(2)
        T=Expansion(q,8,2)
        X,Y,V,W,d,h=T.ctx.gens()
        T.free={2:[('v',X)],3:[('u' if quadratic else 'z',Y)],4:[('y',V),('a',W)]}
        T.solve(False)
        for i,rows in enumerate(T.by,1):
            for f in rows:print(i,f.factor() if len(f)<16 else len(f),flush=True)
        assert T.by[5]==[Y**2/16]
        assert T.by[7]==[19*X*Y**2/80-8*W**2]
        Z,p,A,l,F,D,B=[q.g[k] for k in q.vars]
        Delta=l+2*p+Z
        C=p+Z/4
        assert q.D(Delta,q.FF)==3*p*Delta
        assert q.D(C,q.FF)==2*(p-1)*C+Delta
        assert q.R0==(p+4)*(F*C-8)-F*(Delta+A**2+B/4)+2*D
        print('order 6 and 8 pivots, invariant graph pass')


if __name__=='__main__':check()
