# M138: is an exact stage-11 certificate of (AX)(i) within reach of the dense Macaulay route?

## The problem

(AX)(i) at stage 11 holds mod 65521 and 65519 on all of g0 s0 != 0, through two cores of M60: the three-parameter
core on h0 g0 s0 != 0 [0ff527cf] and the core of the plane h0 = 0 [d8c90967]. Over Q it is open. One route to an
exact proof is M120's: a pure form in the kappa-homogenised ideal, found by a dense Macaulay probe and certified over
Q by Dixon lifting. That pipeline has just produced the (ii-a) certificate (CERT21F, CERTIFICATE OK on 3 Dec; the
independent check REFCHK21 is pending). Decide, by measurement, whether the same route can reach (i).

Definitions. Homogenise each generator with kappa (weight 1) to its top weighted degree (Kummer weights s1v 3, nr2 2,
nr3 4, ni2 3, ni3 5 for the three-parameter core; level weights s1v 3, s2v 5, nr_k 2k-2, ni_k 2k-1 for the h0 = 0
core; parameters weight 1). Call the result I^h. The **pure degree** of a core, or of its restriction to a linear
subspace of parameter space, is the least D at which (I^h)_D contains a nonzero form in the parameters and kappa
alone. A certificate needs a pure form that does not vanish on the region: h0^a g0^b s0^c kappa^m for the
three-parameter core, g0^a s0^b kappa^m on h0 = 0.

Measure, mod p:

- **(P) The generic plane of the three-parameter core.** Its pure degree D_P, or at least whether D_P = 36. The
  universal degree is at least D_P, and D_P is at least the line degree, 36. M120's dense block per parity is at most
  1.37 TB at D = 36 and 2.15 TB at D = 37. So the route fits a 1.5 TB node only if the universal degree is exactly 36.
  D_P >= 37 closes it.
- **(H) The core of the plane h0 = 0.** The three-parameter core cannot reach h0 = 0 (its pivots carry h0), and h0 = 0
  meets D_ell in an open piece (`6394de0d`, note). So an exact (i) needs a second certificate there. Since this core
  has two parameters, its plane is already its universal problem. Measure its pure degree D_H (its lines give lower
  bounds) and the size of the certificate at D_H.

The dense route is a go only if both fit. Then give its costs: the three-parameter universal probe, an exact core, and
two Dixon certificates.

## What is known

