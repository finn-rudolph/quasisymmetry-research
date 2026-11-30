"""M124: workstation timing of the certificate step's LU: M120's right-looking LU (ABCD_NO_LUFILE=1, 64-bit blocked)
against the resumable chunked LU (ABCD_LUCK, h = 8192 and 2048), on the model t_{2..6,1} = 0, degree 17, parity 1,
target k^2*g^13*r2 (pivot columns of M122's chunked probe, test T2), 4 threads, sequential runs, one lifting step.
abcd.in is written by maccert.py (stopped after its first LU chunk by ABCD_STOP_AFTER=1).
Run: swarm/sw run M124 swarm/M124/tests/time_lu.py   -> swarm/M124/tests/time_lu.txt"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SC = ROOT / "swarm/M124/scratch/timing"
OUT = ROOT / "swarm/M124/tests/time_lu.txt"
B = ROOT / "swarm/M124/scratch/bin/new"
os.chdir(ROOT)
w = SC / "w"
shutil.rmtree(w, ignore_errors=True); w.mkdir(parents=True)
env = dict(os.environ, ABCD_STOP_AFTER="1")
mk = subprocess.run([sys.executable, "swarm/M124/lane/maccert.py", "univ", "17", "k^2*g^13*r2", str(SC / "c.cert"), "--raw",
                     "swarm/M120/lane/raw29.json", "--zero", "t2j1,t3j1,t4j1,t5j1,t6j1", "--prime", "2147483647", "--threads", "4",
                     "--solver", "abcd", "--work", str(w), "--cols", str(SC / "cols_D17_p1.txt"), "--lu-chunk"],
                    capture_output=True, text=True, env=env)
lines = [re.sub(r"^\[[^]]*\] ", "", ln) for ln in mk.stdout.splitlines() if "abcd: " in ln and " rows" in ln]
rep = lines[:1]
base = {k: v for k, v in os.environ.items() if not k.startswith("ABCD_")}


def one(label, extra):
    t0 = time.time()
    pr = subprocess.run(["/usr/bin/time", "-f", "TIME max RSS %M kB", str(B), str(w / "abcd.in"), str(w / "o"), "4"],
                        input="1\n0\n", capture_output=True, text=True, env=dict(base, **extra))
    rss = [ln for ln in pr.stderr.splitlines() if ln.startswith("TIME")]
    wall = time.time() - t0
    keep = [ln for ln in pr.stdout.splitlines() if re.match(r"(LU rank|SCHUR|CHUNKED LU)", ln)]
    keep += [ln for ln in pr.stdout.splitlines() if ln.startswith("LUCHUNK")][-1:]
    rep.append(f"== {label}: status {pr.returncode}, wall {wall:.1f} s (incl. reading the input and one lifting step); "
               f"{rss[-1][5:] if rss else ''}")
    rep.extend("   " + ln for ln in keep)


for t in (1, 2):
    one(f"run {t}, M120's right-looking LU (64-bit blocked)", {"ABCD_NO_LUFILE": "1"})
    for h in (8192, 2048):
        shutil.rmtree(w / "luck", ignore_errors=True); (w / "luck").mkdir()
        one(f"run {t}, chunked LU h = {h}", {"ABCD_LUCK": str(w / "luck"), "ABCD_CHUNK": str(h)})
OUT.write_text("\n".join(rep) + "\n")
print("\n".join(rep))
