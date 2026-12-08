"""M164 Part 1: an elimination certificate of (G) without a census (engine: python-flint, exact over Q).

(G): over an algebraic closure K of C(r), r transcendental, the common zeros of X84's eight cleared limiting rows
are exactly the two points of the conic (1): u = r v, z = (4r^2+2) v - 2r(r^2+1), w(v) = v^2 - 4rv + 2(r^2+1) = 0.

Only the four rows H30, W30, W31, H41 are used, so the same certificate serves the eight-row set (X84) and M160's set
without H40.  Steps (each checked here by exact expansion; numbering as in swarm/M164/G_proof.md):

 0. the rows: census8.txt (sha256 pinned); with --x84 they are also regenerated from X84's own generator
    (swarm/X84/position_samples.inputs) and compared term by term.
 1. the conic lies on all eight rows (substitution, remainder 0 modulo w).
 2. H30 = alpha z^2 + beta z + gamma with alpha = -16/3 (r^2-1)^2.  Division in z:
       alpha W30 = q30 H30 + Q30,  alpha W31 = q31 H30 + Q31,  alpha^2 H41 = q41 H30 + Q41,  Q = A z + B,
    and Q31 = (r^2-1)^3 (r v - u) L31 with L31 = A' z + B', A' linear in u, v.
 3. For L = A z + B: N(A,B) := alpha B^2 - beta A B + gamma A^2 = A^2 H30 - L (alpha L - 2 alpha B + beta A)
    (so N lies in the ideal of H30 and L), and M31_41 := A' B41 - A41 B' = A' Q41 - A41 L31.
 4. Branch u = r v:  n30 = N(A30,B30)|_{u=rv}, n41 = N(A41,B41)|_{u=rv} are divisible by w; the quotients are
    coprime over Q(r); A30|_{u=rv} is not divisible by w.
 5. Branch L31 = 0: in coordinates (a, v), u = r v + a, the resultants
       RA = Res_v(N31, N30),  RB = Res_v(N31, M31_41),   N31 = N(A',B'), N30 = N(A30,B30)
    are nonzero and coprime over Q(r) (generic gcd; and at r0 = 5, where lc_a(RA) does not vanish, the specialized
    polynomials are coprime over Q).
Writes the plane polynomials of step 5 to swarm/M164/cert/phi.txt (for the Singular and sympy re-checks) and RA, RB to
scratch/M164/ (sha256 printed).  Usage: G_cert.py [--x84]"""
import os, sys, hashlib, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT + "/swarm/M164/cert")
from polyparse import parse, CTX
import flint

SHA = "1564fa6902d726986ae6a369c1036d2f8b629d2bdbb633887f40003a987b907d"
CENSUS = ROOT + "/swarm/M164/brief/census8.txt"
t0 = time.time()
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        fails.append(name)

# 0. the rows
raw = open(CENSUS, "rb").read()
check("0 census8.txt sha256 " + SHA[:12], hashlib.sha256(raw).hexdigest() == SHA)
P = {k: parse(s) for k, s in (l.split(" ", 1) for l in raw.decode().splitlines())}
check("0 eight rows, degrees 7,10,8,13,13,13,13,11",
      [int(P[k].total_degree()) for k in ("H30", "W30", "W31", "H40", "H41", "H42", "H43", "H44")]
      == [7, 10, 8, 13, 13, 13, 13, 11])
if "--x84" in sys.argv:
    sys.path.insert(0, ROOT + "/swarm/X84")
    import position_samples as PS
    pp = PS.inputs()          # X84's generator; it asserts the conic on each row itself
    same = True
    for k, p in pp.items():   # X84's context is (r,u,v,z); map exponents to (u,v,z,r)
        d = {(e[1], e[2], e[3], e[0]): c for e, c in p.to_dict().items()}
        same &= CTX.from_dict(d) == P[k]
    check("0 rows equal to X84 position_samples.inputs()", same)

