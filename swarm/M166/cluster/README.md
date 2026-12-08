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

## w2: points of the generic second-order jump stratum (rank J = 5, q == 0, non-symmetric constants)

**Purpose.** The stratum {rank J <= 5, q == 0} OFF the theta-fixed families is where a 2-dimensional component of
Z(kappa) must sit at its generic points (brief, "Where a 2-dimensional component must sit"); on the workstation only
the theta-fixed part was reachable. `genq0.py` plants a random point P (non-symmetric constants), solves for five low
constants (hFF, omF, lFF, lFG, lGG; the six high ones are then linear) such that rank J = 5 and q == 0 at P
(20 unknowns: the five constants, two kernel vectors, the left kernel), then runs the Lyapunov-Schmidt test at P
(order of the first nonzero Taylor coefficient of g) and the 15 pair cuts at the F_p-rational kappa.
On the workstation the solve reached the 2.8 GB cap after 383 s (`runs/genq0_s1_p65521.txt`; 26-unknown version: 145 s).
Guess: 5-40 GB, 0.5-6 h.

**Commands** (repository root, conda env qs), two independent runs (one seed, two primes):

    mkdir -p ../out/M166/w2; M166_THREADS=16 M166_MAXGB=60 TMO=40000 python swarm/M166/work/genq0.py 1 65521 1 > ../out/M166/w2/genq0_1_65521.txt 2>&1
    mkdir -p ../out/M166/w2; M166_THREADS=16 M166_MAXGB=60 TMO=40000 python swarm/M166/work/genq0.py 1 65519 1 > ../out/M166/w2/genq0_1_65519.txt 2>&1

(M166_THREADS also sets the threads of the 15 pair cuts afterwards; they need about 2.1 GB.)

**Resources.** Each: 16 CPUs, 64 GB, 12 h, mit_preemptable (not resumable: a preempted run restarts). If 60 GB is
exceeded (NO ANSWER, memory cap), do not rerun larger without asking: report it.

**Expected answer.** `SOLUTIONS (solve, dimension 0, degree N)`, the Galois orbit degrees, an F_p-rational solution
(if none, the script tries the next random P, up to 5 attempts), `LOCAL Lyapunov-Schmidt: first nonzero order k`
(k = 3 expected: g has a nonzero cubic, local dimension 1), and `SUMMARY: all 15 cuts UNIT` (no 2-dim component at
that kappa). A `NOT UNIT` cut or `INCONCLUSIVE` local test is a candidate: report at once.
`dimension 1` (positive-dimensional) would mean the q == 0 conditions are dependent there: also report.

**Return.** The two transcripts.

## w3: points of the rank-<=4 stratum off the theta-fixed families (non-symmetric constants)

**Purpose.** The second place where a 2-dimensional component of Z(kappa) can sit is {rank J <= 4} (brief, "Where a
2-dimensional component must sit"). On the theta-fixed families both components of that locus were tested on the
workstation (unit, local dimension 1); off theta it is untested. `genrank4.py` plants a random point P (eta unknown) and
solves for five low constants (hFF, omF, lFF, lFG, lGG; the six high ones are eliminated linearly) and a 2-dim left
kernel of J (14 equations in 14 unknowns, degrees 3-5). Then it runs the rank-4 local test at P (`corank2_higher`:
lowest forms of the two Lyapunov-Schmidt functions on the 3-dim kernel, coprime -> local dimension 1) and the 15 pair
cuts at the F_p-rational kappa. On the workstation the solve hit the 2.8 GB cap after 22 s
(`runs/genrank4_s1_p65521.txt`). Guess: 5-60 GB, 0.2-6 h.

**Commands** (repository root, conda env qs), two independent runs (one seed, two primes):

    mkdir -p ../out/M166/w3; M166_THREADS=16 M166_MAXGB=60 TMO=40000 python swarm/M166/work/genrank4.py 1 65521 1 > ../out/M166/w3/genrank4_1_65521.txt 2>&1
    mkdir -p ../out/M166/w3; M166_THREADS=16 M166_MAXGB=60 TMO=40000 python swarm/M166/work/genrank4.py 1 65519 1 > ../out/M166/w3/genrank4_1_65519.txt 2>&1

**Resources.** Each: 16 CPUs, 64 GB, 12 h, mit_preemptable (not resumable). If 60 GB is exceeded (NO ANSWER, memory
cap), do not rerun larger without asking: report it.

**Expected answer.** `SOLUTIONS (solve, dimension 0, degree N)`, Galois orbit degrees, an F_p-rational solution (else
the next random P, up to 5 attempts), `LOCAL {... 'dim1': True}` and `SUMMARY: all 15 cuts UNIT`. `dim1: False` or
`None`, or a non-unit cut, is a candidate: report at once. `dimension 1` would mean the rank-4 conditions are dependent
there: also report.

**Return.** The two transcripts.
