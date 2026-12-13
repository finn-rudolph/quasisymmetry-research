"""Extra tests on the lane's exporter. No independent evidence for the exporter itself."""
from fractions import Fraction as F
import sympy as sp
import poly_jets as pj
import d6_general as d6
import poly_rows as R
from contextlib import redirect_stdout
from io import StringIO

samples={}
def capture(*args,**kwargs):
    # Keep just the geometries, avoid reimplementing the parameters.
    out=bg(*args,**kwargs)
    if len(samples)<5:
        samples[len(samples)]=(out,args,kwargs)
    raise_from=5
    if len(samples)==raise_from:
        raise Done
    return out
class Done(Exception): pass
bg=pj.background
# Avoid computing large redundant determinants by extracting geometries
# from the two main functions via the original background callback.
def capture_l(*args,**kwargs):
    out=bg(*args,**kwargs)
    if len(args[3])==4:
        samples['L']=(out,args,kwargs)
        raise Done
    return out
for mod,fn in [(pj,capture),(d6,capture_l)]:
    mod.background=fn
    with redirect_stdout(StringIO()):
        try: mod.main()
        except Done: pass
    mod.background=bg
six=[0,1,2,3,4,6]
x=sp.Symbol('n')
def gcd(p):
    even=sum(sp.Rational(c)*(-1)**(i//2)*x**i for i,c in enumerate(p) if i%2==0)
    odd=sum(sp.Rational(c)*(-1)**(i//2)*x**i for i,c in enumerate(p) if i%2)
    return sp.Poly(sp.gcd(even,odd),x).monic().as_expr().factor()
for key,label in zip([0,1,2,3,'L'],['S','I','I2','I3','L']):
    ((ser,T,_,_),args,kwargs)=samples[key]
    p,_,mat=pj.polynomial(ser,T,extra_rows=2,want_matrix=True)
    p6,_=pj.det_poly([[row[i] for i in six] for row in mat[:6]])
    print(label,'D zero?',not any(p),'D6 degree',len(p6)-1,'ranks n=0,1,2,3,7',[pj.rank_at(mat,n) for n in (0,1,2,3,7)])
    print(' gcd real/imag D6(i n) =',gcd(p6))
    if key==0: print(' gcd real/imag D(i n) =',gcd(p))
    if key==1: saved=p6
    if key=='L': print(' D6 equal I?',p6==saved)
    if key!=0:
        assert not any(p)
        assert all(not any(row[j].values()) for j in (5,7) for row in mat)
# At xi = 0 divide the w,r columns by xi^j using H/xi^j = (3/20) rho^3 c^2 T rho.
(out,args,kwargs)=samples[4]
r=args[2]
ps=args[3][0]
for j in [1,2]:
    A=1+ps/10
    f=args[0]
    g2=r**2-A**2-f**2+ps**j*r**2*sp.Rational(3,10)*(r-sp.Rational(5,3)*A)
    ser,T,_,_=bg(f,g2,r,[ps],{ps:1},A**2,{r:F(5,3),ps:F(0)},(F(16,15),F(4,3),1),k_commutator=True)
    p,_,mat=pj.polynomial(ser,T,want_matrix=True)
    assert not any(p)
    rr,c,t=map(ser,['rho','c','t'])
    pu=c*c*t*2
    Ip=-c*rr.inv()
    left=rr*rr*rr*c*c*T(rr)*F(3,20)
    right=pj.Ser.const(0)
    for row in mat:
        row[5]={0:left.c[0]}
        row[7]={1:right.c[0]}
        left,right=T(left)+pu*left,T(right)+Ip*left
    lead,_=pj.det_poly(mat)
    print('J, j =',j,'nonzero leading coefficients:',[i for i,a in enumerate(lead) if a], 'a21/xi^(2j) limit ~',float(lead[21]))
    assert len(lead)==22 and lead[21]
    if j==1: assert all(lead[3:22])
print('PASS')
