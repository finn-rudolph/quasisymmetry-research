"""M120: the universal pure-degree probe, mod p (CLAIM level).

Universal ideal I: the 29 homogenised polynomials in kappa = k, b, g and the 19 unknowns (maccert.line_generators),
or with --line B1:B0 the line ideal (variables k, s) as a test.  Truncated Groebner basis mod p up to degree D
(Singular).  K_D = { forms phi in (k, b, g) of degree D - 2 : phi * r2 in I_D }  (the normal forms of mu * r2 for all
monomials mu, then linear algebra mod p here).  Printed:
  - the dimension of K_D and the monomials in it; a basis of K_D is written to OUT;
  - for the lines b = beta g (beta in --betas): the gcd of the restrictions phi(k, beta g, g), as a polynomial in
    x = g at k = 1.  If the gcd is a power of x, then on that line r2 = 0 wherever kappa g != 0 (mod p);
  - the dimension of I_D per z-parity (the size of an exact certificate, lane/maccert.py).

With --extra "r2-3*k^2" --mult 1: the same for a fixed slice (forms phi with phi in the slice ideal).

Usage: swarm/sw run M120 swarm/M120/lane/univ_probe.py D OUT [--line B1:B0] [--prime P] [--mem GB] [--timeout S]
       [--extra GENS --mult 1]
"""
import argparse
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import maccert  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("D", type=int); ap.add_argument("out")
ap.add_argument("--line", default=None); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--betas", default="0,1,-1,1/2,-1/2,2,-2,1/4,3")
ap.add_argument("--extra", default="", help="extra generators, comma-separated (e.g. the slice r2-3*k^2)")
ap.add_argument("--mult", default="r2", help="K_D = forms phi with phi * MULT in the ideal (default r2; 1 with a slice)")
ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
ap.add_argument("--lm-out", default=None, help="write the leading monomials in the format of maccert.py --lm")
ap.add_argument("--raw", default=None, help="another system in the format of raw29.json (e.g. scratch/lane/raw_m7.json)")
ap.add_argument("--zero", default="", help="variables set to 0")
args = ap.parse_args()
if args.raw:
    maccert.RAW = Path(args.raw)
P, D = args.prime, args.D
names, w, odd, igens = maccert.line_generators(args.line or "univ", tuple(v for v in args.zero.split(",") if v))
par = [v for v in ("k", "a", "b", "g", "s") if v in names]         # the parameter variables
gens = ["+".join(str(c % P) + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e) for m, c in g.items()) for g in igens] \
    + [e for e in args.extra.split(",") if e]
mus = []


def rec(i, left, cur):
    if i == len(par) - 1:
        mus.append(tuple(cur + [left]))
        return
    for e in range(left + 1):
        rec(i + 1, left - e, cur + [e])


DM = D - {"r2": 2, "1": 0}[args.mult]
rec(0, DM, [])
mu_txt = ["*".join(f"{v}^{e}" for v, e in zip(par, m) if e) or "1" for m in mus]
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0;",
          "ideal I = " + ",\n".join(gens) + ";", "int i; poly f;",
          f"int t0 = rtimer; degBound = {D}; ideal G = std(I); degBound = 0;",
          'print("SIZE " + string(size(G)) + " time " + string(rtimer - t0));',
          f'for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {D}) {{ print("LM " + string(leadmonom(G[i]))); }} }}']
for n, t in enumerate(mu_txt):
    script.append(f'f = reduce(({t})*{args.mult}, G); print("NF {n} " + string(f));')
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"{args.line or 'univ'} D = {D} p = {P}: {run.summary()}", flush=True)
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
idx = {n: i for i, n in enumerate(names)}
lms, nfs = [], {}
for ln in run.output.splitlines():
    if ln.startswith("SIZE"):
        print(ln)
    elif ln.startswith("LM "):
        e = [0] * len(names)
        for t in ln[3:].split("*"):
            v, _, pw = t.partition("^")
            e[idx[v]] = int(pw or 1)
        lms.append(tuple(e))
    elif ln.startswith("NF "):
        _, n, body = ln.split(" ", 2)
        vec = {}
        if body.strip() != "0":
            for word in re.findall(r"[+-]?[^+-]+", body.replace(" ", "")):
                sign = -1 if word[0] == "-" else 1
                toks = word.lstrip("+-").split("*")
                c = 1
                if toks[0][0].isdigit():
                    c = int(toks[0]); toks = toks[1:]
                vec["*".join(toks)] = sign * c % P
        nfs[int(n)] = vec
