"""M44 corner: independent check of the corner equations by the Eulerian linearised MHS equations and the
linearised triple product (no closed-line coordinates, no strain formulation).

Given the series solution of corner.py through order 3 (w1 = -2/f, v0' = 4/f, w3, v2 = V2[f], f'''' = Phi),
build xi = (Vr c, xiphi s, Vz c), B1 = curl(xi x B0) = (B0.grad) xi - (xi.grad) B0, p1 = -xi.grad p0, and test
  (M)  J1 x B0 + J0 x B1 - grad p1 = 0            (three components)
  (W1) P {Q0,G0} - q {p0,G0} + g {p0,Q0} = 0      (m = 1 part of the linearised triple product; Q = |B|^2, G = B.grad Q)
as power series in r.  Orders that involve v4, w5 are reported as such (not tested)."""
import sympy as sp, pickle
from corner import build, smul, sadd, sscale, sshift, sD, sdr, RMAX

J, eqs, S = build()
D = J.D
f = S['f']; P1, P2, P3 = S['P']; A0, A1, A2 = S['A']; C0, C1, C2 = S['C']
v, w = S['v'], S['w']; psi = S['a']
fs = J.syms['f']
d3 = pickle.load(open('ord3.pkl', 'rb'))
Phi, V2 = sp.sympify(d3['Phi']), sp.sympify(d3['V2'])
loc = {str(s): s for name in J.syms for s in J.syms[name]}
loc.update({'A1': A1, 'C1': C1, 'P1': P1})
Phi = sp.sympify(str(Phi), locals=loc); V2 = sp.sympify(str(V2), locals=loc)
f0, f1, f2, f3, f4 = fs[:5]


def dz(a):
    return sD(J, a)


def cyl_ops():
    pass


Br = sscale(sshift(dz(psi), -1), -1)
Bz = sshift(sdr(psi), -1)
Vr = dict(v); Vz = dict(w)
xiphi = sadd(sscale({k: (k + 1) * val for k, val in Vr.items()}, -1), sscale(sshift(dz(Vz), 1), -1))
# fields with phi-dependence: components are series; xi = (Vr c, xiphi s, Vz c)
# (B0.grad) xi: B0 = (Br, 0, Bz): r: Br dr Vr + Bz dz Vr ; phi: Br dr xiphi + Bz dz xiphi ; z: Br dr Vz + Bz dz Vz
# (xi.grad) B0 in cylindrical: r: Vr dr Br + Vz dz Br (c) ; phi: xiphi * Br / r (s) ; z: Vr dr Bz + Vz dz Bz (c)
br = sadd(smul(Br, sdr(Vr)), smul(Bz, dz(Vr)), sscale(sadd(smul(Vr, sdr(Br)), smul(Vz, dz(Br))), -1))
bphi = sadd(smul(Br, sdr(xiphi)), smul(Bz, dz(xiphi)), sscale(smul(xiphi, sshift(Br, -1)), -1))
bz = sadd(smul(Br, sdr(Vz)), smul(Bz, dz(Vz)), sscale(sadd(smul(Vr, sdr(Bz)), smul(Vz, dz(Bz))), -1))
# p0 = p(psi), p' = P1 + P2 psi ; P = -(Vr dr psi + Vz dz psi) p'(psi)
pp = sadd({0: P1}, sscale(psi, P2))
Pm = sscale(smul(pp, sadd(smul(Vr, sdr(psi)), smul(Vz, dz(psi)))), -1)
# div B1 = (r br)_r / r + bphi / r + bz_z
div = sadd(sshift(sdr(sshift(br, 1)), -1), sshift(bphi, -1), dz(bz))
# J1: j_r (s) = -bz/r - dz bphi ; j_phi (c) = dz br - dr bz ; j_z (s) = ((r bphi)_r + br)/r
jr = sadd(sscale(sshift(bz, -1), -1), sscale(dz(bphi), -1))
jphi = sadd(dz(br), sscale(sdr(bz), -1))
jz = sshift(sadd(sdr(sshift(bphi, 1)), br), -1)
J0 = sshift(pp, 1)        # J0phi = r p'(psi)
# force: r: jphi Bz + J0 bz - dr P ; z: -jphi Br - J0 br - dz P ; phi: jz Br - jr Bz + P/r
Fr = sadd(smul(jphi, Bz), smul(J0, bz), sscale(sdr(Pm), -1))
Fz = sadd(sscale(smul(jphi, Br), -1), sscale(smul(J0, br), -1), sscale(dz(Pm), -1))
Fp = sadd(smul(jz, Br), sscale(smul(jr, Bz), -1), sshift(Pm, -1))
# triple product
Q0 = sadd(smul(Br, Br), smul(Bz, Bz))
G0 = sadd(smul(Br, sdr(Q0)), smul(Bz, dz(Q0)))
q = sscale(sadd(smul(Br, br), smul(Bz, bz)), 2)
g = sadd(smul(br, sdr(Q0)), smul(bz, dz(Q0)), smul(Br, sdr(q)), smul(Bz, dz(q)))
p0r = smul(pp, sdr(psi)); p0z = smul(pp, dz(psi))


