"""Residue elimination in Q(X)[L] at both exceptional amplitudes."""
from pathlib import Path
import sympy as s

X,B,L,P,u,v,du,dv=s.symbols("X B L P u v du dv")
prof=s.symbols("hFF omF omG hFFF lFF lFG lGG hFFFF mFFF mFFG mFGG mGGG")
faces={key:s.sympify(expr) for key,expr in
       (line.split('|') for line in Path('swarm/X83/brief/vwall_faces.txt').read_text().splitlines())}
dst=1-X**2
def work(b):
    rows={key:s.expand(f.xreplace({B:s.Integer(b),P:L/2,v:u/2,dv:du/2})) for key,f in faces.items()}
    w=rows["L4_W11"]
    pivot=w.coeff(u)
    assert pivot.is_Rational and pivot!=0
    U=s.cancel(-w.subs(u,0)/pivot)
    def D(f):
        return s.expand(dst*s.diff(f,X)+U*s.diff(f,L))
    rows={key:s.expand(f.xreplace({u:U,du:D(U)})) for key,f in rows.items()}
    print('B',b,'W pivot',pivot,'DL',s.factor(U))
    c=s.expand(rows['C3'].subs(dict.fromkeys(prof,0)))
    # q(X) = c, where q is quadratic. Work before any coefficient extension.
    def dx(f): return s.cancel(D(f)/dst)
    eq=[rows['W30'],rows['W31'],rows['H33'],dx(dx(dx(c)))]
    pol=lambda f:s.Poly(s.fraction(s.cancel(f))[0],L,domain=s.QQ.frac_field(X))
    g=s.gcd_list([pol(f).as_expr() for f in eq],L,domain=s.QQ.frac_field(X))
    for i in range(3):
        if pol(g).degree()<=0: break
        # Passing to the reduced equation is legitimate in a residue field.
        g=pol(g).sqf_part().as_expr()
        g=s.gcd(pol(g),pol(D(g))).monic().as_expr()
    print('monic common invariant divisor in Q(X)[L]',s.factor(g))
    if b==1:
        assert pol(g).degree()==0
        return
    assert s.expand(pol(g).monic().as_expr()-L+4*X/3)==0
    fixed={L:4*X/3}
    G=[]
    for k,f in rows.items():
        G+=s.Poly(f.subs(fixed),X).all_coeffs()
    gb=s.groebner(G,*prof,order='lex')
    expected=[prof[0]-3,prof[1],prof[2],prof[3]-3,prof[4]-prof[8]/3,prof[5],prof[6]+prof[8]/3,*prof[7:8],*prof[9:]]
    assert list(gb)==list(s.groebner(expected,*prof,order='lex')),list(gb)
    print('reduced ideal of profile coefficients:',list(gb))
for b in (1,4): work(b)
print('all checks passed')