- **Line degree 36.** On the lines (3, 5, 7) and (2, 7, 3) of the three-parameter core, the pure forms at D = 36 are
  x^(36-2j) kappa^(2j), j <= 9, and there are none below (X69, exact mod 65521, refereed; the 0ff527cf note "Exact
  universal certificate"). The brief writer's elimination gives the whole line ideal: J_line = x^18 (x^2, kappa^2)^9,
  no further generator (unrefereed; `brief/FIRST_TEST.txt` 1).
- **Divisibility.** On the plane 3:1:5:2:7:4 the core's elimination ideal vanishes on the lines h0 = 0 and s0 = 0. So
  every pure form on that plane is divisible by h0 and by s0. The line g0 = 0 was not decided. (Brief writer, mod
  65521, unrefereed; `brief/FIRST_TEST.txt` 2.)
- **Sizes of the dense plane probe** (both parities). At D = 36: 227,275 columns, 240,864 rows, 4.5e8 nonzeros, a
  dense block of at most 51 GB per parity at 32 bits. At D = 37: 264,823 columns and at most 76 GB per parity
  (`brief/FIRST_TEST.txt` 4; `swarm/X69/brief/sizes_plane_generic.txt`).
- **The h0 = 0 core.** 70 polynomials in 14 unknowns, generators up to weighted degree 26. No pure form at D <= 22 (both
  parities) or at D = 24, parity 1 (X69, CLAIM). It has 1.36 M columns at D = 36. It is the worst core for the dense
  probe (17 variables).
- **The gap.** In (ii-a) the line degree is 18 and the degree on the (b, g) plane is 21: a gap of 3 from line to plane,
  which is exactly what (P) measures here. The gap recurs under other weightings and is unexplained (7be14893 notes;
  M120 result P2-P4).
- **Exactness.** core60 eliminates mod p only, so an exact certificate needs an exact core with the same pivots, or
  the raw export. CERT21F's scale: 0.72 M columns, 14 h, 470 GB peak, a 34 GB certificate, with M135's blocked
  lifting [1f1d5e31].
- **What exact (i) would buy.** (N_sigma) [7f470209] is at CLAIM with no exceptional set. It is exact off S0 (dimension
  <= 2), whose s0 != 0 part lies in {h0 g0 s0 Delta = 0}. CERT21D, once checked, removes the s0 = 0 piece, and g0 = 0
  does not occur in D_ell. Exact (i) at stage 11 on both cores would remove the rest.

Tools:
- `swarm/X69/brief/`: `probe_core.py`, the adapter from a core60 pickle to `swarm/M120/lane/dixon_abcd.c` in probe
  mode, with K_D's dimension and its monomials; `restrict.py` (lines and planes of the three-parameter core);
  `sizes.py`. The commands that regenerate the cores (exp60.py, core60.py --order lin, about 3 min each) are in
  `FIRST_TEST.txt` there.
- `brief/elim_probe.py`: J by `msolve -e` on the Kummer image of I^h, for any core60 pickle. `--sub` restricts to a
  2-dim subspace of (t, u, kappa). `brief/nnz_plane.py` gives the Macaulay sizes.
- In 2 GB only lines through the origin of the three-parameter core run here (1.5 GB, 1 min). These went over 2 GB:
  the generic plane, a generic affine line, the g0 = 0 line, and a line of the h0 = 0 core.

## What is wanted, and what it teaches

- D_P, or D_P >= 37, with the engine, prime and grade. If D_P = 36, the forms at 36.
- D_H, or a lower bound on it, with the size of the probe and certificate at that degree.
- A go/no-go for the dense route to exact (i) at stage 11, with the numbers. If go: the next jobs and the open
  exact-core question.

If the answer is **no-go**: the route is closed by measurement rather than by the heuristic gap. Exact (i) must then
come another way (sparse or rank-aware certificates, M93's characteristic-0 lift, a structural reason for the pure
forms). The measured gap also bears on M120's open question 2.

If the answer is **go**: we get a certificate plan with sizes. Its end, with CERT21D, is (N_sigma) exact through
Theorem 1, which would leave a counterexample to (N) only outside Theorem 1's hypotheses.

Where could a counterexample still live if the lane succeeds? Exactly where it can now. This lane decides a route and
proves nothing about S0. The point of (H): a "go" from (P) alone would still leave S0's part on h0 = 0 without a route.

## Angle

The setup names X69's dense probe on a generic plane at D = 36-37 as one cluster job. Two cheaper tests were not run
for lack of memory, and both cut in the no-go direction only. A generic affine line (a 2-dim subspace of
(t, u, kappa) not containing the kappa axis) has a pure degree at most D_P, so 37 there already decides; it has 7
variables but no Z/2 grading. A line of the h0 = 0 core bounds D_H from below. Elimination is a second engine
alongside the dense probe, and it gives the whole ideal J. Its cost on 8 or more variables is unknown: the
homogenised plane has as many variables as W11ALL's three-parameter system (161 GiB).

## Setup

In the repository. Claude Opus, effort xhigh; cores 4-7, memory 2 GB; time limit 4 h from 12:41 on 3 Dec 2026 (a pause
for the cluster does not count). The lane has the cluster. Beside you: M137's referee (cores 0-3), X78 (12-15), M136
paused (8-11).

## Reading

- `brief/FIRST_TEST.txt`, `swarm/X69/brief/FIRST_TEST.txt`, `swarm/X69/brief/probe_core.py`
- Graph: 0ff527cf (with its note on the exact universal certificate), d8c90967, 7be14893 (notes), 7f470209,
  6394de0d
- `swarm/M120/result.md` P2-P4; the usage lines of `swarm/M120/lane/dixon_abcd.c` and `maccert.py`
- `rules/LANE.md`, Cluster; `qslib/README.md` on `run_msolve` (an `-e` run sets `--elim-drl` explicitly) and
  "Weighted inputs" (read a Kummer-weighted run through its elimination ideal only, never its basis)
