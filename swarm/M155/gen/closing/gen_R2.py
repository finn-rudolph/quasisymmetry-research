"""closing_R2.json: R = 2, w0 free, N = 3 (brief's fin_R2w_N3.txt).  Da[1] = w0*dl, divided by the unit dl, gives
w0 = 0; unit pivots (rational or dl-power slopes, Markowitz order); an exact Singular lift of 1 over Q on what is
left (stored cofactors).
Usage: gen_R2.py [--in EQS.txt] [--out OUT.json]  (default: the brief's fin_R2w_N3.txt, ./closing_R2.json)."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from elim import Elim, singular_lift  # noqa: E402

t0 = time.time()
ARGS = dict(zip(sys.argv[1::2], sys.argv[2::2]))  # optional: --in EQS.txt --out OUT.json
SRC = ARGS.get("--in", str(Path(__file__).resolve().parents[2] / "brief" / "fin_R2w_N3.txt"))
E = Elim(SRC)
E.divide("Da[1]", "dl")
E.pivot("Da[1]", "w0")
E.unit_pivots(allow_units=True)
E.drop_zero()
n, t, used = E.size()
print(f"after pivots: {n} equations, {t} terms, variables {used}", flush=True)
cof, r = singular_lift(E, timeout=600)
assert cof is not None and r.values["chk"].strip() == "1"
E.keep([k for k in cof if not k.startswith("nonzero:")])
E.steps.append({"op": "unit", "cofactors": cof})
out = Path(ARGS.get("--out", str(Path(__file__).parent / "closing_R2.json")))
out.write_text(json.dumps({"vars_extra": [], "steps": E.steps}))
print(f"wrote {out.name}: {out.stat().st_size} bytes, {len(cof)} cofactors, "
      f"{sum(len(v) for v in cof.values())} chars; {time.time()-t0:.1f} s")
