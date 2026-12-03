"""Exact exclusion test with all lower mode and profile data free at a fixed Hessian."""

import argparse
from fractions import Fraction

from tilted_shear import run, setup
from qslib import singular


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ell", type=Fraction, default=Fraction(3))
    parser.add_argument("--beta", type=Fraction, default=Fraction(1))
    parser.add_argument("--g", type=Fraction, default=Fraction(4))
    parser.add_argument("--n", type=int, default=9)
    parser.add_argument("--timeout", type=int, default=15)
    args = parser.parse_args()
    names = ["h", "v", "s"]
    cast, (h2, v0, s1) = setup(names, 0)
    values = [cast(args.ell), h2, v0, s1, cast(args.beta), cast(args.g)]
    *_, defects = run(args.n, cast, values, lambda *args: None)
    polys = [value for _, _, value in defects if value]
    print("ell, beta, g", args.ell, args.beta, args.g, "flux degree", args.n, flush=True)
    print("total degrees", [int(f.total_degree()) for f in polys], flush=True)
    script = (singular.ring(0, names + ["inv"]) + singular.ideal(polys)
              + "I=I,inv*v-1; ideal G=std(I);" + singular.emit("basis", "G"))
    result = singular.run(script, timeout=args.timeout, max_rss_gb=1.6)
    print(result.summary(), flush=True)
    if not result.ok:
        print("UNFINISHED: no certified basis output", flush=True)
        raise SystemExit(3)
    print("basis", result.value("basis"), flush=True)
    if result.value("basis") != "1":
        print("This finite test leaves algebraic roots", flush=True)
        raise SystemExit(3)
    print("PASS: every allowed lower mode/profile triple in this Hessian slice is excluded")


if __name__ == "__main__":
    main()
