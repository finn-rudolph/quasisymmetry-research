"""Independent verification with pressure and current: on a G = 0 axis (kappa^2 = A + B cos(2 nu s),
tau = I2 - nu/kappa^2) with the constants of g0_pressure_solve.py, the map x = x0 + sum_{n<=4} r^n V_n (V1..V3 with
f2, f3; V4 = V4^* from the recurrence) and beta = r beta1 + r^2 beta2 satisfy the MHS Boozer equations
  E1 = Dx.x_r - r beta S,  E2 = Dx.x_theta - I S,  E3 = Dx.x_s - G S,  E4 = x_r.(x_theta x x_s) - r S,
  E5 = D beta - G_psi - iota I_psi - p_psi S,      S = (G + iota I)/B^2,  D = d_s + iota d_theta,
to the orders E1 = O(r^4), E2 = O(r^5), E3 = O(r^5), E4 = O(r^5), E5 = O(r^3): formal quasisymmetry through third
order (P4 complete).  Negative control: pp changed by 1/10 gives E2 = O(r^4) only.
Direct substitution (sympy) and 50-digit evaluation; uses only the recurrence OUTPUT V_n."""
import sys
import sympy as sp, mpmath as mp
from flint import fmpq
from engine_p import EngineP
mp.mp.dps = 50
R = sp.Rational
s, r, th = sp.symbols('s r theta')

def constants(nu, A, I2):
    b02 = -(2*A**2*I2**2*nu**2 + 2*A*I2**2 - A*nu**2 - 2*I2**2*nu**2 + 4*I2*nu - 1)/4
    c = {'b11': 0, 'b02': b02, 'b20': b02 + R(1, 2),
         'pp': nu*(2*A**2*I2**2*nu - A*nu - 2*I2**2*nu + 4*I2)/2,
         'c30': (24*A**3*I2**4*nu + 18*A**3*I2**2*nu**3 - 24*A**2*I2**3*nu**2 - 24*A**2*I2**2*nu - 9*A**2*nu**3 - 24*A*I2**4*nu
                 - 18*A*I2**2*nu**3 + 36*A*I2*nu**2 + 14*A*nu + 24*I2**3*nu**2 - 24*I2**2*nu + 24*I2 + 6*nu**3)/(48*A*nu),
         'c12': (8*A**3*I2**4*nu + 6*A**3*I2**2*nu**3 - 8*A**2*I2**3*nu**2 - 8*A**2*I2**2*nu - 3*A**2*nu**3 - 8*A*I2**4*nu
                 - 6*A*I2**2*nu**3 + 12*A*I2*nu**2 + 2*A*nu + 8*I2**3*nu**2 - 8*I2**2*nu + 8*I2 + 2*nu**3)/(16*A*nu),
         'j2': -nu*(2*A*I2**2 - 1)/4,
         'I4': (4*A**3*I2**4*nu - 2*A**2*I2**3*nu**2 - 4*A**2*I2**2*nu - 4*A*I2**4*nu - 4*A*I2**3 + A*I2*nu**2 + A*nu
                + 2*I2**3*nu**2 - 4*I2**2*nu + 6*I2)/8,
         'c21': R(1, 7), 'c03': R(1, 7), 'I2': I2, 'nu': nu,
         'e40': R(1, 5), 'e31': R(-1, 3), 'e22': R(2, 7), 'e13': R(1, 9), 'e04': R(-2, 5), 'pp2': R(3, 11), 'j4': 0}
    return {k: sp.nsimplify(v) for k, v in c.items()}

