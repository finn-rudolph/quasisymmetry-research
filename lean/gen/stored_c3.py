"""M160 C3. Rebuild the six *full* Macaulay matrices from the primitive generators in Lean.

Run: SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_c3.py
The optional --order/--pos select a pilot without changing the selected module's contents.
Checks the universal source rows against M160 and each dense selected minor against M173.
"""
import argparse
import gzip
import hashlib
import json
import math
import re
import sys

from flint import fmpq_mpoly_ctx

from cert_elim_det import cpoly, pack_minor, run_steps
from stored_io import Modules, ROOT, ls

sys.path.insert(0, str(ROOT / "swarm/X89"))
import generators
from lifts import corrected, sources
from state_ranks import macaulay

M160 = ROOT / "swarm/M160/n0"
# Reuse checked source bytes if a previous reconstruction is present.
old_cache = M160.parent / "scratch/rows"
generators.OUT = old_cache if all((old_cache / f"{i:02d}.gz").is_file() for i in range(24)) else ROOT / "scratch/X106/rows"
SOURCES = [
    "swarm/M160/n0/state_minors9.json", "swarm/M160/n0/lifts9.json", "swarm/M160/n0/verify9.txt",
    "swarm/M173/pilot/gen_sha256.txt", "swarm/X64/lane/polys/C3.txt", "swarm/X73/brief/res_L45.json",
    "swarm/M160/n0/state_ranks9.py", "swarm/M160/n0/common.py", "swarm/X89/generators.py",
    "swarm/X88/review/own.py", "swarm/X89/lifts.py", "swarm/X89/state_ranks.py",
]
HEAD = "@[expose] public section\n\nnamespace QS.Cert.Data.C3\n\nnoncomputable section\n\n"
END = "\n\nend\n\nend QS.Cert.Data.C3"


def verify_rows():
    if not all((generators.OUT / f"{i:02d}.gz").is_file() for i in range(24)):
        generators.OUT.mkdir(parents=True, exist_ok=True)
        generators.main()
    expected = re.findall(r"^\d\d \S+ \d \d+ ([0-9a-f]{64})$", (M160 / "verify9.txt").read_text(), re.M)
    assert len(expected) == 24
    for i, h in enumerate(expected):
        with gzip.open(generators.OUT / f"{i:02d}.gz", "rb") as stream:
            assert hashlib.file_digest(stream, "sha256").hexdigest() == h


