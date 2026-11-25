# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee's check of qslib.lanes.load: every pinned engine imports through it, from another working directory,
with the README's hash prefix; a wrong prefix is refused; README prefixes = test pins = files."""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
fails = []


def check(cond, what):
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        fails.append(what)


readme = open(os.path.join(ROOT, "qslib/README.md")).read()
sec = readme.split("## Engines outside the library", 1)[1].split("\n## ", 1)[0]
rows = re.findall(r"^\| `(swarm/[^`]+)` \(([0-9a-f]{16})\)", sec, re.M)
sys.path.insert(0, ROOT)
from qslib import lanes  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, "qslib", "tests"))
import test_lane_engines as T  # noqa: E402

check(len(rows) == 7, "README lists 7 engines: %s" % [r[0] for r in rows])
for path, prefix in rows:
    full = os.path.join(ROOT, path)
    h = lanes.file_sha256(full)
    check(h.startswith(prefix) and T.PINS.get(path, "").startswith(prefix),
          "%s: README prefix = file hash = test pin" % path)
    code = ("import sys; sys.path.insert(0, %r); from qslib import lanes; m = lanes.load(%r, sha256=%r); "
            "print(m.__name__)" % (ROOT, path, prefix))
    r = subprocess.run([sys.executable, "-c", code], cwd="/tmp", capture_output=True, text=True, timeout=300,
                       env=dict(os.environ, PYTHONPATH=""))
    check(r.returncode == 0 and r.stdout.strip().startswith("qslib_lane_"),
          "%s loads through lanes.load from /tmp (%s)" % (path, (r.stdout + r.stderr).strip()[-120:]))
    bad = prefix[:-1] + ("0" if prefix[-1] != "0" else "1")
    code = ("import sys; sys.path.insert(0, %r); from qslib import lanes\ntry:\n    lanes.load(%r, sha256=%r)\n"
            "except lanes.LaneHashError:\n    print('REFUSED')" % (ROOT, path, bad))
    r = subprocess.run([sys.executable, "-c", code], cwd="/tmp", capture_output=True, text=True, timeout=120)
    check("REFUSED" in r.stdout, "%s: a wrong prefix is refused" % path)

# two instances of m40_engine when m56_qmodel and m40_engine are both loaded (m56 imports it through sys.path)
code = ("import sys; sys.path.insert(0, %r); from qslib import lanes\n"
        "e = lanes.load('swarm/M40/m40_engine.py'); q = lanes.load('swarm/M56/m56_qmodel.py')\n"
        "import m40_engine\nprint('SAME' if m40_engine is e else 'TWO', m40_engine.Model is e.Model)" % ROOT)
r = subprocess.run([sys.executable, "-c", code], cwd="/tmp", capture_output=True, text=True, timeout=300)
print("   m40_engine instances after loading m40_engine and m56_qmodel:", (r.stdout + r.stderr).strip()[-100:])
print("FAILURES:", fails)
raise SystemExit(3 if fails else 0)
