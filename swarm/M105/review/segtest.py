"""Referee of M105 (Last updated 2026-11-26 21:42 by the referee of M105 (Claude Opus 5.5)); usage: swarm/sw run M105 swarm/M105/review/segtest.py
 f4_profile's segment logic on spliced real logs (the lane's tests use synthetic rows).
From a real single-run log L (msolve -v 2): (a) old driver form: L cut inside its row k, the marker glued to the cut,
then a fresh launch with all of L -> totals = f4_profile(L) totals, segment 0 = rows before k (the cut row is not
counted unless complete); (b) new form (newline before the marker): the same; (c) launch L[:k] + restore L[j:] (j < k)
-> totals = sums of both parts (upper bound), largest matrix over both; (d) f4prof.py on (a) adds both (the hazard
the new parser removes)."""
import glob
import os
import tempfile
import random
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
from qslib import msolve as M  # noqa: E402

rng = random.Random(7)
logs = sorted(glob.glob(os.path.join(ROOT, "swarm/M105/scratch/cal/*/*.log")))
for log in logs:
    lines = open(log, errors="replace").read().split("\n")
    rows = [i for i, l in enumerate(lines) if M._F4ROW.match(l)]
    full = M.f4_profile(lines).totals()
    k = rng.choice(rows[5:-5])
    cut = lines[k][:rng.randrange(10, len(lines[k].rstrip()) - 3)]
    for form in ("old", "new"):
        glue = "" if form == "old" else "\n"
        text = ("== segment 0: launch on a 1\n" + "\n".join(lines[:k]) + "\n" + cut + glue +
                "== segment 1: launch on b 2\n" + "\n".join(lines))
        prof = M.f4_profile(text.split("\n"))
        t = prof.totals()
        assert [s.index for s in prof.current] == [1]
        assert (t.rounds, t.zero, t.new, t.max_degree, t.largest[:3], round(t.f4_cpu, 2)) == (
            full.rounds, full.zero, full.new, full.max_degree, full.largest[:3], round(full.f4_cpu, 2)), (log, form)
        s0 = prof.segments[0]
        nk = sum(1 for i in rows if i < k)
        assert s0.rounds in (nk, nk + 1), (s0.rounds, nk)
        assert prof.segments[1].glued is (form == "old")
    # restore: rows up to k, then a restore that repeats from j
    j = rng.choice([i for i in rows if i < k][-5:])
    text = ("== segment 0: launch on a 1\n" + "\n".join(lines[:k]) + "\n== segment 1: restore on b 2\n" +
            "\n".join(lines[j:]))
    prof = M.f4_profile(text.split("\n"))
    t = prof.totals()
    a = M.f4_profile(lines[:k]).totals()
    b = M.f4_profile(lines[j:]).totals()
    assert t.rounds == a.rounds + b.rounds and t.zero == a.zero + b.zero and t.finished == full.finished, (log, k, j, t.rounds, a.rounds, b.rounds, t.zero, a.zero, b.zero, t.finished, [(s.index, s.kind, s.rounds) for s in prof.segments])
    assert t.largest[:2] == max((a.largest, b.largest), key=lambda m: m[0] * m[1])[:2]
    # the old parser adds the launch and the fresh start in (a)
    seglog = os.path.join(tempfile.mkdtemp(), "seg.log")
    with open(seglog, "w") as fh:
        fh.write("== segment 0: launch on a 1\n" + "\n".join(lines[:k]) + "\n" + cut + "== segment 1: launch on b 2\n"
                 + "\n".join(lines))
    out = subprocess.run([sys.executable, os.path.join(ROOT, "swarm/M88/cluster/f4prof.py"), seglog], capture_output=True, text=True).stdout
    old_rounds = int(re.search(r"totals: (\d+) rounds", out).group(1))
    print("%-28s rows %5d cut at row %5d: new parser %d rounds (= full run); f4prof.py %d (adds the killed segment); "
          "restore sum %d" % (log.split("/")[-1], len(rows), nk, t.rounds and full.rounds, old_rounds,
                              a.rounds + b.rounds))
print("OK")
