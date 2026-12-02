"""Check the second harmonic directly in the four unreduced Bishop polynomials."""

import sympy as sp
from flint import nmod_poly
from resonant_symbol import read_terms


def check(prime, profile, amps):
    i, sig = int(sp.sqrt_mod(-1,prime)), int(sp.sqrt_mod(2,prime))
    lam = i*sig % prime
    inverse = lambda v: pow(v % prime,-1,prime)
    w = 3*inverse(2) % prime
    def poly(*coeffs):
        return nmod_poly([v % prime for v in coeffs],prime)
    def inv(series):
        return series.inverse_series_trunc(3)
    def deriv(series):
        return poly(0,lam*int(series[1]),2*lam*int(series[2]))
    equations = {name:list(read_terms(name)) for name in ("C3","w11","e03","e12")}
    def coefficients(k2,p2):
        # y is the positive fundamental exponential times the amplitude.
        # The negative exponential is irrelevant to the second positive harmonic.
        k = poly(1,1,k2)
        p = poly(inverse(16), amps["pc"]+amps["ps"]*inverse(lam),p2)
        ki = inv(k)
        tau = (k*k*(deriv(p)-profile["hF"]+p*p)+w*w*ki*ki)*inverse(2*w)
        env = {key:poly(value) for key,value in profile.items()}
        env.update(K0=k,Kb0=k,u0=ki,ub0=ki,I=poly(i),
                   g0=k*p+i*w*ki,gb0=k*p-i*w*ki)
        for tag,unit in [("Q",i),("Qb",-i)]:
            q = (p-deriv(k)*ki+unit*(w*ki*ki-tau))*inverse(2)
            for j in range(5):
                env[tag+str(j)] = q
                q = deriv(q)+2*unit*tau.mul_low(q,3)
        answers = {}
        for name,terms in equations.items():
            value = poly(0)
            for coeff,monomial in terms:
                term = poly(int(coeff.p)*inverse(int(coeff.q)))
                for variable,exponent in monomial:
                    term = term.mul_low(env[variable].pow_trunc(exponent,3),3)
                value += term
            assert int(value[0])==int(value[1])==0,(name,value)
            answers[name]=int(value[2])
        return answers
    base = coefficients(0,0)
    kcol,pcol = coefficients(1,0),coefficients(0,1)
    a,b = kcol["C3"]-base["C3"], pcol["C3"]-base["C3"]
    c,d = kcol["w11"]-base["w11"], pcol["w11"]-base["w11"]
    det = (a*d-b*c)%prime
    k2 = (b*base["w11"]-d*base["C3"])*inverse(det)%prime
    p2 = (c*base["C3"]-a*base["w11"])*inverse(det)%prime
    residual = coefficients(k2,p2)
    assert residual["C3"]==residual["w11"]==0
    assert residual["e03"] and residual["e12"]==3*residual["e03"]%prime
    print("Direct unreduced first harmonic zero in all four equations.")
    print("Second harmonic determinant, k2, p2, residuals:",det,k2,p2,residual)
