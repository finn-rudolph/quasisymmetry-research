"""Referee check for M167: decode the generated Lean files and re-verify, independently of the lane's
generator and of swarm/M146/attach/rows/laurent.py, that

1. every operand stored in the Lean file is a rational multiple of the named row of rows_chart.txt (or of a
   specialization of it), and the stored D_x are the field of field.txt times one integer;
2. the identity  sum_i q_i * X_i = 0  holds for the decoded data, with my own parser and arithmetic (exact,
   dict-based; D computed from field.txt by my own derivative);
3. no product of codes carries: for each pair (q, X) the field sums stay below 256 (so the kernel's code
   arithmetic is the monomial arithmetic).

Usage (repository root):  swarm/sw run M167 swarm/M167/review/decode_check.py <lean file> [<lean file> ...]
Only plain linear identities (`checkLin` theorems of linear_identity) are handled.
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROWS = Path("swarm/M146/attach/rows")
CHART = ["t", "c", "d", "a", "u", "v", "e"]
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
NAMES = CHART + CONST
NV = len(NAMES)
IDX = {n: i for i, n in enumerate(NAMES)}
INV = {"ti": "t", "ci": "c", "di": "d"}
# the lane's truncations (ring homomorphisms setting these variables to 0), as defined in pilot/gen.py LADDER
LADDER = {
    "L2": ["hFFFF", "mFFF", "mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG", "omF", "hFF", "hF", "e", "a", "v",
           "u", "dl"],
    "L25": ["hFFFF", "mFFF", "mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG", "omF", "hFF", "hF", "e", "a", "v", "u"],
    "L3": ["hFFFF", "mFFF", "mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG", "omF", "hFF", "hF", "e", "a"],
}


# ---------------------------------------------------------------- Singular-syntax parser (my own)
def parse_poly(s):
    s = s.replace(" ", "").replace("\n", "")
    out = {}
    for m in re.finditer(r"([+-]?)([^+-]+)", s):
        sign, body = m.group(1), m.group(2)
        coef = Fr(-1 if sign == "-" else 1)
        ex = [0] * NV
        for f in body.split("*"):
            if "^" in f:
                b, e = f.split("^")
                e = int(e)
            else:
                b, e = f, 1
            if re.fullmatch(r"\d+(/\d+)?", b):
                coef *= Fr(b) ** e
            elif b in INV:
                ex[IDX[INV[b]]] -= e
            else:
                ex[IDX[b]] += e
        k = tuple(ex)
        out[k] = out.get(k, 0) + coef
        if out[k] == 0:
            del out[k]
    return out


def read_defs(path):
    txt = path.read_text()
    defs = {}
    for m in re.finditer(r"poly\s+(\w+)\s*=\s*([^;]*);", txt):
        defs[m.group(1)] = parse_poly(m.group(2))
    return defs


# ---------------------------------------------------------------- arithmetic
def add_into(acc, p, c=1):
    for k, v in p.items():
        w = acc.get(k, 0) + c * v
        if w:
            acc[k] = w
        else:
            acc.pop(k, None)
    return acc


def mul(p, q):
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            w = out.get(k, 0) + v1 * v2
            if w:
                out[k] = w
            else:
                del out[k]
    return out


def deriv(p, i):
    out = {}
    for k, v in p.items():
        if k[i]:
            kk = list(k)
            kk[i] -= 1
            out[tuple(kk)] = out.get(tuple(kk), 0) + v * k[i]
    return {k: v for k, v in out.items() if v}


def D(p, field):
    out = {}
    for i, x in enumerate(CHART):
        dp = deriv(p, i)
        if dp:
            add_into(out, mul(dp, field[x]))
    return out


# ---------------------------------------------------------------- Lean file decoding
LIT = re.compile(r"\((Int\.ofNat|Int\.negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")


def lit_terms(s):
    out = []
    for kind, a, m in LIT.findall(s):
        c = int(a) if kind == "Int.ofNat" else -int(a) - 1
        out.append((c, int(m)))
    return out


def fields(m):
    return [(m >> (8 * i)) & 255 for i in range(NV)]


def decode(terms, depth):
    out = {}
    for c, m in terms:
        f = fields(m)
        assert m >> (8 * NV) == 0, "code beyond 21 fields"
        ex = tuple(f[i] - 16 * depth if i < 3 else f[i] for i in range(NV))
        assert ex not in out, "duplicate code"
        out[ex] = Fr(c)
    return out


def split_pairs(s):
    """Split the theorem's list body '[(A, X), (B, Y), ...]' at depth-1 commas."""
    s = s.strip()
    assert s[0] == "[" and s[-1] == "]"
    s = s[1:-1]
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur).strip())
    return parts


