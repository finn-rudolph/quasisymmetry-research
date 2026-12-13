"""P5 at zero central pressure derivative. Two particular and two forced germs.
Check the roots exactly and rule out closure by interval Taylor steps.
"""
import sys
import traceback
import sympy as sp
from flint import arb, fmpq, ctx
from check5 import A, r, o, matched_data, swarm

sys.path.insert(0, str(swarm/'X158'))
from closure import step

x = (A-4*r)/(2*r**2*(A**2-1))


def reduced():
    pp, pp2, rem = matched_data()
    # With r=I2/n and o=n, F is F4/n in M23. The one changed projection
    # in D=60 A^2 C43[2,1]/n relative to D4/n is checked below.
    F = (A**2-1)*(12*A*r**4*o**4+4*A*r**2*o**4-8*r**3*o**4
                  +8*r**2*o**2-2*o**2)-3*A+8*r
    assert not sp.cancel(rem['Q4', -4, 0]-2*o**4*r**2*F/(5*A))
    assert not sp.cancel(rem['Q4', -2, 0]-o**2*(2*A*r**2*o**2-5)*F/(10*A))
    D = sp.cancel(60*A**2*rem['C43', 2, 1]/o)
    i = r*o
    D0 = (72*A**5*i**6-72*A**4*i**5*o-36*A**4*i**4+48*A**4*i**2*o**2
          -144*A**3*i**6-10*A**3*i**2-24*A**3*o**2+144*A**2*i**5*o
          -60*A**2*i**4+144*A**2*i**3/o-6*A**2*i**2*o**2
          +114*A**2*i*o+5*A**2+72*A*i**6-72*A*i**3*o+10*A*i**2
          -56*A*i/o-21*A*o**2-72*i**5*o+72*i**4-72*i**3/o-18*i**2*o**2)
    assert not sp.cancel(D-D0-12*A**2*(2*A*i**2-1)*(3*A*i**2-1))
    assert not sp.cancel(pp.subs(o**2, x))

    def sub(v):
        p = sp.cancel(v.subs(o**2, x))
        assert not p.has(o)
        num, den = p.as_numer_denom()
        assert all(h in (A, A-1, A+1, r) for h, _ in sp.factor_list(den)[1])
        return sp.Poly(num, A, r).primitive()[1].as_expr()

    return sub(F), sub(D0), sub(D), sp.cancel(pp2.subs(o**2, x))


def ball(q):
    return arb(fmpq(int(q.p), int(q.q)))


def value(poly, alpha):
    ans = arb(0)
    for v in sp.Poly(poly, A).all_coeffs():
        ans = ans*alpha+ball(v)
    return ans


def motion(alpha, ratio, n):
    """Use the X158 real frame recurrence through half an intrinsic period."""
    a, b = ((alpha+1)/2).sqrt(), ((alpha-1)/2).sqrt()
    c, d = (a+b)/n, (a-b)/n
    assert max(abs(c)+abs(d), abs(c)+abs(ratio), abs(d)+abs(ratio)) < 16
    h = arb.pi()/128
    assert 16*h < arb(fmpq(2, 5))
    error = arb(0, arb(fmpq(2, 5)**65))
    frame = [[arb(int(i == j)) for j in range(4)] for i in range(3)]
    for j in range(64):
        frame = [step(row, j*h, h, c, d, ratio, 64, error) for row in frame]
    for i in range(3):
        for j in range(3):
            assert int(i == j) in sum(row[i]*row[j] for row in frame)
    z = frame[2][3]*frame[0][2]-frame[0][3]*frame[2][2]
    print('triple product', z.str(17), 'displacement bound', (2*abs(z)/n).str(17))
    assert 2*abs(z)/n > arb(fmpq(39, 100))


def classify(F, D, forced, pp2):
    print('quadratic' if forced else 'particular', 'F', F, 'D', D)
    proj = sp.Poly(sp.resultant(F, D, r), A)
    H = proj.exquo(sp.Poly(A**7*(A**2-1)**2, A)).primitive()[1]
    H = H*sp.sign(H.LC())
    print('projection', H.as_expr())
    assert H.degree() == 14 and H.is_sqf and H.eval(1) and H.count_roots(1, sp.oo) == 3
    a, b = sp.Poly(sp.subresultants(F, D, r)[-2], r).all_coeffs()
    v = sp.cancel(-b/a)
    print('r =', v)
    for unit in (a, b, A, A**2-1):
        assert H.gcd(sp.Poly(unit, A)).degree() == 0
    # Clear the denominator row by row in the polynomial ring.
    aa, bb = sp.Poly(a, A), sp.Poly(-b, A)
    for pol in (F, D):
        p = sp.Poly(pol, r)
        numerator = sum(sp.Poly(t, A)*bb**j*aa**(p.degree()-j) for (j,), t in p.terms())
        assert numerator.rem(H).is_zero
    ctx.prec = 300
    count = 0
    for (lo, hi), m in H.intervals(eps=sp.Rational(1, 10**78)):
        if hi < 1:
            continue
        assert lo > 1 and m == 1 and H.eval(lo)*H.eval(hi) < 0
        alpha = ball(lo)+arb(0, ball(hi-lo))
        ratio = -value(b, alpha)/value(a, alpha)
        w2 = (alpha-4*ratio)/(2*ratio**2*(alpha**2-1))
        print('A', alpha.str(19), 'r', ratio.str(19), 'x', w2.str(19))
        if w2 < 0:
            continue
        assert w2 > 0
        n = w2.sqrt()
        count += 1
        if forced:
            amplitude = n*(1-2*alpha*w2*ratio**2)/4
            assert not amplitude.contains(0)
            def evaluate(pol):
                return sum(ball(v)*alpha**i*ratio**j for (i, j), v in sp.Poly(pol, A, r).terms())
            num, den = pp2.as_numer_denom()
            pressure = evaluate(num)/evaluate(den)
            assert not pressure.contains(0)
            print('V', amplitude.str(18), 'pp2', pressure.str(18))
        motion(alpha, ratio, n)
    assert count == 2


def run():
    F, D0, D, pp2 = reduced()
    classify(F, D0, False, pp2)
    classify(F, D, True, pp2)
    print('PASS P5 at pp=0: two particular and two quadratic roots, all nonclosing')


if __name__ == '__main__':
    try:
        run()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
