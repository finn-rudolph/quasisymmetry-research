"""M120: independent exact check of a cofactor certificate written by lane/maccert.py (standard library only).

Certificate file: line 1 a JSON header (line "B1:B0", zero variables, extra generators, degree, target, the variable
order `names`, sha256 of raw29.json); line 2 DEN (hex); then lines "j e_1,..,e_n NUM" (hex): generator index,
exponents of the multiplier monomial m in the order `names`, integer NUM.
Checked here, in exact integer arithmetic, with polynomials rebuilt from lane/raw29.json by this file's own code:
        sum_lines NUM * m * F_j  ==  DEN * target,          DEN != 0,
where F_1.. are the 29 polynomials of raw29.json in their order (groups 2..6), with (b, g) = (B1 s, B0 s) (or, for
the line "univ", with b and g kept as variables; for a system with a = -2 s0 the line is "A:B1:B0":
(a, b, g) = s (A, B1, B0), and "univ" keeps a, b, g; the line "aff:g=C" is g = C kappa with b kept), the zero
variables set to 0, homogenised with k to their weighted degree (weights k, s: 1; x_j: j), polynomials that vanish
dropped, then the extra generators; each F_j multiplied by the least common denominator of its coefficients.
Exit status 0 and the line "CERTIFICATE OK" only if the identity holds.

Usage: python3 swarm/M120/lane/certcheck.py CERTFILE [RAWFILE]
(RAWFILE: the system the certificate names in its header, if it is not lane/raw29.json; its sha256 must match.)
"""
import hashlib
import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path


def wt(v):
    return 1 if v in ("k", "s", "a", "b", "g", "z") else int(v[1])       # z: an extra variable of an extra generator


def read_poly(text, variables):
    """Polynomial as {tuple of exponents: Fraction}; grammar: terms joined by + or -, factors by *, powers by ^."""
    poly, i, n = {}, 0, len(text)
    while i < n:
        sign = 1
        if text[i] in "+-":
            sign = -1 if text[i] == "-" else 1
            i += 1
        j = i
        while j < n and text[j] not in "+-":
            j += 1
        coeff, expo = Fraction(sign), [0] * len(variables)
        for factor in text[i:j].split("*"):
            if factor[0] in "0123456789":
                coeff *= Fraction(factor)
            else:
                base, power = (factor.split("^") + ["1"])[:2]
                expo[variables.index(base)] += int(power)
        key = tuple(expo)
        poly[key] = poly.get(key, Fraction(0)) + coeff
        i = j
    return {m: c for m, c in poly.items() if c != 0}


def main(path, rawfile=None):
    here = Path(__file__).resolve().parent
    with open(path) as fh:
        head = json.loads(fh.readline())
        raw_bytes = Path(rawfile).read_bytes() if rawfile else (here / "raw29.json").read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != head["raw29_sha256"]:
            print("raw29.json differs from the one of the certificate"); return 3
        raw = json.loads(raw_bytes)
        names = head["names"]
        aff = head["line"].startswith("aff:")              # "aff:g=C": g = C kappa, the other parameter stays
        aff_var, aff_val = (head["line"][4:].split("=")[0], Fraction(head["line"][4:].split("=")[1])) if aff else (None, None)
        univ = head["line"] == "univ" or aff               # the universal ideal: b and g stay variables
        # a line "B1:B0": (b, g) = s (B1, B0); "A:B1:B0" (a system with a): (a, b, g) = s (A, B1, B0)
        on_line = {} if univ else dict(zip(("g", "b", "a"), reversed([Fraction(x) for x in head["line"].split(":")])))
        if not univ and len(on_line) != (3 if "a" in raw["names"] else 2):
            print("the line of the certificate does not fit the system"); return 3
        zero = set(head["zero"])
        where = {v: i for i, v in enumerate(names)}
        gens = []
        for group in sorted(raw["groups"], key=int):
            for text in raw["groups"][group]:
                f = read_poly(text, raw["names"])
                top = max(sum(wt(v) * e for v, e in zip(raw["names"], m)) for m in f)
                g = {}
                for m, c in f.items():
                    if any(e and v in zero for v, e in zip(raw["names"], m)):
                        continue
                    expo = [0] * len(names)
                    used = 0
                    for v, e in zip(raw["names"], m):
                        used += wt(v) * e
                        if v == aff_var:
                            c *= aff_val ** e
                            used -= e                      # g = C kappa: its exponent is added to kappa's below
                        elif v in on_line:
                            c *= on_line[v] ** e
                            expo[where["s"]] += e
                        elif e:
                            expo[where[v]] += e
                    expo[where["k"]] += top - used
                    key = tuple(expo)
                    g[key] = g.get(key, Fraction(0)) + c
                g = {m: c for m, c in g.items() if c != 0}
                if g:
                    gens.append(g)
        for text in head["extra"]:
            gens.append(read_poly(text, names))
        scaled = []
        for g in gens:
            den = 1
            for c in g.values():
                den = den * c.denominator // gcd(den, c.denominator)
            scaled.append([(m, int(c * den)) for m, c in g.items()])
        target = read_poly(head["target"], names)
        den = int(fh.readline(), 16)
        total, lines = {}, 0
        for ln in fh:
            j, expo, num = ln.split()
            mult = tuple(int(x) for x in expo.split(","))
            num = int(num, 16)
            for m, c in scaled[int(j)]:
                key = tuple(a + b for a, b in zip(m, mult))
                total[key] = total.get(key, 0) + num * c
            lines += 1
    left = {m: v for m, v in total.items() if v != 0}
    right = {m: int(c * den) for m, c in target.items()}
    if den != 0 and left == right:
        deg = {sum(wt(v) * e for v, e in zip(names, m)) for m in right}
        print(f"CERTIFICATE OK: {den.bit_length()}-bit DEN * ({head['target']}) = sum of {lines} terms NUM * m * F_j; "
              f"line {head['line']}, zero {sorted(zero)}, extra {head['extra']}, degree {sorted(deg)}; "
              f"sha256 of the file {hashlib.sha256(Path(path).read_bytes()).hexdigest()}")
        return 0
    print("CERTIFICATE FAILED")
    return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
