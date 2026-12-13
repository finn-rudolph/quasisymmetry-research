"""M185 first test (exact, sympy): is there a closed-form constant vector along the M23 curves?

If a constant spatial vector J = jT T + jN N + jB B had frame components rational in (k, k') (as for
Kirchhoff rods, where tau = c1 + c2/k^2 as here), then the cell rotation axis, the pitch and the
rotation angle would be residue integrals of rational functions of cos over a period, i.e. algebraic,
and closure on the P5 curves would become an algebraic question.

Ansatz: jX = f_X(k) + k' g_X(k), f, g Laurent polynomials in k of degree in [-M, M], with
    k'' = n^2 (k^-3 - k),  k'^2 = n^2 (B^2 - (k^2 - A)^2)/k^2,  B^2 = A^2 - 1,
    tau = i - n/k^2 (i = I2), curvature k.
Equations J' = 0:  jT' = k jN,  jN' = -k jT + tau jB,  jB' = -tau jN.
We solve the linear system for the coefficients at random rational parameters and report the
solution dimension (a nonzero solution would be such a conserved vector).
"""
import sympy as sp

k, kp = sp.symbols('k kp')


def test(Av, nv, iv, M):
    B2 = Av**2-1
    kpp = nv**2*(k**-3-k)
    kp2 = nv**2*(B2-(k**2-Av)**2)/k**2
    tau = iv-nv/k**2
    cs = []

    def lp(name):
        c = sp.symbols(f'{name}_0:{2*M+1}')
        cs.extend(c)
        return sum(c[j]*k**(j-M) for j in range(2*M+1))
    J = [lp('fT')+kp*lp('gT'), lp('fN')+kp*lp('gN'), lp('fB')+kp*lp('gB')]

    def d(e):
        e = sp.expand(e)
        de = sp.diff(e, k)*kp+sp.diff(e, kp)*kpp
        return reduce_(de)

    def reduce_(e):
        e = sp.expand(e)
        p = sp.Poly(e, kp)
        out = 0
        for (m,), cf in p.terms():
            out += cf*kp2**(m//2)*kp**(m % 2)
        return sp.expand(out)
    eqs = [d(J[0])-k*J[1], d(J[1])+k*J[0]-tau*J[2], d(J[2])+tau*J[1]]
    lin = []
    for e in eqs:
        e = reduce_(e)
        num = sp.numer(sp.together(e))
        p = sp.Poly(sp.expand(num), k, kp)
        lin.extend(p.coeffs())
    sol = sp.linsolve(lin, cs)
    (s,) = sol
    free = set().union(*[sp.sympify(v).free_symbols for v in s]) & set(cs)
    return len(free)


if __name__ == '__main__':
    for (Av, nv, iv) in [(sp.Rational(5, 3), sp.Rational(3, 7), sp.Rational(2, 5)),
                         (sp.Rational(7, 4), sp.Rational(5, 2), sp.Rational(-1, 3))]:
        for M in (2, 4, 6):
            print(f'A={Av} n={nv} I2={iv} degree bound M={M}: dimension of rational conserved vectors =',
                  test(Av, nv, iv, M))
    # control: the helix A=1 (k=1 constant) has the constant Darboux vector tau T + k B
    print('control at the helix limit: (jT, jN, jB) = (tau, 0, k) solves J\' = 0 with k\' = 0: ',
          'jN\' = -k*tau + tau*k = 0')
