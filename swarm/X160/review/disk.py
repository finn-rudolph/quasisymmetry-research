"""Independent exporter using complex disk coordinates and Poisson brackets.

The only lane imports are in compare(), after the disk equations have been built.
The output comprises the four reduced polynomials with certificates of their
derivation from the independently exported equations.
"""
import sys
from math import comb
from flint import fmpq_mpoly_ctx, Ordering

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def det(a,b,c):
    return sum(c[i]*(a[i-2]*b[i-1]-a[i-1]*b[i-2]) for i in range(3))

class Disk:
    def __init__(self):
        self.names = 'z w j f df X k L n h I2 I4 pp pp2 a b c d a3 b3 c3 d3'.split()
        self.names += [f'{v}{i}' for v in 'PT' for i in range(10)]
        self.names += [f'{v}{r-i}{i}' for r,v in enumerate('bce',2) for i in range(r+1)]
        self.ring=fmpq_mpoly_ctx.get(self.names,Ordering.lex)
        self.g=dict(zip(self.names,self.ring.gens()))
        self.zero=self.ring.constant(0)
        self.one=self.ring.constant(1)
        z,w,j,k,L,n,h,p,Y,X,I=self.get('z w j k L n h P0 T0 X I2')
        self.j,self.z,self.w=j,z,w
        self.x,self.y,self.q=(z+w)/2,j*(w-z)/2,z*w
        self.inv=[j*j+1,k*L-1,n*h-1]
        self.tau=I+Y-n*L**2
        self.flow=dict(k=k*(p-X),L=-L*(p-X),X=X**2+n**2*(1-L**4)+2*n*Y*L**2,f=self.g['df'])
        for v in 'PT':
            for r in range(9):
                self.flow[v+str(r)]=self.g[v+str(r+1)]
        self.osc=[self.zero]*4
        for r,m,v,b in ((1,1,'a','b'),(2,2,'c','d'),(3,1,'a3','b3'),(3,3,'c3','d3')):
            A,B=self.g[v],self.g[b]
            self.flow[v],self.flow[b]=-m*n*B,m*n*A
            self.osc[r]+=self.q**((r-m)//2)*((A-j*B)*z**m+(A+j*B)*w**m)/2
        self.shape={}
        self.vel={0:(self.zero,self.zero,self.one)}
        self.partial={}

    def get(self,s):
        return [self.g[v] for v in s.split()]

    def clean(self,a):
        for rule in self.inv:
            a=a%rule
        return a

    def dif(self,p,var):
        return p.derivative(self.names.index(var))

    def D(self,a):
        assert all(not self.dif(a,k) for k in ('df','P9','T9'))
        return self.clean(sum((b*self.dif(a,k) for k,b in self.flow.items()),self.zero))

    def modes(self,p):
        groups={}
        for a,b in p.to_dict().items():
            groups.setdefault(a[0]-a[1],{})[a]=b
        return {m:self.ring.from_dict(values) for m,values in groups.items()}

    def rot(self,p):
        return self.clean(self.j*(self.z*self.dif(p,'z')-self.w*self.dif(p,'w')))

    def data(self):
        n,h,I2,I4,pp,pp2=self.get('n h I2 I4 pp pp2')
        q,z,w,j=self.q,self.z,self.w,self.j
        one,zero=self.one,self.zero
        b=[one,self.x]
        for r,v in enumerate('bce',2):
            b.append(self.clean(sum(self.g[f'{v}{r-i}{i}']*self.x**(r-i)*self.y**i
                                    for i in range(r+1) if (r,i)!=(3,3))))
        # Binomial expansion of b^-2, b=1+b1+b2+...
        a,b2,b3,b4=b[1:]
        B=[one,-2*a,3*a*a-2*b2,-4*a**3+6*a*b2-2*b3,
           5*a**4-12*a*a*b2+6*a*b3+3*b2*b2-2*b4]
        H=[one,zero,-q*pp/2,zero,zero]
        S=[]
        beta=[]
        for r in range(5):
            S.append(self.clean(sum(H[i]*B[r-i] for i in range(r+1))))
            if r==4: break
            src=pp*S[r]+(pp2*q*S[r-2] if r>=2 else zero)
            parts=self.modes(src)
            mean=parts.pop(0,zero)
            if r==2: H[4]=-q*mean/4
            if r%2: assert not mean
            primitive=sum((-j*h*u/m for m,u in parts.items()),zero)
            beta.append(self.clean(self.osc[r]+primitive))
            assert not self.clean(self.D(beta[r])+n*self.rot(beta[r])-src+mean)
        self.S=S
        self.GS=[self.clean(sum(S[i]*H[r-i] for i in range(r+1))-
                    n*((q*I2*S[r-2] if r>=2 else zero)+(q*q*I4 if r==4 else zero))) for r in range(5)]
        self.rad=[self.clean(sum(S[i]*beta[r-i] for i in range(r+1))) for r in range(4)]
        self.spin=[S[r]*I2+(q*I4*S[r-2] if r>=2 else zero) for r in range(4)]

    def put(self,r,shape):
        k,n=self.get('k n')
        a,b,c=shape
        self.shape[r]=shape
        self.partial[r]=[tuple(self.dif(p,v) for p in shape) for v in 'zw']
        self.vel[r]=tuple(self.clean(self.D(p)+n*self.rot(p)+t)
                          for p,t in zip(shape,[k*c-self.tau*b,self.tau*a,-k*a]))

    def axis(self,r):
        # Project the longitudinal field against W. Keep the actual angular
        # component, including its residual, to obtain an off-shell identity.
        n=self.g['n']
        val=-self.GS[r]
        for i in range(r+1):
            val+=dot(self.vel[i],self.vel[r-i])
            if i: val-=n*dot(tuple(self.rot(p) for p in self.shape[i]),self.vel[r-i])
        return self.clean(val)

    def jac(self,r):
        # dx wedge dy = (i/2) dz wedge dw. W in place of X_l.
        val=sum(det(self.partial[i][0],self.partial[l][1],self.vel[r+2-i-l])
                for i in self.shape for l in self.shape if i+l<=r+2)
        return self.clean(-2*self.j*val-self.S[r])

    def obs(self,r):
        # d(W.dX) = sum dW_i wedge dX_i at fixed l.
        val=self.zero
        for i in range(1,r+1):
            u,v=self.partial[r+1-i]
            for a,b,c in zip(self.vel[i],u,v):
                val+=self.dif(a,'z')*c-self.dif(a,'w')*b
        return self.clean(-2*self.j*val+self.rot(self.rad[r-1])-(r+1)*self.spin[r-1])

    def coeffs(self,p,r):
        # From z^a w^b to x^(r-j) y^j by a binomial matrix.
        out=[{} for _ in range(r+1)]
        for m,c in p.to_dict().items():
            a,b=m[:2]
            assert a+b==r
            key=(0,0)+m[2:]
            for j in range(r+1):
                val=sum((-1)**v*comb(b,v)*comb(a,j-v) for v in range(j+1))
                if val: out[j][key]=out[j].get(key,0)+val*c
        return [self.clean(self.j**i*self.ring.from_dict(row)) for i,row in enumerate(out)]

    def build(self):
        self.data()
        x,y,q=self.x,self.y,self.q
        k,L,n,h,X,f=self.get('k L n h X f')
        z=self.zero
        self.put(1,(L*x,k*(y-X*h*x),z))
        assert not self.jac(0) and not self.axis(1) and not self.obs(1)
        rows={}
        for r in range(2,5):
            tangent=self.clean(q*self.rad[r-2]-sum(i*dot(v,self.vel[r-i])
                               for i,v in self.shape.items()))/r
            self.put(r,(z,z,tangent))
            normal=self.clean(L*self.axis(r)/2)
            self.put(r,(normal,z,tangent))
            # Integrate d_y through the change-of-basis matrix.
            rhs=self.coeffs(self.clean(-k*self.jac(r-1)),r-1)
            bino=self.clean(sum(v*x**(r-1-i)*y**(i+1)/(i+1) for i,v in enumerate(rhs)))
            self.put(r,(normal,bino+f*x**r,tangent))
            assert not self.axis(r) and not self.jac(r-1)
            rr=self.coeffs(self.obs(r),r-1)
            assert self.dif(rr[1],'f')==-k*n*r*(r-1) and not self.dif(rr[1],'df')
            val=self.clean(L*h*rr[1].subs({'f':0})/(r*(r-1)))
            self.put(r,(normal,bino+val*x**r,tangent))
            df=self.D(val)
            args=[val if a=='f' else df if a=='df' else b for a,b in self.g.items()]
            u=[self.clean(b.compose(*args))/(r+1) for b in rr]
            assert not u[1]
            rows['Q'+str(r)]=self.clean((r-1)*n*u[0])
            for i in range(2,r):
                rows[f'C{r}{i}']=u[i]
            print('Complex disk finished degree',r,flush=True)
        return rows

    def compare(self,rows):
        sys.path.insert(0,'swarm/X152')
        from transfer import raw, reduced, lower
        r,f=raw()
        def convert(p):
            assert all(d<=0 or v in self.g for v,d in zip(r.names,p.degrees()))
            return p.compose(*(self.g.get(v,self.zero) for v in r.names))
        for tag,p in rows.items():
            assert not any(self.dif(p,a) for a in ('z','w','j','df','f'))
            assert p==convert(f[tag]),tag
            print(tag,'identical, terms',len(p))
        target=reduced(r,f)
        target['N']=lower(r,target,f['C43'])
        out={tag:convert(p) for tag,p in target.items()}
        # Verify ideal membership over the Laurent ring. Eliminate the top
        # Y jets instead of the p jets and never invert Y.
        Q,C,M,N=(out[tag] for tag in 'QCMN')
        X,n,k,L,h,p,Y,I=self.get('X n k L h P0 T0 I2')
        D=self.D
        assert Q==rows['Q2']
        qs=[Q]
        for _ in range(4): qs.append(D(qs[-1]))
        assert not self.clean(C-rows['C32']+k**2*h*(qs[2]+X*qs[1]-5*(X**2+n**2)*Q)/8)
        def remainder(a,tag):
            a=self.clean(a)
            power=0
            for i in reversed(range(5)):
                jet='T'+str(i+2)
                v=self.g[jet]
                assert self.dif(qs[i],jet)==8*Y/3
                deg=a.degrees()[self.names.index(jet)]
                while deg>0:
                    # Use the entire nonconstant part in the current jet.
                    u,e=divmod(a-a.subs({jet:0}),v*Y)
                    if e:
                        a*=Y
                        power+=1
                        u,e=divmod(a-a.subs({jet:0}),v*Y)
                        assert not e
                    a=self.clean(a-3*u*qs[i]/8)
                    d=a.degrees()[self.names.index(jet)]
                    assert d<deg
                    deg=d
            assert not a,tag
            print(tag,'remainder zero after multiplication by Y^',power)
        c32=rows['C32']
        remainder(M-rows['Q3']-2*X*h*(D(c32)-2*p*c32)+(14*n*L**4-(16*Y+4*I)*L**2-2*n)*C,'M')
        w=((-16*X**2*p-8*X*D(p))*h+n*(4*X-8*p))*C
        w+=((15*X**2-8*X*p)*h+13*n)*D(C)+6*h*X*D(D(C))+4*(p*M-D(M))
        remainder(N-rows['C43']+k**2*w/15,'N')
        return out

def equations():
    r=Disk()
    return r,r.compare(r.build())

if __name__=='__main__':
    try: equations()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
