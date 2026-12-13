"""Referee follow-up, P4 on the nonzero-spin line. No N coefficients used."""
import traceback
import sympy as s
import jets
import limits

def probe(P,pulse,col):
    r,b,l=s.symbols('R T S')
    Q,C,M=P[:3,1:].tolist()
    def det(left,right):return s.expand(left[0]*right[1]-left[1]*right[0])
    def line(F):
        return s.factor(s.rem(s.expand(F),b**2-2+9*r/2,b))
    f=line(s.cancel(det(Q,C)/(l-3)))
    g=line(s.cancel(det(Q,M)/((l-3)*b)))
    assert f.free_symbols==g.free_symbols=={r,l}
    assert line(det(Q,C)-(l-3)*f)==line(det(Q,M)-b*(l-3)*g)==0
    print('QC / (S-3)',f)
    print('QM / T(S-3)',g)
    result=s.resultant(f,g,l)
    print('resultant',s.factor(result))
    half=s.Rational(1,2)
    assert set(s.ground_roots(result,r))=={half}
    assert s.monic(s.gcd(f.subs(r,half),g.subs(r,half)),l)==l-half
    print('at R=1/2 gcd',l-half)
    # Cross-multiply to remove S^2. If S=a*R+b0 for rationals a,b0,
    # every coefficient in the remainder modulo the minimal polynomial
    # must vanish, giving a small rational linear system.
    comb=s.expand(f*g.expand().coeff(l,2)-g*f.expand().coeff(l,2))
    assert s.degree(comb,l)==1
    print('linear combination',s.factor(comb))
    for H,_ in s.factor_list(result,r)[1]:
        if s.degree(H,r)==1:continue
        a0,b0=s.symbols('a0 b0')
        q=s.rem(comb.subs(l,a0*r+b0),H,r)
        sol=s.linsolve(s.Poly(q,r).all_coeffs(),a0,b0)
        print('factor degree',s.degree(H,r),'affine pairs',sol)
        assert (s.degree(H,r)==3 and sol==s.FiniteSet((0,4))) or (s.degree(H,r)==5 and sol==s.EmptySet)
    for src,rate,roots in [(pulse[:3,:],2*r-1,{s.Rational(5,2),2}),(col,3*r-2,{s.Rational(5,3)})]:
        value=line(s.cancel(P[:3,1:].row_join(src).subs(l,rate).det()))
        print('augmented at',rate,value)
        poly=s.cancel(value/b) if value.has(b) else value
        assert poly.free_symbols=={r} and set(s.ground_roots(poly,r))==roots
        intervals=s.intervals(poly,eps=s.Rational(1,1000))
        assert len(intervals)==s.degree(poly,r) and all(a>0 for (a,c),_ in intervals)
        print('positive roots',intervals)
if __name__=='__main__':
    try:
        probe(*limits.linear(jets.build()))
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
