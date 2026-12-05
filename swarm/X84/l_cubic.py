"""First cubic constraints on the separated F/L affine sheet."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
from math import factorial

def jet3(poly,w0,wx,n):
    # Coefficient of a^n in poly(a,w0+wx[1]a+...), with rational-function coefficients.
    zv={w:w0,a:0}
    def deriv(i,j):
        return s.factor(poly.diff(a,i).diff(w,j).subs(zv)/(factorial(i)*factorial(j)))
    if n==1:return s.factor(deriv(1,0)+wx[1]*deriv(0,1))
    if n==2:return s.factor(deriv(2,0)+wx[1]*deriv(1,1)+wx[1]**2*deriv(0,2)+wx[2]*deriv(0,1))
    return s.factor(deriv(3,0)+wx[1]*deriv(2,1)+wx[2]*deriv(1,1)+wx[1]**2*deriv(1,2)+
                    2*wx[1]*wx[2]*deriv(0,2)+wx[1]**3*deriv(0,3)+wx[3]*deriv(0,1))
def main(engine):
    fs=angular(engine,5,2);w0=(1-f)/16
    rows={k:s.expand(v.subs({l:1,K:0,j:(4-o)*a**2/f})) for k,v in fs.items() if k in ['W','H','B','B2','DW','Z','DB','DB2','DZ','DH','DDH']}
    pivot=s.factor(rows['W'].diff(w).subs({a:0,w:w0}))
    wx=[w0,0,0,0]
    for n in (1,2,3):
        wx[n]=s.factor(-jet3(rows['W'],w0,wx,n)/pivot)
        print('normal',n,'degrees',[(s.degree(y,f),s.degree(y,o)) for y in wx[n].as_numer_denom()],flush=True)
    out={}
    for key,n in [('H',2),('B',3),('DW',3),('Z',3),('DB',3),('DB2',3),('DH',3)]:
        v=jet3(rows[key],w0,wx,n)
        out[key]=v
        print(key,n,s.factor(v),flush=True)
    zs=s.Symbol('zz')
    P=[s.factor(v.as_numer_denom()[0]) for v in out.values()]
    print('projected',s.groebner(P+[zs*f*(f-1)*(3*f+1)*(4*f-1)-1],zs,o,f,order='lex'),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
