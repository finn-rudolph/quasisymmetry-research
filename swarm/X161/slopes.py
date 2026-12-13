"""Direct growing-speed faces of the forced equations over a generic clock.

Vertex (k weight, x weight, P weight, Y weight, upper bound). P=D log k.
At the signed faces replace Y by j(q-p), with q=p-jY, and use q weight.
"""
import sys,traceback
import sympy as s
sys.path.insert(0,'swarm/X152')
from rows import build
from transfer import delta

a,b,c,y,t,n,g,d,z,v,X,Z,E=s.symbols('a b c y t n g d z v X Z E')
B,C21=s.symbols('B C21')
j=s.I
R=s.Rational

def face(r,f,vertices):
    """Check the weak bounds, return equality common to all vertices."""
    original=table=f.to_dict()
    for k,a0,b0,c0,cap in vertices:
        w=dict(k=k,L=-k,X=a0)
        for i in range(10):
            w['P'+str(i)]=max(a0,b0)+i*b0
            w['T'+str(i)]=c0+i*b0
        idx=[(r.idx[u],v0) for u,v0 in w.items() if v0]
        grade=lambda m:sum(m[i]*v0 for i,v0 in idx)
        # Recheck the original polynomial at each vertex.
        assert max((grade(m) for m in original),default=cap)<=cap,(k,a0,b0,c0,cap)
        table={m:q for m,q in table.items() if grade(m)==cap}
    return r.R.from_dict(table)

def evaluate(r,f,x,p,T,speed,power,spin):
    env={k:s.Symbol('u'+k) for k in r.names}
    env.update(k=1,L=1,J=j,n=n,h=1/n,X=x,b02=E+env['b20'],b11=B,c21=C21,
               pp=2+2*E-2*env['b20']-d)
    for i in range(10):
        env['P'+str(i)]=p
        env['T'+str(i)]=T
        p=p*speed*power*(i+1)
        T=T*speed*(spin+i*power)
    return s.factor(sum(s.Rational(str(q))*s.prod(env[u]**e for u,e in zip(r.names,m) if e)
                        for m,q in f.to_dict().items()))

def same(label,expr,expected):
    eq=s.expand(s.together(expr-expected).as_numer_denom()[0])
    if eq!=0:
        print('mismatch',label,str(expr)[:900],str(expected)[:500],str(eq)[:900])
        raise ValueError(label)
    print(label,s.factor(expr),flush=True)

def initial(r,F):
    f=face(r,F['Q'],[(1,0,0,2,4),(0,1,0,2,6),(0,1,1,2,6)])
    x,p,T=r.get('X P0 T0')
    assert 3*f==(-4*x*p-12*r.n*r.L**2*T)*T**2
    print('x faster than P',3*f)
    f=face(r,F['Q'],[(1,0,0,2,4),(0,0,1,1,4),(0,1,1,2,6)])
    same('P faster than divergent x',3*evaluate(r,f,X,y,Z,y,b,c),
         8*y**2*Z**2*c*(2*c+b-2))
    # Comparable x and P. Maximal spin given by Riccati at a miss.
    for key,offset,scale,goal in [
        ('Q',4,y**6*t**2*(t-a)**2/(6*n**2),40*a*a-23*a*t+56*a+t*t-22*t+16),
        ('C',6,-y**8*t**3*(t-a)**3/(16*n**3),80*a*a-77*a*t+112*a+2*t*t-70*t+32)]:
        f=face(r,F[key],[(1,0,0,2,offset),(0,1,1,2,offset+2)])
        value=evaluate(r,f,t*y,(1+t)*y,t*(a-t)*y**2/(2*n),y,a,2*a+2)
        same('miss '+key,value/scale,goal)
    # c>max(a,1), c<2+2a or c<2+a (bounded tilt).
    for hot in (0,1):
        verts=[(1,0,1),(1,1,1),(1,0,2),(0,1,1),(0,1,1+hot)]
        f=face(r,F['Q'],[(k,hot*u,u,o,2*u+2*o) for k,u,o in verts])
        expr=3*evaluate(r,f,a*y if hot else X,(1+hot*a)*y,Z,y,a,c)
        same('large spin hot='+str(hot),expr,
             4*y**2*Z**2*(a+4*c)*(c-a-1) if hot else 8*y**2*Z**2*c*(2*c+a-2))
    f=face(r,F['C'],[(1,0,0,1,3),(0,1,1,1,5)])
    same('large spin c=a+1',evaluate(r,f,a*y,(1+a)*y,Z,y,a,1+a),-y**2*Z**3*a*(18*a+13)/2)

