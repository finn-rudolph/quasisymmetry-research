"""Dimension of the fibre Z(kappa) = V(R0,R1,R2,R3,DR1,DR2) in U, modulo a prime, with Singular.

Writes the six numerators (constants numeric, rational) to a Singular script, adds z*t*c*d - 1, and asks for the
dimension and (optionally) the dimensions of the components.  Exploratory (mod p: an upper-semicontinuity probe,
not a proof over Q).

Usage: pyenv/bin/python work/zdim.py SPEC [extra] [timeout_s]
  SPEC  = "rand:SEED"            random rational constants
        = "name=val,name=val"    explicit constants; unspecified ones are 0 (dl must be nonzero)
  extra = comma separated extra equations in Singular syntax over t,c,d,a,u,v,e (e.g. "c+d,u+v,e")  or "-"
"""
import sys, os, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *

def parse_spec(spec):
    if spec.startswith("rand:"):
        return random_consts(int(spec[5:]))
    c = {k: Fraction(0) for k in CONST}
    for kv in spec.split(","):
        k, v = kv.split("=")
        c[k] = Fraction(v)
    assert c["dl"] != 0
    return c

def poly_str(num, names):
    out = []
    for e, co in zip(num.monoms(), num.coeffs()):
        co = Fraction(int(co.p), int(co.q))
        mon = "*".join("%s^%d" % (n, k) if k > 1 else n for n, k in zip(names, e) if k)
        s = "%d/%d" % (co.numerator, co.denominator) if co.denominator != 1 else "%d" % co.numerator
        out.append(("(%s)" % s) + ("*" + mon if mon else ""))
    return "+".join(out) if out else "0"

def six(S):
    R = {k: S.rows[n] for k, n in (("R0", "R0_Xi"), ("R1", "R1_W12"), ("R2", "R2_W21"), ("R3", "R3_H04"))}
    R["DR1"] = S.D(R["R1"]); R["DR2"] = S.D(R["R2"])
    return R

if __name__ == "__main__":
    spec = sys.argv[1]
    extra = sys.argv[2] if len(sys.argv) > 2 else "-"
    tmo = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    p = 32003
    consts = parse_spec(spec)
    S = Sys(consts)
    R = six(S)
    names = S.names
    lines = ["ring r = %d, (z,%s), dp;" % (p, ",".join(names))]
    gens = []
    for k in ("R0", "R1", "R2", "R3", "DR1", "DR2"):
        num = R[k][0]
        print("  %s: %d terms, total degree %d, shift %s" % (k, len(num), num.total_degree() if num != 0 else -1, R[k][1]))
        if num == 0:
            continue
        lines.append("poly %s = %s;" % (k, poly_str(num, names)))
        gens.append(k)
    gens.append("z*t*c*d-1")
    if extra != "-":
        gens += extra.split(",")
    lines.append("ideal I = %s;" % ",".join(gens))
    lines.append("option(redSB); ideal G = std(I);")
    lines.append('print("DIM (with z; equals dim in U): " + string(dim(G)));')
    lines.append('print("size of GB: " + string(size(G)));')
    lines.append("quit;")
    tmp = os.environ.get("TMPDIR", ".")
    fn = os.path.join(tmp, "zdim_%d.sing" % os.getpid())
    open(fn, "w").write("\n".join(lines) + "\n")
    t0 = time.time()
    try:
        out = subprocess.run(["Singular", "-q", fn], capture_output=True, text=True, timeout=tmo)
        print(out.stdout.strip()[-600:])
        if out.stderr.strip():
            print("stderr:", out.stderr.strip()[-300:])
    except subprocess.TimeoutExpired:
        print("TIMEOUT after %d s" % tmo)
    print("time %.1f s" % (time.time() - t0))
