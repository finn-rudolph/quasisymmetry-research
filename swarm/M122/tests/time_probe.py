"""M122 test driver: run dixon_abcd in probe mode on a kept input (luprobe.py --keep-input) with several settings;
print the time and compare the header and pivot columns of each output with the first setting's.
Usage: python3 time_probe.py EXE IN NT THREADS WORKDIR SETTING..   (SETTING: ref64 | ref32 | ck:H:B)"""
import array
import os
import shutil
import subprocess
import sys
import time

exe, fin, nt, thr, wd = sys.argv[1:6]
base = None
for st in sys.argv[6:]:
    env = dict(os.environ)
    env.pop("ABCD_S32", None)
    out = os.path.join(wd, f"out_{st.replace(':', '_')}")
    cmd = [exe, fin, out, thr, "probe", nt]
    if st == "ref32":
        env["ABCD_S32"] = "1"
    elif st.startswith("ck:"):
        _, h, b = st.split(":")
        env["ABCD_CHUNK"], env["ABCD_BLOCK"] = h, b
        ck = os.path.join(wd, f"ck_{h}_{b}")
        shutil.rmtree(ck, ignore_errors=True)
        os.makedirs(ck)
        cmd.append(ck)
    t = time.time()
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    dt = time.time() - t
    lines = [ln for ln in r.stdout.splitlines() if ln.startswith(("PROBE rank", "CHUNK"))]
    with open(out, "rb") as fh:
        head = array.array("q"); head.fromfile(fh, 4)
        pc = array.array("q"); pc.fromfile(fh, head[0])
    key = (tuple(head), tuple(pc))
    if base is None:
        base = key
    print(f"{st:12s} rc={r.returncode} {dt:7.1f} s  head={tuple(head)}  same rank/pivots as first: {key == base}", flush=True)
    for ln in lines[-3:]:
        print("     ", ln[:160], flush=True)
    os.unlink(out)
    if st.startswith("ck:"):
        shutil.rmtree(ck, ignore_errors=True)
