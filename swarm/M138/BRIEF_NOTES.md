# M138 brief notes (brief writer, 3 Dec)

**Closest earlier work.**
- X69 (2 Dec, no brief; `swarm/X69/BRIEF_NOTES.md`, `brief/`, REVIEW). The line degree of the three-parameter
  stage-11 core is 36, with exact Macaulay sizes; the plane h0 = 0 core is the worst case. Its referee corrected the
  dense block to at most 1.37 TB per parity at D = 36 and 2.15 TB at 37. The referee proposed the generic-plane probe
  at D = 36-37 as the go/no-go, after CERT21F.
- M120: the dense probe and Dixon pipeline (dixon_abcd.c, maccert.py). Its gap of 3, line 18 to plane 21, is in
  (ii-a); M127 saw it recur. CERT21D/F is the certificate at 0.72 M columns.
- M88 and its referee: the stage-11 units mod two primes on both cores (0ff527cf, d8c90967).

**What is new.**
1. The go/no-go needs the h0 = 0 core too. This is the critic's test. The three-parameter core's pivots carry h0, so a
   certificate there covers only h0 g0 s0 != 0. Meanwhile h0 = 0 meets D_ell in an open piece (6394de0d), and it is
   part of S0 for (N_sigma). A "go" from the generic plane alone would leave that piece with no route. The brief adds
   (H).
2. A second engine, elimination (msolve -e on the Kummer image of I^h). It returns the whole J_line =
   x^18 (x^2, kappa^2)^9 in 60 s, against 3 min per degree and parity for the probe. This is the first tested
   elimination through a weighted input (qslib/README lists that row as untested).
3. Every pure form on the plane is divisible by h0 and by s0, because the core's elimination ideal is zero on those
   lines. So plane forms carry linear factors that line forms cannot see. This fits a line-to-plane gap of M120's
   kind, but it does not prove one. On a generic line the factor x^18 bounds the total multiplicity along the special
   lines by 18.

**First test** (`brief/FIRST_TEST.txt`, scripts `brief/elim_probe.py` and `brief/nnz_plane.py`, outputs `brief/runs/`;
mod 65521, internally checked).
- The elimination engine reproduces X69's line result exactly, and shows that the line ideal has no generators beyond
  degree 36.
- The special lines h0 = 0 and s0 = 0 of the plane have J = 0. The line g0 = 0 went over 2 GB.
- These went over 2 GB, so the decisive pieces did not run: a generic affine line (D_W >= 37 would already be the
  no-go), the generic plane, and a line of the h0 = 0 core. So **the test did not decide the go/no-go.** It sized it,
  and it supplied a second engine and a cheaper one-sided test for the cluster.
- Dense plane probe: 4.5e8 nonzeros at D = 36, a block of at most 51 GB per parity at D = 36 and 76 GB at D = 37.
  This fits X69's 50-80 GB estimate, plus a 10-14 GB sparse input.

**Likely failure point.**
- (H). The h0 = 0 core has 17 variables and no pure form up to D = 22-24. Its pure degree may lie beyond both engines.
  Then (H) ends with a lower bound only.
- Elimination on 8 or more variables. The homogenised plane has as many variables as W11ALL's affine system (161 GiB
  weighted DRL, for [1]), and elimination orders cost more. The dense probe at D = 36-37 is the safer engine for (P).
- Even D_P = 36 does not give a go. The universal probe at D = 36 is at the node limit (1.37 TB per parity), and an
  exact core does not exist yet.

**Recommendation.** Launch, with the problem widened from (P) alone to (P) and (H).
- Why widen it: (P) can only say no-go, and a go needs (H) as well.
- Why the lane is worth running: the route's end is (N_sigma) exact through Theorem 1. The measurements are cluster
  jobs of tens of GB.
- The lane's own work: reading J's structure (the factors along special lines, the gap), and the job specs.
- The first requests can go out early: the dense plane probe at D = 36 and 37; the generic affine line by elimination;
  lines of the h0 = 0 core.
- If the orchestrator prefers no lane, the dense plane probe can be submitted from X69's `probe_core.py` alone. Then
  nobody reads (H) or the structure.

**For the user and orchestrator.** The 2 GB share cannot run any of the decisive computations on the workstation.
