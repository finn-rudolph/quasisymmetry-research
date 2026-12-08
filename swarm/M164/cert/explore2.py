"""M164 Part 1 exploration: branch 1 (u = r v) univariate gcds; branch 2 (u = r v + a, a != 0) plane polynomials."""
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
def N(A, B):
    return al * B * B - be * A * B + ga * A * A
t0 = time.time()
# branch 1: u = r v
sub1 = lambda p: p.compose(r * v, v, z, r)
w = v**2 - 4*r*v + 2*(r**2 + 1)
g = None
for k in ["W30", "W31", "H41", "H40", "H42", "H43", "H44"]:
    A, B = AB[k]; A1, B1 = sub1(A), sub1(B)
    n1 = sub1(N(A, B))
    print("branch1", k, "A1 zero?", A1 == 0, "N1 zero?", n1 == 0, "deg_v N1", n1.degrees()[1] if n1 != 0 else None, flush=True)
    if n1 != 0:
        g = n1 if g is None else g.gcd(n1)
        print("   running gcd:", g.factor(), flush=True)
print("t", round(time.time() - t0, 1))
