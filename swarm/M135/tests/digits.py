"""M135 test S2: the digits and residuals of M122's dixon_abcd.c and of M135's (M122's sweeps with ABCD_OLDSWEEP=1,
the blocked sweeps with block 7 and 512, and with M122's sequential reduce) on one input: 60 steps from the start, then 30 steps from M122's residual.
Usage: digits.py INPUT_abcd.in SCRATCH_DIR THREADS.  Prints one line of PASS/FAIL; exit 0 iff all identical."""
import filecmp
import os
import subprocess
import sys
from pathlib import Path

inp, sc, th = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sc.mkdir(parents=True, exist_ok=True)
root = Path(__file__).resolve().parents[3]
for name, src in (("old", "swarm/M122/lane/dixon_abcd.c"), ("new", "swarm/M135/lane/dixon_abcd.c")):
    subprocess.run(["cc", "-O3", "-march=native", "-fopenmp", str(root / src), "-o", str(sc / name)], check=True,
                   stderr=subprocess.DEVNULL)
variants = {"old": ("old", {}), "new_old": ("new", {"ABCD_OLDSWEEP": "1"}), "new_7": ("new", {"ABCD_SWEEP_B": "7"}),
            "new_512": ("new", {}), "new_seqred": ("new", {"ABCD_PREDUCE": "0"})}
for v, (exe, extra) in variants.items():
    env = dict(os.environ, ABCD_NO_LUFILE="1", OMP_NUM_THREADS=th, OMP_WAIT_POLICY="ACTIVE", GOMP_SPINCOUNT="100000", **extra)
    (sc / f"{v}.in").write_bytes(inp.read_bytes())
    for args, cmds, log in (([str(sc / f"{v}.out")], "60\n0\n", "log"),
                            ([str(sc / f"{v}.res"), th, "resume", str(sc / "old.out.d")], "30\n0\n", "reslog")):
        a = [str(sc / exe), str(sc / f"{v}.in")] + (args if len(args) > 1 else args + [th])
        with open(sc / f"{v}.{log}", "w") as fh:
            rc = subprocess.run(a, input=cmds, text=True, stdout=fh, stderr=subprocess.STDOUT, env=env).returncode
        if rc:
            print(f"{v} {log}: status {rc}")


def same(ext, v):
    return "PASS" if filecmp.cmp(sc / f"old.{ext}", sc / f"{v}.{ext}", shallow=False) else "FAIL"


line = (f"digits of 60 steps identical to M122's program: OLDSWEEP {same('out', 'new_old')}, block 7 {same('out', 'new_7')}, "
        f"block 512 {same('out', 'new_512')}, sequential reduce {same('out', 'new_seqred')}; residuals {same('out.d', 'new_7')} {same('out.d', 'new_512')}; "
        f"30 more steps from the residual: {same('res', 'new_7')} {same('res', 'new_512')} {same('res.d', 'new_512')}")
print(line)
sys.exit(1 if "FAIL" in line else 0)
