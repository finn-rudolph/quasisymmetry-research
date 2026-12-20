"""Referee of M293. The cubic pair parts of N, A, B with shear, from X162's Cartesian disk.

X162's data() with plateau=False (j2 free, c03 free), then the transported cubic kernel (index one: a3,b3; index three:
c3,d3 in X162's names; X158's (a_1,b_1), (a_3,b_3)) added to beta_3. Its own pressure identities stay exact through
degree 4 because om_2 = j2 q acts on beta_3 only from degree 5 on. Then raw rows, reduced rows; the oscillator parts of
N, A, B are compared with X158 theorem.md (1):
   5 (dN, dA, dB) = (3 a_3 - a_1, b_1 - 9 b_3, 2p(a_1 + 9 a_3) + 4n(b_1 + 9 b_3)),
and checked for j2 (and every other profile, jet, k).
"""
import sys, time
t0 = time.time()
sys.path.insert(0, "swarm/X162")
import cartesian as X

orig = X.data


def data(top, plateau):
    S, beta, I, G, om = orig(top, False)
    g, u, v, q = X.g, X.u, X.v, X.q
    ker3 = q*(g['a3']*u + g['b3']*v) + g['c3']*(u**3 - 3*u*v*v) + g['d3']*(3*u*u*v - v**3)
    beta = dict(beta)
    beta[3] = beta[3] + ker3
    # transported: D ker3 + n R ker3 = 0
    assert X.red(X.D(ker3) + X.n*X.R(ker3)) == 0
    return S, beta, I, G, om


X.data = data
src = X.raw(4, plateau=False)
tab = X.reduced(src, width=6)
print("rows with j2 and cubic pair:", {s: len(f) for s, f in tab.items()}, "%.0f s" % (time.time() - t0), flush=True)
g = X.g
osc = ['a3', 'b3', 'c3', 'd3']
zero_osc = [X.zero if s in osc else g[s] for s in X.names]
expect = {'N': (3*g['c3'] - g['a3'])/5,
          'A': (g['b3'] - 9*g['d3'])/5,
          'B': (2*g['P0']*(g['a3'] + 9*g['c3']) + 4*X.n*(g['b3'] + 9*g['d3']))/5}
for s in "QCMNAB":
    f = tab[s]
    d = X.red(f - f.compose(*zero_osc))
    used = sorted({nm for nm, e in zip(X.names, d.degrees()) if e > 0})
    line = f"{s}: pair part {len(d)} terms, variables {used}"
    if s in expect:
        line += f" | minus X158 (1): {len(X.red(d - expect[s]))} terms"
    print(line, flush=True)
    if s in expect and X.red(d - expect[s]):
        print("   pair part:", str(d)[:400])
print("done %.0f s" % (time.time() - t0))
