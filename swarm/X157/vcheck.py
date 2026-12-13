"""Verify homogeneous specializations of X151 using only polynomial identities.
The script solves *multiplier* identities by exact polynomial division.
No assumption that a state coordinate or jet divided by is nonzero.
"""
from disk import Disk
from vrows import make,source,group,extract,read_mult,parse
def jet(r,A,m):
    for i in range(m):A=r.D(A)
    return A
def pull(r,a,f):
    env={**r.g,'x':r.X,'I2':r.g['I'],'pp':r.g['P'],'b11':r.g['j']/3,'b20':r.g['e']/4}
    for v in 'PT':
        for i in range(10):env[v+str(i)]=r.g[v.lower()+str(i)]
    y=r.zero
    for k,v in group(a,f,k=1,ki=-1).items():
        assert k%2==0
        t=dict(env,k=r.one,ki=r.one)
        assert all(d<=0 or n in t for n,d in zip(a.names,v.degrees()))
        y+=v.compose(*[t.get(n,r.zero) for n in a.names])*(r.K if k>0 else r.r)**(abs(k)//2)
    return r.red(y)

def check():
    base=make(4)
    a,Y,F=base
    a,out=source(4,True,base)
    g=a.g
    Q=out['Q']
    ms=read_mult(a)
    def m(t,w):return extract(a,ms[t],w)
    C=out['C32']+sum(m('CQ'+str(j),1-j)*jet(a,Q,j) for j in range(3))
    assert a.red(C)==out['C']
    M=out['Q3']+sum(m('MQ'+str(j),-j)*jet(a,Q,j) for j in range(3))
    M+=sum(m('MC'+str(j),-1-j)*jet(a,out['C32'],j) for j in range(2))
    assert a.red(M)==out['M'],a.red(M-out['M'])
    N0=extract(a,Y["C43"],7)+a.k**4*(g['x']-2*g['P0'])*g['j4']*4/5
    N0-=a.k**2*g['x']*g['pp']*(3-2*g['b20'])/15
    N=N0
    for j,z in parse(a,'drop43').items():
        w=dict(Q=4,C=5,M=4)[j[0]]+len(j)-1
        N-=extract(a,z,7-w)*jet(a,out[j[0]],len(j)-1)
    assert a.red(N)==out['N'],a.red(N-out['N'])
    print('All differential subtractions hold.')
    r=Disk('V',4,'c30 c21 c12 I4 e31 e13 e22 j4',bc=1)
    r.run()
    K,X,u=r.K,r.X,r.r
    P,I,j,t,p,e,H04,H13,H22,d,P1,A1,H40,H05,H14,H23=r.get(
        'P I j t0 p0 e H04 H13 H22 d P1 A1 H40 H05 H14 H23')
    subs=dict(c30=H22/3-d*j/12,c21=H13-e*j/12,c12=3*H04-7*j*j/72-P/2,
              I4=(P**2-P1-A1)/8,j4=H40-d*d/8,
              e13=-P*j/6+5*j**3/108-2*j*H04+4*H05,
              e22=(-17*P*e/60+P/10+2*e*j**2/45-8*e*H04/5-4*j*H13/15+8*H14/5)*15/16,
              e31=(-4*d*H04/5+e*e*j/40-e*H13/5+2*H23/5)*5/3)
    print('Active constants:')
    for name,f in subs.items():print(name,f)
    def PULL(f):return r.sub(pull(r,a,f),**subs)
    Q=r.rows[2,0]/3
    W=r.rows[3,2]/4
    Z=r.rows[3,0]/2
    assert Q==PULL(out['Q'])
    assert not r.red(W-PULL(out['C32'])+K*X*r.D(Q)/4-(K*X*X+u)*Q/2)
    z=r.red(Z+(2*u**2-4*u*t)*W-PULL(out['Q3']+2*g['x']*(a.D(out['C32'])-2*g['P0']*out['C32'])))
    for i in (2,1,0):
        l=(r.diff(z,'p'+str(i+2))*3)//(8*p)
        z=r.red(z-l*jet(r,Q,i))
        print('Z multiplier D^%d Q'%i,l)
    assert not z,z
    print('First three rows certified.')
    z=r.red(r.rows[4,3]/5-PULL(N0))
    C,M=PULL(out['C']),PULL(out['M'])
    G=p*p+t*t
    for n in range(6,1,-1):
        if n==3:z=r.red(z-K*r.g['t3']*Q/10)
        if n==2:
            z=r.red(z-(r.diff(z,'p2')*3//(8*p))*Q)
            break
        if n in (4,3):
            c=-K/30 if n==4 else 4*K*X/15
            z=r.red(z-c*jet(r,M,n-3))
        A,B=[r.diff(z,m+str(n)) for m in ('p','t')]
        l=(r.red(A*p+B*t)//G)*3/8
        m=r.red(A*t-B*p)//G
        print('N multipliers lengths',n,len(l),len(m))
        z=r.red(z-l*jet(r,Q,n-2)-m*jet(r,C,n-3))
    assert not z,z
    print('Fourth row certified. Reduced lengths',[(j,len(f)) for j,f in out.items()])
    print('DISK_V_PASS')
if __name__=='__main__':check()
