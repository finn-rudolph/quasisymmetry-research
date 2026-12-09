"""M173: does the kernel's low-64-bit literal hash slow the frozen `checkSum` (lean/QS/Defs/CertCheck.lean)?

Takes M167's A1L4 identity (Theorem A's A1, 24 012 products; scratch/M167/gen_out/A1L4_kernelrec.lean), and writes
two files that run the frozen checker's functions (copied verbatim from CertCheck.lean into a scratch namespace) on
  (a) the codes as they are (digits 0-6 = t c d a u v eta, 7-20 = the constants: the low 64 bits are digits 0-7);
  (b) the same polynomials with the digits permuted, digit i -> 20 - i (the constants in the low digits), re-sorted.
(b) is the same identity in a different variable order (the meaning allows any order: M169 design item 3).
Prints the number of distinct codes per low-64-bit class for the inputs and the products of both.
usage: swarm/sw run M173 swarm/M173/pilot/hash_codes.py
"""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "scratch/M167/gen_out/A1L4_kernelrec.lean"
OUT = ROOT / "scratch/M173/gen"
s = SRC.read_text()
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")


def terms(txt):
    return [((int(c) if k == "ofNat" else -int(c) - 1), int(m)) for k, c, m in TERM.findall(txt)]


chunks = {m.group(1): terms(m.group(2)) for m in re.finditer(r"noncomputable def (\w+_\d+) : Poly :=\s*\[(.*?)\]\n", s, re.S)}
polys = {}
for m in re.finditer(r"noncomputable def (\w+) : Poly := List\.flatten \[(.*?)\]", s):
    polys[m.group(1)] = [t for nm in m.group(2).split(", ") for t in chunks[nm]]
thm = s[s.index("theorem A1L4_kernelrec_pass"):s.index("theorem A1L4_kernelrec_control")]
pairs = [(terms(q), x) for q, x in re.findall(r"\(\[(.*?)\], (\w+)\)", thm)]
assert len(pairs) == 4 and all(x in polys for _, x in pairs)


def perm(code):
    d = [(code >> (8 * i)) & 255 for i in range(21)]
    assert code >> (8 * 21) == 0
    return sum(d[i] << (8 * (20 - i)) for i in range(21))


core = (ROOT / "lean/QS/Defs/CertCheck.lean").read_text()
core = core[core.index("noncomputable section"):core.index("end QS.Cert")].replace("ℤ", "Int").replace("ℕ", "Nat")
head = ("set_option autoImplicit false\nnamespace M173H\nabbrev CPoly := List (Int × Nat)\n\n" + core +
        "\nset_option profiler true\nset_option Elab.async false\n")


def lit(c, m):
    return f"({'Int.ofNat (nat_lit %d)' % c if c >= 0 else 'Int.negSucc (nat_lit %d)' % (-c - 1)}, nat_lit {m})"


def write(tag, f):
    out = [head]
    P = {k: sorted(((c, f(m)) for c, m in v), key=lambda t: t[1]) for k, v in polys.items()}
    Q = [(sorted(((c, f(m)) for c, m in q), key=lambda t: t[1]), x) for q, x in pairs]
    for k, v in P.items():
        parts = []
        for i in range(0, len(v), 256):
            out.append(f"noncomputable def {k}_{i // 256} : CPoly := [{', '.join(lit(c, m) for c, m in v[i:i + 256])}]")
            parts.append(f"{k}_{i // 256}")
        out.append(f"noncomputable def {k} : CPoly := List.flatten [{', '.join(parts)}]")
    cs = ", ".join(f"([{', '.join(lit(c, m) for c, m in q)}], {x})" for q, x in Q)
    out.append(f"theorem A1L4_{tag}_pass : checkSum [{cs}] = true := by decide +kernel")
    out.append(f"#print axioms A1L4_{tag}_pass")
    out.append("end M173H\n")
    (OUT / f"HASH_A1L4_{tag}.lean").write_text("\n\n".join(out))
    codes = {m for v in P.values() for _, m in v}
    prods = {a + b for q, x in Q for _, a in q for _, b in P[x]}
    for name, cs_ in (("inputs", codes), ("products", prods)):
        cl = Counter(c % 2 ** 64 for c in cs_)
        print(f"{tag}: {name}: {len(cs_)} distinct codes, {len(cl)} low-64 classes, mean {len(cs_) / len(cl):.1f}, "
              f"largest {max(cl.values())}")


write("orig", lambda m: m)
write("perm", perm)
