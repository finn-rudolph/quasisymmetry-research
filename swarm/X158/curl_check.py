"""Cross-check on Q5's Cartesian curl disk with a different conic coordinate.

X87 uses w=Dk. Here the extra coordinate is eta, with eta^2=2 A K-K^2-1.
Compare complete raw rows and coefficient vectors before any profile pivots.
"""
from rounds.R22.strategy.review.rows import Disk
from math import comb
from flint import fmpq
from conic import Conic

def q5(mult,cap):
    r=Disk('eta oi W A aC bC a2 b2 a4 b4')
    k,L,x,y,q=r.k,r.L,r.x,r.y,r.q
    K=k**2
    eta,oi,W,A,I=r.get('eta oi W A I2')
    xi=K-A
    r.h=oi/mult
    r.n=mult*W
    r.rules=[eta**2+K**2-2*A*K+1,k*L-1,W*oi-1]
    r.d=dict(k=-W*eta*L,L=W*eta*L**3,eta=2*W*xi)
    r.sigma=-eta*L**2
    r.tau=I-(mult-1)*A*W-W*L**2
    r.p['j2']=r.p['j4']=0
    def harmonic(deg,m,power,key):
        a,b=r.get('a'+key+' b'+key)
        # Real part of (a-i b) (xi-i eta)^power (x+i y)^m
        ans=r.z
        for j in range(power+1):
            for h in range(m+1):
                c=(a,b,-a,-b)[(h-j)%4]
                ans+=comb(power,j)*comb(m,h)*xi**(power-j)*eta**j*x**(m-h)*y**h*c
        ans=r.red(ans*q**((deg-m)//2))
        assert not r.mean(ans,deg)
        assert not r.red(r.D(ans)+r.n*r.rot(ans))
        return ans
    r.osc[3]=harmonic(3,1,1,'C') if mult==2 else harmonic(3,3,2,'C')
    if mult==2:r.osc[4]=harmonic(4,2,2,'2')+harmonic(4,4,4,'4')
    return r,r.compute(cap)

def compare(m,cap):
    d,raw=q5(m,cap)
    c=Conic(m)
    g=dict(d.g)
    g.update(om=g['W'],omi=g['oi'],w=-g['W']*g['eta']*g['L'],u=d.x,v=d.y)
    def translate(f):
        assert all(h<=0 or key in g for key,h in zip(c.r.names,f.degrees()))
        return d.red(f.compose(*(g.get(key,d.z) for key in c.r.names)))
    r=c.r
    assert translate(r.k)==d.k
    assert translate(r.ki)==d.L
    assert translate(r.sigma)==d.sigma
    assert translate(r.tau)==d.tau
    print('ratio',m,'cap',cap,flush=True)
    for i in range(1,cap+1):
        if i>1:
            rhs=c.geo.level(i)
            for key,f in rhs.items():
                assert translate(f)==d.red(raw[key]),key
                print(key,len(raw[key]),'terms agree',flush=True)
        for j in range(3):
            assert translate(c.geo.V[i][j])==d.red(d.X[i][j]),(i,j)
    print(3*cap,'shape components agree',flush=True)

if __name__=='__main__':
    compare(fmpq(4,3),4)
    compare(2,5)
    print('PASS DIRECT CURL ON BOTH FORCED CONICS')
