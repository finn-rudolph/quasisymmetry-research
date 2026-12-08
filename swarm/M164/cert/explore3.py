"""M164 Part 1 exploration: branch 2 (a = u - r v != 0).  W31 = (vr-u) * L31 mod H30; plane polynomials in (a, v)."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT + "/swarm/M164/cert")
from polyparse import parse, CTX
import flint
u, v, z, r = CTX.gens()
L = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
P = {k: parse(s) for k, s in L}
ZERO = CTX.from_dict({})
def zco(p):
    d = {}
    for e, c in p.terms():
        d.setdefault(e[2], {})[(e[0], e[1], 0, e[3])] = c
    return {k: CTX.from_dict(t) for k, t in d.items()}
H = zco(P["H30"]); al, be, ga = H[2], H.get(1, ZERO), H.get(0, ZERO)
def red(p):
    co = zco(p); deg = max(co); cs = [co.get(k, ZERO) for k in range(deg + 1)]
    while len(cs) > 2:
        top = cs.pop(); m = len(cs); cs = [x * al for x in cs]
        cs[m - 1] -= top * be; cs[m - 2] -= top * ga
    return cs[1], cs[0]
AB = {k: red(P[k]) for k in P if k != "H30"}
fac = (r**2 - 1)**3 * (v*r - u)
A31, B31 = AB["W31"]; A31, B31 = A31 / fac, B31 / fac
print("A31' =", A31)
print("B31' deg", B31.degrees(), "terms", len(B31))
N = lambda A, B: al * B * B - be * A * B + ga * A * A
M = lambda A1, B1, A2, B2: A1 * B2 - A2 * B1
Phi = {"N31": N(A31, B31), "M31_30": M(A31, B31, *AB["W30"]), "M31_41": M(A31, B31, *AB["H41"]),
       "N30": N(*AB["W30"]), "N41": N(*AB["H41"]), "M30_41": M(*AB["W30"], *AB["H41"])}
# coordinates (a, v): u = r v + a ; reuse the slot of u for a
sub = lambda p: p.compose(r*v + u, v, z, r)
for k in list(Phi):
    q = sub(Phi[k]); c = q.term_content() if hasattr(q, "term_content") else None
    Phi[k] = q
    print(k, "degrees (a,v,z,r)", q.degrees(), "total", q.total_degree(), "terms", len(q), flush=True)
mode = sys.argv[1] if len(sys.argv) > 1 else "spec"
if mode == "spec":
    r0 = flint.fmpq(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
    for k in Phi:
        Phi[k] = Phi[k].subs({"r": r0})
    t0 = time.time()
    R = {}
    for (i, j) in [("N31", "M31_30"), ("N31", "M31_41"), ("M31_30", "M31_41"), ("N31", "N30")]:
        R[(i, j)] = Phi[i].resultant(Phi[j], "v")
        f = R[(i, j)]
        print("Res_v", i, j, "at r =", r0, "a-degree", f.degrees()[0], "t", round(time.time() - t0, 1), flush=True)
    g = None
    for k, f in R.items():
        if f == 0:
            print("zero resultant", k); continue
        g = f if g is None else g.gcd(f)
        fg = g.factor()
        print("running gcd after", k, ":", [(str(x) if len(x) < 6 else ("deg", x.degrees()), m) for x, m in fg[1]], flush=True)
if mode == "gen":
    t0 = time.time()
    R = {}
    for (i, j) in [("N31", "M31_30"), ("N31", "N30"), ("M31_30", "N30"), ("N31", "M31_41")]:
        R[(i, j)] = Phi[i].resultant(Phi[j], "v")
        f = R[(i, j)]
        print("Res_v", i, j, "degrees", f.degrees(), "terms", len(f), "t", round(time.time() - t0, 1), flush=True)
    keys = list(R)
    for x in range(len(keys)):
        for y in range(x + 1, len(keys)):
            g = R[keys[x]].gcd(R[keys[y]])
            print("gcd", keys[x], keys[y], "a-degree", g.degrees()[0], "r-degree", g.degrees()[3], flush=True)
