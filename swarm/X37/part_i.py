# Last updated 2026-11-18 22:57 by X37
"""Generate M25's (i) plane at g=6 with h,s symbolic, retaining the lane-local export."""
import json
import runpy
import sys
from pathlib import Path

from qslib.msolve import write_input

lane = Path(__file__).resolve().parent
source = lane.parent / "M25"
sys.path.insert(0, str(source))
import slice as native


def write_plane(path, engine, conditions, prime):
    target = lane / "runs" / Path(path).name
    polynomials = [f for _,f in conditions]
    names = [name for i,name in enumerate(engine.names) if any(f.degrees()[i] for f in polynomials)]
    written = write_input(target,polynomials,prime,names)
    data = dict(variables=written.variables,polynomial_count=len(polynomials),sha256=written.sha256,
                guards=[str(f) for _,f in engine.units],bytes=written.nbytes)
    Path(str(target)+".meta.json").write_text(json.dumps(data,indent=1)+"\n")
    print("X37 output",target.name,flush=True)
    return names


native.write_msolve = write_plane
sys.argv = ["par_pt.py","--a0","0","--g0","6","--h0","sym","--s0","sym","--L","10",
            "--p","65521","--tag","i_g6_hs"]
runpy.run_path(str(source/"par_pt.py"),run_name="__main__")
