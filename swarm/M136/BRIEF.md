# M136: the stellarator-symmetric (R5) at all constants and all W, by elimination with the level-5 W conditions

Brief by the brief writer of M136 (Opus, 3 Dec). The problem as given was a census at all constants with the level-5
W-equation as a filter (M132's next steps). The brief writer's first test found that census already answered at
every prime M132 ran (below, "Known", item 4). This brief therefore aims at the decision the census can only
approximate. It uses the same inputs and the same tooling. The orchestrator agreed with the change and launched the lane
(`rules/ORCH.md`, step 3); the user was told (`BRIEF_NOTES.md`).

## The problem

Every stellarator-symmetric solution passes a symmetry point. There the state lies in Fix = (k, gam, bet, rho)
(K = Kb = k, g = i gam, Q = i bet, Q' = rho, J = 0, W = 4 k gam), and the symmetric constants are
(h_F, h_FF, omega_F, l_FF, l_GG), with omega_G = l_FG = 0 [fa5003f0]. The dilation normalises k = 1 on k != 0, with no
stratum lost over C. Let

  V5 = { x = (gam, bet, rho; h_F, h_FF, omega_F, l_FF, l_GG) in C^8 : gam bet != 0, X^(2m) Xi_4 = 0 for all m >= 1,
         and the level-5 W-equation holds along the X-orbit through x for some constant cubic m }.

Here m = (m_FFF, m_FFG, m_FGG, m_GGG) are the third derivatives of log w (symmetric: m_FFG = m_GGG = 0). "Holds"
means the two mixed rows L5_W12, L5_W21 of X73's export vanish identically in s along the orbit.

**(R5_sigma) at all constants over C (CLAIM mod two primes):** is every point of V5 a symmetric Killing point
(KC1 = ... = KC4 = 0; M128 `gen_jobS.py`)? If not, where in the constants does it fail, and with which states?

The level-5 H-equation (constancy of L = h_FFFF) is left out. V5 contains the true level-5 set, so "every point of V5
is Killing" implies (R5_sigma) for germs with k gam bet != 0 at a symmetry point. Add the H-equation only if it helps.

## Known (what this problem needs)

1. **Level 5 on an X-orbit.** On the cubic guard Da Db != 0, levels <= 5 hold along an orbit iff
   Phi = (w_0, Xi_4, M, L) is constant. M is recovered from the two mixed W rows and their first derivatives (X73
   Lemma 1 and the compatibility lemma, `swarm/X73/fibers.md`; graph d5aef20e). At Fix, Da = Db = KC1. Off the guard
   the right formulation is the linear system in m along the orbit, which needs no guard. The rows are in
   `swarm/X73/brief/res_L45.json` (graph c0286807): linear in m, with jets Q_0..Q_5.
2. **Helical germs fail level 5 at every constant**, through the W-equation alone (exact, two engines; graph 828a3af9,
   90f798f4; M132 REVIEW, Addendum). So the four helical points P* of level 4 need no guard at level 5.
3. **M132's level-4 ladder** (k = 1 chart, constants on a random d-plane; `swarm/M132/lane/gen_rung.py`,
   `swarm/M132/cluster/rung.sh`; statement and read-out in `swarm/M128/REVIEW_JOBS.md`). A unit ideal of `rab` at rung d
   excludes every non-Killing component whose image in constant space has codimension <= d. Measured at level 4:
   - rung 1: 84-121 s, 3.7 GB, 32 cores;
   - rung 2: 5.2-7.7 h, 268-290 GB;
   - rung 3: about 20 TB by the measured growth. The top rung (d = 5, 8 unknowns) is out of reach.
   Isolated non-Killing points such as P* (codimension 5) are invisible below the top rung.
4. **The census is answered at level 5 on the primes already run (corollary; CLAIM per prime).** A level-5 solution
   is a level-4 solution, so V5(F_p) lies inside M132's census set V(F_p).
   - M132's census found no non-Killing F_p-points of V(30) other than reductions of P*, at p = 13, 17, 29, 37, 41
     (both charts) and p = 53, 61 (k = 1 chart). `swarm/M132/result.md`; C53t and C61t are still running.
   - These reductions fail the W-filter at order 2 (the brief writer's test, `brief/test1_controls.txt`).
   - So V5 has no non-Killing F_p-point at these primes and charts.
   - A new census can add primes only, at M132's cost of p^7 per chart: C61 took 2 x 6 h on 32 cores, and the twisted
     chart takes much longer.
5. **From the brief writer's first test** (exact mod p, internally checked; scripts and outputs in `brief/`):
   - *Filter* `l5w.py`: the W rows along the Hurwitz orbit (M132's `lane/hz.py`), consistency in m per truncation,
     0.1 s per point. L4_W11 vanishes identically along X-orbits, a sanity check. Killing points are consistent at
     every order. The reductions of P* mod 13, 41 and 53 are inconsistent from order n = 2 (`test1_controls.txt`).
   - *Strength* (`test2_count.txt`, Jacobians mod p): from order n = 2 on, each order adds exactly one independent
     condition. W12 and W21 are dependent on Fix. These conditions are independent of the N_j: N_2, N_4, N_6 with
     W_2..W_6 have Jacobian rank 8, the full census space. At level 4 this takes N_2..N_16.
   - *Generator* `build_l5.py` builds the msolve inputs for any rung:
     - W_n = det of the rows n = 0, 1 and n (columns m_FFF, m_FGG and the m-free part) of L5_W12, monomial content
       removed. The determinant is a necessary condition for consistency, also off the guard;
     - N_2..N_K, the guard gam bet, the target sum c_i KC_i;
     - the same seed and plane convention as `gen_rung.py`.
     Its symbolic W_n agree with the Hurwitz filter at random points. Sizes at rung 1: W_2..W_7 have 740-3,688
     terms and degree 17-27; N_2..N_6 have degree 12-20. At level 4, rung 2 used N_14, with 43,673 terms and
     degree 36.
   - *Rung 0 at P*'s constants* (mod 65537, `build_l5_pstar_p65537.txt`): level 4 (N_2..N_12) gives the helical
     pair; level 5 (N_2..N_6, W_2..W_7) gives [1].
   - *Rung 1* (seed 7, the plane of M132's R1; N_2..N_6 and W_2..W_7; guard weight 4; sound linear algebra):
     - `rab` = [1] at 65537 and 65521, 4.5 s and 0.75 GB on 4 threads;
     - `kill` = `ctl` (15 elements, as at level 4), and `main` is not unit (37 elements).
     So rung 1 costs roughly 150 times less CPU (thread-seconds) than at level 4 (`build_l5_d1_W7_sound_p*.txt`).
     CLAIM.
   - *Rung 2* does not fit 3 GB: `rab` and `main` were killed at 2.6 GB after 70-105 s (`build_l5_d2_*.txt`).

## What is wanted

1. **Decide (R5_sigma) at all constants**: the top rung (8 unknowns, no plane) at two primes, with positive controls.
   If the top stays out of reach, give the highest rung reached, its cost, and the growth per rung. Go up quickly:
   - rung 2 is a cluster job now;
   - look for structure that keeps the top small. Some measured facts may help: the first W condition (in its
     4-unknown determinant form, `test2_count.txt`) has degree 6, 3, 4, 2, 2 in h_F, h_FF, omega_F, l_FF, l_GG; KC3
     is affine in h_FF and KC4 in l_GG. Other options are the
     quotient chart of the sign group, more W_n to lower the degree of regularity, and eliminating the constants
     first.
2. **A non-unit answer** at any rung is a candidate counterexample to (R5_sigma):
   - read the non-Killing part exactly;
   - make sure it is not an artefact of the pivot rows. Check it with the full consistency (all minors, or `l5w.py`
     to high order) and with the H-equation;
   - lift and recognise it with M132's tools (`newton.py`, `algdep.py`);
   - put it in the status line at once.
3. **Pending census answers.** C53t and C61t (M132) are due after M132 ends. Apply the W-filter to any of their
   survivors.
4. **Scope.** Say what the statement needs at the symmetry point: k gam bet != 0. Then say which germs this leaves
   out: Q = 0 or k = 0 at every symmetry point.

## What we learn

- **Top rung [1] at two primes:** (R5_sigma) holds at every symmetric constant (CLAIM). A counterexample could then
  live only:
  - at Q = 0 or k = 0 at every symmetry point of the germ;
  - at primes where both computations reduce badly;
  - outside the symmetric class, in (R5) [4033d044]. The same method there has 10 unknowns.
  These are explicit strata, no longer an unknown set of special constants. This is the first decision of a
  near-axis rigidity statement at all constants. With M126 Cor. 3.1 it gives (N_sigma) on the same scope.
- **Only rungs up to d:** non-Killing level-5 components with constant image of codimension <= d are excluded.
  Isolated points at special constants, as P* was at level 4, remain possible. The census corollary (seven primes)
  is then the only evidence there. Report it as a measurement towards the top, with its cost.
- **A non-Killing point of V5:** the first candidate against (R5_sigma). Test it at level 6, where X73's engine can be
  raised to degree 6 (graph c0286807, Notes).

## Angle

M132's ladder tooling (`gen_rung.py`, `cluster/rung.sh`), extended by the level-5 W conditions: `brief/build_l5.py`
builds those inputs at any rung. Use the census tooling with the W-filter (`brief/l5w.py`) for cross-checks, and for
census survivors still to come.

## Setup

- Agent: Claude Opus 5.5, effort xhigh, in the repository. Rules: `rules/LANE.md`, `rules/COMMON.md`.
- Cores 8-11 (`swarm/sw run M136 ...` pins them); memory 3 GB (`SW_MEM_GB=3`). Beside you: X75 (cores 0-3), M132's
  referee (4-7; it may use M132's census tooling), the independent lane X76 (12-15).
- Time limit: 4 hours from the start, 3 Dec 08:45.
- The cluster through `swarm/sw ask` (`rules/LANE.md`, Cluster); the orchestrator submits your requests at once.

## Reading

- The graph: 4033d044 ((R5)), d5aef20e (level 5 as first integrals), 85a384b9 (the census and ladder bullets).
- `swarm/X73/fibers.md`: Lemma 1 and the compatibility lemma.
- `swarm/M128/REVIEW_JOBS.md`: the ladder statement and its read-out.
- `swarm/M132/result.md`: the census and the ladder; `swarm/M132/cluster/README.md`.
- This lane's `brief/` scripts and outputs.