assert len(nfs) == len(mus)
# kernel of mu -> NF(mu * r2) mod p: row reduction with the combination tracked
pivots = {}                      # leading key -> (vector, combination)
kernel = []
for n in range(len(mus)):
    vec, comb = dict(nfs[n]), {n: 1}
    while vec:
        key = min(vec)
        if key not in pivots:
            break
        pv, pc = pivots[key]
        f = vec[key] * pow(pv[key], -1, P) % P
        for kk, c in pv.items():
            x = (vec.get(kk, 0) - f * c) % P
            if x:
                vec[kk] = x
            else:
                vec.pop(kk, None)
        for kk, c in pc.items():
            x = (comb.get(kk, 0) - f * c) % P
            if x:
                comb[kk] = x
            else:
                comb.pop(kk, None)
    if vec:
        pivots[min(vec)] = (vec, comb)
    else:
        kernel.append(comb)
print(f"K_D: dimension {len(kernel)} (of {len(mus)} monomials of degree {DM} in {par}; multiplier {args.mult}; extra [{args.extra}])")
inside = [mu_txt[n] for n in range(len(mus)) if not nfs[n]]
print(f"monomials mu with mu * {args.mult} in the ideal:", ", ".join(inside) or "none")
Path(args.out).write_text("\n".join(" + ".join(f"{c}*{mu_txt[n]}" for n, c in sorted(comb.items())) for comb in kernel) + "\n")


def pgcd(a, b):
    """gcd of two polynomials mod P (coefficient lists, lowest degree first)."""
    def trim(x):
        while x and x[-1] == 0:
            x.pop()
        return x
    a, b = trim(a[:]), trim(b[:])
    while b:
        inv = pow(b[-1], -1, P)
        while len(a) >= len(b):
            f = a[-1] * inv % P
            s = len(a) - len(b)
            for i, c in enumerate(b):
                a[s + i] = (a[s + i] - f * c) % P
            trim(a)
            if not a:
                break
        a, b = b, a
    return a


if "b" in par and "g" in par and "a" not in par and kernel:
    ik, ib, ig = par.index("k"), par.index("b"), par.index("g")
    for bt in args.betas.split(","):
        beta = Fraction(bt)
        bp = beta.numerator * pow(beta.denominator, -1, P) % P
        g = []
        for comb in kernel:
            pol = [0] * (DM + 1)
            for n, c in comb.items():
                m = mus[n]
                pol[m[ib] + m[ig]] = (pol[m[ib] + m[ig]] + c * pow(bp, m[ib], P)) % P
            g = pgcd(g, pol) if g else pgcd(pol, [])
        low = next((i for i, c in enumerate(g) if c), None)
        if not g:
            print(f"line b = {bt} g: every form of K_D vanishes on the line")
        else:
            print(f"line b = {bt} g: gcd of the restrictions has degree {len(g) - 1} in x = g/kappa, lowest power x^{low}"
                  + (": a power of x, so r2 = 0 on this line where kappa g != 0 (mod p)" if low == len(g) - 1 else
                     f": {len(g) - 1 - low} possible exceptional values of g/kappa (roots mod p or in an extension)"))
if args.lm_out:
    Path(args.lm_out).write_text("\n".join(",".join(map(str, e)) for e in lms) + "\n")
    print(f"leading monomials (maccert.py --lm; prime {P}; only valid without --extra) written to {args.lm_out}", flush=True)
for parity in (0, 1):
    C = maccert.nonstandard(w, odd, D, parity, lms)
    tot = len(maccert.monomials(w, odd, D, parity))
    print(f"parity {parity}: {tot} monomials of degree {D}, dim I_D = {len(C)}", flush=True)
