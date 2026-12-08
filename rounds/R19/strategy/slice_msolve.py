"""S4's own test (unrefereed): does Z(kappa) = V(R0,R1,R2,R3,DR1,DR2) in U have a component of dimension >= 2
at given constants?  Z has such a component iff Z cap H1 cap H2 is nonempty for generic hyperplanes H1, H2.
So: is the ideal (N_R0, ..., N_DR2, z t c d - 1, H1, H2) the unit ideal?  msolve (F4) modulo a prime.

Mod-p evidence only (CLAIM level): fixed hyperplanes, one prime.  The numerators come from M163's toolkit fl.py
(read only).
Usage: swarm/sw run S4 rounds/R19/strategy/slice_msolve.py SPEC [timeout_s]
  SPEC = "dl=1" (delta = 1, the other constants 0) or "name=val,..." or "rand:SEED" (as M163's zdim.py)
"""
import sys, os, subprocess, time
from fractions import Fraction
from math import lcm
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "swarm", "M163", "lane", "work"))
from fl import *            # noqa: F401,F403

P = 65521
H = ["3*t+5*c-2*d+7*a-u+4*v+2*e-11", "-4*t+c+6*d-3*a+5*u-2*v+9*e+7"]

def parse_spec(spec):
    if spec.startswith("rand:"):
        return random_consts(int(spec[5:]))
    c = {k: Fraction(0) for k in CONST}
    for kv in spec.split(","):
        k, v = kv.split("="); c[k] = Fraction(v)
    assert c["dl"] != 0
    return c

def modp_str(num, names):
    cs = [Fraction(int(co.p), int(co.q)) for co in num.coeffs()]
    L = 1
    for co in cs: L = lcm(L, co.denominator)
    out = []
    for e, co in zip(num.monoms(), cs):
        k = (co * L).numerator % P
        if k == 0: continue
        mon = "*".join("%s^%d" % (n, x) if x > 1 else n for n, x in zip(names, e) if x)
        out.append(str(k) + ("*" + mon if mon else ""))
    return "+".join(out) if out else "0"

if __name__ == "__main__":
    spec = sys.argv[1]; tmo = int(sys.argv[2]) if len(sys.argv) > 2 else 900
    T0 = time.time()
    S = Sys(parse_spec(spec))
    R = {k: S.rows[n] for k, n in (("R0", "R0_Xi"), ("R1", "R1_W12"), ("R2", "R2_W21"), ("R3", "R3_H04"))}
    R["DR1"] = S.D(R["R1"]); R["DR2"] = S.D(R["R2"])
    names = S.names
    vars_ = ["z", "t", "c", "d", "a", "u", "v", "e"]
    assert all(n in names for n in vars_[1:])
    polys = []
    for k in ("R0", "R1", "R2", "R3", "DR1", "DR2"):
        num = R[k][0]
        print("  %s: %d terms, total degree %d" % (k, len(num), num.total_degree()), flush=True)
        polys.append(modp_str(num, names))
    polys.append("z*t*c*d-1")
    polys += H   # msolve accepts signed integer coefficients
    tmp = os.environ.get("TMPDIR", ".")
    fin = os.path.join(tmp, "slice_%d.ms" % os.getpid()); fout = fin + ".out"
    with open(fin, "w") as f:
        f.write(",".join(vars_) + "\n" + str(P) + "\n" + ",\n".join(polys) + "\n")
    print("input written (%.1f s); msolve -g 2 -t 4, timeout %d s" % (time.time() - T0, tmo), flush=True)
    t1 = time.time()
    try:
        r = subprocess.run(["msolve", "-g", "2", "-t", "4", "-f", fin, "-o", fout],
                           capture_output=True, text=True, timeout=tmo)
        print("msolve exit %d after %.1f s" % (r.returncode, time.time() - t1))
        if r.stderr.strip(): print("stderr:", r.stderr.strip()[-400:])
        gb = open(fout).read() if os.path.exists(fout) else ""
        body = gb.strip()
        print("GB output: %d characters; head: %s" % (len(body), body[:300].replace("\n", " ")))
        print("(unit ideal iff the basis is [1])")
    except subprocess.TimeoutExpired:
        print("TIMEOUT after %d s (not a result)" % tmo)
    print("total %.1f s" % (time.time() - T0))
