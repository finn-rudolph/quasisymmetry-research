# Last updated 2026-11-18 23:09 by X37
"""Check a calibration fibre with M35's one-system engine and Singular."""
import argparse
import subprocess
import time
from pathlib import Path
from qslib.engines.axis import axis_system

args = argparse.ArgumentParser(description=__doc__)
args.add_argument("--h", type=int, default=1)
args.add_argument("--g", type=int, default=6)
args.add_argument("--p", type=int, default=1073741827)
args.add_argument("--level",type=int,choices=[9,10,11],default=10)
args.add_argument("--imag",action="store_true",help="set nr2=0 and invert ni2")
options = args.parse_args()
st = time.monotonic()
sys = axis_system(options.level, dict(h0=options.h,g0=options.g), options.p, vac=True, mode="iia")
assert not sys.guards and "nr2" in sys.targets
if options.imag:
    assert "ni2" in sys.targets
names = [n for i,n in enumerate(sys.names) if any(f.degrees()[i] for f in sys.polys)]
assert "tt" not in names
kind = "imag" if options.imag else "real"
case = Path(__file__).resolve().parent / "runs" / f"ind_{kind}_L{options.level}_{options.h}_{options.g}_{options.p}.sing"
content = f'ring r={options.p},({",".join(names)},tt),dp;\n'
target = "nr2,ni2*tt-1" if options.imag else "nr2*tt-1"
content += "ideal I=" + ",\n".join(str(f) for f in sys.polys) + "," + target + ";\n"
content += 'ideal G=std(I); if (size(G)==1 && G[1]==1){print("X37_UNIT");} else {print("X37_OTHER");} quit;\n'
case.write_text(content)
print("one-system rows", len(sys.polys), "variables incl. inverse", len(names)+1,
      "generator seconds", round(time.monotonic()-st,2), flush=True)
st = time.monotonic()
result = subprocess.run(["Singular","-q",str(case)],capture_output=True,text=True,timeout=180)
lines = (result.stdout+result.stderr).splitlines()
if result.returncode or any(line.lstrip().startswith("?") for line in lines) or lines.count("X37_UNIT") != 1:
    raise RuntimeError(f"Singular rc {result.returncode}, output {lines[-8:]}")
print("Singular std = [1]", "chart",kind,"h", options.h, "g", options.g, "p", options.p, "seconds", round(time.monotonic()-st,2))
