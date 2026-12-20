"""M297 referee. A two25/two21 residual pickle (over Q with j, n, h) over F_p with n kept: eliminate all but n.

usage: resn.py pickle      prints the elimination ideal in n (msolve -e), with n*h = 1."""
import sys, os, re, time, pickle
sys.set_int_max_str_digits(0)
sys.path.insert(0, ".")
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, fmpq
from qslib import msolve
P, JV = 65537, 256
res = pickle.load(open(sys.argv[1], "rb"))
names = sorted({w for _, s in res for w in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", s)} | {"j", "n", "h"})
Rq = fmpq_mpoly_ctx.get(names)
Gq = dict(zip(names, Rq.gens()))
polys = [eval(re.sub(r"(\d+)/(\d+)", r"fmpq(\1,\2)", s.replace("^", "**")), {"fmpq": fmpq}, Gq) for _, s in res]
vs = [v for v in names if v not in ("j", "n", "h")] + ["h", "n"]
Rp = nmod_mpoly_ctx.get(vs, modulus=P)
Gp = dict(zip(vs, Rp.gens()))
out = []
for f in polys:
    d = {}
    for mono, c in f.to_dict().items():
        e = dict(zip(names, map(int, mono)))
        co = int(c.p) * pow(int(c.q), -1, P) % P * pow(JV, e.get("j", 0), P) % P
        key = tuple(e.get(v, 0) for v in vs)
        d[key] = (d.get(key, 0) + co) % P
    g = Rp.from_dict({k: v for k, v in d.items() if v})
    if g:
        out.append(g)
out.append(Gp["n"] * Gp["h"] - 1)
path = sys.argv[1].replace(".pkl", "_elimn.ms")
msolve.write_input(path, out, P, vs)
t0 = time.time()
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "500")), mode="g2", elim=len(vs) - 1, linalg=2,
                        cores="12-13", max_rss_gb=1.5, executable="/usr/bin/msolve", require_pass=False)
print("msolve %.1fs" % (time.time() - t0), run.summary()[:200])
for b in (getattr(run.answer, "basis", None) or ()):
    s = str(b)
    if not any(re.search(r"\b%s\^" % re.escape(v), s) for v in vs[:-1]):
        print("n-only:", s[:600])
        from flint import nmod_poly
        co = {}
        for term in s.replace("-", "+-").split("+"):
            term = term.strip()
            if not term:
                continue
            m = re.fullmatch(r"(-?\d+)\*?(?:n\^?(\d+)?)?", term)
            c = int(m.group(1)); e = 0 if "n" not in term else int(m.group(2) or 1)
            co[e] = (co.get(e, 0) + c) % P
        fpoly = nmod_poly([co.get(i, 0) for i in range(max(co) + 1)], P)
        c0, facs = fpoly.factor()
        print("factors (degree, mult):", [(g.degree(), e) for g, e in facs])
        for g, e in facs:
            r = [int(x) for x in g.coeffs()]
            print("   ", r, "root" if g.degree() == 1 else "", (-r[0]) % P if g.degree() == 1 else "")
