from vbound import *
def check(r,F):
    f=F.copy()
    g=r.g
    f['R']=r.red(f.pop('C')-3*g['T0']*f['Q']/2)
    w=wt(-2,8,x=-4)|dict(k=7,ki=-7)
    tops={'Q':12,'M':14,'N':26,'R':18}
    rows={}
    for n,v in f.items():
        a=group(r,v,**w)
        assert max(a)==tops[n] and tops[n]-1 not in a
        rows[n]=[a[tops[n]-j] for j in (0,2)]
    E=env(Y,Z,-s.Rational(2,7),-s.Rational(2,7),s.Rational(8,7),-7*Z/(2*Y))
    for n,v in rows.items():
        print(n,s.factor(coeff(r,v[0],E)))
    scales=wt(3,2,x=-1)|dict(k=0,ki=0,j4=14)
    for n,wt0 in zip(["Q","M","N","R"],[10,14,17,8]):
        for j0,y0 in enumerate(rows[n]):assert set(group(r,y0,**scales))=={wt0-4*j0}
    y=z=-s.Rational(100,1029)
    x=-7*z/(2*y)
    b,H,R,j,A,U,V=s.symbols('b20 j4 R j A U V')
    h=s.solve(coeff(r,rows['M'][0],E).subs({Y:y,Z:z}),H)[0]
    print('normal',x,y,z,h)
    # use additive correction: coefficient of rho**j
    def envj(advance):
        T={};d={}
        T.update(ki=1,k=1,j4=h,x=x)
        d['x']=A
        def jets(name,r0,v,w):
            for i in range(7):
                r=r0-2*i
                t=name+str(i)
                T[t]=v
                d[t]=w
                v,w=y*r*v/7,(y*(r-j)*w+U*r*v)/7
        jets('P',-2,y,U+x*advance)
        jets('T',8,z,V)
        return T,d
    def linear(advance):
        T,d=envj(advance)
        a={}
        for n,(v,f1) in rows.items():
            assert not coeff(r,v,T)
            val=sum(u*coeff(r,v.derivative(r.idx[k]),T) for k,u in d.items())
            if advance:val+=coeff(r,f1,T)
            a[n]=s.expand(val)
        a['D']=(-(4+j)*y*A-4*x*U)/7-2*V-x*x*advance
        return a
    m=linear(0)
    mat=s.Matrix([[v.diff(g) for g in (A,U,V)] for v in m.values()])
    from itertools import combinations
    z0=0
    for t in combinations(range(5),3):
        det=s.factor(mat[t,:].det())
        print(t,det)
        z0=s.gcd(z0,det)
    print('common minors',z0)
    n=linear(1)
    for k,v in n.items():print(k,s.factor(v.subs(j,2)))
    assert z0==1
    E=s.Matrix([[n[k].subs(j,2).diff(i) for i in (U,V)]+[n[k].subs({j:2,U:0,V:0})] for k in ("Q","M","N")])
    assert E.det() and not E.det().free_symbols
    print("augmented",E.det(),"TIE_PASS")
if __name__=='__main__':check(*source())
