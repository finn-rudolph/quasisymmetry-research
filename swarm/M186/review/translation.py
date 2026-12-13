"""Exact checks of the two six-column coefficients and axial translation.
No lane imports. Run through swarm/sw run M186 from the root.
"""
from flint import fmpq_series as Series, fmpq as Q, fmpq_mat as Mat, ctx

ctx.cap = 10  # the longest path differentiates four times

def check(r0, g0, alpha, pressure):
    # psi = Z + alpha*r^2/2 - pressure*r^4/8. Cylindrical B = (1/r,A/r,-f/r).
    A = 1
    r = Series([r0,1])
    f = alpha*r - pressure*r**3/2
    assert not (f.derivative()-f/r+r*r*pressure)
    G = g0*((1+f*f)/(g0*g0)).sqrt()
    T = lambda v: v.derivative()/G
    X = lambda v: f*v.derivative()/G**2
    b, k, q, z, t = G/r, -f.derivative()/G**3, -f*f.derivative()/G**3, f/(r*G), 1/(r*G)
    L, om, eta = A/b, A/(r*G), A*A/G**2
    Ip, c, B0 = 1/(r*G), -1/G, -1/r**2
    m = X(om)-k*om/G
    j = X(L)+k*L/G
    fp = c*(1+eta)
    pu = 2*eta*t
    Vu = B0*j-2*om*z*fp-m
    Cd = c*B0*(pu-2*(q-t))
    H = r*(T(b)/b-eta*t)
    chi, beta = c*H, k-eta*z
    J = beta*(1+eta)
    Delta = beta*J-A*A*chi**2*B0
    fs = H/J
    ds = A*A*chi*H/Delta
    us = -A*beta*H/Delta
    # Four successive observation rows on the kernel of the principal
    # matrix. The normalized derivative here is r*d/dr.
    a = (pu+Cd*ds+Vu*us)/Ip
    bslow = A*(Vu*(1+c*B0*ds)+Cd*fp*us-m)/Ip
    p, mu = pu/Ip, A*m/Ip
    assert not (a-p+fs*(mu+bslow))
    at = lambda x: x[0] if isinstance(x,Series) else Q(x)
    row = [Series([1]),fs,Series([]),Series([])]
    obs = []
    for i in range(4):
        obs.append(list(map(at,row)))
        if i < 3:
            u,v,h,l = row
            row = [r*u.derivative()+a*u+bslow*v, r*v.derivative()+p*v,
                   r*h.derivative()+u-mu*l, r*l.derivative()+v]
    dslow = -Mat(obs).det()
    # With the same column ordering, compare the two fast rows.
    matrix = lambda rows: Mat([list(map(at,row)) for row in rows])
    Mf = matrix([[0,beta,A*chi,0],[0,0,0,1],[B0,0,0,0],[0,A*chi*B0,J,0]])
    cy = -T(fp*B0)-(T(fp)+fp*pu)*B0
    ce = -4*m-Vu
    red = matrix([[0,J*Cd,J*Vu,0]]) + matrix([[cy,0,0,ce]])*Mf
    full = red + matrix([[0,H*A*Vu*c*B0,H*A*Cd*fp,0]])
    def det6(w):
        rows = []
        for i in range(4):
            w = w*Mf
            rows.append(w.entries())
        return at(J**2*Ip)*Mat(rows).det()
    a16, red16 = det6(full), det6(red)
    a21abs = abs(a16*Mf.det()**2*at(J**2*Ip**5)*dslow)
    print('alpha =',alpha,' A =',A,' pprime =',pressure,' rho =',r0)
    print('H =',at(H),' beta =',at(beta),' Shat =',at(q-t+eta*q/(1+eta)))
    print('slow factor =',dslow,' |a21| =',a21abs)
    print('a16 full =',a16,' reduced =',red16,' reduced/full =',red16/a16)
    return dslow, a21abs, red16/a16

d, a21, ratio = check(Q(3,4),Q(5,4),1,0)
assert d == 0 and a21 == 0 and abs(ratio) != 1
d, a21, ratio = check(Q(1),Q(1),Q(-1,2),-1)
assert d and a21
