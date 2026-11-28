"""M112: second engine for the experiment's point certificates (PROOF.md Sec. 4).

The experiment proves its point claims by a rank certificate (rank_check.c, FLINT). This computes, from the same
reduced polynomials (its verify.point_polynomials, copy in swarm/M112/astra/), a Groebner basis over Q with Singular
(std, degrevlex; exact rational arithmetic) and reduces the targets: 1 for (i) at (b, g, a) = (1, 1, 1), i.e.
(h0, g0, s0) = (-1, 2, -1/2); r2 and t2j1 for (ii-a) at (b, g, a) = (1, 1, 0), i.e. (h0, g0) = (-1, 2).
The polynomials themselves come from the experiment's generator; that generator is checked separately
(forward.py, trunc_check.py, sym_check.py).

Usage: swarm/sw run M112 swarm/M112/review/gb_check.py {i|ii-a} [timeout_s]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "astra"))
import verify  # noqa: E402  (the experiment's code, copy)

from qslib import singular  # noqa: E402


def main():
    case = sys.argv[1]
    timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 1200
    polys, variables = verify.point_polynomials(case)
    targets = ["1"] if case == "i" else ["r2", "t2j1"]
    script = "\n".join([
        f"ring R=0,({','.join(variables)}),dp;", "short=0;", "option(redSB);",
        "ideal I=" + ",\n".join(polys) + ";",
        "int t0=timer;", "ideal G=std(I);",
        singular.emit("size", "size(G)"),
        singular.emit("first", "G[1]"),
        singular.emit("dim", "dim(G)"),
    ] + [singular.emit(f"reduce_{t}", f"reduce({t},G)") for t in targets])
    r = singular.run(script, timeout=timeout, max_rss_gb=2.5, cores="12-15")
    print(f"point {case}: {len(polys)} polynomials in {variables}; Singular std over Q: {r.summary()}")
    if not r.ok:
        print("RESULT UNFINISHED", r.reason)
        sys.exit(3)
    v = r.values
    print(f"  GB size {v['size']}, G[1] = {v['first'][:80]}, dim {v['dim']}; "
          + ", ".join(f"NF({t}) = {v['reduce_' + t]}" for t in targets))
    ok = all(v["reduce_" + t] == "0" for t in targets)
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
