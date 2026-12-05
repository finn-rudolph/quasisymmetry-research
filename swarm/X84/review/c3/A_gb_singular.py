"""Fork A (REVIEW_3): second Groebner engine (Singular, fail-closed runner) for the lane's three unit-ideal
certificates at the intermediate node. The lane's scripts build the polynomial lists and call sympy.groebner; here
sympy.groebner is intercepted, the generators are recorded, and Singular's std over Q (char 0) recomputes the basis.
Usage: A_gb_singular.py refine | second | half
  refine: critical_refine.main('review')            (upper interval, rank 3, quartic)
  second: critical_second_factor.main('review')     (r^2+4r+1, K0 = 0, m = 1/2)
  half:   critical_half_fast.main('review')         (ordinary half-wall, sextic)
"""
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from qslib import singular as sg  # noqa: E402

CAPTURED = []
_orig = s.groebner


def spy(F, *gens, **kw):
    res = _orig(F, *gens, **kw)
    CAPTURED.append((list(F), [str(g) for g in gens], kw, list(res) == [1]))
    return res


def main():
    which = sys.argv[1]
    s.groebner = spy
    import sympy.polys.polytools as pt
    pt.groebner = spy
    buf = StringIO()
    with redirect_stdout(buf):
        if which == "refine":
            import critical_refine as m
            m.s.groebner = spy
            m.main("review")
        elif which == "second":
            import critical_second_factor as m
            m.s.groebner = spy
            m.main("review")
        else:
            import critical_half_fast as m
            m.s.groebner = spy
            m.main("review")
    lane_out = buf.getvalue()
    print("lane run finished:", lane_out.strip().splitlines()[-1], flush=True)
    print("captured groebner calls:", len(CAPTURED), flush=True)
    for F, gens, kw, unit in CAPTURED:
        names = gens
        polys = [s.Poly(s.numer(s.together(f)), *[s.Symbol(g) for g in names]) for f in F]
        print("generators", len(polys), "variables", names, "order", kw.get("order"), "sympy basis is [1]:", unit,
              flush=True)
        script = "\n".join([sg.ring(0, names, name="R0"), sg.ideal([p.as_expr() for p in polys], names),
                            "ideal G = std(I);", sg.emit("size", "size(G)"), sg.emit("basis", "G")])
        ret = sg.run(script, timeout=1200, max_rss_gb=0.8)
        if not ret.ok:
            print("Singular unfinished:", ret.reason, flush=True)
            sys.exit(3)
        print("Singular std over Q: size", ret.values["size"], "basis", str(ret.values["basis"])[:200], flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    main()
