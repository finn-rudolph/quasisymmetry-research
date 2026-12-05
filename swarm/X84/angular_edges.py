"""Face certificates and first transverse coefficients with F/VL symbolic."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
from stationary_chart import table
from conic_split import ALL

def full_centre(engine):
    c,d,V,A,b=s.symbols('c d V A b4',nonzero=True)
    T=b*A/(12*c*V)
    jets={'c0':c,'d0':d,'c1':0,'d1':V,'c2':0,'d2':A*V,'s':c+d,'y':c-d,
          's1':V,'y1':-V,'s2':A*V,'y2':-A*V,'omF':4+b}
    for row in ALL:
        z=0
        for h,l0,x,fac,co in table(engine,row):
            if l0:continue
            term=s.Rational(int(co.p),int(co.q))*T**h*A**x
            for n,m in fac:
                if n[0] in ('s','c','d','y') and n[1:].isdigit():term*=jets.get(n,0)**m
                else:term*=jets.get(n,s.Symbol(n))**m
            z+=term
        print('centre exact',row,s.factor(z),flush=True)

def leading(engine):
    eq=angular(engine,5,2)
    for k0 in ('H','W','B','B2','Z','DH','DW','DB','DB2','DZ'):
        y=s.Poly(eq[k0],w)
        print('large w',k0,y.degree(),s.factor(y.LC()),flush=True)
    # At F=L and p<2 there is a unit f=F/(VL), l=1 and a=cA/L tends to zero.
    sheet={l:1,j:(4-o)*a**2/f}
    vals={k:s.factor(y.subs(sheet)) for k,y in eq.items() if k not in ('J','DJ')}
    for branch,w0 in [('axial',s.Integer(0)),('affine',(1-f)/16)]:
        print('F=L root',branch,flush=True)
        Z={a:0,w:w0}
        for k in ('H','W','B','DH','DB','DB2'):
            print('pivot',k,s.factor(vals[k].diff(w).subs(Z)),flush=True)
        # Solve W at generic f. The derivative of the analytic root used for Taylor coefficients.
        W=vals['W'];pivot=W.diff(w).subs(Z)
        w1=s.factor(-W.diff(a).subs(Z)/pivot)
        w2=s.factor(-(W.diff(a,2)/2+w1*W.diff(a,w)+w1**2*W.diff(w,2)/2).subs(Z)/pivot)
        print('w1',w1,flush=True)
        for k,v in vals.items():
            v1=s.factor((v.diff(a)+w1*v.diff(w)).subs(Z))
            v2=s.factor((v.diff(a,2)/2+w1*v.diff(a,w)+w1**2*v.diff(w,2)/2+w2*v.diff(w)).subs(Z))
            print('Taylor',k,1,v1,flush=True)
            print('Taylor',k,2,v2,flush=True)
    print('complete',flush=True)

if __name__=='__main__':
    import sys
    full_centre(sys.argv[1]);leading(sys.argv[1])
