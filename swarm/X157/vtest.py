from disk import Disk
import sys
sys.path.append('swarm/X151')
from speed import raw,group
from reduced import reduce,step
from pole7 import lower
from flint import fmpq_mpoly
from pathlib import Path
def make(top):
    a,Y=raw(top)
    F=reduce(a,Y)
    F['M']=step(a,F)
    del F['H']
    if top>=4:
        F['N']=lower(a,F,Y['C43'],'drop43')
    return a,Y,F
def wts(a):
    return dict(nu=3,k=1,ki=-1,ni=-3,x=1,I2=1,b11=2,b02=4,pp=4,**{f"{v}{k}":k+1 for v in 'PT' for k in range(13)},c30=0,c21=2,c12=4,c03=6,I4=5,j2=7,e31=2,e13=6,e22=4,e04=8,pp2=8)
def convert(r,a,f,h):
    env={**r.g,'x':r.X,'nu':r.one,'ni':r.one,'I2':r.g['I'],'pp':r.g['P'],'b11':r.g['j']/3,'b20':r.g['e']/4}
    for v in 'PT':
        for i in range(10):env[v+str(i)]=r.g[v.lower()+str(i)]
    p=group(a,f,**wts(a)).get(h,a.zero)
    y=r.zero
    for k,v in group(a,p,k=1,ki=-1).items():
        assert k%2==0
        t=dict(env,k=r.one,ki=r.one)
        assert all(d<=0 or n in t for n,d in zip(a.names,v.degrees()))
        y+=v.compose(*[t.get(n,r.zero) for n in a.names])*(r.K if k>0 else r.r)**(abs(k)//2)
    return r.red(y)
def run(top=3):
    a,Y,F=make(top)
    r=Disk('V',top,'b02 c30 c21 c12 c03 j2 I4 e31 e13 e04 e22 pp2 Z',bc=1)
    r.run()
    Q=r.rows[2,0]/3
    W=r.rows[3,2]/4
    Z=r.rows[3,0]/2
    assert convert(r,a,F['Q'],4)==Q
    C=convert(r,a,Y['C32'],5)
    M=convert(r,a,Y['Q3'],4)
    dC=W-C
    dM=r.red(Z-M)
    w=r.red(dC+r.K*r.X*r.D(Q)/4)
    P,I,j,t,p,e,b02,c12,c30,c21,H04,H13,H22,d,P1,A1,j2=r.get('P I j t0 p0 e b02 c12 c30 c21 H04 H13 H22 d P1 A1 j2')
    l=r.red(r.diff(w,'p2')*3//(8*p))
    subs=dict(c30=H22/3-d*j/12,c21=H13-e*j/12,c12=3*H04-7*j*j/72-P/2+b02*e/2-3*j2/4,I4=(P**2-P1-A1+2*P*b02)/8)
    assert not r.sub(w-l*Q,**subs)
    X=r.X
    m=W
    dH=r.sub(Z+(2*r.r**2-4*r.r*t)*W-convert(r,a,Y['H'],4),**subs)
    print('dH',len(dH))
    def order(y,start=5,show=True):
        jets=[Q]
        for _ in range(start):jets.append(r.D(jets[-1]))
        for n in range(start,1,-1):
            a=r.diff(y,'p'+str(n))
            if not a:continue
            l,rem=divmod(a*3,8*p)
            if rem:print('rem',n,rem)
            if show:print(n,l)
            y=r.red(y-l*jets[n-2])
        return y
    y=order(dH)
    print('mod',len(y),y if len(y)<150 else '')
    if top>=4:
        dN=r.sub(r.rows[4,3]/5-convert(r,a,Y["C43"],7),**subs)
        print("dN",len(dN))
        C0=r.sub(convert(r,a,F["C"],5),**subs)
        M0=r.sub(convert(r,a,F["M"],4),**subs)+y
        def jets(A,m):
            l=[A]
            for i in range(m):l.append(r.D(l[-1]))
            return l
        js=[jets(Q,4),jets(C0,3),jets(M0,3)]
        z=dN
        p1=r.g['p1']
        t1=r.g['t1']
        G=p*p+t*t
        for n in range(6,1,-1):
            if n==3:z=r.red(z-r.K*r.g["t3"]*Q/10)
            u,v=[r.diff(z,m+str(n)) for m in ('p','t')]
            a1,rem=divmod(r.red(u*p+v*t),G)
            print('deg',n,'rem',len(rem))
            if rem and n>=3:
                c=divmod(r.sub(u,p0=0,t0=0)*r.K,4*p1)[0]
                c=r.red(c)
                print('c',len(c),c if len(c)<20 else '')
                z=r.red(z-c*js[2][n-3])
                u,v=[r.diff(z,m+str(n)) for m in ('p','t')]
                a1,rem=divmod(r.red(u*p+v*t),G)
                print('new rem',len(rem),rem if len(rem)<35 else '')
            if n==2:
                z=r.red(z-(u*3//(8*p))*Q)
                break
            assert not rem
            a1=a1*3/8
            b1=r.red(u*t-v*p)//G
            z=r.red(z-a1*js[0][n-2]-b1*js[1][n-3])
        print("modN",len(z),z if len(z)<70 else "")
    return a,Y,F,r
if __name__=='__main__':run(4)
