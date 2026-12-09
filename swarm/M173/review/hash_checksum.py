"""M173 referee: is the frozen checkSum (lean/QS/Defs/CertCheck.lean) affected by the kernel hash pitfall when the
*coefficients* share their low 64 bits? (The lane tested only the codes, by permuting digits.)

Reads the frozen A1 data (lean/QS/Data/CertA1Rows.lean, CertA1.lean: X0, X1, X3, X4 and the cofactors q4, q3, q1, q0),
multiplies every coefficient of every polynomial by S (the identity sum q X = 0 still holds, scaled by S^2), and writes
scratch/M173R/hcs_<tag>.lean, which imports the frozen checker itself (`import QS.Defs.CertCheck`) and runs
`QS.Cert.checkSum` on the scaled data by `decide +kernel`. Also writes hcs_frozen.lean: the frozen theorem's own
call `checkSum QS.Cert.A1.a1` on the imported frozen data.
  S = 1            the data as frozen (inline copy)
  S = 2^45         M152-like 2-adic content (inputs spread mod 2^64, every product 0 mod 2^64)
  S = 2^45 + k     k odd, 41 bits: the same size as 2^45, low bits spread (control)
  S = 2^64         every coefficient 0 mod 2^64
  S = 2^64 + K     K odd, 63 bits: the same size as 2^64, low bits spread (control)
Prints, per variant, the number of distinct low-64-bit classes among the input coefficients and the products.
usage: swarm/sw run M173 swarm/M173/review/hash_checksum.py
"""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "lean/QS/Data"
OUT = ROOT / "scratch/M173R"
OUT.mkdir(parents=True, exist_ok=True)

TERM = re.compile(r"\(\s*(Int\.ofNat \(nat_lit (\d+)\)|Int\.negSucc \(nat_lit (\d+)\)|(-?\d+))\s*,\s*(?:nat_lit )?(\d+)\s*\)")
DEF = re.compile(r"^def (\w+) : CPoly :=\s*\n?\s*(.*?)(?=\n\n|\n/--|\ndef |\nend )", re.S | re.M)


def terms(body):
    out = []
    for m in TERM.finditer(body):
        if m.group(2) is not None:
            c = int(m.group(2))
        elif m.group(3) is not None:
            c = -int(m.group(3)) - 1
        else:
            c = int(m.group(4))
        out.append((c, int(m.group(5))))
    return out


polys = {}
for fn in ("CertA1Rows.lean", "CertA1.lean"):
    s = (DATA / fn).read_text()
    for m in DEF.finditer(s):
        name, body = m.group(1), m.group(2)
        if body.startswith("List.flatten"):
            parts = re.findall(r"\w+", body[len("List.flatten"):])
            polys[name] = [t for p in parts for t in polys[p]]
        else:
            polys[name] = terms(body)
pairs = [("q4", "X4"), ("q3", "X3"), ("q1", "X1"), ("q0", "X0")]
for q, x in pairs:
    assert polys[q] and polys[x], (q, x)
nprod = sum(len(polys[q]) * len(polys[x]) for q, x in pairs)
print("products:", nprod, {k: len(polys[k]) for q, x in pairs for k in (q, x)})

# the identity itself, in Python: sum of q * X = 0 (codes add without carry: checked by the kernel's checker)
acc = Counter()
for q, x in pairs:
    for c1, m1 in polys[q]:
        for c2, m2 in polys[x]:
            acc[m1 + m2] += c1 * c2
assert all(v == 0 for v in acc.values()), "A1 sum is not zero"


def lit(c):
    return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"


def write(tag, S):
    out = ["import QS.Defs.CertCheck", "set_option autoImplicit false", "set_option profiler true",
           "set_option Elab.async false", "open QS.Cert", "namespace R173C"]
    coeffs, prods = [], []
    for q, x in pairs:
        for name in (q, x):
            v = [(c * S, m) for c, m in polys[name]]
            coeffs += [c for c, _ in v]
            parts = []
            for i in range(0, len(v), 256):
                out.append(f"noncomputable def {name}_{i // 256} : CPoly := "
                           f"[{', '.join(f'({lit(c)}, nat_lit {m})' for c, m in v[i:i + 256])}]")
                parts.append(f"{name}_{i // 256}")
            out.append(f"noncomputable def {name} : CPoly := List.flatten [{', '.join(parts)}]")
        prods += [c1 * c2 * S * S for c1, _ in polys[q] for c2, _ in polys[x]]
    out.append(f"theorem a1_{tag} : checkSum [{', '.join(f'({q}, {x})' for q, x in pairs)}] = true := by decide +kernel")
    out.append("end R173C\n")
    f = OUT / f"hcs_{tag}.lean"
    f.write_text("\n\n".join(out))
    lc = Counter(abs(c) % 2 ** 64 for c in coeffs)
    lp = Counter(abs(c) % 2 ** 64 for c in prods)
    print(f"{tag}: S = {S}: {len(coeffs)} input coefficients in {len(lc)} low-64 classes (largest {max(lc.values())}); "
          f"{len(prods)} products in {len(lp)} classes (largest {max(lp.values())}); {f.stat().st_size} bytes")


write("s1", 1)
write("s45", 2 ** 45)
write("s45k", 2 ** 45 + 0x1F3A5C7B9D1)
write("s64", 2 ** 64)
write("s64k", 2 ** 64 + 0x9E3779B97F4A7C15)
(OUT / "hcs_frozen.lean").write_text(
    "import QS.Data.CertA1\nset_option profiler true\nset_option Elab.async false\n"
    "theorem a1_frozen : QS.Cert.checkSum QS.Cert.A1.a1 = true := by decide +kernel\n")