u, v, z, r = CTX.gens()
ZERO = CTX.from_dict({})
w = v**2 - 4*r*v + 2*(r**2 + 1)
conic = (r*v, v, (4*r**2 + 2)*v - 2*r*(r**2 + 1), r)

# 1. the conic lies on every row
for k, p in P.items():
    q, rem = divmod(p.compose(*conic), w)
    check("1 conic on " + k, rem == 0)

# 2. division by H30 in z
def zcoeffs(p):
    d = {}
    for e, c in p.terms():
        d.setdefault(e[2], {})[(e[0], e[1], 0, e[3])] = c
    return {k: CTX.from_dict(t) for k, t in d.items()}
H = zcoeffs(P["H30"])
alpha, beta, gamma = H[2], H.get(1, ZERO), H.get(0, ZERO)
check("2 H30 has z-degree 2", max(H) == 2)
check("2 alpha = -16/3 (r^2-1)^2", alpha == flint.fmpq(-16, 3) * (r**2 - 1)**2)
def zdivide(p):
    """alpha^k p = q H30 + A z + B; returns (k, q, A, B), the identity checked by expansion."""
    co = zcoeffs(p); cs = [co.get(j, ZERO) for j in range(max(co) + 1)]; k = 0
    while len(cs) > 2:
        top = cs.pop(); m = len(cs)
        cs = [x * alpha for x in cs]; k += 1
        cs[m - 1] -= top * beta; cs[m - 2] -= top * gamma
    A, B = (cs + [ZERO, ZERO])[1], cs[0]
    q = (alpha**k * p - A * z - B) / P["H30"]          # exact division, or an exception
    check("2 alpha^%d %s = q H30 + A z + B" % (k, kname), alpha**k * p == q * P["H30"] + A * z + B)
    return k, q, A, B
D = {}
for kname in ("W30", "W31", "H41"):
    D[kname] = zdivide(P[kname])
_, _, A31, B31 = D["W31"]
fac = (r**2 - 1)**3 * (r*v - u)
Ap, Bp = A31 / fac, B31 / fac
check("2 Q31 = (r^2-1)^3 (rv-u) (A'z+B')", A31 == fac * Ap and B31 == fac * Bp)
check("2 A' is linear in u, v: A' = " + str(Ap), Ap.degrees()[0] <= 1 and Ap.degrees()[1] <= 1 and Ap.degrees()[2] == 0)
L31 = Ap * z + Bp
_, _, A30, B30 = D["W30"]
_, _, A41, B41 = D["H41"]
Q30, Q41 = A30 * z + B30, A41 * z + B41

# 3. ideal memberships
def N(A, B):
    return alpha * B * B - beta * A * B + gamma * A * A
for nm, (A, B) in {"N30": (A30, B30), "N41": (A41, B41), "N31": (Ap, Bp)}.items():
    L = A * z + B
    check("3 %s = A^2 H30 - L (alpha L - 2 alpha B + beta A)" % nm,
          N(A, B) == A * A * P["H30"] - L * (alpha * L - 2 * alpha * B + beta * A))
M3141 = Ap * B41 - A41 * Bp
check("3 M31_41 = A' Q41 - A41 L31", M3141 == Ap * Q41 - A41 * L31)

# 4. branch u = r v
on1 = lambda p: p.compose(r * v, v, z, r)
n30, n41 = on1(N(A30, B30)), on1(N(A41, B41))
check("4 n30, n41 are free of u, z and nonzero", n30 != 0 and n41 != 0 and n30.degrees()[0] == n30.degrees()[2] == 0
      and n41.degrees()[0] == n41.degrees()[2] == 0)