def primitive(f, ws):
    exs = sorted((tuple(map(int, ex)), c) for ex, c in f.terms())
    den = math.lcm(*(int(c.q) for _, c in exs))
    vals = [int(c.p) * (den // int(c.q)) for _, c in exs]
    content = math.gcd(*vals)
    degs = {sum(a*b for a, b in zip(ex, ws, strict=True)) for ex, _ in exs}
    assert len(degs) == 1 and all(max(ex) < 256 for ex, _ in exs)
    terms = [(z // content, sum(a << (8*i) for i, a in enumerate(ex))) for ((ex, _), z) in zip(exs, vals)]
    return degs.pop(), terms


def compress(row):
    slots = []
    while row:
        x = row % (1 << 72)
        assert x < 1 << 18
        slots.append(x)
        row >>= 72
    return sum(x << (18*i) for i, x in enumerate(slots))


def write_generators(mods, where, ring, fs, ws):
    name = f"{ring}{where}"
    defs = []
    pairs = []
    for i, f in enumerate(fs):
        if not f:
            continue
        deg, terms = primitive(f, ws)
        defs.append(f"def {name}P{i} : CPoly :=\n  {cpoly(terms)}")
        pairs.append(f"({deg}, {name}P{i})")
    defs.append(f"def {name} : List (ℕ × CPoly) :=\n  {ls(pairs)}")
    module = f"NZeroC3{ring.title()}{where}"
    mods.write("Data", module, ["QS.Defs.CertMacaulay"], HEAD + "\n\n".join(defs) + END,
               f"`QS.Cert.Data.C3.{name}` and its primitive generators",
               f"M160 C3, direction {where}, variables {fs[0].context().names()}")
    return module, name


def write_tie(mods, suffix, polys, source_module, fs, ws, n):
    """Store the column lists produced by M160, and separately check their monomial meaning."""
    name = "stored" + suffix
    data, checks, blocks, ties = [], [], [], []
    for i, f in enumerate(fs):
        if not f:
            continue
        rows, _ = macaulay([f], ws, n, True)
        js = f"{name}Indices{i}"
        p = f"{polys}P{i}"
        d, _ = primitive(f, ws)
        literal = ",\n   ".join(ls("nat_lit " + str(j) for j in sorted(row)) for row in rows)
        data.append(f"def {js} : List (List ℕ) :=\n  [{literal}]")
        blocks.append(f"Macaulay.withCoefficients {p} {js}")
        checks.append(f"private theorem indices{i} : {js} = Macaulay.indices {ls(ws)} {n} {d} {p} "
                      ":= by decide +kernel")
        ties.append(f"indices{i}")
    data.append(f"def {name} : List (List (ℕ × ℤ)) :=\n  {ls(blocks)}.flatten")
    module = f"NZeroC3{suffix}Rows"
    mods.write("Data", module, [f"QS.Data.{source_module}"], HEAD + "\n\n".join(data) + END,
               f"`QS.Cert.Data.C3.{name}` and its column indices", "M160 state_ranks9.py, all Macaulay rows")
    checks.append(f"""public theorem tie{suffix} : {name} = Macaulay.rows {ls(ws)} {n} {polys} := by
  unfold {name}
  rw [{", ".join(ties)}]
  rfl""")
    proof = module + "Tie"
    mods.write("Proofs", proof, [f"QS.Data.{module}"],
               "namespace QS.Cert.Data.C3\n\n" + "\n\n".join(checks) + "\n\nend QS.Cert.Data.C3", "", "")
    return name, module, proof


def write_case(mods, fs, ws, n, N, w, where, source_module, polys, hashes):
    rows, ncols = macaulay(fs, ws, n, True)
    idx, omit = w["rows"], w["omit_columns"]
    cols = [j for j in range(ncols) if j not in omit]
    dense = [[rows[i].get(j, 0) for j in cols] for i in idx]
    # The determinant residue here is just part of the byte-level cross-check of M173's export.
    from flint import nmod_mat
    residue = int(nmod_mat(dense, 65521).det())
    exact_export = json.dumps(dict(order=N, matrix=dense, det_mod_65521=residue)).encode()
    assert hashlib.sha256(exact_export).hexdigest() == hashes[f"minors/minor{N}_{where}.json"]
    c = dict(p=65521, rows=[sorted(row.items()) for row in rows], ncols=ncols, rowSel=idx, omitCols=omit)
    cuts = [0, 25, 60, 115, 207] if N == 560 else [N // 2]
    packed = pack_minor(c)
    last, cps = 0, []
    suffix = f"D{where}N{N}"
    cert = f"cert{suffix}"
    stored, matrix_module, tie_proof = write_tie(mods, suffix, polys, source_module, fs, ws, n)
    imports = [f"QS.Data.{matrix_module}"]
    for stop in cuts:
        packed = run_steps(65521, N, stop-last, N-last, packed)
        assert packed is not None
        compact = [compress(r) for r in packed]
        width = 1 << (N-stop).bit_length()
        blocks = [1 << i for i in reversed(range(width.bit_length()-1))]
        cp = f"cp{suffix}S{stop}"
        module = f"NZeroC3{suffix}S{stop}"
        vec = ls(f"nat_lit {hex(r)}" for r in compact)
        body = (f"def {cp} : List ℕ :=\n  ({vec} : List ℕ).map "
                f"(Macaulay.expandCheckpoint {ls(blocks)} {width})")
        mods.write("Data", module, ["QS.Defs.CertMacaulay"], HEAD + body + END, f"`QS.Cert.Data.C3.{cp}`",
                   f"M160 C3 {where}, order {N}, checkpoint after {stop} eliminations")
        imports.append(f"QS.Data.{module}")
        cps.append(f"({stop-last}, {cp})")
        last = stop
    assert run_steps(65521, N, N-last, N-last, packed) == []
    module = f"NZeroC3{suffix}"
    data = f"""def {cert} : MinorCert where
  p := 65521
  ncols := (Macaulay.columns {ls(ws)} {n}).length
  rows := {stored}
  rowSel := {ls(idx)}
  omitCols := {ls(omit)}
  cps := {ls(cps)}"""
    mods.write("Data", module, imports, HEAD + data + END, f"`QS.Cert.Data.C3.{cert}`",
               f"M160 C3 {where}, original selection in the {len(rows)} by {ncols} matrix")
    statement = f"{module}Accept"
    reading = (f"M160 n0/state_ranks9.py, C3 at {where}. The order-{N} minor of the full "
               f"{len(rows)} by {ncols} degree-{n} Macaulay matrix passes form 8a.")
    modbegin = "namespace QS\nopen Cert Cert.Data.C3\n\n"
    conjunction = (f"{cert}.rows = Macaulay.rows {ls(ws)} {n} {polys} ∧\n  "
                   f"Macaulay.homogeneous {ls(ws)} {polys} = true ∧\n"
                   f"  {cert}.rows.length = {len(rows)} ∧ {cert}.ncols = {ncols} ∧ "
                   f"{cert}.rowSel.length = {N} ∧\n  minorHead {cert} = true ∧\n  "
                   f"∀ k ≤ {cert}.cps.length, minorSeg {cert} k = true")
    mods.write("Statements", statement, [f"QS.Data.{module}"],
               "@[expose] public section\n\n" + modbegin + f"/-- {reading} -/\ndef {statement} : Prop :=\n  "
               + conjunction + "\n\nend QS", f"`QS.{statement}`", reading)
    proofs = [f"private theorem segment{i} : minorSeg {cert} {i} = true := by decide +kernel"
              for i in range(len(cuts)+1)]
    alts = " ∨ ".join(f"k = {i}" for i in range(len(cuts)+1))
    pats = " | ".join("rfl" for _ in range(len(cuts)+1))
    proofs.append(f"""public theorem {statement}.proof : {statement} := by
  refine ⟨tie{suffix}, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, fun k hk => ?_⟩
  change k ≤ {len(cuts)} at hk
  rcases (by omega : {alts}) with {pats}
""" + "\n".join(f"  · exact segment{i}" for i in range(len(cuts)+1)))
    mods.write("Proofs", statement, [f"QS.Statements.{statement}", f"QS.Proofs.{tie_proof}"],
               modbegin + "\n\n".join(proofs) + "\n\nend QS", "", "")
    print(module, len(rows), ncols, N, residue, flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pos", choices=["123", "135"])
    ap.add_argument("--order", type=int, choices=[161, 203, 560])
    args = ap.parse_args()
    verify_rows()
    mods = Modules(__file__, SOURCES)
    hashes = dict(reversed(line.split()) for line in (ROOT / SOURCES[3]).read_text().splitlines()
                  if line and not line.startswith("#"))
    wit, rels = (json.loads((ROOT / path).read_text()) for path in SOURCES[:2])
    for where in ([args.pos] if args.pos else ["135", "123"]):
        b, f = sources(tuple(map(int, where)))
        full = [f[i] for i in range(9)] + [corrected(r, b, f) for r in rels]
        R = fmpq_mpoly_ctx.get(("u", "v", "e", "h"))
        u, v, e, h = R.gens()
        hyper = [p.compose(-u-v, u, v, e, h, ctx=R) for p in full]
        for ring, fs, ws, plan in [("hyper", hyper, [1,1,2,1], [(10,161,1), (11,203,2)]),
                                    ("full", full, [1,1,1,2,1], [(10,560,0)])]:
            cases = [(n,N,k) for n,N,k in plan if not args.order or N == args.order]
            if cases:
                module, name = write_generators(mods, where, ring, fs, ws)
                for n, N, k in cases:
                    write_case(mods, fs, ws, n, N, wit[k], where, module, name, hashes)
    mods.register()


if __name__ == "__main__":
    main()
