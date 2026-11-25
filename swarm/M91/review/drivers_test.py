"""Referee of M91 (swarm/M91/REVIEW.md, verdicts 3-4): the drivers on the workstation, as on the cluster (old command
lines after a pull, explicit builds, refusals, the checkpoint driver's command record).  Run from the repository root:
    swarm/sw run M91 swarm/M91/review/drivers_test.py          (about 15 s; output review/drivers_test.txt)
Prints ALL DRIVER CHECKS PASSED or stops at the first failed assertion."""
import os
import subprocess
import sys
import tempfile

T = tempfile.mkdtemp(prefix="m91_drivers_")
ROOT = os.getcwd()
BASIS = "x,y\n65521\n1*x^2+65517,\n1*y+65519\n"
open(os.path.join(T, "a.ms"), "w").write(BASIS)
MASTER = os.path.expanduser("~/opt/msolve-master-ws/bin/msolve")

# a prefix with an explicit 0.11.0 build and an unregistered 'foo' build (a wrapper around master)
pre = os.path.join(T, "prefix")
for ver, target in (("0.11.0", "/usr/bin/msolve"), ("foo", None)):
    d = os.path.join(pre, "msolve-%s-v3" % ver, "bin")
    os.makedirs(d)
    if target:
        os.symlink(target, os.path.join(d, "msolve"))
    else:
        open(os.path.join(d, "msolve"), "w").write('#!/bin/bash\nexec %s "$@"\n' % MASTER)
        os.chmod(os.path.join(d, "msolve"), 0o755)


# local copies of the sbatch drivers without the cluster's module / conda lines (on the workstation
# /etc/profile.d/modules.sh exits a 'set -u' script silently); everything else verbatim
LOC = os.path.join(T, "drivers")
os.makedirs(LOC)
for f in ("swarm/ORCH/cluster/msolve_job.sbatch", "swarm/M84/cluster/msolve_ckpt.sbatch", "swarm/ORCH/cluster/shell_job.sbatch"):
    src = open(f).read().split("\n")
    keep = [ln for ln in src if not ln.startswith(("source /etc/profile.d/modules.sh", "module load miniforge",
                                                     'eval "$(conda shell.bash hook)"'))]
    assert len(src) - len(keep) == 3, f
    open(os.path.join(LOC, os.path.basename(f)), "w").write("\n".join(keep))


