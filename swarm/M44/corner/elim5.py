"""M44 corner, orders 3 and 5: eliminate the displacement and get the conditions on the base profile f = sqrt(B0).
Normalisation: sqrt(2) A0 = 1, tilt = translation = 0.
Order 3:  C3 gives v2' ; E2 then gives v2 = V2[f..f'''] ; consistency = 4th-order ODE  f'''' = Phi(f, f', f'', f''').
Order 5:  C5 gives v4' ; E4 gives v4 ; consistency = relation R(f, f', f'', f'''; constants) = 0 on solutions of Phi.
Writes ord5.pkl (srepr of Phi, V2, R numerator)."""
import sympy as sp, pickle, time, sys
from corner import build

t0 = time.time()
J, eqs, S = build()
D = J.D
f = S['f']; P1, P2, P3 = S['P']; A0, A1, A2 = S['A']; C0, C1, C2 = S['C']
v, w = S['v'], S['w']
fs = J.syms['f']
sub0 = {A0: 1 / sp.sqrt(2), C0: -2 / sp.sqrt(2)}
rep = {}
e = -2 / f
for k, s in enumerate(J.syms['w1'][:9]):
    rep[s] = e; e = D(e)
e = 4 / f
for k, s in enumerate(J.syms['v0'][1:9]):
    rep[s] = e; e = D(e)


def red(e):
    return sp.expand(sp.expand(e.subs(sub0)).subs(rep))


E = {k: red(val) for k, val in eqs.items()}
w3s, v2s, w5s, v4s = J.syms['w3'], J.syms['v2'], J.syms['w5'], J.syms['v4']
# ---- order 3
w3 = sp.expand(sp.solve(E['ir2'], w3s[0])[0])
repw3 = {}
e = w3
for k in range(5):
    repw3[w3s[k]] = e; e = D(e)
iz3 = sp.expand(E['iz3'].subs(repw3))
ip2 = sp.expand(E['ip2'].subs(repw3))
v21 = sp.expand(sp.solve(ip2, v2s[1])[0])            # C3: v2' = lin(v2) + src
# E2 with v2' and v2'' (= D(v21) with v2_1 -> v21) substituted: linear in v2
v22 = sp.expand(D(v21).subs(v2s[1], v21))
e2 = sp.expand(iz3.subs(v2s[2], v22).subs(v2s[1], v21))
V2 = sp.cancel(sp.solve(e2, v2s[0])[0])
print('V2 found; jets:', sorted(map(str, V2.free_symbols)), 'time', round(time.time() - t0, 1), flush=True)
num, den = sp.fraction(V2)
print('V2 denominator:', sp.factor(den), flush=True)
# consistency: D(V2) = v21(V2)
cons = sp.cancel(D(V2) - v21.subs(v2s[0], V2))
cn, cd = sp.fraction(cons)
cn = sp.expand(cn)
print('consistency numerator: degree in f_4:', sp.degree(cn, fs[4]), 'terms', len(sp.Add.make_args(cn)), flush=True)
Phi = sp.cancel(sp.solve(cn, fs[4])[0])
pn, pd = sp.fraction(Phi)
print('Phi denominator:', sp.factor(pd))
print('Phi numerator terms:', len(sp.Add.make_args(sp.expand(pn))), flush=True)
pickle.dump(dict(Phi=sp.srepr(Phi), V2=sp.srepr(V2), v21=sp.srepr(v21)), open('ord3.pkl', 'wb'))
print('C3tilde: f\'\'\'\' = Phi, with Phi numerator =', sp.collect(sp.expand(pn), [A1, C1, P1]))

# ---- order 5
if len(sys.argv) > 1 and sys.argv[1] == '3':
    sys.exit(0)
f0, f1, f2, f3, f4 = fs[:5]


def DP(h):
    """total derivative on functions of (f, f', f'', f''') modulo f'''' = Phi."""
    return sp.cancel(sp.diff(h, f0) * f1 + sp.diff(h, f1) * f2 + sp.diff(h, f2) * f3 + sp.diff(h, f3) * Phi)