q30, rem30 = divmod(n30, w); q41, rem41 = divmod(n41, w)
check("4 w divides n30 and n41", rem30 == 0 and rem41 == 0)
g = q30.gcd(q41)
check("4 gcd(n30/w, n41/w) over Q(r) has v-degree 0 (generic, flint): gcd = " + str(g.factor()), g.degrees()[1] == 0)
def lc_in(p, var):
    """leading coefficient of p as a polynomial in variable index var (coefficient in the other variables)."""
    dmax = p.degrees()[var]
    return CTX.from_dict({e: c for e, c in p.to_dict().items() if e[var] == dmax}), dmax
R0 = flint.fmpq(5)
lc30, d30 = lc_in(q30, 1)
s30, s41 = q30.subs({"r": R0}), q41.subs({"r": R0})
check("4 at r=5: v-degree of n30/w kept (%d) and gcd over Q is 1" % d30,
      lc30.subs({"r": R0}) != 0 and s30.gcd(s41).degrees()[1] == 0)
a30rv = on1(A30)
check("4 w does not divide A30(rv, v)", divmod(a30rv, w)[1] != 0)

# 5. branch L31 = 0, coordinates (a, v): the slot of u carries a = u - r v
toa = lambda p: p.compose(r * v + u, v, z, r)
Phi = {"N31": toa(N(Ap, Bp)), "N30": toa(N(A30, B30)), "M31_41": toa(M3141)}
for k, p in Phi.items():
    check("5 %s: free of z, (a,v)-degrees %s, r-degree %d, %d terms" % (k, p.degrees()[:2], p.degrees()[3], len(p)),
          p.degrees()[2] == 0 and p != 0)
with open(ROOT + "/swarm/M164/cert/phi.txt", "w") as fh:
    fh.write("# M164 G_cert.py: plane polynomials of step 5 in the variables a (= u - r v), v, r; Singular syntax\n")
    for k, p in Phi.items():
        fh.write(k + " " + str(p).replace("u", "a") + "\n")
print("phi.txt sha256", hashlib.sha256(open(ROOT + "/swarm/M164/cert/phi.txt", "rb").read()).hexdigest())
RA = Phi["N31"].resultant(Phi["N30"], "v")
RB = Phi["N31"].resultant(Phi["M31_41"], "v")
for nm, R in (("RA", RA), ("RB", RB)):
    check("5 %s = Res_v nonzero, a-degree %d, r-degree %d, %d terms" % (nm, R.degrees()[0], R.degrees()[3], len(R)),
          R != 0 and R.degrees()[1] == R.degrees()[2] == 0)
    os.makedirs(ROOT + "/scratch/M164", exist_ok=True)
    s = str(R).replace("u", "a")
    open(ROOT + "/scratch/M164/%s.txt" % nm, "w").write(s + "\n")
    print(nm, "sha256 of str (a for u) + newline", hashlib.sha256((s + "\n").encode()).hexdigest())
G = RA.gcd(RB)
check("5 gcd(RA, RB) over Q(r) has a-degree 0 (generic, flint); r-degree %d" % G.degrees()[3], G.degrees()[0] == 0)
lcA, dA = lc_in(RA, 0)
sA, sB = RA.subs({"r": R0}), RB.subs({"r": R0})
check("5 at r=5: lc_a(RA) != 0 (a-degree %d kept) and gcd over Q of RA(5,a), RB(5,a) is 1" % dA,
      lcA.subs({"r": R0}) != 0 and sA.degrees()[0] == dA and sA.gcd(sB).degrees()[0] == 0)
for nm, s in (("RA", sA), ("RB", sB)):
    t = str(s).replace("u", "a")
    print(nm + "(5) sha256", hashlib.sha256((t + "\n").encode()).hexdigest(), "a-degree", s.degrees()[0])
    open(ROOT + "/scratch/M164/%s_r5.txt" % nm, "w").write(t + "\n")
print("seconds", round(time.time() - t0, 1))
if fails:
    print("NOT CERTIFIED:", fails); raise SystemExit(1)
print("ALL PASS: (G) holds for {H30, W30, W31, H41}, hence for the eight rows and for M160's seven rows")
