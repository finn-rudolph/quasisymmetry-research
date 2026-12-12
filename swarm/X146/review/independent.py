"""Referee checks over Q. No lane code or data imported.
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X146 -u swarm/X146/review/independent.py
"""
import sympy as sp


def zero(*exprs):
    for expr in exprs:
        residual = sp.cancel(expr)
        if residual != 0:
            raise AssertionError(residual)


def label():
    # Profiles at the real section, t = sn^2(tau | 1-m).
    p, q, m, t = sp.symbols('p q m t')
    quartic = lambda v: (1-v**2)*(1-m*v**2)
    lam = 1-(1-m)*t
    dp, dq = (1-t + m*j**2*t for j in (p, q))
    H = m*lam*(q-p)**2/(dp*dq)
    # N = D B. Along it dt/ds = 2*kappa*r*c*Lambda*A.
    # In N(H), the coefficient of h vanishes by the first identity.
    hp, hq, ht = (sp.diff(H, j) for j in (p, q, t))
    zero(hp/dq+hq/dp,
         quartic(p)*hp/dp+quartic(q)*hq/dq+2*lam*(p/dp+q/dq)*ht,
         (lam-H*t*(1-t))*dp*dq-lam*(1-t+m*p*q*t)**2)
    print('Squared label, independent metric weights and positive discriminant OK')


def separation():
    k, p, q, j = sp.symbols('k p q j')
    f = lambda v: (1-v**2)*(1-k**2*v**2)
    # d = x-y at fixed a=x+y. Compute d/d(d) of (p'+q')/(p+q).
    deriv = ((sp.diff(f(p),p)-sp.diff(f(q),q))*(p+q)/2 - f(p)+f(q))/(2*(p+q)**2)
    zero(2*deriv/(p+q)-k**2*(p-q))
    # At d=0 use q=1/(kp). No imaginary shifts in this reconstruction of Q.
    alpha, beta = (1-k)**2, (1+k)**2
    Q = beta*((1-k*p**2)/(1+k*p**2))**2
    cubic = lambda r: r*(r-alpha)*(beta-r)
    zero((k**2*(p-q)**2-f(p)*((1-1/(k*p**2))/(p+q))**2).subs(q,1/(k*p))-Q,
         sp.diff(Q,p)**2*f(p)/4-cubic(Q))
    # j = sn^2(tau | 1-m), z_tau=2i
    lam = 1-(1-k**2)*j
    Qz = lam/(j*(1-j))
    zero(-sp.diff(Qz,j)**2*j*(1-j)*lam-cubic(Qz),
         Qz.subs(j,1/(1+k))-beta, sp.diff(Qz,j).subs(j,1/(1+k)))
    print('Separation at fixed sum, rational Q, two cubic identities OK')


def jets():
    # Use the ambient derivation N = D B directly, without a field-line ansatz.
    # b,e are imaginary profiles and A the sum of the real parts.
    # a+i*j, g+i*l are physical profile derivatives. h1 = partial_zeta h.
    b, e, A, a, g, j, l, c, r, d, s, h, hu, hv, h1 = sp.symbols(
        'b e A a g j l c r d s h hu hv h1')
    U, V = b-h*e, e-h*b
    W = b*U+e*V+A**2
    # Directional derivative of each analytic profile uses U+iA, V+iA.
    # Leave higher derivatives arbitrary apart from reality on the section.
    table = {b:j*U+a*A, e:l*V+g*A, A:a*U+g*V-(j+l)*A,
             a:c*U-r*A, j:r*U+c*A, g:d*V-s*A, l:s*V+d*A,
             h:hu*U+hv*V+h1*A}
    table.update({x:sp.Symbol('N'+str(x)) for x in (c,r,d,s,hu,hv,h1)})
    N = lambda f: sum(sp.diff(f,var)*v for var,v in table.items())
    # At the section N=A partial_zeta, so real second profile derivatives
    # also have zero N derivative by Schwarz reflection.
    at = lambda f: f.subs({b:0,e:0,j:0,l:0,r:0,s:0,table[c]:0,table[d]:0})
    R = a*a+g*g-2*h*a*g
    NA, NW = N(A), N(W)
    W2 = N(NW)
    zero(at(NA),at(NW),at(N(NA))-A*(R-A*(c+d)),
         at(W2)-2*A**2*(2*R-A*(c+d)),at(N(W2))+20*A**3*h1*a*g)
    # Y=N/W. Use N zeta = A and the vanishing first derivatives.
    zero(at(N(NA))/A**6-at(W2)/A**7+(3*R-A*(c+d))/A**5)
    print('Ambient derivatives N A, N W through second and third orders and inverse time OK')


if __name__ == '__main__':
    print('sympy', sp.__version__)
    label()
    separation()
    jets()
    print('PASS')
