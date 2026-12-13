"""Run the X151 checks in fresh interpreters under a single sw run.
From repo root use SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run X151 swarm/X151/replay.py
Optional arguments are a subset of the check names, without .py.
Never read exploratory scratch data. Require exact output including assertions.
"""
import hashlib
from pathlib import Path
import os
import subprocess
import sys
HERE=Path(__file__).resolve().parent
CHECKS="""chart_check row_lifts series_check dominance endpoint_cert finite zero_norm slow_cert zero_b0
cancel_cert edges_cert pole7 cone_identity tconst_faces cone_cert
affine_cert spin_cert spin_finish mixed_cert tilt_cert norm_cert crit_cert
angular_cert alt_cert bounded_ind fifth_cert ellipse_cert quartic_half quartic_cert ellipse_audit
algebraicity check_rows cone_alg circle_check lift_check moving_lift circle_jets rank6""".split()
def one(name):
    if name not in CHECKS or not __debug__:
        raise SystemExit("invalid check name or optimizations enabled")
    import runpy
    src=HERE/(name+".py")
    sys.argv=[str(src)]
    def deny(event,args):
        if event!="open" or isinstance(args[0],int):return
        if "scratch" in Path(os.fsdecode(args[0])).parts:
            raise RuntimeError("scratch access forbidden")
    sys.addaudithook(deny)
    runpy.run_path(str(src),run_name="__main__")
def all_checks(names):
    errors=[]
    assert __debug__
    for name in names:
        if name not in CHECKS:raise ValueError(name)
        expected=(HERE/(name+".txt")).read_bytes()
        print("start",name,flush=True)
        try:
            z=subprocess.run([sys.executable,"-B",__file__,"--one",name],
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=180,
                             env={**os.environ,"PYTHONHASHSEED":"0"})
        except subprocess.TimeoutExpired:
            print("unfinished",name,"individual timeout",flush=True)
            errors.append(name)
            continue
        if z.returncode!=0 or z.stdout!=expected:
            (HERE/"scratch").mkdir(exist_ok=True)
            (HERE/"scratch"/("recheck_"+name+".txt")).write_bytes(z.stdout)
            errors.append(name)
            print("mismatch",name,"status",z.returncode,"bytes",len(z.stdout),len(expected),flush=True)
        else:
            print("match",name,hashlib.sha256(z.stdout).hexdigest(),flush=True)
    if errors:
        print("replay incomplete",*errors,flush=True)
        return 3
    print("EXACT_TRANSCRIPT_REPLAY_PASS",len(names),flush=True)
    return 0
if __name__=='__main__':
    if sys.argv[1:2]==['--one']:
        one(sys.argv[2])
    else:
        raise SystemExit(all_checks(sys.argv[1:] or CHECKS))