def run(nu, A, I2, dpp=0):
    cs = constants(nu, A, I2)
    cs['pp'] = cs['pp'] + dpp
    E = EngineP()
    E.setB(); E.first_order(); E.level(2); E.level(3)
    V4 = E.reconstruct(4)
    zero = {('P%d' % i): fmpq(0) for i in range(E.kmax + 1)}
    zero.update({('T%d' % i): fmpq(0) for i in range(E.kmax + 1)})
    for k, v in cs.items():
        if k != 'nu':
            zero[k] = fmpq(int(v.p), int(v.q))
    Bc = sp.sqrt(A**2 - 1)
    kap = sp.sqrt(A + Bc * sp.cos(2 * nu * s)); tau = I2 - nu / kap**2
    loc = {'L': 1 / kap, 'k0': kap, 'k1': sp.diff(kap, s), 'nu': nu, 'nui': 1 / nu, 'u': sp.cos(th), 'v': sp.sin(th)}
    def tosym(p):
        p = E.red(p.subs(zero)); tot = 0
        for m, c in p.to_dict().items():
            term = R(int(c.p), int(c.q))
            for i, e in enumerate(m):
                if e:
                    term *= loc[E.names[i]] ** int(e)
            tot += term
        return tot
    Vs = {1: E.V[1], 2: E.V[2], 3: E.V[3], 4: V4}
    comp = [sum(r**n * tosym(Vs[n][i]) for n in (1, 2, 3, 4)) for i in range(3)]
    def d_s(W):
        return [sp.diff(W[0], s) - tau * W[1] + kap * W[2], sp.diff(W[1], s) + tau * W[0], sp.diff(W[2], s) - kap * W[0]]
    xs = d_s(comp); xs[2] = xs[2] + 1
    xr = [sp.diff(c, r) for c in comp]; xt = [sp.diff(c, th) for c in comp]
    u, v = sp.cos(th), sp.sin(th)
    b2 = cs['b20'] * u**2 + cs['b02'] * v**2
    b3 = cs['c30'] * u**3 + cs['c21'] * u**2 * v + cs['c12'] * u * v**2 + cs['c03'] * v**3
    b4 = cs['e40'] * u**4 + cs['e31'] * u**3 * v + cs['e22'] * u**2 * v**2 + cs['e13'] * u * v**3 + cs['e04'] * v**4
    Bm = 1 + r * u + r**2 * b2 + r**3 * b3 + r**4 * b4
    pp, pp2, j2, I4 = cs['pp'], cs['pp2'], cs['j2'], cs['I4']
    G2 = -pp / 2 - nu * I2
    GI4 = j2 * I2 / 2 - (pp / 4) * (R(3, 2) - cs['b20'] - cs['b02'] - pp / 2) - pp2 / 4
    G4 = GI4 - nu * I4 - j2 * I2
    Gp = 1 + G2 * r**2 + G4 * r**4; Ip = I2 * r**2 + I4 * r**4; io = nu + j2 * r**2
    Sg = (Gp + io * Ip) / Bm**2
    beta = r * (-2 * pp / nu) * v + r**2 * (pp / nu) * ((R(3, 4) - (cs['b20'] - cs['b02']) / 2) * 2 * u * v)
    Dx = [xs[i] + io * xt[i] for i in range(3)]
    dot = lambda a, b: sum(a[i] * b[i] for i in range(3))
    det = xr[0] * (xt[1] * xs[2] - xt[2] * xs[1]) - xr[1] * (xt[0] * xs[2] - xt[2] * xs[0]) + xr[2] * (xt[0] * xs[1] - xt[1] * xs[0])
    Gpsi = 2 * G2 + 4 * G4 * r**2; Ipsi = 2 * I2 + 4 * I4 * r**2; ppsi = pp + pp2 * r**2
    Es = {'E1': (dot(Dx, xr) - r * beta * Sg, 4), 'E2': (dot(Dx, xt) - Ip * Sg, 5), 'E3': (dot(Dx, xs) - Gp * Sg, 5),
          'E4': (det - r * Sg, 5), 'E5': (io * sp.diff(beta, th) - Gpsi - io * Ipsi - ppsi * Sg, 3)}
    out = []
    for k, (e, order) in Es.items():
        fn = sp.lambdify((r, th, s), e, 'mpmath')
        vals = []
        for rr in (mp.mpf(10)**-7, mp.mpf(10)**-8):
            vals.append(fn(rr, mp.mpf('0.7'), mp.mpf('0.4')) / rr**order)
        out.append('%s/r^%d: %s, %s' % (k, order, mp.nstr(vals[0], 5), mp.nstr(vals[1], 5)))
    return ' | '.join(out)

if __name__ == '__main__':
    nu, A = R(3, 7), R(5, 3)
    print('I2 = 0      :', run(nu, A, R(0)))
    print('I2 = 2/5    :', run(nu, A, R(2, 5)))
    print('I2 = 0, pp+1/10 (control):', run(nu, A, R(0), dpp=R(1, 10)))
