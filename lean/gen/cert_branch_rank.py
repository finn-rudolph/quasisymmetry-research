"""Generate C5 certificates from X89's two branch expansions, restricted to M160's nine rows.

Run from the repository root with SW_CORES=8-11 swarm/sw run X114 lean/gen/cert_branch_rank.py.
An optional --rows DIRECTORY uses an existing X89 row export. Every uncompressed row hash
is checked against X89's committed manifest before either expansion. The Python elimination
proposes column relations and minor indices. Their verification is in QS.Defs.CertBranchRank.
"""
import argparse
import gzip
from hashlib import sha256
from math import gcd, lcm, prod
from pathlib import Path
from random import Random
import re
import sys

from flint import fmpq
from certfmt import code, lit

ROOT = Path(__file__).resolve().parents[2]
X89 = ROOT / "swarm/X89"
sys.path.insert(0, str(X89))
import branch_rank as branch
import generators

DATA = ROOT / "lean/QS/Data"
MANIFEST = X89 / "verify.txt"
SOURCES = [MANIFEST, X89 / "branch_rank.py", X89 / "generators.py",
           ROOT / "swarm/M160/n0/branch9.py", ROOT / "swarm/X88/review/own.py",
           ROOT / "swarm/X64/lane/polys/C3.txt", ROOT / "swarm/X73/brief/res_L45.json"]


def prepare_rows(cache):
    generators.OUT = cache
    if not cache.is_dir():
        cache.mkdir(parents=True)
        generators.main()
    hashes = re.findall(r"^(\d\d) \S+ \d \d+ ([a-f0-9]{64})$", MANIFEST.read_text(), re.M)
    if len(hashes) != 24:
        raise ValueError("missing X89 row hashes")
    for index, expected in hashes:
        with gzip.open(cache / f"{index}.gz", "rb") as row:
            actual = sha256(row.read()).hexdigest()
        if actual != expected:
            raise ValueError(f"row {index} has sha256 {actual}, expected {expected}")
    return hashes[:9]


def pack(exponents):
    return code(tuple(map(int, exponents)), depth=0)


def integer_terms(poly, scale):
    terms = []
    for ex, q in poly.terms():
        a = q * scale
        if a.q != 1:
            raise ValueError("a denominator was not cleared")
        terms.append((int(a), pack(ex)))
    return sorted(terms, key=lambda term: term[1])


def denominator(polys):
    return lcm(*(int(q.q) for p in polys for q in p.coeffs()))


