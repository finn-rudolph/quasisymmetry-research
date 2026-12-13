"""Exact rational checks for exceptional.md, including both beta=m ties."""
import sys
from normal import model, scalar, solve, trim
from tangent import tangent

def linear(c,fs,jet):
    p,t,d,S,e=c.get('y0 y1 V S e')
    F,L,u,l=c.get('F T c l')
    D,res=tangent(c,fs,jet)
    U=t-d
    assert set(res)=={'M3','M4','N0','N1','N2'}
    # First variations are computed with extra factors D*U^2.
    den=D*U**2
    pt=dict(y0=c.one*3/4,y1=c.one*5/4)
    h,v={},{}
    for tag,y in res.items():
        y-=den*3*L/5 if tag=='N0' else c.z
        assert not c.diff(y,'T')
        m=1 if tag=='N0' else 2
        f,r=divmod(y,(d*d-1)**m)
        assert not r,tag
        def ratio(z,d0):
            point=dict(**pt,V=c.one*d0)
            return c.sub(z,**point)/scalar(c.sub(den,**point))
        h[tag],v[tag]=ratio(y,0),ratio(f,1)
        print(tag,'d=0:',h[tag],'; d=1 divided by r^%d:'%m,v[tag])
    assert h['M3']==-192*S*u/19-4608*l/95
    assert c.diff(h['N1'],'F')==32*c.one/55
    assert v['N0']==448*S*u/195+16*F/39-512*l/65
    assert v['M3']==-5184*S*u/65-1728*F/65+13824*l/13
    assert v['M4']==-5*v['M3']/2
    assert v['N1']==896*S*u/65+32*F/13-3072*l/65
    return h,v

def second(c,fs,jet,h,v):
    u,l,S,e,H,F,L,B=c.get('c l S e H F T B')
    a,_=solve(c,fs,jet,d=0,quadratic=False)
    for k in h:
        assert a[k]==h[k]+(3*L/5 if k=='N0' else c.z)
    a,b=solve(c,fs,jet,d=1,quadratic=True)
    assert a=={'N0':3*L/5}
    assert c.diff(b['N1'],'T')==9*e*u/5
    assert all(not c.diff(b[k],'T') for k in ('M3','M4','N0'))
    b={k:trim(c,c.sub(z,T=c.z)) for k,z in b.items()}
    for k,y in b.items():
        assert not c.sub(y,c=c.z,l=c.z,F=c.z)
        assert not c.diff(c.diff(y,'H'),'H')
        if k in ('M3','M4','N1'):print(k,'degree 2:',y)
    m,n,y=b['M3'],b['M4'],b['N1']
    assert c.coeff(m,l=2)==2752928*c.one/169
    # beta>m. Two tests of independence.
    fm,fn=c.coeff(m,F=2),c.coeff(n,F=2)
    hm,hn=c.coeff(m,H=1,F=1),c.coeff(n,H=1,F=1)
    assert fm and hm and fm*hn-hm*fn
    print('F^2,HF determinant',fm*hn-hm*fn)
    rm,ry=c.coeff(v['M3'],c=1),c.coeff(v['N1'],c=1)
    jm,jy=c.coeff(m,H=1,c=1),c.coeff(y,H=1,c=1)
    assert jm and rm and rm*jy-ry*jm
    print('c r^2,c H determinant',rm*jy-ry*jm)
    # beta=m, v=l/c at the point. Eliminate H*c and B*c^2.
    a=c.sub(n+5*m/2,c=c.one,F=c.z)
    assert not c.diff(a,'B') and not c.diff(a,'H')
    print('tie M4+5 M3/2',a)
    # The special ratio is singled out by the first variation of N0.
    at=dict(c=c.one,l=7*S/24,F=c.z)
    assert not c.sub(v['N0'],**at)
    assert c.sub(v['M3'],**at)
    assert c.sub(a,**at)
    print('special ratio',c.sub(a,**at))
    # Any other ratio must have growth one in S by the eliminated equation.
    # Compare degree 2 in S, with l=S*z and H=B/l, B=O(1/S).
    z=c.g['z']
    q=c.coeff(c.sub(a,l=S*z),S=2)
    assert c.coeff(q,z=2) and c.coeff(q,z=0)
    w=c.coeff(c.sub(y,c=c.one,F=c.z,l=S*z,H=c.z,B=c.z),S=2)
    print('generic ratio polynomials',q,w,'gcd',q.gcd(w))
    assert q.gcd(w).is_constant()

def run():
    c,fs,jet=model()
    # Exact first-order Q terms needed in the horizontal tie.
    P,Q,A,S=c.get('P0 Q0 A S')
    G=2*P*Q-Q**2
    env=dict(c=c.z,H=c.z,l=c.z,F=c.z,T=c.z)
    assert c.sub(c.diff(fs['Q0'],'c'),**env)==-4*S*(P*G+c.D(G)/2)/3
    assert c.sub(c.diff(fs['Q0'],'l'),**env)==-2*A*P/3
    h,v=linear(c,fs,jet)
    second(c,fs,jet,h,v)
    print('horizontal Euler terms and all tests passed')

if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
