"""Exact checks for critical.md. Rebuild the forced rows from the disk."""
import sys
from faces import Chart, get_rows, group


def verify():
    a,rows=get_rows('QCM')
    c=Chart()
    faces=c.faces(a,rows,loss=2)
    data=c.linear(faces)
    S,e,A,H,C,M,R,b,z,K=c.get('S e A H C M R b z k')
    Z=A*(S+e)
    D=dict(k=1,L=-1,**{'Q'+str(i):4 for i in range(10)})
    # K has weight 2. These bounds apply before substituting any jets.
    for (l,r),vs in sorted(faces.items()):
        if (l,r)==(2,2): continue
        for label,v in vs.items():
            v=c.sub(v,F=c.z,T=c.z,V=c.z)
            assert max(group(c,v,D),default=0)<=2*(2+l+(l==2))
        print((l,r),'K-degree at most',2+l+(l==2))
    # All omitted monomials have loss greater than h=2-gamma
    # for 0<=gamma<2 by the endpoint bounds in faces().
    sym=[]
    for i,label in enumerate('QCM'):
        v,osc,ordinary,quad=data[label]
        assert osc==[c.z,-c.g['F']*c.K**3/2,
                     -10*c.g['F']*c.K**3-2*(S+e)*c.g['F']*c.K**4][i]
        assert c.splitK(ordinary).keys()<=set(range(4))
        # Leading linearization at U=B/K. Verify symbol columns.
        dy=c.sub(v,**{'y'+str(i):z**i for i in range(11)},
                   **{'l'+str(i):c.z for i in range(11)})
        dl=c.sub(v,**{'l'+str(i):(z+4)**i for i in range(11)},
                   **{'y'+str(i):c.z for i in range(11)})
        dy=c.splitK(dy)
        assert dy.keys()<=set(range(3)) and c.splitK(dl).keys()<={0}
        dy,rem=divmod(dy[2],Z)
        assert not rem
        # Constant change of B at fixed a, hence changing A, and change of C.
        env={};t=C-A*c.K*(6+c.Z)/48
        for m in range(11):
            env['l'+str(m)]=t
            env['y'+str(m)]=(c.one if not m else c.z)
            t=c.D(t)
        assert not c.sub(v,**env)
        assert not c.diff(v,'l0')
        # Nonlinear source. Check also the nominal face alone.
        base,_,_,_=c.linjets()
        q22=c.sub(faces[2,2][label],F=c.z,T=c.z,V=c.z,**base)
        assert max(c.splitK(quad-q22),default=0)<=5
        q=c.splitK(quad)
        assert max(q)==6
        top=[-c.one/72,c.one/48,-c.one/24][i]
        assert q[6]==c.red(top*Z**2)
        sym.append((dy,dl,top))
        print(label,'symbol:',dy,',',dl,'; quadratic:',top)
    (a,b,_),(d,f,_),_=sym
    den=a*f-b*d
    print('leading minor',den.factor())
    assert den==z**2*(z+4)*(z*z+2*z-16)/36
    # At z=0 the l column of M rules out a free K^2 term.
    assert c.sub(sym[2][1],z=c.z)==-576*c.one
    (a,b,r),(d,f,s),(g,h,t)=sym
    final=c.sub(a*(f*t-s*h)-b*(d*t-s*g)+r*(d*h-f*g),z=c.one*8)
    print('order h, K^6 determinant',final)
    assert final==-512*c.one/9
    print('Passed.')


if __name__=='__main__':
    try:verify()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
