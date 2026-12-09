"""M173: export the N = 0 C3 integer minors (M160 state_minors9.json; orders 560, 161, 203) as integer matrices.

Reuses M160's row set and X89's Macaulay construction exactly as `swarm/M160/n0/state_ranks9.py` does (rows 0-8 and
the five lifts of lifts9.json, direction (1,3,5) and (1,2,3)); writes one JSON per minor into scratch/M173/minors/
with the matrix, its residue mod 65521 (flint) and the entry sizes. No determinant over Z is recomputed here.
Run: swarm/sw run M173 swarm/M173/pilot/export_minors.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M160/n0"))
from common import SUB  # noqa: E402  (also puts swarm/X89 on the path)
from flint import fmpq_mpoly_ctx, nmod_mat  # noqa: E402
from lifts import sources, corrected  # noqa: E402
from state_ranks import macaulay  # noqa: E402

OUT = ROOT / "scratch/M173/minors"
OUT.mkdir(parents=True, exist_ok=True)
PLAN = (("full", 10, 560), ("hyper", 10, 161), ("hyper", 11, 203))
P = 65521

wit = json.loads((ROOT / "swarm/M160/n0/state_minors9.json").read_text())
rels = json.loads((ROOT / "swarm/M160/n0/lifts9.json").read_text())
for pos in ((1, 3, 5), (1, 2, 3)):
    bs, fs = sources(pos)
    allrows = [fs[i] for i in SUB] + [corrected(r, bs, fs) for r in rels]
    R = fmpq_mpoly_ctx.get(("u", "v", "e", "h"))
    u, v, e, h = R.gens()
    hyper = [f.compose(-u - v, u, v, e, h, ctx=R) for f in allrows]
    for k, (ring, n, wanted) in enumerate(PLAN):
        fsk, w = (allrows, (1, 1, 1, 2, 1)) if ring == "full" else (hyper, (1, 1, 2, 1))
        rows, ncols = macaulay(fsk, w, n, True)
        idx = wit[k]["rows"]
        cols = sorted(set(range(ncols)) - set(wit[k]["omit_columns"]))
        M = [[rows[i].get(j, 0) for j in cols] for i in idx]
        nz = sum(1 for r in M for x in r if x)
        bits = max(abs(x).bit_length() for r in M for x in r)
        mp = nmod_mat(wanted, wanted, P)
        for i, r in enumerate(M):
            for j, x in enumerate(r):
                mp[i, j] = x % P
        res = int(mp.det())
        name = f"minor{wanted}_{''.join(map(str, pos))}"
        (OUT / f"{name}.json").write_text(json.dumps({"order": wanted, "matrix": M, "det_mod_65521": res}))
        print(f"{name}: order {wanted}, from {len(rows)}x{ncols}, nonzeros {nz} ({nz / wanted**2:.3f}), "
              f"max entry {bits} bits, det mod {P} = {res}", flush=True)
