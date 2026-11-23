Last updated 2026-11-23 10:05 by lane M79 (Claude Opus 5.5)

# M79 cluster requests

## ORBIT

What: numerical monodromy of E_T -> h-line (M70's 11 x 11 kernel form, float64, numpy/scipy only) from M65's
certified real E_T jet: the orbit of that jet in the fibre over h = 1 under a fixed set of 16 loops in the h-plane
(14 random triangles 1 -> p1 -> p2 -> 1 avoiding h = 0 by 0.3, two lassos around h = 0), closed under complex
conjugation; every (point, loop) pair is tracked (`swarm/M79/bfs.py`, tracker `swarm/M79/trk.py`, evaluator
`swarm/M79/etfast.py`). Every endpoint is verified (Newton at h = 1, residual <= 1e-14 relative to the term scale,
scaled condition < 1e13) and compared with the known set at scaled distance 1e-6. Locally (3 workers) the known set
grows by about 30 points per minute; four tasks of 62 workers give about 20 times that each.

Why: D_h (the number of points over h = 1 of E_T's component through M65's jet) decides route 1 of the round-10
panel (D_h x 7-30 core-min): D_h <= ~2000 feasible, D_h > 5000 priced out. A closed orbit gives the count (then a trace
test, locally); a known set beyond 5000 verified distinct points decides "> 5000" as a numerical lower bound.

Commands (from the repository root of the cluster checkout; conda env `qs`; one job per seed; the node script rebuilds
M70's cores from git into `$OUT/tmp_s<seed>` (2 min) and runs `bfs.py ... --resume`, so a preempted, requeued job
continues from `$OUT/bfs_s<seed>/` instead of starting over):

    OUT=~/orcd/scratch/orch/out/M79/ORBIT; mkdir -p $OUT
    for a in "11 0.2 3.0" "12 0.2 3.0" "13 0.5 6.0" "14 0.1 1.5"; do set -- $a
      sbatch -p mit_preemptable -c 64 --mem=64G -t 04:00:00 --requeue -J M79o$1 -o $OUT/s$1.%j.log \
        swarm/ORCH/cluster/shell_job.sbatch M79 "bash swarm/M79/cluster/bfs_node.sh $1 62 200 $OUT $2 $3"
    done

(`bfs_node.sh SEED WORKERS MINUTES OUTROOT RMIN RMAX`: 62 workers, 200 minutes of submitting tasks, loop vertices at
|p - 1| log-uniform in [RMIN, RMAX]; four different loop sets, so that a small orbit of one loop set (an intransitive
subgroup) shows as a disagreement between seeds.)

Resources: 4 jobs x 64 cores, 64 GB each (workers fork from a parent that holds the evaluator, about 0.2 GB each),
4 h, `mit_preemptable`. Disk: per seed at most about 20 MB (known.npy, known_meta.json) plus edges.jsonl (about 40 MB).

Outputs to copy back (into `swarm/M79/scratch/cl/` locally; git-ignored): `$OUT/bfs_s<seed>/{known.npy,
known_meta.json, loops.json, progress.txt}` for each seed, and the tail of each `s<seed>.*.log`. edges.jsonl only on
request (large).

Merge step (local): `swarm/sw run M79 swarm/M79/merge.py swarm/M79/scratch/cl/bfs_s11 swarm/M79/scratch/cl/bfs_s12
swarm/M79/scratch/cl/bfs_s13 swarm/M79/scratch/cl/bfs_s14 swarm/M79/scratch/bfsB --out swarm/M79/scratch/union.npy`
(union, conjugation closure, pairwise overlaps).

Expected answers and meaning:
- A seed's `progress.txt` ends with `queue empty: True` at |K| = N (with a few % failed tasks, which are holes): the
  orbit of M65's jet under that loop set has about N points (exactly N if `closed: True`, no failed task). The same N from several seeds: D_h = N (numerical); I then run the trace test.
- |K| > 5000 in any seed (verified distinct points): D_h > 5000 (numerical lower bound): route 1 is priced out.
- |K| still growing at the time limit below 5000: a lower bound and a growth curve; the merge gives the overlaps.
- Different closed sizes across seeds: the loop sets generate intransitive subgroups; the union is the bound.
- A crash in the build (start.py's residual is printed: it must be about 1e-17) or in bfs.py: report the log tail.
Priority: high (the lane's question). My next steps do not wait for it: I keep measuring locally and merge at the end.
