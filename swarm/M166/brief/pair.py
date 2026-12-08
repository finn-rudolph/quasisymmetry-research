"""M166 brief writer, first test: is Z(kappa) cut by {x = x0, y = y0} empty?  (msolve over F_p.)

A component of Z(kappa) of dimension >= 2 has two chart coordinates algebraically independent on it; since R0 is
quadratic in eta with unit leading coefficient -16 c^2 d^2 t^2 (numerator form), eta is integral over the other six, so
the two can be taken among t, c, d, a, u, v (15 pairs). For random x0, y0 the cut is then nonempty. So:
dim Z(kappa) <= 1  <=>  for all 15 pairs the cut is the unit ideal (for random values; mod p a CLAIM).

The generators are the numerators of R0, R1, R2, R3, DR1, DR2 (gens.py); the coordinates among t, c, d that are not
fixed are guarded (nonzero on U).  mode 'raw': the six numerators; mode 'red': R0 and the remainders of the other five
modulo R0 in eta (pseudo-division by the unit lc), so every generator but R0 is affine in eta.

Usage: swarm/sw run M166 swarm/M166/brief/pair.py SPEC x y [p] [seed] [mode] [timeout] [threads]
  y = "-": cut by {x = x0} only (then the answer should be a finite nonempty set when Z is a curve dominating x).
  env FIX="x0:y0" (rationals): cut through these values instead of random ones (planted-point control).
  SPEC: "dl=1" (radial model), "dl=1,hF=2", or "rand:SEED".
Exit status 3 if the run did not finish.
"""
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gens  # noqa: E402
from qslib import msolve  # noqa: E402
import flint  # noqa: E402

COORDS = ("t", "c", "d", "a", "u", "v")


def parse_spec(s):
    if s.startswith("rand:"):
        return s
    return {kv.split("=")[0]: kv.split("=")[1] for kv in s.split(",")}


def reduce_mod_R0(S, f, r0):
    """remainder of f modulo r0 in eta, times a power of lc(r0) (a unit on U)."""
    ie = S.names.index("e")
    cs0 = gens.eta_coeffs(S, r0)
    assert len(cs0) == 3
    lc = cs0[2]
    e = S.g["e"]
    while True:
        cs = gens.eta_coeffs(S, f)
        if len(cs) <= 2:
            return f
        k = len(cs) - 1
        f = lc * f - cs[k] * e ** (k - 2) * r0


def cleanup(path):
    if not os.environ.get("KEEP"):          # KEEP=1 keeps the msolve input (and output) for inspection
        for f in (path, path + ".out"):
            if os.path.exists(f):
                os.remove(f)


def main():
    spec = parse_spec(sys.argv[1])
    x, y = sys.argv[2], sys.argv[3]
    p = int(sys.argv[4]) if len(sys.argv) > 4 else 65521
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    mode = sys.argv[6] if len(sys.argv) > 6 else "raw"
    tmo = int(sys.argv[7]) if len(sys.argv) > 7 else 600
    thr = int(sys.argv[8]) if len(sys.argv) > 8 else 4
    assert x in COORDS and (y == "-" or (y in COORDS and x != y))
    rnd = random.Random(1000 * seed + 17 * COORDS.index(x) + (COORDS.index(y) if y != "-" else 9))
    fixed = {x: rnd.randrange(2, p - 1)}
    if y != "-":
        fixed[y] = rnd.randrange(2, p - 1)
    if os.environ.get("FIX"):      # control: slice through given rational values "x0:y0"
        from fractions import Fraction
        for n, v in zip([x, y], os.environ["FIX"].split(":")):
            v = Fraction(v)
            fixed[n] = v.numerator % p * pow(v.denominator % p, p - 2, p) % p
    t0 = time.time()
    S, R = gens.six(spec)
    nums = [R[k][0] for k in gens.NAMES]
    if mode == "red":
        r0 = nums[0]
        nums = [r0] + [reduce_mod_R0(S, f, r0) for f in nums[1:]]
    # to F_p, substitute the fixed coordinates
    keep = [n for n in S.names if n not in fixed]
    ctxp = flint.nmod_mpoly_ctx.get(keep, ordering=flint.Ordering.degrevlex, modulus=p)
    polys = []
    for f in nums:
        d = {}
        for ex, co in zip(f.monoms(), f.coeffs()):
            val = int(co.p) % p * pow(int(co.q) % p, p - 2, p) % p
            key = []
            for n, k in zip(S.names, ex):
                if n in fixed:
                    val = val * pow(fixed[n], k, p) % p
                else:
                    key.append(k)
            key = tuple(key)
            d[key] = (d.get(key, 0) + val) % p
        d = {k: v for k, v in d.items() if v}
        polys.append(ctxp.from_dict(d))
    guards = [ctxp.gens()[keep.index(n)] for n in ("t", "c", "d") if n not in fixed]
    if os.environ.get("GUARD1") and len(guards) > 1:     # one guard row z*t*c*d - 1 instead of one per coordinate
        g = guards[0]
        for h in guards[1:]:
            g = g * h
        guards = [g]
    import hashlib
    tag = "%s_%s%s_p%d_s%d_%s_%d" % (hashlib.sha256(sys.argv[1].encode()).hexdigest()[:10], x, y, p, seed, mode, os.getpid())
    tmp = os.environ.get("TMPDIR", "/tmp")
    path = os.path.join(tmp, "m166_%s.ms" % tag)
    info = msolve.write_input(path, polys, p, keep, guards=guards)
    print("spec %s  pair (%s,%s) = %s  p=%d  mode %s  terms %s  degs %s  prep %.1f s" % (
        sys.argv[1], x, y, fixed, p, mode, [len(f) for f in polys], [f.total_degree() for f in polys],
        time.time() - t0))
    if os.environ.get("ENGINE") == "singular":     # second engine: Singular std over F_p on the same input file
        from qslib import singular
        script = "\n".join(singular.from_msolve_input(path)) + "\noption(redSB);\nideal G = std(I);\n" + \
            singular.emit("unit", "(size(G) == 1 && deg(G[1]) == 0)") + "\n" + singular.emit("ngens", "size(G)")
        run = singular.run(script, timeout=tmo, max_rss_gb=float(os.environ.get("MAXGB", "2.6")))
        cleanup(path)
        print(run.summary())
        if not run.ok:
            print("NOT FINISHED:", run.reason)
            sys.exit(3)
        print("RESULT pair (%s,%s): %s [Singular]" % (x, y, "UNIT (cut empty)" if run.values["unit"] == "1"
                                                      else "NOT UNIT, %s generators" % run.values["ngens"]))
        return
    run = msolve.run_msolve(path, timeout=tmo, mode="g2", threads=thr, linalg=44, max_rss_gb=float(os.environ.get("MAXGB", "2.6")),
                            max_pairs=int(os.environ.get("PAIRS", "0")))
    print(run.summary())
    cleanup(path)
    ans = run.answer
    if not ans.ok:
        print("NOT FINISHED:", ans.reason)
        sys.exit(3)
    if ans.is_unit:
        print("RESULT pair (%s,%s): UNIT (cut empty)" % (x, y))
    else:
        lm = ans.leading_monomials()
        print("RESULT pair (%s,%s): NOT UNIT, basis of %d elements; vdim %s" % (x, y, len(ans.basis), ans.vdim()))
        print("leading monomials (first 20):", lm[:20])


if __name__ == "__main__":
    main()
