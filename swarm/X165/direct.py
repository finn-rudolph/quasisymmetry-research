"""Direct full-series check from X161's longitudinal complex disk.

Uses unshifted log-curvature and physical torsion jets, and no X162 code.
Substitute H=tZ and logarithmic polynomials at once, truncating only
in clock degree. The proofs justify which sources can be omitted.
"""
import sys
import traceback
from flint import fmpq
sys.path.insert(0,'swarm/X161')
from corner import Disk,Algebra,equations


class Test(Algebra):
    def __init__(self):
        d=self.disk=Disk(use_norm=False)
        self.rows=equations(d)
        self.init('t Z l J n h d0 x a v z w B O A I2 I4 b20 c12 pp2')
        t,Z,l,j,n,h,d0,x,a,v,z,w,B,O,A,I2,I4,b20,c12,pp2=self.get(' '.join(self.names))
        self.rules=[t**3,j*j+1,n*h-1]
        self.unknown=(t,Z,l,j,n,h,d0,x,a,v,z,w,B,O,A)
        # Group each unshifted row by explicit powers of H, before
        # substituting the free scaled jet data. Also count the poles
        # allowed for the actual harmonic coefficients.
        blocks={}
        for name,upper in zip('QCM',[2,3,2]):
            groups={}
            for m,c in self.rows[name].to_dict().items():
                hdeg=upper
                minus=0
                for key,p in zip(d.names,m):
                    if key.startswith('T') or key=='k':
                        hdeg-=int(p)
                    if key=='L':hdeg+=int(p)
                    if key in ('a','b'):minus+=int(p)
                    if key in ('c','d'):minus+=2*int(p)
                assert hdeg>=minus
                if hdeg-minus>2:continue
                groups.setdefault((hdeg,minus),{})[m]=c
            blocks[name]={key:d.ctx.from_dict(val) for key,val in groups.items()}
        self.blocks=blocks

    def compute(self,R,g,X,U,T,*,first=False,second=False):
        t,Z,l,j,n,h,d0,x,a,v,z,w,B,O,A=self.unknown
        E=fmpq(1,2)-R+(1-4*R)*g
        C0=(16*R*R*g*g+41*R*R*g/4+R*R-15*R*g*g/2-151*R*g/12
            -4*R/3+7*g*g/6+11*g/3+fmpq(1,2))
        env=dict(k=self.one,L=self.one,X=j*n*X,b02=self.g['b20']+E,
                 pp=2+2*E-2*self.g['b20']-d0,c30=self.g['c12']+C0,
                 c21=self.zero,b11=self.zero,a=self.zero,b=self.zero,c=self.zero,d=self.zero)
        if first:
            env.update(a=j*n*(A+t*t*O),b=n*(-A+t*t*O))
        if second:
            env.update(c=j*n*n*B,d=-n*n*B)
        def D(f):
            return self.red(t*self.diff(f,'t')+self.diff(f,'l')+(X-U-1)*Z*self.diff(f,'Z'))
        H=t*Z
        check=self.red(D(X)-X*X+1-H**4+2*H*T*h)
        p=self.red(j*n*(U-X))
        y=self.red(T-n*H**3)
        for i in range(10):
            env['P%d'%i],env['T%d'%i]=p,y
            p,y=self.red(j*n*D(p)),self.red(j*n*(D(y)-(X-U)*y))
        out={}
        for name,group in self.blocks.items():
            total=self.zero
            for (power,pole),poly in group.items():
                mp=[]
                for key,degree in zip(self.disk.names,poly.degrees()):
                    if degree>0:
                        assert key in env or key in self.g,key
                    mp.append(env.get(key,self.g.get(key,self.zero)))
                total+=t**(power-pole)*Z**power*poly.compose(*mp)
            out[name]=self.red(-h*h*total)
            assert not self.extract(out[name],'t',0),(name,self.extract(out[name],'t',0))
        return check,out

    def go(self):
        t,Z,l,j,n,h,d,x,a,v,z,w,B,O,A=self.unknown
        full=fmpq(1)
        def coeff(row,power,deg):
            return self.extract(self.extract(row,'t',power),'Z',deg)
        # Opposite polarization. First solve Riccati at degree one and
        # allow linear in Z changes at degree two.
        for T in (j,-j):
            x1=2*Z*T*h
            V=2*Z*T*h*(9-d)
            X=1+t*x1+t*t*x*Z
            ric,rows=self.compute(full,-full,X,t*V+t*t*a*Z,T+t*T*V+t*t*v*Z,first=True)
            assert not ric
            assert not coeff(rows['Q'],1,1)
            assert coeff(rows['C'],1,1)==(3*d-26)*h/4
            q,c,m=[coeff(rows[name],2,1) for name in 'QCM']
            sol=self.red(a-q/2)
            assert not self.diff(sol,'a') and not self.sub(q,a=sol)
            post=self.sub(c,a=sol),self.sub(m,a=sol)
            print('T',T,'opposite post Q',post)
            assert post==(T*x*(54-5*d)/4,(21*d-234)*x+2*T*n*O)
        # For the nonzero-spin second-pair tests retain the whole
        # first correction and take [t Z^3]. The fixed spins use a
        # quadratic quotient, so this checks both signs at once.
        for R,g,want in [(full,w*w,-4*w*(2*w*w-1)*(3*w*w+2)),
                         (fmpq(2,3),fmpq(-1),-58*w),
                         (fmpq(7,16),fmpq(1,32),-3749745*w/131072)]:
            if R!=1:self.rules.append(w*w-g)
            X=1+t*Z*2*w*h/(2-R)
            U=t*a*Z**3+(1-R)
            T=w+t*v*Z**3
            ric,rows=self.compute(R,g,X,U,T,second=True)
            assert not self.extract(ric,'t',1)
            q,c,m=[coeff(rows[key],1,3) for key in 'QCM']
            vec=[]
            for f in (q,c,m):
                row=[self.diff(f,key) for key in ('a','v','B')]
                assert f==sum(co*k for co,k in zip(row,(a,v,B)))
                vec.append(row)
            assert [r[2] for r in vec]==[self.zero,-self.one/2,-12*w]
            det=self.red(sum(vec[0][i]*(vec[1][i-2]*vec[2][i-1]-vec[1][i-1]*vec[2][i-2]) for i in range(3)))
            print('second source R',R,'determinant',det)
            assert det==want
            if R!=1:self.rules.pop()
        # R=1/2, g=0. The coefficients retained are the two lowest
        # weights described in second.md. The unforced equations can
        # contribute other monomials outside the selected weights.
        X=1+t*t*v*h*Z**4
        U=self.one/2+t*t*a*Z**6
        T=t*v*Z**3+t*t*z*Z**6
        ric,rows=self.compute(fmpq(1,2),fmpq(0),X,U,T,second=True)
        assert not ric
        assert coeff(rows['C'],1,3)==-v/4-B/2
        sol={'v':-2*B,'a':12*B**2}
        assert not self.sub(coeff(rows['Q'],2,6),**sol)
        value=self.sub(coeff(rows['M'],2,6),**sol)
        print('half speed post C,Q',value)
        assert value==30*B**2
        # Full speed, zero spin. Substitute the log polynomials before
        # differentiating. Keep a free term w at order t and an arbitrary
        # degree-two pure spin column z through log squared.
        L=d*Z*h-2*B*Z**3
        X2=x-2*Z*h*w*l-Z*h*L*l*l
        X=1+t*t*X2
        U=t*t*(a*l*l+v*l)
        T=t*(w+l*L)+t*t*z*l*l
        ric,rows=self.compute(full,fmpq(0),X,U,T,second=True)
        assert not ric
        assert not any(self.extract(row,'t',1) for row in rows.values())
        change=self.red(-d*Z*h*L-L*L)
        def lead(name):
            return self.sub(self.extract(self.extract(rows[name],'t',2),'l',2),a=change)
        assert not lead('Q')
        m=lead('M')
        print('full speed M log squared',m)
        assert self.extract(m,'Z',6)==-20*B**2


if __name__=='__main__':
    try:
        Test().go()
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
