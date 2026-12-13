from heads import *
def go(src):
    raw=norm(*src,2)
    a={k:s.expand(y.subs({h:p-x,H[1]:u-x*x+1,H[2]:v-2*x*(x*x-1)})) for k,y in raw.items()}
    # g=-1/4
    q={k:s.factor(y.subs({B:0,d:3,g:-s.Rational(1,4),E:s.Rational(1,4)})) for k,y in a.items()}
    dp=solve(q['C'],u)
    D={x:x*x-1,p:dp}
    print('exceptional',dp)
    for k in 'MN':
        print(k,s.factor(q[k].subs({u:dp,v:dot(dp,D)})))
    # affine slope
    m=s.symbols('m')
    a={k:s.expand(y.subs({p:m*x,u:m*(x*x-1),v:2*m*x*(x*x-1),B:0,F:0})) for k,y in a.items()}
    d0=solve(a['Q'].coeff(x,2),d)
    E0=solve(a['Q'].subs({x:0,d:d0}),E)
    print('profile',d0,E0)
    a={k:s.expand(y.subs({d:d0,E:E0})) for k,y in a.items()}
    C0=solve(a['M'].subs(x,1),C)
    print('C',C0)
    a={k:s.factor(y.subs(C,C0)) for k,y in a.items()}
    for k in 'CMN':print(k,a[k])
    for case in [{g:0,m:0},{g:0,m:s.Rational(1,2)},{m:0},{m:s.Rational(1,3),g:-1},{m:s.Rational(9,16),g:s.Rational(1,32)}]:
        print('case',case)
        for k in 'CMN':
            if case.get(g,1)==0 and k=='C':continue
            print(k,s.factor(a[k].subs(case)))

if __name__=='__main__':
    try:go(build())
    except Exception:traceback.print_exc();raise SystemExit(3)