def brk(ar, az, cr, cz):
    return sadd(smul(ar, cz), sscale(smul(az, cr), -1))


W1 = sadd(smul(Pm, brk(sdr(Q0), dz(Q0), sdr(G0), dz(G0))), sscale(smul(q, brk(p0r, p0z, sdr(G0), dz(G0))), -1),
          smul(g, brk(p0r, p0z, sdr(Q0), dz(Q0))))
# substitute the solution
sub0 = {A0: 1 / sp.sqrt(2), C0: -2 / sp.sqrt(2)}
rep = {}
e = -2 / f
for s in J.syms['w1'][:10]:
    rep[s] = e; e = D(e)
e = 4 / f
for s in J.syms['v0'][1:10]:
    rep[s] = e; e = D(e)
w3s, v2s = J.syms['w3'], J.syms['v2']
E = {k: sp.expand(sp.expand(val.subs(sub0)).subs(rep)) for k, val in eqs.items()}
w3 = sp.expand(sp.solve(E['ir2'], w3s[0])[0])
repw3 = {}
e = w3
for k in range(6):
    repw3[w3s[k]] = e; e = D(e)


def DP(h):
    return sp.cancel(sp.diff(h, f0) * f1 + sp.diff(h, f1) * f2 + sp.diff(h, f2) * f3 + sp.diff(h, f3) * Phi)


fj = {}; cur = Phi
for k in range(4, 9):
    fj[fs[k]] = cur; cur = DP(cur)
v2j = {}; cur = V2
for k in range(0, 7):
    v2j[v2s[k]] = cur; cur = DP(cur)
high = set(J.syms['v4']) | set(J.syms['w5'])


def test(name, ser, kmax):
    for k in sorted(ser):
        if k > kmax:
            break
        e = sp.expand(ser[k])
        if e == 0:
            print(f'  {name} r^{k}: 0 identically'); continue
        e = sp.expand(sp.expand(e.subs(rep)).subs(repw3))
        if e.free_symbols & high:
            print(f'  {name} r^{k}: involves v4/w5 (not tested)'); continue
        e1 = sp.cancel(e.subs(v2j).subs(fj))
        # also without imposing f'''' = Phi and v2 = V2 (to see what the order needs)
        print(f'  {name} r^{k}: residual with solution inserted = {sp.factor(e1) if e1 != 0 else 0}')


print('div B1:'); test('div', div, 5)
print('force r:'); test('Fr', Fr, 4)
print('force z:'); test('Fz', Fz, 5)
print('force phi:'); test('Fphi', Fp, 4)
print('linearised triple product:'); test('W1', W1, 6)
