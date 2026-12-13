"""Normal ranks for the comparable signed components with K smaller than p^2."""
from faces import group

def layers(c,faces):
    # F=K d0, A=K a0, T=c3 at this scale before -(S+e) in A,F.
    # Use K^-1=L^2, K*c^2=n^2 H and c=t^m.
    f={}
    for (l,r),rows in faces.items():
        a=l-(2*r-2) if r else l
        for label,v in rows.items():
            wt=dict(k=1,L=-1,H=-2,A=-4,F=-8,T=-10,V=-10)
            g=group(c,v,wt)
            for j,p in g.items():
                assert j%2==0
                p=c.sub(p,k=c.one,L=c.one,V=c.z)
                j=j//2-l
                if j>0:
                    assert a>=2*j
                    p=c.red(p*(c.n**2*c.H)**j)
                if not p:continue
                key=max(0,-j),a-2*max(0,j)
                f.setdefault(key,{}).setdefault(label,c.z)
                f[key][label]+=p
    return f

def family(c):
    """Leading family, in P and T=P-Q, with U=B/R and H=R/n^2."""
    P,Y,U,H,C,A=c.get('y0 y1 y2 H C A')
    D=Y-U
    c.d=dict(y0=-2*Y*U+H/4,y1=-2*P*U,y2=-2*P*U,H=2*P*H)
    assert not c.D(P*P-Y*Y-H/4) and not c.D(D)
    env=dict(F=c.z,T=c.z)
    p,q=P,P-Y
    for i in range(10):
        env['P'+str(i)]=p
        env['Q'+str(i)]=q
        p,q=c.D(p),c.D(q)
    g=P*P-Y*Y-H/4
    v=8*g*D*D-2*H*U*D+4*g*g
    return env,v

def checkfamily(c,rows):
    env,v=family(c)
    U,A=c.get('y2 A')
    for label,p in rows.items():
        f=c.sub(p,**env)
        assert not c.diff(c.diff(f,'A'),'A')
        rem=c.sub(f,A=c.z)*U+c.diff(f,'A')*v
        assert not rem,(label,rem)
        print(label,"leading family verified")

