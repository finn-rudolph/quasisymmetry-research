"""Referee rerun of M146's scripts on a copy (Singular through the fail-closed qslib.singular.run).
Usage: SW_CORES=4-13 swarm/sw run M146 swarm/M146/review/rerun_all.py COPYDIR [job ...]
COPYDIR holds copies of the lane's proof/, explore/ and the rows as rows/ (e.g.
  mkdir -p scratch/M146rr && cp -r swarm/M146/lane/proof swarm/M146/lane/explore scratch/M146rr/ &&
  cp -r swarm/M146/attach/rows scratch/M146rr/rows).
Each job runs from COPYDIR/proof (or explore/); Singular scripts lose their final `quit;`, get the prefix lines the
lane's commands put in front, and their outputs go to COPYDIR/out_ref/<job>.out. Python scripts run with this
interpreter. Prints one line per job: ok, time, number of lines with FAIL/NOT/error."""
import os, sys, time, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
from qslib import singular

copy = os.path.abspath(sys.argv[1])
out = os.path.join(copy, "out_ref"); os.makedirs(out, exist_ok=True)
PY = sys.executable
# name: (dir, kind, file or argv, prefix lines for Singular)
JOBS = {
    "structure_check": ("proof", "py", ["structure_check.py"], ""),
    "fam21": ("proof", "sing", "fam21.sing", ""),
    "alllarge_top": ("proof", "py", ["alllarge_top.py"], ""),
    "alllarge_fix": ("proof", "sing", "alllarge_fix.sing", ""),
    "inflection_lead_py": ("proof", "py", ["inflection_lead.py"], ""),
    "inflection_lead": ("proof", "sing", "inflection_lead.sing", ""),
    "inflection_sub_py": ("proof", "py", ["inflection_sub.py"], ""),
    "inflection_sub": ("proof", "sing", "inflection_sub.sing", ""),
    "layers5": ("proof", "py", ["inflection_layers.py", "5"], ""),
    "inflection_sym3": ("proof", "sing", "inflection_sym.sing", "int NO = 3;"),
    "inflection_sym4": ("proof", "sing", "inflection_sym.sing", "int NO = 4;"),
    "theta_info": ("proof", "sing", "theta_info.sing", ""),
    "series9": ("proof", "py", ["inflection_series.py", "9", "1"], ""),
    "rank6": ("proof", "py", ["inflection_rank.py", "6", "1", "30", "ontheta"], ""),
    "o2pt1": ("proof", "sing", "inflection_o2pt.sing", "int trial = 1;"),
    "o2pt2": ("proof", "sing", "inflection_o2pt.sing", "int trial = 2;"),
    "lead_w": ("proof", "py", ["lead_w.py", "-2", "1", "1", "1", "1", "1", "2", "8"], ""),
    "o4slice": ("proof", "sing", "inflection_o4slice.sing", ""),
    "layers8": ("proof", "py", ["inflection_layers.py", "8"], ""),
    "slice": ("proof", "sing", "inflection_slice.sing", ""),
    "slice_b": ("proof", "sing", "inflection_slice_b.sing", ""),
    "slice_test_p": ("proof", "sing", "inflection_slice_test.sing", "int USECHAR = 32003;"),
    "slice_b_test_p": ("proof", "sing", "inflection_slice_b_test.sing", "int USECHAR = 32003;"),
    "cert3": ("proof", "sing", "inflection_slice_cert3.sing", ""),
    "cert3_b": ("proof", "sing", "inflection_slice_cert3.sing", 'string SLICEFILE = "inflection_slice_b.txt";'),
    "cert3_p2": ("proof", "sing", "inflection_slice_cert3.sing", "int PRIME = 10007;"),
    "cert3_b_p2": ("proof", "sing", "inflection_slice_cert3.sing",
                   'string SLICEFILE = "inflection_slice_b.txt"; int PRIME = 30011;'),
    "minors3": ("proof", "sing", "inflection_slice_minors3.sing", ""),
    "bopen": ("explore", "sing", "bopen.sing", ""),
    "bopen_p2": ("explore", "sing", "bopen_p2.sing", ""),          # bopen.sing with 32003 -> 30011 (sed)
    "slice_test_q4": ("proof", "sing", "inflection_slice_test.sing", "int NO = 4;"),
}
names = sys.argv[2:]
bad = 0
for n in names:
    d, kind, f, pre = JOBS[n]
    os.chdir(os.path.join(copy, d))
    t0 = time.time()
    log = os.path.join(out, n + ".out")
    if kind == "py":
        r = subprocess.run([PY] + f, capture_output=True, text=True, timeout=3000)
        txt = r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr.strip() else "")
        open(log, "w").write(txt)
        ok, reason = r.returncode == 0, "rc=%d" % r.returncode
    else:
        src = open(f).read()
        lines = [l for l in src.splitlines() if l.strip() != "quit;"]
        r = singular.run(pre + "\n" + "\n".join(lines), timeout=3000, cores="4-13", log_path=log)
        txt = r.output
        ok, reason = r.ok, r.reason
    nfail = sum(1 for l in txt.splitlines() if ("FAIL" in l or "NOT" in l or l.lstrip().startswith("?")))
    print("%-16s ok=%s reason=%s %.1fs lines=%d FAIL/NOT/?=%d" % (n, ok, reason, time.time() - t0,
          len(txt.splitlines()), nfail), flush=True)
    if not ok or nfail:
        bad += 1
print("jobs with problems:", bad)