def signed(r,F):
    for hot in (0,1):
        f=face(r,F['Q'],[(1,hot,1,1,4),(0,hot,1,1,4)])
        ans=3*evaluate(r,f,a*y if hot else X,(1+hot*a)*y,Z,y,a,a)
        coeff=-20*a if hot else 8*a*(3*a-2)
        same('steep squares hot='+str(hot),ans,coeff*y**2*((1+hot*a)**2*y**2+Z**2))
    J=r.g['J']
    r.rules.insert(0,J**2+1)
    env={'T'+str(i):J*(r.g['T'+str(i)]-r.g['P'+str(i)]) for i in range(10)}
    rows={key:r.sub(F[key],**env) for key in 'QCN'}
    for hot in (0,1):
        f=face(r,rows['Q'],[(1,hot,1,1,4),(0,hot,1,-1,2),(0,hot,1,1,4)])
        ans=3*evaluate(r,f,a*y if hot else X,(1+hot*a)*y,Z,y,a,c)
        coeff=(4*(a+1)*(3*a+2*c)*(c-a-2) if hot else 8*(a+c)*(2*a+c-2))
        same('small component hot='+str(hot),ans,coeff*y**3*Z)
        edge=[]
        for key,power in zip('QC',[2,3]):
            f=face(r,rows[key],[(1,hot,1,1,2+power),(0,hot,1,-1,power)])
            if hot:
                # The second vertex certifies homogeneity of degree power in y.
                edge.append(evaluate(r,f,a,1+a,g/(2*(1+a)),1,a,2-a))
            else:edge.append(evaluate(r,f,X,y,Z,y,a,2-a))
        if hot:
            d0=4+4*g+4*(1+4*g)/a
            g0=(5*a**2+16*a+8)/(16*(4*a**2-a-2))
            same('steep Q',edge[0],a**2*(d-d0)/3)
            same('steep C',edge[1].subs(d,d0),-j*(a+1)*(5*a**2+16*a+8-16*(4*a**2-a-2)*g)/4)
            N=face(r,rows['N'],[(1,1,1,1,7),(0,1,1,-1,5)])
            moving=evaluate(r,delta(r,N),a,1+a,g/(2*(1+a)),1,a,2-a)
            same('steep N oscillators',moving,-j*a**2*(a-2)*(a+1)*(a+2)*s.Symbol('ua')/(5*n))
            assert g0.subs(a,2)==R(5,16) and d0.subs({a:2,g:R(5,16)})==R(39,4)
            special=evaluate(r,N,2,3,R(5,96),1,2,0)
            same('steep N at 2',special.subs(d,R(39,4)),-R(23328,5))
        else:
            same('steep bounded Q',edge[0],2*y**2*a*(8*y*Z+1)/3)
            same('steep bounded C',edge[1].subs(Z,-1/(8*y)),-j*y**3*a*(a+1)*(a+2)/2)
    r.rules.pop(0)

