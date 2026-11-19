"""M44 corner, order 3: eliminate w3, v2 and get the condition on the base (f = sqrt(B0), P1) at order r^3.
Normalisation: alpha = sqrt(2) A0 = 1 (the problem is linear in (V, A, C)); tilt and translation removed (tau = 0)."""
import sympy as sp, pickle, time
from corner import build

J, eqs, S = build()
D = J.D
f = S['f']; P1, P2, P3 = S['P']; A0, A1, A2 = S['A']; C0, C1, C2 = S['C']
v, w = S['v'], S['w']
fs = J.syms['f']
al = sp.Integer(1)
sub0 = {A0: al / sp.sqrt(2), C0: -2 * al / sp.sqrt(2)}
w1 = -2 * al / f
v01 = 4 * al / f
# jets of w1, v0_1
rep = {}
e = w1
for k, s in enumerate(J.syms['w1']):
    rep[s] = e
    e = D(e)
    if k > 6:
        break
e = v01
for k, s in enumerate(J.syms['v0'][1:]):
    rep[s] = e
    e = D(e)
    if k > 6:
        break


def red(e):
    return sp.expand(sp.expand(e.subs(sub0)).subs(rep))


E = {k: red(val) for k, val in eqs.items()}
assert E['ir0'] == 0 and E['iz1'] == 0 and E['ip0'] == 0, (E['ir0'], E['iz1'], E['ip0'])
print('order 0 solved: w1 = -2/f, v0\' = 4/f, C0 = -2 A0, A0 = 1/sqrt(2)')
# order 1: w3 from ir2
w3s = J.syms['w3']; v2s = J.syms['v2']
sol_w3 = sp.solve(E['ir2'], w3s[0])
assert len(sol_w3) == 1
w3 = sp.expand(sol_w3[0])
print('w3 =', sp.factor(w3))
repw3 = {}
e = w3
for k in range(4):
    repw3[w3s[k]] = e
    e = D(e)
iz3 = sp.expand(E['iz3'].subs(repw3))
ip2 = sp.expand(E['ip2'].subs(repw3))
print('iz3 symbols:', sorted(map(str, iz3.free_symbols)))
print('ip2 symbols:', sorted(map(str, ip2.free_symbols)))
# E2: v2'' from iz3
sol_v22 = sp.solve(iz3, v2s[2])
assert len(sol_v22) == 1
v22 = sp.together(sol_v22[0])
print('E2: v2\'\' =', sp.collect(sp.expand(v22), [v2s[0], v2s[1]]))
print('C3 (ip2) =', sp.collect(sp.expand(ip2 * f), [v2s[0], v2s[1]]))
pickle.dump(dict(w3=sp.srepr(w3), v22=sp.srepr(v22), ip2=sp.srepr(ip2)), open('swarm/M44/corner/ord3.pkl', 'wb'))
