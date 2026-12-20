"""M297. Groebner consistency test of the local end system (Singular, fail-closed)."""
import sys, time
sys.path.insert(0, "swarm/M297/review/code")
sys.path.insert(0, ".")
from qslib import singular


def test(R, eqlist, extra_gens=(), timeout=900, label="", elim_keep=None, cores="12-13", maxgb=2.5):
    """eqlist: polynomials in R (flint). Adds j^2+1, n*h-1, T*sT-1. Reports whether 1 is in the ideal.

    elim_keep: if given, eliminate all variables except these and print the elimination ideal."""
    names = list(R.names()) + ["sT"]
    polys = [p for p in eqlist if p]
    used = set()
    for p in polys:
        for nm, d in zip(R.names(), p.degrees()):
            if d:
                used.add(nm)
    used |= {"j", "T", "n", "h"}
    vs = [nm for nm in names if nm in used] + ["sT"]
    # rewrite polynomials over the reduced variable list
    gens = []
    for p in polys:
        terms = {}
        for mono, c in p.to_dict().items():
            e = dict(zip(R.names(), mono))
            terms[tuple(e.get(v, 0) for v in vs)] = c
        gens.append(terms)
    def mono(**kw):
        return {tuple(kw.get(v, 0) for v in vs): 1}
    def add(*ds):
        out = {}
        for d in ds:
            for k, c in d.items():
                out[k] = out.get(k, 0) + c
        return out
    from fractions import Fraction
    rel = [add({tuple(2 if v == "j" else 0 for v in vs): 1}, {tuple(0 for v in vs): 1}),
           add({tuple(1 if v in ("n", "h") else 0 for v in vs): 1}, {tuple(0 for v in vs): -1}),
           add({tuple(1 if v in ("T", "sT") else 0 for v in vs): 1}, {tuple(0 for v in vs): -1})]
    allg = rel + gens + list(extra_gens)
    script = singular.ring(0, vs, "dp") + "\n"
    script += "option(redSB);\n"
    script += singular.ideal([{k: (Fraction(int(c.p), int(c.q)) if hasattr(c, "p") else Fraction(c)) for k, c in g.items()} for g in allg], vs, name="I0") + "\n"
    script += "ideal G = std(I0);\n"
    script += singular.emit("one", "reduce(1,G)") + "\n"
    script += singular.emit("dim", "dim(G)") + "\n"
    script += singular.emit("size", "size(G)") + "\n"
    if elim_keep:
        drop = "*".join(v for v in vs if v not in elim_keep)
        script += f"ideal E = eliminate(G, {drop});\n"
        script += singular.emit("elim", "E") + "\n"
    t0 = time.time()
    run = singular.run(script, timeout=timeout, max_rss_gb=maxgb, cores=cores)
    print(f"[{label}] Singular ok={run.ok} {time.time()-t0:.1f}s", flush=True)
    if not run.ok:
        print(run.summary())
        return None
    v = run.values
    print(f"[{label}] reduce(1,G)={v['one']} dim={v['dim']} size={v['size']}")
    if elim_keep:
        print(f"[{label}] elimination ideal:", v["elim"][:3000])
    return v
