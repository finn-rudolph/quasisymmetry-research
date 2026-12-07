#!/usr/bin/env python3
"""Referee of M155: unit pivots on my own equations (review/fin_<CASE>.json), then write the reduced system.
A pivot: an equation linear in a variable x whose coefficient is a nonzero rational; x := -(rest)/coefficient in
all equations (an invertible substitution: the ideal maps isomorphically, so the unit-ideal question is unchanged).
Preference: the equation with the fewest terms.  Hypothesis polynomials are substituted too.
usage: pivot.py CASE hyp=h1,h2 [extra=p1;p2] [max=N] [avoid=v1,v2]   -> review/piv_<CASE>.json"""
import json, sys, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import parse_terms

HERE = Path(__file__).resolve().parent


def to_poly(ctx, g, s):
    out = ctx.constant(0)
    for co, mono in (parse_terms(s) if s.strip() not in ("0", "") else []):
        t = ctx.constant(fmpq(co.numerator, co.denominator))
        for v, e in mono.items():
            t = t * g[v] ** e
        out = out + t
    return out


def main(argv):
    case = argv[0]
    opts = dict(a.split("=", 1) for a in argv[1:] if "=" in a)
    d = json.loads((HERE / f"fin_{case}.json").read_text())
    names = [v for v in d["vars"]]
    ctx = fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
    g = dict(zip(names, ctx.gens()))
    eqs = [to_poly(ctx, g, s) for s in d["eqs"].values()]
    eqs += [to_poly(ctx, g, s) for s in opts.get("extra", "").split(";") if s]
    eqs = [f for f in eqs if f != 0]
    hyps = [to_poly(ctx, g, h) for h in opts.get("hyp", "dl").split(",") if h]
    avoid = set(opts.get("avoid", "").split(","))
    units = [u for u in opts.get("units", "").split(",") if u]      # single-variable hypotheses: monomial slopes
    ui = [names.index(u) for u in units]

    def unit_mono(co):
        """co = c * monomial in the units?"""
        if len(co) != 1:
            return False
        ex = co.monoms()[0]
        return all(e == 0 or i in ui for i, e in enumerate(ex))

    def strip(h):
        if h == 0 or not ui:
            return h
        mins = [min(m[i] for m in h.monoms()) for i in ui]
        if not any(mins):
            return h
        mono = ctx.constant(1)
        for i, k in zip(ui, mins):
            mono = mono * g[names[i]] ** k
        q, r = divmod(h, mono)
        assert r == 0
        return q
    piv = []
    t0 = time.time()
    while len(piv) < int(opts.get("max", 999)):
        best = None
        for k, f in enumerate(eqs):
            if f.is_constant():
                if f != 0:
                    print("constant equation", f, "-> UNIT")
                    (HERE / f"piv_{case}.json").write_text(json.dumps({"unit": True, "pivots": piv}))
                    return 0
                continue
            degs = f.degrees()
            for i, v in enumerate(names):
                if degs[i] != 1 or v in avoid:
                    continue
                co = f.derivative(v)
                if co.is_constant() or unit_mono(co):
                    if best is None or len(f) < best[0]:
                        best = (len(f), k, v, co)
        if best is None:
            break
        _, k, v, co = best
        f = eqs.pop(k)
        rest = f - co * g[v]
        if co.is_constant():
            val = -rest / co.leading_coefficient()
            args = [val if n == v else g[n] for n in names]
            eqs = [h.compose(*args) for h in eqs]
            hyps = [h.compose(*args) for h in hyps]
        else:
            # x = -rest/co with co = c*m, m a unit monomial: h -> m^deg_x(h) * h(x = -rest/co)
            c0 = co.leading_coefficient()
            m = co / c0
            num = -rest / c0
            vi = names.index(v)

            def sub(h):
                dgr = h.degrees()[vi]
                if dgr == 0:
                    return h
                out = ctx.constant(0)
                # coefficients of h in x
                args0 = [ctx.constant(0) if n == v else g[n] for n in names]
                hh = h
                for kk in range(dgr + 1):
                    hk = hh.compose(*args0)            # h_k (x = 0 in the current remainder)
                    out = out + hk * num ** kk * m ** (dgr - kk)
                    hh = (hh - hk)
                    q, r = divmod(hh, g[v])
                    assert r == 0
                    hh = q
                return out
            eqs = [sub(h) for h in eqs]
            hyps = [sub(h) for h in hyps]
        eqs = [strip(h) for h in eqs if h != 0]
        piv.append(v)
    nterms = sum(len(f) for f in eqs)
    print(f"{case}: {len(piv)} unit pivots {piv}; {len(eqs)} equations left, {nterms} terms ({time.time()-t0:.1f} s)")
    used = sorted({v for f in eqs + hyps for v, dd in zip(names, f.degrees()) if dd > 0})
    print("variables left:", used)
    (HERE / f"piv_{case}.json").write_text(json.dumps({"pivots": piv, "eqs": [str(f) for f in eqs],
                                                         "hyps": [str(h) for h in hyps], "vars": used}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