def bounded(r,F):
    for key,o,sub,unit in [
        ('Q',2,2*y*y*a*(4*Z**2+1)/3,2*y*y*(4*y*y+4*Z*Z+1)/3),
        ('C',3,y*y*Z*(16*a*Z**2+7*a+9)/4,4*y*y*Z*(y*y+Z*Z+1))]:
        verts=[(1,0,i,1,2*i+o) for i in [0,1]]
        f=face(r,F[key],verts)
        same('bounded 0<a<1 '+key,evaluate(r,f,X,y,Z,y,a,1),sub)
        f=face(r,F[key],verts[1:])
        same('bounded a=1 '+key,evaluate(r,f,X,y,Z,y,1,1),unit)
    f=face(r,F['C'],[(1,0,1,i,4+i) for i in (0,1)])
    expr=evaluate(r,f,X,y,Z,y,1,c)
    same('fast 0<c<1',expr.subs(y,j/2),-Z*c*(c+2)*(c+3)/16)
    assert s.cancel(expr.subs(y,j/2)-expr.subs(y,-j/2))==0

def moderate(r,F):
    # 0<a<=1, x ~ a*y*k^a. Use pi=0 only after its own coefficient.
    b02,b20,pp,b11=r.get('b02 b20 pp b11')
    d0=2-4*b20+2*b02-pp
    repl=dict(c21=-(12*(b02-b20)-d0+2)*b11/4)
    data=dict(Q=F['Q'],C=F['C'],Pi=F['M'],M=r.sub(F['M'],**repl),N=r.sub(F['N'],**repl))
    def get(key,aa,cc):
        def cap(x0,t0):return dict(Q=2+2*x0,C=2+2*x0+t0,Pi=2+3*x0,M=2+2*x0,N=4+3*x0)[key]
        verts=[(1,x0,x0,t0,cap(x0,t0)) for x0 in ([0,1] if aa==a else [aa])
               for t0 in ([0,1] if cc==c else [cc])]
        v=face(r,data[key],verts)
        return evaluate(r,v,aa*y,(aa+1)*y,Z,y,aa,cc)
    for aa in (a,s.Integer(1)):
        for cc in (0,c,1):
            tag='x divergent a='+str(aa)+' c='+str(cc)
            g0=(4*y**2 if aa==1 else 0)+(Z**2 if cc==1 else 0)
            ds=4+4*g0+4*(1+4*g0)/aa
            same(tag+' Q',get('Q',aa,cc),aa**2*y**2*(d-ds)/3)
            same(tag+' M highest',get('Pi',aa,cc),-3*y**3*aa**3*((12*E-d+2)*B+4*C21)/(4*n))
            if cc!=0:
                f=s.factor(get('C',aa,cc).subs(d,ds)/(Z*y**2/4))
                if aa==a:
                    want=(6*a**2+14*a+9-(6*a**2+10*a)*g0 if cc==1 else 6*a**2+14*a+8-c**2+2*c)
                else:
                    want=(29-16*g0 if cc==1 else -g0*(2*c**3+21*c**2+42*c-49)-c**2+2*c+28)
                same(tag+' C normalized',f,want)
            if cc!=c:
                h=s.cancel((get('N',aa,cc)+2*aa*y*get('M',aa,cc)/15).subs(d,ds)/(aa*y)**3)
                if cc==1:
                    zg=(6*aa**2+14*aa+9)/(6*aa**2+10*aa) if aa==a else R(29,16)-4*y**2
                    numer,denom=s.together(h).as_numer_denom()
                    assert not denom.has(Z)
                    h=s.rem(numer,Z**2-zg,Z)/denom
                if aa==a:
                    h=h.subs(a,1/v)
                    want=(-(v+2)*(3*v+2)*(320*v**4+1076*v**3+1367*v**2+780*v+168)/(10*(5*v+3)**2)
                          if cc==1 else 2*(v+1)**2*(4*v+1)/15)
                else:
                    want=(-3*(57904*y**2+3711)/128 if cc==1 else -8*(9*y**2+1)*(583*y**2-5)/15)
                same(tag+' normalized NM',h,want)

def check():
    r,F=build()
    initial(r,F)
    bounded(r,F)
    signed(r,F)
    moderate(r,F)
    print('PASS')
if __name__=='__main__':
    try:check()
    except Exception:traceback.print_exc();raise SystemExit(3)