def sh(name, cmd, env_extra=None, path_first=None):
    env = {k: v for k, v in os.environ.items() if k not in ("OMP_WAIT_POLICY", "MSOLVE_VER", "MSOLVE_PREFIX",
                                                             "QSLIB_MSOLVE_REGISTRY", "PYTHONPATH")}
    env.update({"SLURM_CPUS_PER_TASK": "2"})
    env.update(env_extra or {})
    if path_first:
        env["PATH"] = path_first + os.pathsep + env["PATH"]
    r = subprocess.run(["bash", "-c", cmd], cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
    out = (r.stdout + r.stderr).replace(os.path.expanduser("~"), "~")
    lines = [ln for ln in out.split("\n") if ln.strip() and "conda" not in ln and "module" not in ln]
    print("=== %s: rc=%d" % (name, r.returncode))
    for ln in lines[:14]:
        print("   " + ln[:230])
    return r.returncode, out


o = os.path.join(T, "out")
# T1: msolve_job default (master)
rc, out = sh("T1 msolve_job.sbatch, default build", "bash " + LOC + "/msolve_job.sbatch %s %s t1 20" % (
    os.path.join(T, "a.ms"), o), {"G": "2"})
assert rc == 0 and "msolve-master-ws/bin/msolve sha256" in out and "build=master-v3" in out and "OMP_WAIT_POLICY=PASSIVE" in out
# T2: MSOLVE_VER=0.11.0 (explicit release)
rc, out = sh("T2 msolve_job.sbatch, MSOLVE_VER=0.11.0", "bash " + LOC + "/msolve_job.sbatch %s %s t2 20" % (
    os.path.join(T, "a.ms"), o), {"G": "2", "MSOLVE_VER": "0.11.0", "MSOLVE_PREFIX": pre})
assert rc == 0 and "msolve: /usr/bin/msolve sha256 d46d1e03" in out
# T3: MSOLVE_VER=foo (an unregistered build): refused, exit 5, not run
rc, out = sh("T3 msolve_job.sbatch, MSOLVE_VER=foo (unregistered)", "bash " + LOC + "/msolve_job.sbatch %s %s t3 20" % (
    os.path.join(T, "a.ms"), o), {"G": "2", "MSOLVE_VER": "foo", "MSOLVE_PREFIX": pre})
assert rc == 5 and "refused: msolve-foo-v3" in out and not os.path.exists(os.path.join(o, "t3.answer"))
# T4: msolve_ckpt, a directory without a cmd file but with an image: refused without MSOLVE_VER; passes with it
ck = os.path.join(o, "t4.ckpt")
os.makedirs(ck)
open(os.path.join(ck, "ckpt_msolve_x.dmtcp"), "w").write("image")
cmd4 = "bash " + LOC + "/msolve_ckpt.sbatch %s %s t4 3600 -g 2" % (os.path.join(T, "a.ms"), o)
rc, out = sh("T4a msolve_ckpt.sbatch, no cmd file, MSOLVE_VER unset", cmd4, {"DMTCP": os.path.join(T, "nodmtcp")})
assert rc == 4 and "refused: its images record no build" in out
rc, out = sh("T4b msolve_ckpt.sbatch, no cmd file, MSOLVE_VER=0.11.0", cmd4,
             {"DMTCP": os.path.join(T, "nodmtcp"), "MSOLVE_VER": "0.11.0", "MSOLVE_PREFIX": pre})
assert rc == 3 and "note: " in out and "build 0.11.0-v3" in out    # past the check; no DMTCP here: no coordinator
# T4c: msolve_ckpt with a cmd file recorded under the old default (0.11.0), resubmitted without MSOLVE_VER: exit 4
ck5 = os.path.join(o, "t5.ckpt")
os.makedirs(ck5)
import hashlib
h = hashlib.sha256(BASIS.encode()).hexdigest()[:16]
open(os.path.join(ck5, "cmd"), "w").write("input sha256 %s | msolve 0.11.0 | options -g 2\n" % h)
rc, out = sh("T4c msolve_ckpt.sbatch, cmd file of a 0.11.0 run, new default", cmd4.replace(" t4 ", " t5 "),
             {"DMTCP": os.path.join(T, "nodmtcp")})
assert rc == 4 and "belongs to another command" in out and "msolve master" in out
# T5: an old command line after a pull: old shell_job put 0.11.0 on PATH; new with_master.sh + new gen_solve.sh
rc, out = sh("T5 old command: with_master.sh gen_solve.sh (0.11.0 first on PATH)",
             "export PYTHONPATH=$PWD/swarm/M88:$PWD; bash swarm/M84/cluster/with_master.sh qslib/cluster/gen_solve.sh "
             "-G g2 -t 20 -j 1 -o %s/t5 -- %s" % (o, os.path.join(T, "a.ms")), path_first="/usr/bin")
assert rc == 0 and "with_master: msolve = ~/opt/msolve-master-ws/bin/msolve" in out
assert "msolve 0.11.0+dev ~/opt/msolve-master-ws/bin/msolve" in out and "(OMP_WAIT_POLICY PASSIVE)" in out
assert "   msolve: 0.11.0+dev ~/opt/msolve-master-ws/bin/msolve" in out and "a.ms: BASIS" in out
# T6: an old job naming 'msolve' (0.11.0 on PATH, old shell_job) through qslib: still 0.11.0, logged
rc, out = sh("T6 old job: qslib run --msolve msolve with 0.11.0 first on PATH",
             "export PYTHONPATH=$PWD; python -m qslib.msolve run %s --timeout 20 --msolve msolve --out %s/t6.answer"
             % (os.path.join(T, "a.ms"), o), path_first="/usr/bin")
assert rc == 0 and "   msolve: 0.11.0 /usr/bin/msolve" in out
# T7: the new shell_job.sbatch: master on PATH, logged
rc, out = sh("T7 new shell_job.sbatch", "bash " + LOC + "/shell_job.sbatch M91 'command -v msolve'")
assert rc == 0 and "msolve: 0.11.0+dev ~/opt/msolve-master-ws/bin/msolve (OMP_WAIT_POLICY=PASSIVE)" in out
assert "~/opt/msolve-master-ws/bin/msolve\n" in out
# T8: the new shell_job.sbatch with no master build (empty prefix): none put on PATH, the reason logged
rc, out = sh("T8 new shell_job.sbatch, no master build", "bash " + LOC + "/shell_job.sbatch M91 'command -v msolve'",
             {"MSOLVE_PREFIX": os.path.join(T, "empty")})
assert "msolve: none admitted on this node, not on PATH" in out
# T9: the new with_master.sh without an admitted build: exit 5, the command is not run
rc, out = sh("T9 with_master.sh, no master build", "bash swarm/M84/cluster/with_master.sh touch %s/ran" % T,
             {"MSOLVE_PREFIX": os.path.join(T, "empty")})
assert rc == 5 and "with_master: refused" in out and not os.path.exists(os.path.join(T, "ran"))
print("ALL DRIVER CHECKS PASSED")
subprocess.run(["rm", "-rf", T])
