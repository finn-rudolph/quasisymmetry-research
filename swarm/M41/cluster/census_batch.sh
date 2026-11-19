#!/usr/bin/env bash
# M41: one cluster task that runs a census on the same point set at several primes in turn (fewer, longer tasks:
# the cluster caps a user at 256 queued jobs). Restart-safe like census_job.sh (finished points are skipped).
# usage (repository root): bash swarm/M41/cluster/census_batch.sh PART OUTDIR POINTS TAG P1 [P2 ...]
#   e.g. bash swarm/M41/cluster/census_batch.sh iia $OUT hline:0 h0 241 251 257 263
# Output per prime: OUTDIR/<PART>_<TAG>_p<P>_L<L>.0-of-1.txt (the same names as census_job.sh with K = 1).
set -u
PART=$1; OUT=$2; POINTS=$3; TAG=$4; shift 4
rc=0
for P in "$@"; do
  bash swarm/M41/cluster/census_job.sh "$PART" "$P" 1 0 "$OUT" "$POINTS" "$TAG" || rc=1
done
exit $rc
