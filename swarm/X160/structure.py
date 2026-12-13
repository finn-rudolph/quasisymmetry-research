"""Algebraic identities in the leading equations at simultaneous large scales."""
from lift import *
from ends import series

def reduced(c,g,kap):
    return {label:sum((v.get(label,c.z) for (k,i),v in g.items()
                       if kap or not k),c.z) for label in "QCMN"}

def integrals(c,rows,kap):
    P,Q,H=c.get("P0 Q0 H")
    A,F,T=c.get('A F T')
    c.d={s+str(i):c.g[s+str(i+1)] for s in 'PQ' for i in range(9)}
    c.d.update(H=2*P*H,A=2*P*A,F=2*P*F)
    D=c.D
    Y=P-kap*Q
    G=2*P*Q-kap*Q**2
    f=D(D(G))-2*P*D(G)-H*D(P)/2
    w=Q*D(P)-P*D(Q)
    J=D(w)+2*P*w+H*(P*Y-D(Y)/4)
    assert rows['Q']==4*f/3
    assert rows['C']==D(J)-2*Y*f
    v=A*(D(D(Y))-2*P*D(Y))+2*F*P
    def diff(label):
        h=rows[label]
        return h-c.sub(h,A=c.z,F=c.z,T=c.z)
    assert diff('M')==v
    assert diff('N')==2*(D(v)-4*P*v)/15+3*T/5
    print('kappa =',kap,'integrals and forcing identities checked')

def signed_form(c,rows):
    # Verify both exact leading solutions at an arbitrary Euler point, P=1
    # by homogeneity. U=B/R, g=C+H/4+A/(48P) on the second.
    P,U,I,H,A,C=c.get('y0 y2 b H A C')
    for alt in (0,1):
        Y=P
        c.d=dict(y0=-2*P*U,y2=-2*P*U,b=2*U*I,H=2*P*H,A=2*P*A)
        env=dict(F=c.z,T=c.z)
        g=C+H/4+alt*A*I/48
        v=8*C*(P-U)**2-2*H*U*(P-U)
        p,q=P,g*I/2
        for i in range(10):
            env['P'+str(i)]=p
            env['Q'+str(i)]=q
            p,q=c.D(p),c.D(q)
        for label,row in rows.items():
            val=c.sub(c.sub(row,**env),y0=c.one,b=c.one)
            if alt:
                r=c.sub(val,y2=c.one)
            else:
                assert not c.diff(c.diff(val,'A'),'A')
                r=c.sub(val,A=c.z)*U+c.diff(val,'A')*c.sub(v,y0=c.one)
            if r:print(label,'alternate',alt,'remainder',r.factor())
            assert not r
        print('signed family',alt,'checked')

def conic(c,rows):
    # P0=1, T0=j. z = DP/P^2 on the constant-ratio curve.
    P,Z,j,A,F=c.get('y0 z J A F')
    c.d=dict(y0=Z*P**2,z=(2-3*Z)*P*Z)
    p,q=P,(1-j)*P
    env=dict(H=c.z,A=A*Z*P**3,F=F*Z*P**3)
    for i in range(10):
        env['P'+str(i)]=p
        env['Q'+str(i)]=q
        p,q=c.D(p),c.D(q)
    assert not c.sub(rows['Q'],**env) and not c.sub(rows['C'],**env)
    m=c.sub(rows['M'],**env)
    print('conic M',m)
    assert c.coeff(m,z=1)==64*P**6+2*F*P**4
    assert not c.diff(m-2*F*Z*P**4,'F')
    _,rem=divmod(m-2*F*Z*P**4,P**6)
    assert not rem

def moment(c,g):
    for kap in (0,1):
        rows=reduced(c,g,kap)
        integrals(c,rows,kap)
        if kap:
            checkfamily(c,{label:(row,None,None) for label,row in rows.items()})
            conic(c,rows)
        else:signed_form(c,rows)
        print('quadratic incoming G, kappa',kap)
        data,_=series(c,g,1,2,1,4,mode='AFT',kappa=kap)
        print(data)

def demo():
    a,rows=get_rows()
    c=Chart()
    g=leading(c,c.faces(a,rows,loss=99),False)
    moment(c,g)
    print('passed')

if __name__=='__main__':
    try:demo()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
