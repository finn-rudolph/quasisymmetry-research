"""Full speed. Jets along a formal trajectory with free leading curvature coefficient."""
from slow import build, group, weights
from meridian import Meridian
from flint import fmpq as Q
import traceback

class Series(Meridian):
    def __init__(self,g0):
        super().__init__('J T H A R B F V X P Y d W')
        J,T,H,A,R,B,F,V,X2,U2,T2,d,W=self.get('J T H A R B F V X P Y d W')
        self.rules[:0]=[H**3,J**2+1,T**2-g0]
        n,ni=self.n,self.h
        self.H,self.J,self.T,self.A,self.V=H,J,T,A,V
        # Check the two Riccati pivots before setting the coefficients.
        temp=1+V*H+X2*H**2
        U=U2*H**2
        diff=lambda f:(temp-U)*H*self.diff(f,'H')-temp**2+1-H**4+2*H*T*ni
        assert self.coeff(self.red(diff(temp)),H=1)==-V+2*T*ni
        X=1+2*T*H*ni+H**2*X2
        U=V*H+U2*H**2
        self.d['H']=H*(X-U)
        assert self.red(self.D(X)-X*X+1-H**4+2*H*(T+W*H)*ni)==2*H**2*ni*(W-T*V)
        Y=T+T*V*H+T2*H**2
        aa=1+(2*T*ni-V)*H
        assert not self.coeff(self.red(self.D(aa)-(X-U-1)*aa),H=1)
        # A and R are the growing and opposite cosine amplitudes in H a/(j n).
        # Only the leading parts of B and F are needed at order 1.
        self.env=dict(X=J*n*X,k=self.one,L=self.one,
                      a=J*n*(A*aa+R*H**2),b=-n*(A*aa-R*H**2),
                      c=J*n**2*B,d=-n**2*B,
                      c3=J*n**3*F,d3=-n**3*F)
        shift=-Q(1,2)-3*g0
        cent=(58*g0*g0+8*g0+1)/6
        self.env.update(b11=self.z,c21=self.z,b02=self.g['b20']+shift,
                        pp=2+2*shift-2*self.g['b20']-d,
                        c30=self.g['c12']+cent,I2=W*ni)
        a0,y0=U,Y
        for j in range(10):
            self.env['P'+str(j)]=self.red((J*n)**(1+j)*a0)
            self.env['T'+str(j)]=self.red((J*n)**j*y0)
            a0,y0=self.D(a0),self.red(self.D(y0)+(U-X)*y0)

    def pull(self,r,rows):
        wt=weights(0,1,1)
        wt.update(a=1,b=1,c=2,d=2,c3=3,d3=3,a3=1,b3=1)
        # Arbitrary cubic index one only enters at H^3.
        eq={}
        env=[self.env.get(k,self.g.get(k,self.z)) for k in r.names]
        for name,m in zip('QCMN',[2,3,2,4]):
            v=group(r,rows[name],wt)
            assert max(v)<=m
            expr=self.z
            for j in range(3):
                part=v.get(m-j,r.z)
                assert all(a<=0 or (b in self.env or b in self.g)
                           for a,b in zip(part.degrees(),r.names))
                expr+=self.H**j*part.compose(*env)
            inv=-self.J*self.h
            val=self.red(expr*inv**(3 if name=='N' else 2))
            assert not self.coeff(val,H=0)
            eq[name]=[self.coeff(val,H=j) for j in (1,2)]
        return eq

def verify(src):
    for gg in [Q(1,2),Q(-1)]:
        q=Series(gg)
        eq=q.pull(*src)
        print('g=',gg)
        f={k:v[0] for k,v in eq.items()}
        slope=q.diff(f['Q'],'V')
        assert slope==(Q(-8,3) if gg>0 else Q(4,3))
        sol=q.red(q.V-f['Q']/slope)
        print('Q pivot',slope,'U1',sol)
        f={k:q.sub(v,V=sol) for k,v in f.items()}
        for k,v in f.items():print(k,v)
        B,F,d,h,T=q.get('B F d h T')
        if gg>0:
            assert f['C']==-B/2-h/8
        else:
            assert f['C']==-B/2+(3*d/4-13*q.one/2)*h
            init=dict(B=q.z,d=q.one*26/3)
            assert q.sub(f['M'],**init)==T*h*(3+18*q.g['b20'])
            init.update(b20=-q.one/6)
            assert q.sub(f['N'],**init)==-3*F/5
            init.update(F=q.z)
            v1=q.sub(sol,**init)
            assert v1==2*T*h/3-q.A/2
            f={k:q.sub(v[1],V=v1,**init) for k,v in eq.items()}
            for k,v in f.items():
                print('second order',k,'coefficients X2,U2,T2,R,A^2',*[q.diff(v,k) for k in ['X','P','Y','R']],q.coeff(v,A=2))
            residual=q.red(f['N']+(2*f['M']+127*f['Q']-56*T*f['C'])/15)
            print('combination',residual)
            for k in ['X','P','Y','R','B','F','V','d','b20']:
                assert not q.diff(residual,k)
            assert q.diff(q.diff(residual,'A'),'A')==Q(31,15)
    print('PASS')
if __name__=='__main__':
    try:verify(build())
    except Exception:traceback.print_exc();raise SystemExit(3)
