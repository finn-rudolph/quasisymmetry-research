"""Referee rerun of M148's scripts on a copy, fail-closed through qslib.singular.run.
Usage: SW_CORES=10-13 swarm/sw run M148 swarm/M148/review/rerun_all.py COPYDIR
COPYDIR holds copies of the lane's work/ and rows/; each script is run from COPYDIR/work with its final
`quit;` removed (the runner appends its own end marker). Outputs go to COPYDIR/work/out_ref/NAME.out."""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
from qslib import singular

copy = os.path.abspath(sys.argv[1])
names = sys.argv[2:] or ["check_field", "fam_a", "fam_bc", "check_s0", "check_ode", "check_lemma5", "dir_de",
    "check_tinf", "dir_tan_Bk", "dir_tan_B0", "dir_Y0", "dir_de2", "dir_tan", "dir_tan_gen", "dir_tan_deg",
    "check_misc", "check_branch", "check_branch_c", "check_branch2", "check_point", "check_point_dir2",
    "check_point2", "check_point3", "check_point4", "check_point5", "dir_Y0b",
    "explore_typeb", "explore_typeb2", "explore_typeb3", "explore_delta0", "explore_delta0b"]
os.chdir(os.path.join(copy, "work"))
os.makedirs("out_ref", exist_ok=True)
bad = 0
for n in names:
    src = open(n + ".sing").read()
    lines = [l for l in src.splitlines() if l.strip() != "quit;"]
    r = singular.run("\n".join(lines), timeout=600, cores="10-13", log_path="out_ref/%s.out" % n)
    out = r.output
    nfail = sum(1 for l in out.splitlines() if "FAIL" in l or "NOT" in l)
    print("%-18s ok=%s reason=%s %.1fs  lines=%d FAIL/NOT=%d" % (n, r.ok, r.reason, r.seconds, len(out.splitlines()), nfail), flush=True)
    if not r.ok or nfail:
        bad += 1
print("scripts with problems:", bad)
