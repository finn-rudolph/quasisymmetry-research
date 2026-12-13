"""Re-derive source terms for the different-line proposal. No M181 rows imported."""
import runpy
import sympy as sp
base = runpy.run_path('swarm/X155/review/frame.py')
def take(names):
    return (base[key] for key in names.split())
pjet,xjet,matrix,right,b,metric = take('pjet xjet matrix right b metric')
Py,Pu,Xy,Xd,Pe,Xe,Ps,P,X,curl,eliminate,equal = take('Py Pu Xy Xd Pe Xe Ps P X curl eliminate equal')
y,d,u,e,s,h,D,om,eta,c,f,rho,B0 = take('y d u e s h D om eta c f rho B0')
original = [P(y),P(u),X(y),X(d),P(e),X(e),P(s),P(h),curl(e)]
S,U,V,C,pprime = sp.symbols('sigma Xsigma XXsigma C pprime')
change = sp.Matrix(list(b*metric[:,0])+[1])*S
pjet[y],pjet[u],xjet[y],xjet[d] = map(sp.cancel,matrix.inv()*(right-change))
pjet.update({e:Pe,s:Ps,h:pprime*S/b,S:-C*D*S})
xjet.update({e:Xe,S:U,U:V})
pjet[e]=eliminate(curl(y),Pe)
xjet[e]=eliminate(curl(d),Xe)
pjet[s]=eliminate(curl(u),Ps)
# X(Pe) differentiates sigma and Xsigma. P(Xe) needs only P sigma.
rows = [P(y),P(u),X(y),X(d),P(e),X(e),P(s),P(h),curl(e)]
diffs = [sp.expand(a-v) for a,v in zip(rows,original)]
for name,a in zip('Py Pu Xy Xd Pe Xe Ps Ph constraint'.split(),diffs):
    ds = [a.diff(i) for i in (S,U,V)]
    equal(a,sum(x*z for x,z in zip(ds,(S,U,V))))
    print(name,'degrees in D on sigma, Xsigma, X^2sigma',[sp.degree(x,D) if x!=0 else '-' for x in ds])
Q = -(1+eta)/2
for a,v in zip(diffs,[Q*S,-om*S,0,f*S/2]):
    equal(a,v)
equal(diffs[4].diff(U),Q/c)
equal(diffs[4].diff(D),0)
equal(diffs[5].diff(D),-f*(om+C/2)*S)
equal(diffs[6].diff(U),-om)
equal(diffs[-1].diff(V),Q/c)
equal(diffs[-1].diff(U,D),0)
equal(diffs[-1].diff(S,D,D)/2,Q/c*c**2*(rho**-2+(om+C)**2))
print('All source and principal coefficients verified')
