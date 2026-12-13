"""A second construction of the four input rows from Cartesian pairings.

Independent of the meridian recurrence, dehomogenization, and its profiles.
The disk coordinates are x,y. X=-n*sigma, P0=p, T0=Y.
"""
from flint import fmpq_mpoly_ctx, Ordering
import sys


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def mixed(u,v,w):
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3])
               for i in range(3))


class Cartesian:
    def __init__(self):
        names='x y f df X k L n h a b c d a3 b3 c3 d3 I2 I4 pp pp2'.split()
        names += [u+str(i) for i in range(10) for u in 'PT']
        names += [v+str(i-j)+str(j) for i,v in enumerate('bce',2) for j in range(i+1)]
        self.names=names
        self.R=fmpq_mpoly_ctx.get(names,Ordering.lex)
        self.g=dict(zip(names,self.R.gens()))
        self.idx={v:i for i,v in enumerate(names)}
        self.zero=self.R.constant(0)
        self.one=self.R.constant(1)
        x,y,n,h,k,L,X,p,T=self.get('x y n h k L X P0 T0')
        self.x,self.y,self.n,self.h,self.k,self.L=x,y,n,h,k,L
        self.q=x*x+y*y
        self.tau=T+self.g['I2']-n*L**2
        self.sigma=-X*h
        self.rules=[k*L-1,n*h-1]
        self.d=dict(f=self.g['df'],k=k*(p-X),L=L*(X-p))
        self.d['X']=self.red(n*(n*(1+self.sigma**2+L**4)+2*L**2*(self.tau-self.g['I2'])))
        for s in 'PT':
            for i in range(9):
                self.d[s+str(i)]=self.g[s+str(i+1)]
        for a,b,m in [('a','b',1),('c','d',2),('a3','b3',1),('c3','d3',3)]:
            self.d[a],self.d[b]=-m*n*self.g[b],m*n*self.g[a]
        self.W={0:(self.zero,self.zero,self.one)}
        self.dl=dict(self.W)
        self.dx,self.dy={},{}
        self.data()
        self.put(1,(L*x,k*(self.sigma*x+y),self.zero))

    def get(self,words):
        return tuple(self.g[w] for w in words.split())

    def red(self,f):
        for r in self.rules:
            f=f%r
        return f

    def D(self,f):
        v=f.degrees()
        assert all(v[self.idx[t]]<=0 for t in ('P9','T9','df'))
        return self.red(sum((q*f.derivative(self.idx[k]) for k,q in self.d.items()
                            if v[self.idx[k]]>0),self.zero))

    def rot(self,f):
        return self.x*f.derivative(self.idx['y'])-self.y*f.derivative(self.idx['x'])

    def data(self):
        # Degree at most 4 only. H_psi= -p_psi <S>, S=H/strength^2.
        x,y,q=self.x,self.y,self.q
        z,o=self.zero,self.one
        p,p2,I2,I4=self.get('pp pp2 I2 I4')
        b=[o,x]
        for i,name in enumerate('bce',2):
            b.append(sum(self.g[name+str(i-j)+str(j)]*x**(i-j)*y**j
                         for j in range(i+1) if (i,j)!=(3,3)))
        H=[o,z,-p*q/2,z,z]
        I=[z,z,I2*q,z,I4*q*q]
        sq=[sum(b[j]*b[i-j] for j in range(i+1)) for i in range(5)]
        S=[o]
        for i in range(1,5):
            if i==4:
                mean=(S[2].subs(dict(x=1,y=0))+S[2].subs(dict(x=0,y=1)))/2
                H[4]=-(p*mean+p2)*q*q/4
            S.append(H[i]-sum(sq[j]*S[i-j] for j in range(1,i+1)))
        self.S=S
        a,b,c,d,u,v,g,f=self.get('a b c d a3 b3 c3 d3')
        beta=[z,a*x+b*y,c*(x*x-y*y)+2*d*x*y,
              q*(u*x+v*y)+g*x*(x*x-3*y*y)+f*y*(3*x*x-y*y)]
        for i in range(1,4):
            # Invert angular differentiation on frequencies 1, 2, or {1,3}.
            src=p*S[i]+(p2*q*S[i-2] if i>=2 else z)
            w=self.rot(src)
            b={1:-w,2:-w/4,3:-(10*w+self.rot(self.rot(w)))/9}[i]
            beta[i]+=self.h*b
            rhs=src+(4*H[4]//q if i==2 else z)
            assert self.red(self.D(beta[i])+self.n*self.rot(beta[i]))==rhs
        self.axial_target=[sum(S[j]*(H[i-j]-self.n*I[i-j]) for j in range(i+1))
                    for i in range(5)]
        self.cart=[(z,z)]
        for i in range(1,5):
            r=sum(S[j]*beta[i-1-j] for j in range(i))
            w=S[i-1]*I2+(S[i-3]*I4*q if i>=3 else z)
            self.cart.append((x*r-y*w,y*r+x*w))

    def put(self,i,shape):
        a,b,c=shape
        self.dx[i]=tuple(u.derivative(self.idx['x']) for u in shape)
        self.dy[i]=tuple(u.derivative(self.idx['y']) for u in shape)
        self.dl[i]=tuple(self.red(u) for u in (self.D(a)+self.k*c-self.tau*b,
                                             self.D(b)+self.tau*a,self.D(c)-self.k*a))
        self.W[i]=tuple(self.red(d+self.n*self.rot(v)) for d,v in zip(self.dl[i],shape))

    def residual(self,i):
        # Cartesian covector equality in homogeneous disk degree i.
        return tuple(self.red(sum((dot(v,self.W[i+1-j]) for j,v in partial.items()
                                   if i+1-j in self.W),self.zero)-target)
                     for partial,target in zip((self.dx,self.dy),self.cart[i]))

    def curl(self,i):
        a,b=self.residual(i)
        return self.red(b.derivative(self.idx['x'])-a.derivative(self.idx['y']))

    def jac(self,i):
        return self.red(sum((mixed(u,v,self.dl[i+2-j-k])
                        for j,u in self.dx.items() for k,v in self.dy.items()
                        if i+2-j-k in self.dl),self.zero)-self.S[i])

    def axial(self,i):
        return self.red(sum((dot(u,self.dl[i-j]) for j,u in self.W.items()
                            if i-j in self.dl),self.zero)-self.axial_target[i])

    def compute(self):
        z,x,y,k,n=self.zero,self.x,self.y,self.k,self.n
        rows={}
        assert not self.jac(0) and not self.axial(1) and not self.curl(1)
        for i in range(2,5):
            a,b=self.residual(i-1)
            t=self.red(-(x*a+y*b)/i)
            self.put(i,(z,z,t))
            u=self.red(self.L*self.axial(i)/2)
            self.put(i,(u,z,t))
            v=self.red(-k*self.jac(i-1)).integral(self.idx['y'])
            self.put(i,(u,v+self.g['f']*x**i,t))
            c=self.curl(i)
            linear=c.derivative(self.idx['y']).subs(dict(x=1,y=0))
            assert linear.derivative(self.idx['f'])==-n*k*i*(i-1)
            assert not linear.derivative(self.idx['df'])
            f=self.red(linear.subs(dict(f=0))*self.L*self.h/(i*(i-1)))
            self.put(i,(u,v+f*x**i,t))
            assert not self.axial(i) and not self.jac(i-1)
            a,b=self.residual(i-1)
            assert not self.red(x*a+y*b)
            obs=self.curl(i)/(i+1)
            assert obs==self.red(c.compose(*(f if key=='f' else self.D(f) if key=='df'
                                             else self.g[key] for key in self.names)))/(i+1)
            for j in range(i):
                val=obs.subs(dict(x=1,y=0))
                if not j:rows['Q'+str(i)]=self.red((i-1)*n*val)
                elif j==1:assert not val
                else:rows['C'+str(i)+str(j)]=val
                obs=obs.derivative(self.idx['y'])/(j+1)
            assert not obs
            print('Cartesian disk degree',i,'complete',flush=True)
        return rows


def check_rows():
    s=Cartesian()
    F=s.compute()
    from faces import raw, reduced, lower
    r,H=raw()
    for tag,f in F.items():
        assert not any(d>0 and k not in r.names for d,k in zip(f.degrees(),s.names))
        assert f.compose(*(r.g.get(k,r.z) for k in s.names))==H[tag],tag
        print(tag,'verified, monomials',len(f))
    print('all input equations verified')
    rr=reduced(r,H)
    rr['N']=lower(r,rr,H['C43'])
    # Test differential consequences by independent elimination of D^j p.
    # No Laurent triangularization and no reading the listed Q multipliers.
    W={}
    for tag,f in rr.items():
        assert not any(d>0 and k not in s.names for d,k in zip(f.degrees(),r.names))
        W[tag]=f.compose(*(s.g.get(k,s.zero) for k in r.names))
    assert W['Q']==F['Q2']
    x,n,k,L,h,p,p1,Y,I=s.get('X n k L h P0 P1 T0 I2')
    Q,C,M,N=[W[k] for k in 'QCMN']
    q=[Q]
    for j in range(4):
        q.append(s.D(q[-1]))
    def check(tag,f):
        g=s.red(f)
        print('reducing',tag,'terms',len(g),end=' ')
        # Leading coefficient 8p/3 in D^i Q, linear in D^(i+2) p.
        # Use pseudo-division, valid since the signed pole has p nonzero.
        power=0
        for i in range(4,-1,-1):
            j=s.idx['P'+str(i+2)]
            assert q[i].derivative(j)==8*p/3
            b=g.degrees()[j]
            while b>0:
                hi,tail=divmod(g,s.g['P'+str(i+2)])
                mult,rem=divmod(hi,p)
                if rem:
                    power+=1
                    g=g*p
                    mult=hi
                g=s.red(g-3*mult*q[i]/8)
                a=g.degrees()[j]
                assert a<b
                b=a
        assert not g,(tag,len(g),str(g)[:140])
        print('remainder 0, p powers cleared',power)
    check('C',C-F['C32'])
    u=14*n*L**4-16*L**2*Y-4*L**2*I-2*n
    check('M',M-F['Q3']-2*x*h*(s.D(F['C32'])-2*p*F['C32'])+u*C)
    w=((-16*x**2*p-8*x*p1)*h+n*(4*x-8*p))*C
    w+=((15*x**2-8*x*p)*h+13*n)*s.D(C)+6*h*x*s.D(s.D(C))
    w+=4*(p*M-s.D(M))
    check('N',N-F['C43']+k**2*w/15)
    return s,W

if __name__=='__main__':
    try:check_rows()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
