import sympy as sp
m,e,v,L=sp.symbols('m e v L',positive=True)
m1,e1,v1=sp.symbols('m1 e1 v1')
X=e**2+v+v**2/4
Le=-L**3*e; Lv=-L**3*(1+v/2)/2
K=L*(1-v/2); P=2*L/m; A2=m*L**2*v*(1-e**2)
def d(F):
    # derivative along (m1,e1,v1) with L as function of (e,v)
    return sp.diff(F,m)*m1+(sp.diff(F,e)+sp.diff(F,L)*Le)*e1+(sp.diff(F,v)+sp.diff(F,L)*Lv)*v1
K1=d(K); P1=d(P); a1=d(A2)
G1=sp.Rational(3,2)*P**2-P1
G2=-4*K*P+2*K1+P1*A2-a1/2*P
G3=2*K**2-2*A2*K1-2+K*a1
print('K1 =',sp.factor(K1)); print('P1 =',sp.factor(P1)); print('a1 =',sp.factor(a1))
hL=L**2*X-1
R1=v*e1+e*(2+v)*m1/m
R0=v1*(2+v)/2+m1/(2*m)*v*(1+v)-e*e1-e**2*m1/m
al=sp.symbols('al0:3')
for name,R in [('R1',R1),('R0',R0)]:
    comb=sum(a*g for a,g in zip(al,[G1,G2,G3]))
    eqs=[sp.diff(comb-R,x) for x in (m1,e1,v1)]
    s=sp.solve(eqs,al,dict=True)
    if not s: print(name,'no solution'); continue
    s=s[0]
    res=sp.together(sp.expand((comb-R).subs(s).subs({m1:0,e1:0,v1:0})))
    num,den=sp.fraction(sp.factor(res))
    q,rem=sp.div(sp.expand(num),sp.expand(hL*4),L)
    print(name,'alphas',[sp.factor(s[a]) for a in al])
    print(name,'residual num rem',sp.simplify(rem),' quotient',sp.factor(q),' den',den)
