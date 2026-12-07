"""Float check of the periodic linear modes at the quadrupole-free helices found by msolve (work/q0/lin8.real):
evaluates the base values and the linearised rows (all ten rows of (S) and item 1 is built in) on the mode.
    python3 work/q0/check_modes.py"""
import re, cmath
from fractions import Fraction
def load(path, assign_re):
    out = {}
    for line in open(path).read().split("\n"):
        m = re.match(assign_re, line.strip())
        if m:
            out[m.group(1)] = m.group(2).rstrip(";").replace("^", "**")
    return out
E = load("work/q0/lin3.out", r"poly (\w+) = (.*)")
E.update(load("work/q0/lin9.out", r"(\w+) = (.*)"))
sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
for r in sols:
    v = {n: float((Fraction(a) + Fraction(b)) / 2) for n, (a, b) in zip(names, r)}
    if v["mu"] <= 0 or v["N"] <= 0:
        continue
    mu, omF, lGG, mFGG, N = v["mu"], v["omF"], v["lGG"], v["mFGG"], v["N"]
    nu = N ** 0.5
    env = dict(I=1j, lam=1j * nu, mu=mu, mui=1 / mu, omF=omF, omG=0.0, lFG=0.0, lGG=lGG, mFFG=0.0, mGGG=0.0, mFGG=mFGG)
    env["mFFF"] = 2 * omF**3 - (4 * mu**3 + 18) * omF**2 + (51 * mu**3 + 108) / 2 * omF + mu**2 * lGG - mu**2 * mFGG - (73 * mu**3 + 96) / 2
    env["hFFFF"] = 36 * mu**5 * omF**2 - 296 * mu**5 * omF - mu**4 * omF * lGG + 602.5 * mu**5 + 26 * mu**4 * lGG + 3 * mu**4 * mFGG - 4 * mu**2 * omF**2 + 26 * mu**2 * omF - 42 * mu**2
    val = {k: complex(eval(e, {}, env)) for k, e in E.items()}
    Q, Qb = val["c3Qb"], -val["c3Q"]
    nrm = (abs(Q)**2 + abs(Qb)**2) ** 0.5
    print(f"mu={mu:.9f} (hF={-mu*mu:.6f}, t={mu:.6f}, tau={mu:.6f}), nu={nu:.9f}, omF={omF:.9f}, lGG={lGG:.9f}, mFGG={mFGG:.9f}")
    print(f"   lFF={-(omF**2 + lGG*mu**2 - 0.5*mu**3 - 6*omF + 12):.6f} hFF={-(1+omF)*mu**2:.6f} hFFF={2*lGG*mu**4 - 0.5*mu**5 + 3*omF**2*mu**2 - 31*omF*mu**2 + 66*mu**2:.6f} mFFF={env['mFFF']:.6f} hFFFF={env['hFFFF']:.6f}")
    print("   base values:", " ".join(f"{k}={abs(val[k]):.1e}" for k in ("r1b", "r2b", "r5b", "r3b", "r4b", "r6b", "r7b")))
    print(f"   mode (Q, Qb') = ({Q / nrm:.4f}, {Qb / nrm:.4f})")
    line = "   linearised rows on the mode, relative to |cQ||Q|+|cQb||Qb|:"
    for row in ("c3", "w11", "r0", "r1", "r2", "r5", "r3", "r4", "r6", "r7"):
        cQ, cQb = val[row + "Q"], val[row + "Qb"]
        line += f" {row}={abs(cQ * Q + cQb * Qb) / (abs(cQ * Q) + abs(cQb * Qb)):.1e}"
    print(line)
