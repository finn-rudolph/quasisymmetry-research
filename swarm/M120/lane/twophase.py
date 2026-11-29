"""M120: the truncated Groebner basis mod p of the universal (or line) ideal in two Singular runs, to stay under
the workstation's one-hour limit per run.

Phase 1 (`twophase.py 1 D1 FILE ..`): basis up to degree D1, written to FILE (text).
Phase 2 (`twophase.py 2 D FILE OUT ..`): reads FILE (a Groebner basis up to D1, so it generates the same graded
pieces up to D1, and for D > D1 the piece of degree D is spanned by its multiples because every generator has
degree <= D1), continues to degree D, then does what lane/univ_probe.py does: K_D, the monomials, the leading
monomials (--lm-out), the dimensions.  Ring and conventions: lane/maccert.py (--raw, --line as in univ_probe.py).

Usage: swarm/sw run M120 swarm/M120/lane/twophase.py 1 17 GBFILE [--raw F] [--line B1:B0]
       swarm/sw run M120 swarm/M120/lane/twophase.py 2 18 GBFILE OUT [--raw F] [--line B1:B0] [--lm-out F]
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import maccert  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("phase", type=int); ap.add_argument("D", type=int); ap.add_argument("gbfile"); ap.add_argument("out", nargs="?")
ap.add_argument("--raw", default=None); ap.add_argument("--line", default=None)
ap.add_argument("--prime", type=int, default=2147483647); ap.add_argument("--lm-out", default=None)
ap.add_argument("--timeout", type=float, default=3400); ap.add_argument("--mem", type=float, default=4.0)
args = ap.parse_args()
if args.raw:
    maccert.RAW = Path(args.raw)
P, D = args.prime, args.D
names, w, odd, igens = maccert.line_generators(args.line or "univ")
ring = f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0;"
gb = str(Path(args.gbfile).resolve())
if args.phase == 1:
    gens = ["+".join(str(c % P) + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e) for m, c in g.items()) for g in igens]
    assert max(sum(a * b for a, b in zip(w, next(iter(g)))) for g in igens) <= D, "phase 1 must reach the top generator degree"
    script = [ring, "ideal I = " + ",\n".join(gens) + ";", f"int t0 = rtimer; degBound = {D}; ideal G = std(I); degBound = 0; int i;",
              f"ideal H; for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {D}) {{ H[size(H) + 1] = G[i]; }} }}",
              f'write(":w {gb}", H);',
              'print("PHASE1 size " + string(size(H)) + " time " + string(rtimer - t0));']
    run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
    print(f"phase 1, degree {D}: {run.summary()}")
    for ln in run.output.splitlines():
        if ln.startswith("PHASE1"):
            print(ln)
    if not run.ok:
        print("NOT OK:", run.reason); sys.exit(3)
    sys.exit(0)
par = [v for v in ("k", "b", "g", "s") if v in names]
mus = []


def rec(i, left, cur):
    if i == len(par) - 1:
        mus.append(tuple(cur + [left])); return
    for e in range(left + 1):
        rec(i + 1, left - e, cur + [e])


rec(0, D - 2, [])
mu_txt = ["*".join(f"{v}^{e}" for v, e in zip(par, m) if e) or "1" for m in mus]
script = [ring, f'string gbtxt = read("{gb}"); execute("ideal I = " + gbtxt + ";"); kill gbtxt; int i; poly f;',
          f"int t0 = rtimer; degBound = {D}; ideal G = std(I); degBound = 0;",
          'print("SIZE " + string(size(G)) + " time " + string(rtimer - t0));',
          f'for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {D}) {{ print("LM " + string(leadmonom(G[i]))); }} }}']
for n, t in enumerate(mu_txt):
    script.append(f'f = reduce(({t})*r2, G); if (f == 0) {{ print("IN {n}"); }} else {{ print("NF {n} " + string(f)); }}')
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"phase 2, degree {D}: {run.summary()}", flush=True)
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
    elif ln.startswith("IN "):
        nfs[int(ln.split()[1])] = {}
    elif ln.startswith("NF "):
        _, n, body = ln.split(" ", 2)
        vec = {}
        for word in re.findall(r"[+-]?[^+-]+", body.replace(" ", "")):
            sign = -1 if word[0] == "-" else 1
            toks = word.lstrip("+-").split("*")
            c = 1
            if toks[0][0].isdigit():
                c = int(toks[0]); toks = toks[1:]
            vec["*".join(toks)] = sign * c % P
        nfs[int(n)] = vec
assert len(nfs) == len(mus)
pivots, kernel = {}, []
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
print(f"K_D: dimension {len(kernel)} (of {len(mus)} monomials of degree {D - 2} in {par}; multiplier r2)")
print("monomials mu with mu * r2 in the ideal:", ", ".join(mu_txt[n] for n in range(len(mus)) if not nfs[n]) or "none")
if args.out:
    Path(args.out).write_text("\n".join(" + ".join(f"{c}*{mu_txt[n]}" for n, c in sorted(comb.items())) for comb in kernel) + "\n")
if args.lm_out:
    Path(args.lm_out).write_text("\n".join(",".join(map(str, e)) for e in lms) + "\n")
    print(f"leading monomials written to {args.lm_out}", flush=True)
for parity in (0, 1):
    C = maccert.nonstandard(w, odd, D, parity, lms)
    print(f"parity {parity}: {len(maccert.monomials(w, odd, D, parity))} monomials of degree {D}, dim I_D = {len(C)}", flush=True)
