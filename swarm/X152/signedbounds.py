"""Signed polar reduction at large components. Conventions of X87/reduced_faces.py."""
from transfer import *


def build():
    r=Meridian(pairs+' J s Ri F0 F1 F2 '+' '.join('R'+str(i) for i in range(10)))
    R,Ri,J,s,G,G1,G2,n=r.get('R0 Ri J s F0 F1 F2 n')
    r.rules[:0]=[R*Ri-1,J**2+1]
    q=G*Ri
    x=s+J*r.L**2
    P=(R+q)/2-x
    r.sigma=-x
    r.tau=r.g['I2']+n*(J*(q-R)/2-r.L**2)
    r.d.update(k=n*r.k*P,L=-n*r.L*P,s=n*(1+s**2+2*J*r.L**2*q),F0=n*G1,F1=n*G2,Ri=-n*Ri**2*r.g['R1'])
    for i in range(9):
        r.d['R'+str(i)]=n*r.g['R'+str(i+1)]
    r.block.append('R9')
    force(r)
    Q=r.compute(2)['Q2']
    assert r.diff(Q,'F2')==4*n**4/3
    r.d['F1']=r.red(-3*r.h**3*(Q-4*G2*n**4/3)/4)
    f=r.compute(3)
    assert not f['Q2']
    C=f['C32']
    U=r.red(f['Q3']+2*x*r.D(C))
    W=r.red(U-2*n*s*R*C)
    return r,dict(Q=Q,C=C,W=W,Wp=r.red(W-2*n*s*q*C))


def wt(s,R,G,j,k):
    w=dict(k=k,L=-k,s=s,Ri=-R)
    for i in range(10):w['R'+str(i)]=R+j*i
    for i in range(3):w['F'+str(i)]=G+j*i
    return w


def go():
    r,F=build()
    u=delta(r,F['C'])
    print('change in the signed C32',u)
    # large R of weight a, G of weight up to 2a
    for k,d in [('Q',1),('C',2)]:
        v=delta(r,F[k])
        for a,b in [(2,-1),(1,0),(1,1)]:
            assert max(group(r,v,wt(a,a,2*a,a,b)))<=d*a
    # Converted C numerators in the spin variables, with R^3 cleared.
    t=Meridian('P T Z V X J '+pairs)
    J,P,T,Z,V,X=t.get('J P T Z V X')
    t.rules.insert(0,J**2+1)
    env=dict(R0=P+J*T,R1=Z+J*V,F0=P*P+T*T,F1=2*(P*Z+T*V),s=X-J*t.L**2)
    f=r.red(u*r.g['R0']**3)
    assert all(s in env or s in t.g or d<=0 for s,d in zip(r.names,f.degrees()))
    out=t.red(f.compose(*(env.get(v,t.g.get(v,t.z)) for v in r.names)))
    for c in [0,1]:
        p=t.coeff(out,J=c)
        z=[]
        for a,y in [(0,1),(1,1),(1,0)]:
            val=max(group(t,p,dict(k=1,L=-1,P=a,Z=2*a,T=y,V=y+a)))
            z.append(val)
        print('converted power J',c,'changes at (0,1),(1,1),(1,0)',z)
    print('signed change tests passed')


if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
