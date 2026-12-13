from lproject import *
U=s.Symbol("U")
I0,P=s.symbols('I P')
def scaled(r,vars=None,mode=0):
    if vars is None:vars=polys(r)
    a0=[2,7,5,3,2]
    fac=[e,1,1,e,e]
    wt=dict(p0=1,t0=1,K=2,r=-2,G=2,iG=-2,H=1,A=4,m=1)
    terms=[]
    for p,A,F in zip(vars,a0,fac):
        tab=r.group(p,**wt)
        env=dict(K=L,r=1/L,G=1,iG=1,H=u,A=b,m=z/e)
        terms.append(s.expand(F*convert(r,tab[A-mode],**env)) if A-mode in tab else 0)
    return s.Matrix(terms)
def conj():
    return 2*(1+L/4)**2-u**2-L*y*u/2
def modx(p):
    P0=s.Poly(p,x)
    return s.expand(sum(c*x**(a[0]%2)*(1-y*y)**(a[0]//2) for a,c in P0.terms()))
def subst(p):
    w0=s.cancel(p)
    a,d=s.fraction(w0)
    return s.factor(modx(a).subs(y,4*(1+L/4)**2/(L*u)-2*u/L))/s.factor(modx(d).subs(y,4*(1+L/4)**2/(L*u)-2*u/L))
if __name__=='__main__':
    r=Reduced()
    J=scaled(r)
    C=scaled(r,mode=1)
    at0={b:0,z:0}
    T=J.jacobian([u,b,z]).subs(at0)
    for j,f in enumerate(J.subs(at0)):
        print(j,'leading',s.factor(modx(f)))
        print('  dU dB dZ',list(T[j,:].applyfunc(subst)))
        print('  sublead',subst(C[j].subs(at0)))
    for js in [(0,1),(0,3),(0,1,3),(0,1,2),(0,2,3)]:
        print('min',js,subst(T.extract(js,range(len(js))).det(method='domain-ge')))
    print('q',conj())
