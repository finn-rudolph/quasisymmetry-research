"""Algebraic identities in the leading equations at simultaneous large scales."""
import sys
from normal import scalar
from lift import checkfamily
from faces import Chart, get_rows, labels, group
from scale import leading, unmixed
from ends import series

def homogeneous(c,g):
    # Exact grading behind the local expansion in ends.py.
    wt={s+str(i):i+shift for s,shift in [('P',1),('Q',-1)] for i in range(8)}
    wt.update(H=0,A=1,F=3,T=5)
    slopes={k:1 for k in wt if k[0]!='P'}
    for (k,i),table in g.items():
        for tag,v in table.items():
            if not v:continue
            assert set(group(c,v,wt))=={labels[tag]-2*k}
            assert set(group(c,v,slopes))=={1+k}
            assert set(group(c,v,dict(H=1)))=={i}
            extra=[key for key,d in zip(c.names,v.degrees()) if d>0 and key not in wt]
            if extra:
                assert tag=='N' and k and i and set(extra)<={'n','b20','b02','I2','pp'}
                print(tag,'kappa and H powers',k,i,'retained coefficients',extra)
    print('all leading polynomials have the stated two gradings')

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
    # Third signed family P=B sqrt(G)/R, with I=H/(4G).
    Q=c.g['y3']
    c.d=dict(y0=P**2*(I-2),y3=P*Q*(I+2),b=2*P*I*(1-I))
    env=dict(F=c.z,T=c.z,A=c.z,H=8*P*Q*I)
    p,q=P,Q
    for i in range(10):
        env['P'+str(i)],env['Q'+str(i)]=p,q
        p,q=c.D(p),c.D(q)
    for tag,row in rows.items():
        assert not c.sub(row,**env),tag
    print('square-root family checked')

def indicial(c,rows):
    z,x,y=c.get('z b c')
    for mu,nu,alpha in ((1,0,1),(1,1,1),(1,2,2),(1,2,1)):
        # z is the E-exponent, not the local parameter here.
        v=dict(H=(4*c.one if nu==alpha else c.z),A=c.z,F=c.z,T=c.z)
        w={}
        for s,q,dq in [('P',c.one,x),('Q',c.one/2,y)]:
            for i in range(7):
                k=s+str(i)
                v[k],w[k]=q,dq
                u=((-mu*(1+i)) if s=='P' else (nu+mu*(1-i)))
                shift=c.one*(2*u)/alpha
                dq,q=(z+shift)*dq+shift*x*q,shift*q
        mat=[]
        for k in 'QC':
            r=rows[k]
            assert not c.sub(r,**v)
            f=sum((c.sub(c.diff(r,name),**v)*j for name,j in w.items()),c.z)
            mat.append((c.diff(f,'b'),c.diff(f,'c')))
        (a,b),(d,e)=mat
        det=a*e-b*d
        print('indicial',(mu,nu,alpha),det.factor())
        roots=[]
        for f,n in det.factor()[1]:
            if f.degrees()[c.idx['z']]==1:
                r=-scalar(c.coeff(f,z=0))/scalar(c.coeff(f,z=1))
                if r>0:roots.append(r)
        expected={(0,1):[2,4],(1,1):[2],(2,2):[1],(2,1):[]}[nu,alpha]
        assert sorted(roots)==expected

def plateau(c,rows):
    P,Y,S,h,a,j=c.get('y0 y1 z H b J')
    env=dict(H=c.z,A=c.z,F=c.z,T=c.z,P0=P,Q0=P-Y)
    for i in range(1,8):
        env['P'+str(i)],env['Q'+str(i)]=c.z,c.z
    v=c.sub(rows['M'],**env)
    print('plateau M constant',v.factor())
    assert v==-32*P**2*(P**2-Y**2)*(P**2+Y**2)
    env.update(P0=c.one+(h/8+a/4)*S,Q0=1-j+(h/8+(1-j)*a/4)*S,
               H=h*S,A=c.g['A']*S,F=c.g['F']*S)
    for i in range(1,8):
        env['P'+str(i)],env['Q'+str(i)]=2**i*(h/8+a/4)*S,2**i*(h/8+(1-j)*a/4)*S
    for k in 'QCM':
        f=c.coeff(c.sub(rows[k],**env),z=1)
        print('plateau',k,'linear',f)
        assert f==(32*a+2*c.g['F'] if k=='M' else c.z)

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
    assert m==P**6*(64*Z+128*Z**2-8*Z**3+32*Z**4-j*A*Z**3)+2*F*Z*P**4

def moment(c,g):
    for kap in (0,1):
        rows=reduced(c,g,kap)
        integrals(c,rows,kap)
        if kap:
            checkfamily(c,rows)
            plateau(c,rows)
            conic(c,rows)
        else:
            signed_form(c,rows)
            indicial(c,rows)
        print('quadratic incoming G, kappa',kap)
        data,_=series(c,g,1,2,1,4,mode='AFT',kappa=kap)
        print(data)
        A,F,L=c.get('A F T')
        assert data['M0']==12*A-576
        assert data['M2']==2*F and data['N3']==3*L/5
        if kap:assert data['M4']==3*A/2-168

def demo():
    a,rows=get_rows()
    unmixed(a,rows)
    c=Chart()
    g=leading(c,c.faces(a,rows))
    homogeneous(c,g)
    moment(c,g)
    print('passed')

if __name__=='__main__':
    try:demo()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
