"""Independent X186 check. Work in orthogonal coordinates with metric
diag(a^2,rho^2,ell^2). Use a formal azimuthal derivative D on linear fields.
All identities below are exact. No geometric data or lane imports.
"""
import sympy as sp


def verify(expr):
    value = sp.expand(expr)
    if value != 0:
        value = sp.cancel(value)
    if value != 0:
        raise AssertionError(value)


a, rho, b, A, t, z, k, q, D, C, dp = sp.symbols("a rho b A t z k q D C dp")
ell, L = 1 / (b*rho), A/b
omega, eta = L/rho**2, L**2/rho**2
g = -q-t
c, B0, delta = -ell, -1/rho**2, -1/b
alpha, beta = -eta*t, k-eta*z
J, pu, Q, f = beta*(1+eta), 2*eta*t, -(1+eta)/2, c*(1+eta)
H = rho*(g-eta*t)
chi, Ip = c*H, delta*B0
y, d, u, e, s, h, w, rh = sp.symbols("y d u e s h w rh")
sigma, xs, xxs = sp.symbols("sigma xs xxs")
ty, tu, xy, xd = sp.symbols("ty tu xy xd")
# Free coefficient derivatives except those forced by metric / profiles.
Tco = {rho: t*rho, b: g*b, A: 0, dp: 0, D: 0}
Xco = {rho: z*rho*ell, a: -ell*k*a, D: 0}
for name, data in (("T", Tco), ("X", Xco)):
    for sym in (a, b, A, t, z, k, q, C, dp):
        data.setdefault(sym, sp.Symbol(name+sym.name))


def derive(expr, data, prefix):
    result = 0
    for sym in expr.free_symbols:
        result += expr.diff(sym)*data.get(sym, sp.Symbol(prefix+sym.name))
    return sp.expand(result)


m = derive(omega, Xco, "X")-ell*k*omega
j_u = derive(L, Xco, "X")+ell*k*L
Xu = s+c*B0*D*d
# Coordinate Lie derivative using v's contravariant components.
Traw = Tco | {y: ty, d: e-omega*D*d, u: tu}
Xraw = Xco | {y: xy, d: xd, u: Xu}
coord = [lambda ex: a*derive(ex, Traw, "T"), lambda ex: D*ex,
         lambda ex: derive(ex, Xraw, "X")]
v = [(y-L*u)/a, u, d/ell]
metric = sp.diag(a**2, rho**2, ell**2)
jac = sp.Matrix(3, 3, lambda i, j: coord[j](v[i]))
strain = metric*jac+jac.T*metric
for i in range(3):
    strain[i, i] += sum(v[j]*coord[j](metric[i, i]) for j in (0, 2))
pvec = sp.Matrix([1/a, omega, 0])
system = list((strain+sigma*metric)*pvec+sp.Matrix([0, 0, h/b]))
system.append((metric.inv()*strain).trace()/2+sigma)
sol = sp.solve([sp.expand(eq) for eq in system], (ty, tu, xy, xd), dict=True)[0]
Py, Pu = sp.expand(sol[ty]+omega*D*y), sp.expand(sol[tu]+omega*D*u)
Xy, Xd = sp.expand(sol[xy]), sp.expand(sol[xd])
verify(Py-alpha*y-beta*d-A*chi*u-Q*sigma)
verify(Pu-B0*D*y+2*omega*(t*y+z*d)-pu*u+omega*sigma)
verify(Xy-c*e-delta*h+ell*k*y-ell*q*d-j_u*u)
verify(Xd-f*(D*u+sigma/2)+ell*((q+(1+eta)*t)*(y-L*u)+(1+eta)*z*d))
print("Metric divergence and strain solve -> all four rows (4)")

# Differentiate coefficients in the plane, using P as T on coefficients.
Pdata = Tco | {y: Py, d: e, u: Pu, e: 0, h: dp*sigma/b, sigma: -C*D*sigma}
Xdata = Xco | {y: Xy, d: Xd, u: Xu, s: (w-rh/A)/A, h: rh/A,
               sigma: xs, xs: xxs}


def P(ex):
    return derive(ex, Pdata, "T")


def X(ex):
    return derive(ex, Xdata, "X")


Pe = sp.expand((X(Py)-P(Xy)-ell*k*Py-m*D*y)/c)
Pdata[e] = Pe
Xe = sp.expand(P(Xd)+ell*k*e+m*D*d)
Xdata[e] = Xe
Ps = sp.expand(X(Pu)-P(Xu-s)-ell*k*Pu-m*D*u)
Pdata[s] = Ps
row = sp.expand(X(Pe)-P(Xe)-ell*k*Pe-m*D*e)
sources = {sigma: 0, xs: 0, xxs: 0}


