"""Independent extreme weights and ordinary corrections on exterior-derivative rows."""
import traceback
import sympy as s
import jets as t

def fast(tab):
    g=t.g
    n,H,x,y=t.n,t.L,g['X'],g['T0']
    p=[g['P'+str(i)] for i in range(4)]
    a,b,c,f=p
    _,u,v,w=[g['T'+str(i)] for i in range(4)]
    F=tab['C']-3*y*tab['Q']/2
    # Subtract the full claimed numerators. Test the remainders at both
    # rays r=m and r=m/2, keeping derivative weights on the free jets.
    q=tab['Q']-8*(v*y+u*u-2*a*u*y)/3+4*x*(a*y+u)*y/3+4*n*H**2*y**3
    m=tab['M']-H**2*y**2*((32*a*a-8*b-21*x**2-82*x*a)*y*y+
                      124*y*v+188*u*u-(296*a+88*x)*y*u-186*n*H**2*y**3)
    F+=5*n*H**2*y**4+(5*x*x*y+13*x*u)*y*y/2
    F-=(-2*a*a*v-2*a*b*u+2*a*c*y-a*w+2*b*b*y-b*v+c*u+f*y+
        5*x*x*(-a*a*y-a*u+b*y)/2+x*(-7*a*a*u-6*a*b*y-5*a*v+5*c*y)/2)
    for name,row,dy,dk in [('Q',q,2,0),('M',m,4,2),('F',F,3,0)]:
        for _,ex in t.monomials(row):
            i=ex.get
            num=sum(i('T'+str(l),0) for l in range(6))-dy
            jets=i('X',0)+sum((l+1)*i('P'+str(l),0)+l*i('T'+str(l),0) for l in range(6))
            units=i('k',0)-i('L',0)+dk+2*num
            # slope = (growth - bound - units)/r
            for ratio in (1,2):
                slope=jets+ratio*num-(ratio if name=='F' else 2)
                assert units<=0 and slope<=0 and units+slope<0
        print('strict remainder',name,len(row))
    # Scale v=1 on the open set. Use the projective variable p/h as
    # parameter. With v=0 only the z,w columns can contribute.
    U,V=s.symbols('U V')
    dU,dV=4*U**2-6*U*V+8*V**2,2*U*V-2*V**2
    def D(f):return (dU*f.diff(U)+dV*f.diff(V)).expand()
    y2=dV+V**2
    y3=D(y2)+V*y2
    K=s.expand(-2*U**2*y2-2*U*dU*V+2*U*D(dU)-U*y3+2*dU**2-dU*y2+D(dU)*V+D(D(dU)))
    print('normalized quartic',K)
    cols=s.Matrix([[-5,-13*V/2,K]])
    flow=s.Matrix([[V-2*U,0,0],[2,0,0],[0,0,-2*V]])
    for _ in range(3):
        last=cols[-1,:]
        cols=cols.col_join((last.applyfunc(D)+last*flow).applyfunc(s.expand))
    Z=cols.subs({U:1,V:0})
    assert Z[:,1].is_zero_matrix and Z[:2,[0,2]].det()!=0
    a0=cols.subs(V,1)
    gcd=s.gcd(*[a0[[0,1,i],:].det() for i in (2,3)])
    print('at V=0 minor',Z[:2,[0,2]].det(),'at V=1 gcd',gcd)
    assert gcd and not gcd.free_symbols

def ordinary(tab):
    # Difference caused by the second pair at fixed free jets
    y2=t.Q(-3711,57904)
    g=t.g
    x,a,b,c,d,p,Y,I=[g[k] for k in ['X','a','b','c','d','P0','T0','I2']]
    n,H=t.n,t.L
    delta={}
    for k in 'QCM':
        old=tab[k].subs({'a':0,'b':0})
        delta[k]=old-old.subs({'c':0,'d':0})
    assert delta['Q']==0 and delta['C']==-d/2
    assert delta['M']==(7*n*H**4-8*Y*H**2-2*I*H**2+2*n+2*x*p*t.h)*d+2*(p-x)*c
    print('second increments',delta)
    # Ordinary pole with simultaneous linear tilt and spin. Perturb
    # z*x=1+eps*X1, z*P=1+eps*V1, z*Y=T+eps*U1.
    J,T,S,e=t.J,t.T,t.S,t.eps
    w2=29/(16*y2)-4
    t.rules[:]=[T*T-w2,e**2]
    X,V,U=1+e*t.X1,1+e*t.V1,T+e*t.U1
    env=dict(X=X,k=t.one,L=t.one,pp=2-4*g['b20']+2*g['b02']-8-t.one*20*29/16)
    wt=dict(X=1,k=1,L=-1)
    for label,q in [('P',V+X),('T',U)]:
        for i in range(4):
            env[label+str(i)]=q
            wt[label+str(i)]=1+i
            q=t.red(V*((1+i)*q-S*e*q.derivative('eps')))
    rows=[t.red(V*(X-S*e*t.X1)-X*X)]
    for name,cap in [('Q',4),('C',5)]:
        rows.append(t.pull(tab[name],wt,cap,env,0,y2))
    assert not any(f.subs({'eps':0}) for f in rows)
    m=[[f.derivative('eps').derivative(k) for k in ('X1','V1','U1')] for f in rows]
    det=t.red(sum(m[0][i]*(m[1][i-2]*m[2][i-1]-m[1][i-1]*m[2][i-2]) for i in range(3)))
    D=s.Symbol('S')
    det=s.factor(s.sympify(str(det),locals={'S':D}))
    print('ordinary determinant',det)
    assert det.free_symbols=={D} and set(s.ground_roots(det,D))=={-3,-2,0}
    # The whole steep face after the change Y=J*(q-p).
    t.rules.clear()
    a=t.alpha
    rotated=t.sub(tab['N'],**{f'T{i}':J*(g[f'T{i}']-g[f'P{i}']) for i in range(6)})
    face=t.zero
    for val,ex in t.monomials(rotated):
        j=ex.get
        lin=j('X',0)+sum((i+1)*j(f'P{i}',0)+(i-1)*j(f'T{i}',0) for i in range(6))
        unit=j('k',0)-j('L',0)+2*sum(j(f'T{i}',0) for i in range(6))
        assert lin<=5 and lin+unit<=7
        if (unit,lin)==(2,5):face+=val*t.prod(g[key]**power for key,power in ex.items())
    pp,yy=a+1,t.small
    env=dict(X=a,k=t.one,L=t.one,a=t.zero,b=t.zero,**t.get_profiles())
    for i in range(6):
        env[f'P{i}'],env[f'T{i}']=pp,yy
        pp,yy=(i+1)*a*pp,(2+(i-1)*a)*yy
    A,B,d0=s.symbols('alpha small d0')
    top=s.sympify(str(t.sub(face,**env)),locals={str(x):x for x in (A,B,d0)})
    G=(5*A**2+16*A+8)/(16*(4*A**2-A-2))
    residual=s.factor(top.subs({d0:4+4*G+4*(1+4*G)/A,B:G/(2*(A+1))}))
    print('steep residual',residual)
    assert residual.free_symbols=={A}
    assert all(c<0 for c in s.Poly(s.cancel((4*A*A-A-2)*residual/A**2),A).all_coeffs())

if __name__=='__main__':
    try:
        tab=t.build()
        fast(tab)
        ordinary(tab)
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
