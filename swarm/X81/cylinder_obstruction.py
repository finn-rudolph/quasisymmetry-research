"""Strict rotation-invariant obstruction at the geometric axis for X26.
Algebra in Q(t)[a,b,e,j] with fixed denominators in the axial variable only.
"""
import sympy as S
from sympy.polys.rings import ring

def run():
    # Treat all variables as polynomial generators; cancel only after each rational scalar step.
    t,a,b,e,j=S.symbols('t a b e j')
    p=a+b*t**2+8*e*t**4
    d4=j-12*e*t**2
    U=1-t*t
    def rat(f): return S.cancel(f)
    L=8*t*p/(1-4*t*t)
    def D(f): return rat(f.diff(t)+L*f)
    def Db(f): return rat(D(f)+t/U*f)
    A1=rat(-L/4)
    B1=rat(p-3*t*A1)                    # B1 encodes sqrt(U)*B1/C1
    h1=rat((p.diff(t)+t*p/U)/2)         # sqrt(U)*h1
    Q1=2*d4+p*p/(2*U)                  # sqrt(U)*Q1
    C2=rat((-t*D(A1)-2*h1-Db(B1)+2*p*L)/(4*t))
    A2=rat(-D(C2)/6)
    obs=rat(2*(U-5*t*t)*A2+t*p*(D(A1)+4*C2)+4*t*Q1
            -6*t*h1*A1+2*h1*B1-p*Db(B1))
    num,den=S.fraction(obs)
    print('den',S.factor(den),flush=True)
    poly=S.Poly(num,t)
    rows=[S.factor(co) for co in poly.all_coeffs() if co]
    print('number of coefficient conditions',len(rows),'first',rows[:4],flush=True)
    G=S.groebner(rows,a,b,j,e,order='grevlex')
    print('basis',list(G),flush=True)
    # Check the ideal again projectively on the e!=0 branch, and on e=0 with b!=0.
    h=S.Symbol('h')
    for var,sub in [(e,{}),(b,{e:0})]:
        gg=S.groebner([r.subs(sub) for r in rows]+[1-h*var],
                      *[x for x in [h,a,b,j,e] if x not in sub],order='grevlex')
        print('guard',var,'specialization',sub,'basis',list(gg),flush=True)

if __name__=='__main__':
    run()
