"""M191: replay one Lean export with each kernel of the toolchain; per-kernel wall time, CPU time and peak RSS.

usage: swarm/sw run <ID> swarm/M191/replay/kernels.py <export.ndjson> [<toolchain bin dir>]
Kernel commands as in Lake/CLI/Check.lean (`lake comparator`): leanchecker(-paranoid) --silent --from-export,
lean4lean --import, nanoda_bin <config.json>, con-leche, con-ron. Exit 0 only if every kernel accepts.
"""
import json, os, subprocess, sys, tempfile, time

JOBS = int(os.environ.get("M191_JOBS", "4"))
exp = os.path.abspath(sys.argv[1])
bindir = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "lean-pressure/.lake/toolchain/bin")
env = dict(os.environ, PATH=bindir + os.pathsep + os.environ.get("PATH", ""), LEAN_ABORT_ON_PANIC="1")
cfg = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
json.dump({"use_stdin": False, "export_file_path": exp,
           "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
           "unpermitted_axiom_hard_error": False, "num_threads": 4,
           "nat_extension": True, "string_extension": True}, cfg)
cfg.close()
kernels = [
    ("Lean paranoid", ["leanchecker-paranoid", "--silent", "--from-export", exp]),
    ("lean4lean", ["lean4lean", "--import", exp]),
    ("nanoda", ["nanoda_bin", cfg.name]),
    # --jobs: the default worker count (one per hardware thread, each reserving 1 GiB of address space) cannot
    # start under the address-space cap of `swarm/sw run` (failed to create thread / os error 11)
    ("con-leche", ["con-leche", "--jobs=%d" % JOBS, exp]),
    ("con-ron", ["con-ron", "--jobs=%d" % JOBS, exp]),
    ("Lean default", ["leanchecker", "--silent", "--from-export", exp]),
]
print("export %s, %d bytes" % (exp, os.path.getsize(exp)))
bad = 0
for name, cmd in kernels:
    cmd = [os.path.join(bindir, cmd[0])] + cmd[1:]
    t0 = time.time()
    p = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = p.stdout.read().decode(errors="replace")
    _, status, ru = os.wait4(p.pid, 0)
    rc = os.waitstatus_to_exitcode(status)
    wall = time.time() - t0
    last = (out.strip().splitlines() or [""])[-1][:110]
    print("%-14s exit %d  wall %6.2f s  cpu %6.2f s  peak RSS %7.0f MB  | %s" % (
        name, rc, wall, ru.ru_utime + ru.ru_stime, ru.ru_maxrss / 1024, last))
    bad += rc != 0
os.unlink(cfg.name)
print("all kernels accept" if bad == 0 else "%d kernel(s) rejected" % bad)
sys.exit(0 if bad == 0 else 1)
