# assembly

Use a git archive of lean-pressure at the requested revision and the driver
from that revision, staged as for X328. Run from the cluster checkout
with `bash ../in/ORCH-X331-build-<rev>.sh <rev>` (full commit). Request
2 cores, 16 GiB and 30 min. The driver uses a private copy of the
verified cache of 33884030. Return the job output with the axiom lists.
It should end with `X331 <rev> passed`.

The workstation cache lacks the required data modules of 23K. The local
subset runs with `bash swarm/X331/cluster/build.sh --small` from the root.