def null_vector(basis, pivots, free):
    """Back-substitute in X89's echelon basis, keeping a common polynomial denominator."""
    v = {free: branch.ONE}
    for col in reversed(pivots):
        row = basis[col]
        total = sum((row[j]*a for j, a in v.items() if j in row), branch.ZERO)
        if total:
            common = total.gcd(row[col])
            factor = row[col] // common
            v = {j: a*factor for j, a in v.items()}
            v[col] = -(total // common)
    den = denominator(v.values())
    entries = {m: integer_terms(p, den) for m, p in v.items()}
    content = gcd(*(a for vj in entries.values() for a, _ in vj))
    return {m: [(a//content, k) for a, k in vj] for m, vj in entries.items()}


def select_minor(gens, columns, pivots):
    """Find independent multiplier rows in the pivot columns at one natural point."""
    point = [1, 2, 3] + [0]*13
    for prime in (101, 103, 107, 109):
        kept, echelon = [], {}
        for i, f in enumerate(gens):
            den = denominator(f.values())
            specialized = {m: int(p(*point)*den) % prime for m,p in f.items()}
            for b in columns:
                v = [specialized.get(tuple(k-l for k,l in zip(c,b)), 0) for c in pivots]
                for j in range(len(v)):
                    a = v[j]
                    if not a:
                        continue
                    if j not in echelon:
                        echelon[j] = [w*pow(a, -1, prime) % prime for w in v]
                        kept.append((i, pack(b)))
                        break
                    v = [(w-a*p) % prime for w,p in zip(v,echelon[j])]
                if len(kept) == len(pivots):
                    return point, prime, kept
    raise ValueError("no full minor found at the chosen point")


def jet_decl(name, f):
    den = denominator(f.values())
    blocks = [f"({pack(m)}, {lit(integer_terms(p, den))})"
              for m,p in sorted(f.items(), key=lambda t: pack(t[0]))]
    return f"def {name} : Jet := ⟨[\n  " + ",\n  ".join(blocks) + f"], {den}⟩"


def certificate(gens, columns, power):
    extra = [{(0,0,power): branch.ONE}] if power else []
    rows = gens + extra
    basis = branch.echelon(rows)
    pivots = sorted(basis, key=branch.order)
    if len(pivots) != [18,25,19,18][power]:
        raise ValueError(f"unexpected candidate rank {len(pivots)}")
    relations = []
    for m in columns:
        if m in basis:
            continue
        v = null_vector(basis, pivots, m)
        weights = [f"({pack(j)}, {lit(p)})" for j,p in v.items() if j != m]
        relations.append(f"⟨{pack(m)}, {lit(v[m])}, [" + ", ".join(weights) + "]⟩")
    point, prime, kept = select_minor(rows, columns, pivots)
    jetlist = "jets" if not extra else f"jets ++ [⟨[({pack((0,0,power))}, [(1,0)])], 1⟩]"
    return (f"def cert{power} : Certificate where\n  order := 4\n  rank := {len(pivots)}\n"
            f"  generators := {jetlist}\n  pivots := {list(map(pack, pivots))}\n"
            + "  relations := [\n    " + ",\n    ".join(relations) + "]\n"
            + f"  point := {point}\n  rows := {kept}\n  prime := {prime}")


def rational(x):
    return str(x.p) if x.q == 1 else f"({x.p} / {x.q})"


def sample(gens, centre):
    rng = Random(114)
    samples = []
    for _ in range(2):
        params = [fmpq(rng.choice([-3,-2,-1,1,2,3]), rng.randint(1,3)) for _ in range(16)]
        local = [fmpq(rng.choice([-2,-1,1,2]), rng.randint(1,3)) for _ in range(3)]
        expected = [sum((p(*params)*prod(x**i for x,i in zip(local,m))
                          for m,p in f.items()), fmpq(0)) for f in gens]
        args = [", ".join(map(rational, v)) for v in (local, params, expected)]
        samples.append(f"#guard values {centre.upper()}.jets [{args[0]}] [{args[1]}] == [{args[2]}]")
    return samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=Path, default=ROOT / "lean/scratch/X114/rows")
    hashes = prepare_rows(parser.parse_args().rows)
    provenance = "\n".join(f"{p.relative_to(ROOT)} sha256 {sha256(p.read_bytes()).hexdigest()}"
                           for p in SOURCES)
    provenance += "\nX89 uncompressed rows used by C5 (index and sha256)\n" + "\n".join(
        f"{i} {h}" for i,h in hashes)
    columns = sorted(branch.monomials(3, branch.CUTOFF), key=pack)
    tests = []
    for centre in ("u","v"):
        # original is X89's 24-row routine. The implicit solution uses row 0 and only
        # rows 1,...,8 enter the residual list, exactly as in M160 branch9.original.
        jets = branch.remove_eta(branch.original(centre)[:9])
        names = [f"jet{i}" for i in range(1, 9)]
        body = [jet_decl(n,f) for n,f in zip(names,jets)]
        body.append("def jets : List Jet := [" + ", ".join(names) + "]")
        body.extend(certificate(jets, columns, power) for power in range(4))
        if centre == "v":
            body.append("""/-- Add t−1 to the coefficient of sh in the numerator of the first jet.
The selected minor at t=1 stays the same. -/
noncomputable def changedJet : Jet :=
  {jet1 with terms := jet1.terms.map fun (m,p) =>
    (m, if m == 65792 then addP [(-1,0),(1,1)] p else p)}

noncomputable def changedSource : Certificate := {cert0 with generators := changedJet :: jets.tail}
def singularPoint : Certificate := {cert0 with point := List.replicate cert0.point.length 0}
def zeroDiagonal : Certificate :=
  {cert0 with relations := cert0.relations.map fun r => {r with diagonal := []}}
def missingColumn : Certificate := {cert0 with relations := cert0.relations.tail}""")
        ns = f"QS.Cert.BranchRank.Examples.{centre.upper()}"
        path = DATA / f"CertBranchRank{centre.upper()}.lean"
        path.write_text("module\n\npublic import QS.Defs.CertBranchRank\n\n"
                        + f"/-! Generated by lean/gen/cert_branch_rank.py. Chart {centre} = 1.\n"
                        + provenance + " -/\n\nset_option compiler.extract_closed false\n\n"
                        + f"@[expose] public section\n\nnamespace {ns}\n\n"
                        + "\n\n".join(body) + f"\n\nend {ns}\n")
        tests.extend(sample(jets, centre))
        print(f"wrote {path.name}, {path.stat().st_size} bytes", flush=True)
    (ROOT / "lean/QS/Tests/CertBranchRank.lean").write_text("""module

import QS.Data.CertBranchRankU
meta import QS.Data.CertBranchRankU
import QS.Data.CertBranchRankV
meta import QS.Data.CertBranchRankV

/-! Generated by lean/gen/cert_branch_rank.py. Compare the packed jets at two
rational points in each chart with FLINT evaluation of the unencoded residuals. -/

open QS.Cert.BranchRank QS.Cert.BranchRank.Examples

private def monomialAt (x : List ℚ) (m : ℕ) : ℚ :=
  (x.zipIdx.map fun (v,i) => v ^ QS.Cert.digit m i).prod

private def values (fs : List Jet) (localPoint params : List ℚ) : List ℚ :=
  fs.map fun f =>
    (f.terms.map fun (m,q) => monomialAt localPoint m *
      (q.map fun (a,k) => (a : ℚ) * monomialAt params k).sum).sum / f.den

""" + "\n\n".join(tests) + "\n")


if __name__ == "__main__":
    main()