def hom(ex):
    return ex.xreplace(sources)


def deg(ex, var):
    return sp.Poly(ex, var, domain="EX").degree()


def check_source(ex, leading, bound):
    tail = sp.expand(ex-hom(ex)-leading)
    verify(tail-sigma*tail.coeff(sigma))
    assert deg(tail, D) <= bound
    assert C not in tail.free_symbols


check_source(Pe, Q/c*xs, 0)
check_source(Xe, -f*(omega+C/2)*D*sigma, 0)
check_source(Ps, -omega*xs, 1)
gc = c**2*(1/rho**2+(omega+C)**2)
rest = sp.expand(row-hom(row)-Q/c*(xxs+gc*D**2*sigma))
verify(rest-rest.coeff(xs)*xs-rest.coeff(sigma)*sigma)
aff = [C, Tco[C], Xco[C]]
assert deg(rest.coeff(xs), D) <= 0 and rest.coeff(xs).free_symbols.isdisjoint(aff)
assert deg(rest.coeff(sigma), D) <= 1
assert sp.Poly(rest.coeff(sigma), *aff).total_degree() <= 1
verify(Pe.coeff(h)-H)
verify(Pe.coeff(s)-A*H)
verify(Pe.coeff(u).coeff(D)-J)
verify(row.coeff(s).coeff(D)-J)
assert deg(row.coeff(s), D) <= 1
print("All sources (15)-(16), remaining D and C degrees, H couplings and both J pivots")

# The transverse system uses Pe as a datum.
pe_datum = sp.Symbol("pe_datum")
Pdata[e] = pe_datum
XPe = sp.expand(P(Xe)+ell*k*pe_datum+m*D*e)
for ex, bounds in zip([Xy, Xd, Xe, XPe], [(0,0,0,0,-1), (0,0,1,-1,-1),
                                         (2,1,1,0,-1), (2,2,2,1,0)]):
    for sym, limit in zip([y,d,u,e,pe_datum], bounds):
        assert deg(sp.expand(ex).coeff(sym), D) <= limit
print("Transverse degrees in rotation section 2")

Pw = sp.expand(-m*D*h+A*(X(hom(Ps))-ell*k*hom(Ps)-m*D*s))
verify(Pw.coeff(w)-pu)
base = [y, d, u, e, s, h, w, rh]
weights = [0, 1, 1, 2, 3, 1, 5, 3]
lam = sp.Symbol("lam")
scale = {sym: lam**i*sym for sym, i in zip(base, weights)} | {D: lam**2}


def weighted(ex):
    obj = sp.expand(hom(ex).xreplace(scale))
    verify(hom(ex)-sum(hom(ex).coeff(sym)*sym for sym in base))
    return obj


transports = [Py, e, Pu, Pe, Ps, sp.Integer(0), Pw, -A*m*D*h]
scaled = [weighted(ex) for ex in transports]
M1 = {sym: obj.coeff(lam, i+1) for sym, obj, i in zip(base, scaled, weights)}
M0 = {sym: obj.coeff(lam, i) for sym, obj, i in zip(base, scaled, weights)}
for idx, obj in enumerate(scaled):
    assert deg(obj, lam) <= weights[idx]+1
    if idx < 6:
        assert obj.free_symbols.isdisjoint({w, rh})
for sym, expected in zip(base, [beta*d+A*chi*u, e, B0*y, J*u+A*chi*B0*d+A*H*s, 0,0,0,0]):
    verify(M1[sym]-expected)
row0 = weighted(row)
assert deg(row0, lam) == 5
lead = row0.coeff(lam, 5)
verify(lead-J*s-H*w)
verify(lead.xreplace(M1))
row1 = sp.expand(P(J)*s+P(H)*w+lead.xreplace(M0)+row0.coeff(lam,4).xreplace(M1))
Shat = q-t+eta*q/(1+eta)
fast = -4*(f*B0*Shat*(beta*d+A*chi*u)+m*(A*chi*B0*d+J*u))
verify(row1.xreplace({s:0, w:0, h:0, rh:0})-fast)
verify(row1.coeff(h)-J*Ip)
print("Scaled transport, closure, constraint weights, fast row and h pivot")
# Direct restriction to the leading nullspace, eliminating the slow s slot.
Delta = beta*J-A**2*chi**2*B0
null = {y:0, e:0, d:A**2*chi*H, u:-A*beta*H, s:Delta, rh:0, h:0, w:0}
for ex in M1.values():
    verify(ex.xreplace(null))
slow_times_JDelta = J*Delta*row1.coeff(w)-H*row1.xreplace(null)
verify(slow_times_JDelta-Delta*(J*P(H)-H*P(J)+A*m*H**2))
print("Slow coefficient after solving for s equals J I' times the claimed factor")
