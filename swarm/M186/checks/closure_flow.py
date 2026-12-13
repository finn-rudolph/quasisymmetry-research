"""M186 check 1b: is the closing integral I = int (K - P x/2) dx / sqrt(c) constant along the
normalized profile ODEs (shells.md: 'I' = 0 even off closure')?  mpmath, 40 digits.
Also e(psi), Theta(psi) along the flow: dTheta/dpsi != 0."""
import mpmath as mp
mp.mp.dps = 40
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def rhs(t, y):
    K, P, a = y
    den = -2*K + P*a
    return [P*(-6*K**2 + 3*K*P*a - 2)/(2*den), mp.mpf(3)/2*P**2, (4*K**2 - 8*K*P*a + 3*P**2*a**2 - 4)/den]
def roots(K, P, a):
    r = mp.polyroots([-(P**2)/4, K*P, 1 - K**2, -a], maxsteps=500, extraprec=400)
    return sorted(mp.re(z) for z in r), max(abs(mp.im(z)) for z in r)
def Iint(K, P, a):
    r, im = roots(K, P, a)
    xm, xp = r[1], r[2]
    X = lambda s: (xm + xp)/2 - (xp - xm)/2*mp.cos(s)
    # c = (P^2/4)(x - r0)(x - xm)(xp - x); dx/sqrt((x-xm)(xp-x)) = ds
    return mp.quad(lambda s: (K - P*X(s)/2)/((P/2)*mp.sqrt(X(s) - r[0])), [0, mp.pi])
def Theta(K, P, a):
    r, im = roots(K, P, a)
    xm, xp = r[1], r[2]
    X = lambda s: (xm + xp)/2 - (xp - xm)/2*mp.cos(s)
    return mp.sqrt(a)*mp.quad(lambda s: 1/(X(s)*(P/2)*mp.sqrt(X(s) - r[0])), [0, mp.pi])
def avg(fun, e_, v_):
    w = lambda t: (1 + e_*mp.cos(t) + v_)**(-0.5)
    return mp.quad(lambda t: fun(t)*w(t), [0, mp.pi])/mp.quad(w, [0, mp.pi])
def start(e_, voff=0):
    v_ = mp.findroot(lambda v: v + 2*e_*avg(mp.cos, e_, v), e_, tol=mp.mpf(10)**-36) + voff
    L = (e_**2 + v_ + v_**2/4)**(-0.5)
    return [L*(1 - v_/2), 2*L, L**2*v_*(1 - e_**2)]
for label, y0 in [("closed, e=1/2", start(mp.mpf(1)/2)), ("closed, e=1/5", start(mp.mpf(1)/5)),
                  ("NOT closed, e=1/2, v shifted by 0.05", start(mp.mpf(1)/2, mp.mpf(1)/20))]:
    say(label, ": (K,P,a) =", [mp.nstr(t, 12) for t in y0])
    sol = mp.odefun(rhs, 0, y0, tol=mp.mpf(10)**-34)
    I0 = Iint(*y0); T0 = Theta(*y0)
    say("   psi = 0      I = %s   Theta = %s" % (mp.nstr(I0, 15), mp.nstr(T0, 15)))
    for h in [mp.mpf(1)/1000, mp.mpf(1)/100, mp.mpf(1)/20]:
        y = sol(h); r, im = roots(*y)
        say("   psi = %s  I - I(0) = %s   Theta - Theta(0) = %s   (Theta-Theta0)/psi = %s  roots real to %s"
            % (mp.nstr(h, 3), mp.nstr(Iint(*y) - I0, 5), mp.nstr(Theta(*y) - T0, 8), mp.nstr((Theta(*y) - T0)/h, 8), mp.nstr(im, 2)))
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