def parse_lean(path):
    txt = path.read_text()
    chunks = {}
    for m in re.finditer(r"def (\w+) : Poly :=\n  (\[.*?\])\n", txt):
        chunks[m.group(1)] = lit_terms(m.group(2))
    data = {}
    for m in re.finditer(r"def (\w+) : Poly := List\.flatten \[([^\]]*)\]", txt):
        data[m.group(1)] = [t for cn in m.group(2).split(", ") for t in chunks[cn]]
    thm = re.search(r"theorem (\w+)_pass : checkLin (\d+) \[([^\]]*)\]\n  (.*?) = true := by", txt, re.S)
    assert thm, "no checkLin pass theorem"
    guard, ins, body = int(thm.group(2)), thm.group(3).split(", "), thm.group(4)
    pairs = []
    for p in split_pairs(body):
        assert p[0] == "(" and p[-1] == ")"
        inner = p[1:-1]
        k = inner.rindex("], ")
        q, X = inner[:k + 1], inner[k + 3:].strip()
        md = re.fullmatch(r"\(derivD fld1 (\w+)\)", X)
        pairs.append((lit_terms(q), ("D", md.group(1)) if md else ("row", X)))
    return data, guard, ins, pairs


# ---------------------------------------------------------------- check
def ratio(p, q):
    """p = r q for a rational r? Return r or None."""
    if set(p) != set(q):
        return None
    k0 = next(iter(p))
    r = Fr(p[k0]) / q[k0]
    return r if all(Fr(p[k]) == r * q[k] for k in p) else None


def specialize_zero(p, zero_vars):
    zi = [IDX[z] for z in zero_vars]
    return {k: v for k, v in p.items() if all(k[i] == 0 for i in zi)}


def main(files):
    rows = read_defs(ROWS / "rows_chart.txt")
    fieldd = read_defs(ROWS / "field.txt")
    field = {x: fieldd["D_" + x] for x in CHART}
    print("rows parsed:", {k: len(v) for k, v in rows.items()})
    for f in files:
        path = Path(f)
        data, guard, ins, pairs = parse_lean(path)
        has_D = any(k == "D" for _, (k, _) in pairs)
        T = 3 if has_D else 2
        print(f"== {path.name}: inputs {ins}, {len(pairs)} pairs, depth {T}")
        # 1. operands against the rows
        dec = {}
        for nm in ins:
            dec[nm] = decode(data[nm], 1)
        lvl = re.match(r"A1(L2|L25|L3)_", path.name)
        zero = LADDER[lvl.group(1)] if lvl else []
        for nm in ins:
            if nm.startswith("D_"):
                r = ratio(dec[nm], field[nm[2:]])
                print(f"  {nm}: {len(dec[nm])} terms, = {r} * field.txt D_{nm[2:]}")
                assert r is not None
                continue
            base = nm[1:] if nm.startswith("D") and nm[1:] in rows else nm
            ref = rows.get(base)
            if ref is None:
                print(f"  {nm}: no row of that name (truncation or constructed); not compared")
                continue
            if nm != base:
                ref = D(ref, field)
            ref = specialize_zero(ref, zero)
            r = ratio(dec[nm], ref)
            print(f"  {nm}: {len(dec[nm])} terms, = {r} * {'D ' if nm != base else ''}{base}"
                  f"{' (vars set to 0: ' + ' '.join(zero) + ')' if zero else ''}")
            assert r is not None, nm
        # 2. the identity, and 3. no carry
        Dfield = {x: dec["D_" + x] for x in CHART} if has_D else None
        total, nprod, worst = {}, 0, [0] * NV
        for q, (kind, X) in pairs:
            qd = decode(q, T - 2 if kind == "D" else T - 1)
            Xd = dec[X]
            if kind == "D":
                # the kernel computes D'(X) = sum_x dX/dx * D_x(stored); its codes are depth 2
                for i, x in enumerate(CHART):
                    dX = deriv(Xd, i)
                    if not dX:
                        continue
                    Dx = dec["D_" + x]
                    # field maxima of the depth-2 product codes, then with the cofactor (depth 1)
                    for j in range(NV):
                        mx = (max(k[j] for k in dX) + (16 if j < 3 else 0)) + \
                             (max(k[j] for k in Dx) + (16 if j < 3 else 0)) + \
                             (max(k[j] for k in qd) + (16 * (T - 2) if j < 3 else 0))
                        worst[j] = max(worst[j], mx)
                    nprod += len(dX) * len(Dx)
                DX = {}
                for i, x in enumerate(CHART):
                    dX = deriv(Xd, i)
                    if dX:
                        add_into(DX, mul(dX, dec["D_" + x]))
                add_into(total, mul(qd, DX))
                nprod += len(qd) * len(DX)
            else:
                for j in range(NV):
                    mx = (max(k[j] for k in Xd) + (16 if j < 3 else 0)) + \
                         (max(k[j] for k in qd) + (16 * (T - 1) if j < 3 else 0))
                    worst[j] = max(worst[j], mx)
                add_into(total, mul(qd, Xd))
                nprod += len(qd) * len(Xd)
        print(f"  identity sum q_i X_i: {len(total)} terms left ({'HOLDS' if not total else 'FAILS'}); "
              f"products {nprod}; largest field sum {max(worst)} (< 256: {max(worst) < 256})")
        # lower bound of the Laurent fields in every product (no borrow in derivP needs >= 1 at depth 1)
        assert not total
        assert max(worst) < 256
    print("all checks passed")


if __name__ == "__main__":
    main(sys.argv[1:])
