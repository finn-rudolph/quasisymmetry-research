"""M328 brief, first test (b). The parity of the needed parts in 21.

For real T the minimal inconsistent sets use Re M_m and Im N_m; for imaginary T the parity alternates with m.
'right' parts: those; 'wrong' parts: the others. This script, at one sample, with R, Q, C kept in full:
  1. right parts alone: UNIT?   2. wrong parts alone: UNIT? (and Singular dim)
  3. at order N: does each wrong part reduce to 0 modulo a Groebner basis of R, Q, C + right parts (Singular)?

usage: parity21.py N T n [p]"""
import sys, os, time
sys.path.insert(0, "swarm/M328/brief")
sys.path.insert(0, ".")
from parts21 import build
from qslib import msolve, singular
from fractions import Fraction

N, tv, nv = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
P = int(sys.argv[4]) if len(sys.argv) > 4 else 65537
pv, parts = build(N, "QCMN", tv, nv, P)
imag = tv.startswith("j")


def right(lab):
    row, m, ri = lab[0], int(lab[1:-1]), lab[-1]
    want = "r" if row == "M" else "i"
    if imag and m % 2 == 1:
        want = "i" if want == "r" else "r"
    return ri == want


base = [(l, q) for l, q in parts if l[0] in "RQC"]
R_ = [(l, q) for l, q in parts if l[0] in "MN" and right(l)]
W_ = [(l, q) for l, q in parts if l[0] in "MN" and not right(l)]
print("right:", [l for l, _ in R_]); print("wrong:", [l for l, _ in W_], flush=True)
tag = f"scratch/M328B_par_N{N}_{tv.replace('/', '_')}_n{nv}_{P}"


def ms(sub, name):
    path = f"{tag}_{name}.ms"
    msolve.write_input(path, [q for _, q in sub], P, pv)
    run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "300")), mode="g2", linalg=2,
                            cores="12-13", max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
    return run.answer.is_unit if run.answer.ok else None


def sing(sub, extra, name):
    gens = [{tuple(map(int, m)): Fraction(int(c)) for m, c in q.to_dict().items()} for _, q in sub]
    script = singular.ring(P, pv, "dp") + "\n" + singular.ideal(gens, pv, char=P, name="I0") + "\n"
    script += "option(redSB);\nideal G = std(I0);\n" + singular.emit("dim", "dim(G)") + "\n"
    for i, (l, q) in enumerate(extra):
        g = {tuple(map(int, m)): Fraction(int(c)) for m, c in q.to_dict().items()}
        script += "poly w%d = %s;\n" % (i, singular.poly(g, pv, char=P))
        script += singular.emit("red_" + l, "reduce(w%d, G) == 0" % i) + "\n"
    run = singular.run(script, timeout=float(os.environ.get("SG_TIMEOUT", "600")), max_rss_gb=2.5, cores="12-13")
    return run


t0 = time.time()
print("RQC + right: UNIT =", ms(base + R_, "right"), "%.0fs" % (time.time() - t0), flush=True)
print("RQC + wrong: UNIT =", ms(base + W_, "wrong"), "%.0fs" % (time.time() - t0), flush=True)
r = sing(base + W_, [], "wrongdim")
print("RQC + wrong: Singular", r.values.get("dim") if r.ok else r.summary()[:200], "%.0fs" % (time.time() - t0), flush=True)
if os.environ.get("RED"):
    r = sing(base + R_, W_, "red")
    print("RQC + right: dim", r.values.get("dim") if r.ok else r.summary()[:200])
    if r.ok:
        for l, _ in W_:
            print("   wrong part", l, "in the ideal of RQC + right:", r.values.get("red_" + l))
