"""M296: the first V row R20 in the chart omega = xi + i eta = (z+i)/F (xi=z/F, eta=1/F), exact (sympy).
K = (xi^2+eta^2)/eta, X = xi/(xi^2+eta^2), zeta = p+iY = -i omega (1+conj(omega'))/(2 eta conj(omega)).
Prints 3*R20*eta^a cleared of denominators as a polynomial in the jets of xi, eta, and some regroupings."""
import pickle, sympy as sp
d=pickle.load(open('scratch/M296_review/vrows.pkl','rb'))
names=d['names']; loc={n:sp.Symbol(n) for n in names}
R20=sp.sympify(d['rows'][(2,0)].replace('^','**'),locals=loc)
l=sp.Symbol('l')
xi=sp.Function('xi')(l); eta=sp.Function('eta')(l)
om=xi+sp.I*eta; omb=xi-sp.I*eta
K=(xi**2+eta**2)/eta; X=xi/(xi**2+eta**2)
zeta=-sp.I*om*(1+sp.diff(omb,l))/(2*eta*omb)
p=sp.simplify(sp.re(sp.expand(zeta*om*omb*0+0)) if False else (zeta+sp.conjugate(zeta))/2)
# real and imaginary parts by hand (xi, eta real)
num=sp.expand(-sp.I*om*om*(1+sp.diff(omb,l)))          # zeta = num/(2 eta |om|^2)
x1,e1=sp.symbols('x1 e1',real=True)
rep={sp.Derivative(xi,l):x1,sp.Derivative(eta,l):e1}
xs,es=sp.symbols('xs es',real=True)
numr=sp.expand(num.subs(rep).subs({xi:xs,eta:es}))
pre=sp.re(numr); pim=sp.im(numr)
back={xs:xi,es:eta,x1:sp.Derivative(xi,l),e1:sp.Derivative(eta,l)}
den=2*eta*(xi**2+eta**2)
p=(pre.subs(back))/den; Y=(pim.subs(back))/den
# consistency with the definitions p = X + K'/(2K), Y = (K(X'-X^2)+1/K)/2
print('p check:',sp.simplify(p-(X+sp.diff(K,l)/(2*K)))==0,'  Y check:',sp.simplify(Y-(K*(sp.diff(X,l)-X**2)+1/K)/2)==0)
sub={loc['K']:K,loc['r']:1/K,loc['X']:X}
f,g=p,Y
for i in range(3):
    sub[loc[f'p{i}']]=f; sub[loc[f't{i}']]=g; f,g=sp.diff(f,l),sp.diff(g,l)
E=sp.together(R20.subs({loc['d']:0}).subs(sub))
numE,denE=sp.fraction(E)
numE=sp.expand(numE); denE=sp.factor(denE)
js=sp.symbols('xi0 eta0 xi1 eta1 xi2 eta2 xi3 eta3',real=True)
jr={sp.Derivative(xi,(l,3)):js[6],sp.Derivative(eta,(l,3)):js[7],sp.Derivative(xi,(l,2)):js[4],sp.Derivative(eta,(l,2)):js[5],
    sp.Derivative(xi,l):js[2],sp.Derivative(eta,l):js[3]}
numP=sp.expand(numE.subs(jr).subs({xi:js[0],eta:js[1]}))
print('3*R20 = N/D with D =',denE.subs(jr).subs({xi:js[0],eta:js[1]}),'; N has',len(numP.as_ordered_terms()),'terms')
cons=[loc[c] for c in ('I','P','e','j')]
Pn=sp.Poly(numP,*cons)
for mon,co in sorted(Pn.terms()):
    name='*'.join(f'{c}^{m}' if m>1 else str(c) for c,m in zip(cons,mon) if m) or '1'
    print(f'  coefficient of {name}:',sp.factor(co))
# compact forms with Om' = 1 + D(omega) = a + i b  (Om = omega + l) and m = eta |omega|^2 = K/F^2
a_,b_=1+js[2],js[3]; x0,e0=js[0],js[1]
omc=x0-sp.I*e0; Omp=a_+sp.I*b_; m=e0*(x0**2+e0**2)
Dn=2*e0**4*(x0**2+e0**2)**4
cf={mon:co for mon,co in Pn.terms()}
tests={'P':(cf[(0,1,0,0)]/Dn,-2),
       'I^2':(cf[(2,0,0,0)]/Dn,-2*sp.im(sp.expand(omc*Omp))/m),
       'I':(cf[(1,0,0,0)]/Dn,4-2*(a_**2+b_**2)/m),
       'j':(cf[(0,0,0,1)]/Dn,-2*sp.re(sp.expand(omc*Omp))/m),
       'e':(cf[(0,0,1,0)]/Dn,-(2*sp.re(sp.expand(omc**2*Omp))+x0**2+e0**2)/m)}
for nm,(lhs,rhs) in tests.items():
    print(f'coefficient of {nm} in 3*R20 equals the compact form:',sp.simplify(lhs-rhs)==0)
print('m = eta|omega|^2 = K/F^2:',sp.simplify(m-((x0**2+e0**2)/e0)*e0**2)==0)
