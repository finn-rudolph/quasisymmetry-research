"""M120 referee: a second, independent exact check of a cofactor certificate of M120 (format of lane/maccert.py).

Written by the referee from the certificate format and the definitions in swarm/M120/PROOF_A.md (not from
lane/certcheck.py's code). Arithmetic: python-flint fmpz_mpoly. Instead of adding NUM * m * F_j term by term, the
cofactor C_j = sum NUM * m of every generator is assembled first and the identity

        DEN * target  ==  sum_j C_j * F_j          in Z[names]

is tested with FLINT polynomial products. Checked besides:
  - the sha256 of the system file equals the header's;
  - every multiplier exponent is >= 0 (a negative exponent would make the identity a Laurent identity, not an
    ideal membership), every generator index is in range, every exponent vector has the length of `names`;
  - the certificate's variable list is exactly: the unknowns of the system (minus the zero variables), plus s and k
    on a line, plus the kept parameters and k for "univ";
  - DEN != 0.
F_j = c_j * homog(f_j restricted), where f_j is the j-th polynomial of the system (groups in increasing order), the
restriction sets the zero variables to 0 and puts the parameters on the line ("B1:B0": b = B1 s, g = B0 s;
"A:B1:B0": a = A s, b = B1 s, g = B0 s; parameters absent from the system file were substituted by the exporter),
homog multiplies each term by k^(top - weight), top = the weighted degree of the UNRESTRICTED f_j (weights: a, b, g,
s, k -> 1; r_n, i_n, b_n, t_nj1 -> n), generators that vanish are dropped, then the extra generators are appended,
and c_j is the least common multiple of the coefficient denominators.

Usage: python3 swarm/M120/review/refcheck.py CERTFILE SYSTEMFILE
Exit status 0 and a line "REFCHECK OK" only if everything holds.
"""
import hashlib
import json
import re
import sys
import time
from fractions import Fraction
from math import lcm

import flint

PARAMS = ("a", "b", "g")


def weight(v):
    if v in ("a", "b", "g", "s", "k"):
        return 1
    m = re.fullmatch(r"[rib](\d+)|t(\d+)j1", v)
    if not m:
        raise ValueError(f"unknown variable {v}")
    return int(m.group(1) or m.group(2))


TERM = re.compile(r"[+-]?[^+-]+")


def parse(text, names):
    """{exponent tuple: Fraction}; terms c*v^e*... as Singular prints them."""
    if not re.fullmatch(r"[0-9a-z+\-*/^]+", text):
        raise ValueError("unexpected character in a polynomial")
    pos = {v: i for i, v in enumerate(names)}
    out = {}
    for term in TERM.findall(text):
        sign = -1 if term[0] == "-" else 1
        body = term.lstrip("+-")
        coeff = Fraction(sign)
        expo = [0] * len(names)
        for fac in body.split("*"):
            if fac[0].isdigit():
                coeff *= Fraction(fac)
            else:
                v, _, e = fac.partition("^")
                expo[pos[v]] += int(e) if e else 1
        key = tuple(expo)
        out[key] = out.get(key, 0) + coeff
    return {m: c for m, c in out.items() if c}


def main(cert, system):
    t0 = time.time()
    sysbytes = open(system, "rb").read()
    with open(cert) as fh:
        head = json.loads(fh.readline())
        if hashlib.sha256(sysbytes).hexdigest() != head["raw29_sha256"]:
            print("REFCHECK FAILED: the system file is not the certificate's"); return 3
        raw = json.loads(sysbytes)
        rnames = raw["names"]
        names = head["names"]
        zero = set(head["zero"])
        line = head["line"]
        if line == "univ":
            onl = {}
            want = {v for v in rnames if v not in zero} | {"k"}
        else:
            coords = [Fraction(x) for x in line.split(":")]
            keys = PARAMS[-len(coords):]             # 2 numbers: (b, g); 3 numbers: (a, b, g)
            onl = dict(zip(keys, coords))
            if any(p in rnames for p in PARAMS if p not in onl):
                print("REFCHECK FAILED: a parameter of the system is neither on the line nor kept"); return 3
            want = {v for v in rnames if v not in zero and v not in onl} | {"s", "k"}
        if set(names) != want or len(names) != len(want):
            print(f"REFCHECK FAILED: variable list {names} is not {sorted(want)}"); return 3
        ctx = flint.fmpz_mpoly_ctx.get(tuple(names), "lex")
        idx = {v: i for i, v in enumerate(names)}
        gens = []
        for grp in sorted(raw["groups"], key=int):
            for text in raw["groups"][grp]:
                f = parse(text, rnames)
                top = max(sum(weight(v) * e for v, e in zip(rnames, m)) for m in f)
                h = {}
                for m, c in f.items():
                    if any(e and v in zero for v, e in zip(rnames, m)):
                        continue
                    ex = [0] * len(names)
                    w = 0
                    for v, e in zip(rnames, m):
                        if not e:
                            continue
                        w += weight(v) * e
                        if v in onl:
                            c = c * onl[v] ** e
                            ex[idx["s"]] += e
                        else:
                            ex[idx[v]] += e
                    ex[idx["k"]] += top - w
                    assert top - w >= 0
                    key = tuple(ex)
                    h[key] = h.get(key, 0) + c
                h = {m: c for m, c in h.items() if c}
                if h:
                    gens.append(h)
        nsys = len(gens)
        for text in head["extra"]:
            gens.append(parse(text, names))
        F = []
        for h in gens:
            cj = lcm(*[c.denominator for c in h.values()])
            F.append(ctx.from_dict({m: int(c * cj) for m, c in h.items()}))
        target = parse(head["target"], names)
        if any(c.denominator != 1 for c in target.values()):
            print("REFCHECK FAILED: target with fractions"); return 3
        den = int(fh.readline(), 16)
        if den == 0:
            print("REFCHECK FAILED: DEN = 0"); return 3
        cof = [dict() for _ in F]
        nl = 0
        for ln in fh:
            j, ex, num = ln.split()
            j = int(j)
            ex = tuple(int(x) for x in ex.split(","))
            if not 0 <= j < len(F) or len(ex) != len(names) or min(ex) < 0:
                print(f"REFCHECK FAILED: bad line {nl + 3}"); return 3
            d = cof[j]
            d[ex] = d.get(ex, 0) + int(num, 16)
            nl += 1
    t1 = time.time()
    total = ctx.from_dict({})
    used = 0
    for j, d in enumerate(cof):
        if d:
            used += 1
            total = total + ctx.from_dict(d) * F[j]
    rhs = ctx.from_dict({m: int(c) * den for m, c in target.items()})
    ok = (total - rhs) == ctx.from_dict({})
    t2 = time.time()
    print(f"system {system}: {nsys} generators after restriction (+{len(head['extra'])} extra); line {line}; "
          f"zero {sorted(zero)}; names {names}")
    print(f"certificate {cert}: {nl} lines, {used} generators used, DEN {den.bit_length()} bits, target "
          f"{head['target']}, degree {head['degree']}; read {t1 - t0:.1f} s, products {t2 - t1:.1f} s")
    if ok:
        print(f"REFCHECK OK: DEN * ({head['target']}) = sum_j C_j F_j exactly (fmpz_mpoly); sha256 of the "
              f"certificate {hashlib.sha256(open(cert, 'rb').read()).hexdigest()}")
        return 0
    print("REFCHECK FAILED: the identity does not hold")
    return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
