"""Radial transport on the finite-F0 intermediate half-wall."""
from halfwall import run
from contextlib import redirect_stdout
from io import StringIO
import sympy as s

def main(engine):
    with redirect_stdout(StringIO()):K,H,rows=run(engine,'full',True)
    r,h,c,d,o,x,e,b,og,lg,mg,lf,hf=s.symbols('r h c d omF chi eta b omG lGG mGGG lFF hF')
    loc={str(a):a for a in [r,h,c,d,o,x,e,b,og,lg,mg,lf,hf]}
    def scalar(y):
        raw=s.sympify(str(y.n).replace('^','**'),locals=loc)
        raw=s.expand(raw.subs(lf,e-hf*(og**2+lg)))
        clean=s.expand(raw.subs({b:1,og:0,lg:0,mg:x}))
        assert not s.expand(raw-clean.subs(x,b*(og**3+3*og*lg+mg)))
        return s.factor(clean)
    def stripped(p):
        guards=[r+1,h+1,h*r-1,3*h*r-h-r-1,4*h*r+h+r,o-4]
        fac=s.factor_list(p)
        left=[]
        for a,k in fac[1]:
            if not any(s.cancel(a/g).is_number for g in guards):left.append(a**k)
        return s.prod(left)
    def desc(k,v):
        print(k,'degree',s.Poly(v,r,h,o,x,e).degree_list(), 'terms',len(s.Poly(v,r,h,o,x,e).terms()),flush=True)
    Q=scalar(H);print('H2 remaining profiles',sorted(map(str,Q.free_symbols-{r,h,o,x,e,c,d})),flush=True)
    v=scalar(rows['DH30'])
    print('DH3 remaining profiles',sorted(map(str,v.free_symbols-{r,h,o,x,e,c,d})),flush=True)
    assert Q.free_symbols<={r,h,o,x,e} and v.free_symbols<={r,h,o,x,e}
    E=s.factor(s.resultant(Q,v,e))
    R=stripped(E);desc('radial compatibility',R)
    B=s.Poly(scalar(rows['H41']),c,d).coeffs()
    B=[stripped(y) for y in B]
    assert len(B)==2
    m=s.Matrix([[p.diff(o),p.diff(x),p.subs({o:0,x:0})] for p in B])
    den=s.factor(m[0,0]*m[1,1]-m[0,1]*m[1,0])
    os=s.factor((m[0,1]*m[1,2]-m[1,1]*m[0,2])/den)
    xs=s.factor((m[1,0]*m[0,2]-m[0,0]*m[1,2])/den)
    print('regular two-profile minor',s.factor(den),flush=True)
    # One exact evaluation witnesses properness of the new constraint in the two-rate plane.
    point={r:2,h:3}
    op=s.factor(os.subs(point));xp=s.factor(xs.subs(point))
    er=s.factor(R.subs(point).subs({o:op,x:xp}))
    print('sample r,h=2,3',op,xp,'radial compatibility',er,flush=True)
    eq=s.Poly(R,o,x)
    od,xd=os.as_numer_denom(),xs.as_numer_denom()
    Pmax,Qmax=eq.degree(o),eq.degree(x)
    full=sum(cf*od[0]**i*od[1]**(Pmax-i)*xd[0]**j*xd[1]**(Qmax-j) for (i,j),cf in eq.terms())
    facts=s.factor_list(full)
    print('two-rate factors',[(s.Poly(p,r,h).degree_list(),len(s.Poly(p,r,h).terms()),k) for p,k in facts[1]],flush=True)
    for p,k in facts[1]:
        if len(s.Poly(p,r,h).terms())<35:print('factor',p,flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
