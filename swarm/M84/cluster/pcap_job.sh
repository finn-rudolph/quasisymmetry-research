#!/bin/bash
# Last updated 2026-11-23 18:14 by M84 (Claude Opus 5.5)
# M84 task 3, the plane-size pair-cap check: M61's IIA10W plane (swarm/M61/cluster/README.md, IIA10W: (ii-a) chart AN,
# Kummer weights (4,8,2,2,4), the whole (h0, g0)-plane) with msolve -m 0 (no cap on the pairs per F4 matrix) instead
# of M61's -m 300 (65521: [1] in 22 h 59, 111 GB, 16 cores, rounds/R10/JOBS.md 11-22 13:49). msolve 0.11.0 as there.
# Usage (from the repository root, through the orchestrator's driver):
#   sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 -J M84-pcap -o <OUT>/slurm.out \
#       swarm/ORCH/cluster/shell_job.sbatch M84 'bash swarm/M84/cluster/pcap_job.sh 65521 <OUT> 0 168000'
# Steps: (1) gen.sh writes both inputs (hashes as in M61's README) and gen_solve runs the generic-line calibration l1
# at -m 300 (M61's run: 169 s on its node, so this measures the node's speed); (2) gen_solve runs l1 and then the plane
# at -m <pairs>, timeout <timeout_s> each. Meanwhile the RSS of every msolve below this script is sampled every 60 s
# into <OUT>/rss.txt ("<date> pid elapsed_s rss_GB <input>"), for the memory trend of a run that has not ended.
set -u
P=$1; OUT=$2; PAIRS=$3; TMO=$4
mkdir -p "$OUT/cal_m300" "$OUT/m$PAIRS"
(
  qslib/cluster/gen_solve.sh -g "bash swarm/M61/cluster/gen.sh $P $OUT" -G g2 -l 44 -m 300 -t 3000 \
      -o "$OUT/cal_m300" -- "$OUT/iiaW_${P}_l1.ms"
  echo "pcap_job: calibration rc=$?"
  qslib/cluster/gen_solve.sh -G g2 -l 44 -m "$PAIRS" -t "$TMO" -o "$OUT/m$PAIRS" -- "$OUT/iiaW_${P}_l1.ms" \
      "$OUT/iiaW_${P}_AN.ms"
) &
GS=$!
while kill -0 "$GS" 2>/dev/null; do
  now=$(date -Is)
  ps -e -o pid=,ppid=,rss=,etimes=,comm=,args= | awk -v root="$GS" -v now="$now" '
    { pid[NR] = $1; ppid[NR] = $2; rss[NR] = $3; et[NR] = $4; comm[NR] = $5; inp[NR] = "";
      for (k = 6; k < NF; k++) if ($k == "-f") inp[NR] = $(k + 1); n = NR }
    END { mine[root] = 1; ch = 1
          while (ch) { ch = 0; for (i = 1; i <= n; i++) if (!(pid[i] in mine) && (ppid[i] in mine)) { mine[pid[i]] = 1; ch = 1 } }
          for (i = 1; i <= n; i++) if ((pid[i] in mine) && comm[i] == "msolve")
            printf "%s %s %s %.2f %s\n", now, pid[i], et[i], rss[i] / 1048576, inp[i] }' >> "$OUT/rss.txt"
  sleep 60
done
wait "$GS"; rc=$?
echo "pcap_job: rc=$rc"
exit $rc