# jets of f beyond f''' reduced: f_4 = Phi, f_5 = DP(Phi), ...
fj = {f4: Phi}
cur = Phi
for k in range(5, 8):
    cur = DP(cur)
    fj[fs[k]] = cur
    print(f'f_{k} reduced, time', round(time.time() - t0, 1), flush=True)
# jets of v2 = V2
v2j = {v2s[0]: V2}
cur = V2
for k in range(1, 5):
    cur = DP(cur)
    v2j[v2s[k]] = cur
print('v2 jets reduced, time', round(time.time() - t0, 1), flush=True)
# w3 jets in terms of v2 jets (symbolic), then substituted
w5 = sp.expand(sp.solve(sp.expand(E['ir4'].subs(repw3)), w5s[0])[0])
repw5 = {}
e = w5
for k in range(3):
    repw5[w5s[k]] = e; e = D(e)
iz5 = sp.expand(sp.expand(E['iz5'].subs(repw5)).subs(repw3))
ip4 = sp.expand(sp.expand(E['ip4'].subs(repw5)).subs(repw3))
print('iz5 symbols:', sorted(map(str, iz5.free_symbols)))
print('ip4 symbols:', sorted(map(str, ip4.free_symbols)), flush=True)
# C5: v4' = lin(v4) + src (src contains v2 jets and f jets up to ?)
v41 = sp.expand(sp.solve(ip4, v4s[1])[0])
print('C5: v4\' = ', sp.collect(v41, [v4s[0]], evaluate=False).get(v4s[0], 0), '* v4 + src; src symbols',
      sorted(map(str, v41.free_symbols)), flush=True)
v42 = sp.expand(D(v41).subs(v4s[1], v41))
e4 = sp.expand(iz5.subs(v4s[2], v42).subs(v4s[1], v41))
co = sp.collect(e4, [v4s[0]], evaluate=False)
c1 = sp.expand(co.get(v4s[0], 0)); c0 = sp.expand(co.get(sp.Integer(1), 0))
print('E4 reduced: coefficient of v4 =', sp.factor(c1), '; rest has', len(sp.Add.make_args(c0)), 'terms, symbols',
      sorted(map(str, c0.free_symbols)), flush=True)
pickle.dump(dict(v41=sp.srepr(v41), c1=sp.srepr(c1), c0=sp.srepr(c0)), open('ord5_raw.pkl', 'wb'))

# ---- reduce everything to (f, f', f'', f''') and constants
allrep = dict(fj); allrep.update(v2j)


def reduce_jets(e):
    e = e.subs({k: val for k, val in allrep.items()})
    return sp.cancel(e)


c0r = reduce_jets(c0); c1r = reduce_jets(c1)
V4 = sp.cancel(-c0r / c1r)
print('V4 reduced, time', round(time.time() - t0, 1), flush=True)
src = sp.expand(v41 - 3 * f1 / f0 * v4s[0])
assert v4s[0] not in src.free_symbols
srcr = reduce_jets(src)
print('src reduced, time', round(time.time() - t0, 1), flush=True)
R = sp.cancel(DP(V4) - 3 * f1 / f0 * V4 - srcr)
Rn, Rd = sp.fraction(R)
Rn = sp.factor(Rn)
print('R computed, time', round(time.time() - t0, 1), flush=True)
print('R denominator:', sp.factor(Rd))
print('R numerator factors:')
for fac, mult in sp.factor_list(Rn)[1]:
    fe = sp.expand(fac)
    print('  mult', mult, 'terms', len(sp.Add.make_args(fe)), 'symbols', sorted(map(str, fe.free_symbols)),
          'total degree in jets', sp.Poly(fe, f0, f1, f2, f3).total_degree())
pickle.dump(dict(Rn=sp.srepr(Rn), Rd=sp.srepr(Rd), V4=sp.srepr(V4)), open('ord5.pkl', 'wb'))
