"""M124 copy of M122's referee test (swarm/M122/review/), run on M124's binary.  M122 referee: SIGKILL at random moments (also inside the append to E.bin and the commit), then resume.

A synthetic probe input of fuzz_probe.py's big kind (r2 > 2048, several column tiles), chunked probe with small chunks.
The program is killed with SIGKILL after a random delay, again and again, until a run ends; the final output must be
byte-identical to an uninterrupted run with the same chunk size, and both must agree with flint (rank, pivot columns,
K_D).  Usage: python kill_test.py ROUNDS SEED
"""
import os
import random
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

sys.argv += ["big"] if len(sys.argv) == 3 else []
import fuzz_probe as fz  # noqa: E402

HERE = Path(__file__).resolve().parent
SCR = HERE.parent / "scratch" / "kill"


def main():
    rounds, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    SCR.mkdir(exist_ok=True)
    fails = 0
    for rd in range(rounds):
        d = SCR / f"s{seed}_r{rd}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
        while True:
            p, r, ntc, rows, pl = fz.gen_case(rng)
            if len(rows) - len(pl) > 600:
                break
        fin = d / "in"
        fz.write_input(fin, p, r, rows, pl)
        nrest = len(rows) - len(pl)
        h = rng.choice([40, 64, 100])
        env = dict(os.environ, ABCD_CHUNK=str(h), ABCD_BLOCK=str(rng.choice([8, 64])))
        ck = d / "ck_ref"; ck.mkdir()
        t0 = time.time()
        pr = subprocess.run([str(fz.BIN / "new"), str(fin), str(d / "ref.out"), "2", "probe", str(ntc), str(ck)], env=env,
                            capture_output=True, text=True)
        assert pr.returncode == 0, pr.stdout + pr.stderr
        tref = time.time() - t0
        ck2 = d / "ck_kill"; ck2.mkdir()
        kills, resumes, starts = 0, 0, 0
        while True:
            starts += 1
            proc = subprocess.Popen([str(fz.BIN / "new"), str(fin), str(d / "k.out"), str(rng.randint(1, 3)), "probe",
                                     str(ntc), str(ck2)], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            delay = rng.uniform(0.01, max(0.05, tref / 6))
            try:
                out, _ = proc.communicate(timeout=delay)
                ended = True
            except subprocess.TimeoutExpired:
                proc.send_signal(signal.SIGKILL)
                out, _ = proc.communicate()
                ended = False
                kills += 1
            resumes += "RESUME" in out
            if ended:
                assert proc.returncode == 0, out
                break
            if starts > 400:
                raise RuntimeError("no progress")
        same = (d / "k.out").read_bytes() == (d / "ref.out").read_bytes()
        want = fz.engine(p, r, ntc, rows)
        got = fz.canon(p, r, ntc, rows, pl, fz.read_out(d / "ref.out", ntc))
        eng = got == (want[0], sorted(want[1]), want[2])
        print(f"round {rd}: p={p} r={r} nrest={nrest} h={h} chunks={(nrest + h - 1) // h} uninterrupted {tref:.1f} s; "
              f"{kills} SIGKILLs, {resumes} resumes; output identical {same}; engine {eng}", flush=True)
        if same and eng:
            shutil.rmtree(d)
        else:
            fails += 1
    print(f"FAILS {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
