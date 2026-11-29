"""Referee of M112's cluster result AXREPRO (28 Nov): rerun swarm/M112/cluster/axrepro.sh unchanged in a clean git
worktree of the submit commit dc4a5495, to show that the committed code gives the cluster job's output (the cluster
checkout was marked +dirty).

  git worktree add --detach WT dc4a5495
  SW_TIMEOUT=2400 SW_MEM_GB=3 swarm/sw run M112 swarm/M112/review/run_axrepro_clean.py WT LOG
"""
import subprocess
import sys

wt, log = sys.argv[1], sys.argv[2]
with open(log, "w") as fh:
    st = subprocess.run(["git", "-C", wt, "status", "--short"], capture_output=True, text=True).stdout
    fh.write("worktree clean: %s\n" % (st.strip() == ""))
    fh.flush()
    r = subprocess.run(["bash", "-c", "set -o pipefail; bash swarm/M112/cluster/axrepro.sh 2>&1"], cwd=wt,
                       stdout=fh, stderr=subprocess.STDOUT)
    fh.write("rc=%d\n" % r.returncode)
sys.exit(r.returncode)
