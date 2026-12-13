from heads import *
def go():
    r,rows=build()
    f=norm(r,rows,2)
    R=s.symbols('R')
    for X in (0,1):
        print('g pole finite',X)
        t=s.symbols('t')
        for k,beta in zip('QCMN',[1,1,2,2]):
            a=s.expand(f[k]).coeff(g,beta)
            m=a.subs({x:t*X,H[2]:2*h*t**3,H[1]:h*t*t,v:2*p*t**3,u:p*t*t,h:h*t,p:p*t},simultaneous=True)
            top=s.Poly(m,t).nth(3 if k=='N' else 2)
            print(k,s.factor(top))
        print('g=0 endpoint')
    D={x:x*x-1}
    for gg in (True,False):
        # g constant nonzero gives h=p-x. g=0 omits C.
        print('constant g',gg)
        a={k:s.expand(y.subs({h:p-x,H[1]:u-D[x],H[2]:v-2*x*D[x]})) for k,y in f.items()}
        if not gg:a={k:y.subs(g,0) for k,y in a.items() if k!='C'}
        dp=a['Q'].diff(u)
        print('Q',s.factor(a['Q']),'pivot',dp)
        if gg:
            print('C',s.factor(a['C']))
            cv=s.factor(dp*a['C']-a['C'].diff(u)*a['Q'])
            print('Q,C',cv)
        else:
            print('M',s.factor(a['M']))
    # endpoint g axis, all components
    r=s.symbols('r')
    a={k:y.subs({x:1,H[1]:0,H[2]:0,u:0,v:0,h:p-1+r}) for k,y in f.items()}
    a={k:s.factor(y.subs(E,solve(a['Q'],E))) for k,y in a.items()}
    a={k:s.factor(y.subs(C,solve(a['M'],C))) for k,y in a.items()}
    for k in 'CN':
        for var in (g,r):print(k,var,s.factor(a[k].subs(var,0)))

if __name__=='__main__':
    try:go()
    except Exception:traceback.print_exc();raise SystemExit(3)
