# M166 cluster requests

## w1: the 15 pair cuts at constants from the special strata, second prime and more points (census)

**Purpose.** Pointwise evidence for (T0) on each special stratum (CLAIM level needs two primes): for every task, a
constant vector kappa from a stratum (a planted point of the polar strata B_3^a, B_2; theta-fixed points with
rank J = 4; symmetric Killing points with rank J = 4; theta-fixed points with rank J = 5 and q == 0; the free-fall
family; g = k = 0; g = k = 0 symmetric; random), the local test at the planted point, and the 15 coordinate-pair cuts
of Z(kappa) mod p (msolve -l 44, one guard row). Not decisive by itself; it frees the workstation for the structural
computations. Each task is 5-15 min single-threaded, peak about 2.1 GB (pairs (a,u), (a,v), (u,v)).

**Command** (from the repository root, conda env qs):

    M166_THREADS=1 M166_MAXGB=3.5 bash qslib/cluster/run_slices.sh -l swarm/M166/cluster/tasks_w1.txt \
        -o ../out/M166/w1 -x txt -t 5400 -- python swarm/M166/work/task.py

**Resources.** 1 node, 28 CPUs (one task each), 100 GB, 3 h, mit_preemptable (resumable: finished tasks are skipped).

**Expected answer and meaning.** Each `<id>.txt` ends with `SUMMARY <stratum> seed s p p: all 15 cuts UNIT`
(then Z(kappa) has no component of dimension >= 2 at that kappa, mod p: CLAIM) or names the cuts that are not unit.
A cut that is NOT unit at random cut values is a candidate jumped fibre: report at once (the lane then checks it with
the other prime and Singular). `LOCAL` lines: rank of J at the planted point and the local test.

**Return.** `../out/M166/w1/*.txt` (small text files); the `.log` files only for failed tasks.

**Tested on the workstation** (the exact command with M166_PAIRS=tc,ta, one task): see `test_w1.txt`.
