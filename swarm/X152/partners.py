"""Profile comparison at logarithmic and ordinary poles. See global.md."""
import sympy as s
from sympy import Rational as q


def ordinary(E):
    d = 12*E+7
    return [(-d*d/120-d/10+q(13,40),d),
            ((324*E**2+234*E+79)/162,-q(8,9)),
            ((4078668*E**2-6817602*E+7244253)/2039334,8+q(400,583)),
            ((173712*E**2-1834833*E+10436082)/86856,q(177,4))]


def check():
    a = s.Symbol('a')
    C = (58*a**2+8*a+1)/6
    D = -q(1,2)-3*a
    for E,H in [(s.S.Zero,q(1,12)),(q(3,2),q(7,2)),(-q(1,2),q(1,6))]:
        vals = [s.cancel(v-H) for v,d in ordinary(E)]
        assert all(vals)
        print('Delta',E,'ordinary differences',vals)
        g = -(E+q(1,2))/3
        if g:
            print('other logarithmic difference',C.subs(a,g)-H)
            assert C.subs(a,g)!=H
    dlog = -9*a-q(1,2)-1/(4*a-2)
    for v,d in ordinary(D):
        p = s.cancel(C-v).as_numer_denom()[0]
        t = s.cancel(dlog-d).as_numer_denom()[0]
        print('forced partner polynomial',s.factor(p),'gcd if second absent',s.gcd(p,t))
        assert s.degree(s.gcd(p,t),a)==0


if __name__=='__main__':
    try:
        check()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
