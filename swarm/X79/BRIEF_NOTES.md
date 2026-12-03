# X79 brief notes (brief writer, 3 Dec)

**Closest earlier work.**
- X26 (`swarm/X26/theorem.md`, `genericity.md`, `axis_minor.md`, `axis_conditions.md`): tokamak-like data class T;
  regular members are rigid (Theorem C, ACCEPTED); E_all lies in E113 = 0 (Theorems A, B, in outline). E113 comes
  from one fixed 673-minor along the ray (R0, t): its constant term has rank 664 at the axis, its order is 113, and
  it involves data through degree 123. Theorem D: invariant axis-extended modes force up-down symmetry. Open there:
  whether E_all meets T.
- X25 (`theorem.md`, `global_corollary.md`): Solov'ev c = 2 regular; Theorem P (one regular centre excludes
  non-Killing V(B) germs everywhere; the converse is open); global modes Killing for all Solov'ev c > 0.
- X74's first test (`swarm/X74/brief/rank_scan.txt`, REVIEW verdict 1, ACCEPTED (exact)): at Solov'ev c = 2 the
  axis point itself has the regular nullity 58. X74's notes proposed this lane (option 1).

**What is new.**
- The full stage-9 Jacobian at the magnetic axis has rank 673 for generic members (X26's fixed minor had rank 664
  there). With semicontinuity in the centre, axis-regular implies regular. That replaces E113 by a condition on about
  30 axis data. As far as I can see this was not noticed: X26 expanded one fixed minor instead of the full matrix.
- The only axis drop measured is the round-Hessian stratum a = d, b = 0, codimension 2.
- Round members are not exceptional in the exact polynomial examples: they are regular off the axis.

**First test** (scripts and outputs in `brief/`; exact mod p, internally checked, unrefereed). Each run took
seconds, except the F_p scans, which took 13-17 min each on cores 0-3.
- `axis_seed.py`: an engine for the axis jet of any member of T (Grad-Shafranov by Cauchy-Kowalevski in q = R^2).
  Seed residual 0 in every run. Solov'ev c = 2 reproduces X74's axis ranks: nullity 58 at L = 9; at L = 7, 8 the
  criterion is unreachable even at regular points (X18: stage 9 is the first).
- `axis_strata.txt` (L = 9, primes 40009 and 40031): rank 673 for
  - 3 random generic members,
  - 3 up-down symmetric,
  - 3 with constant I,
  - 3 with linear P,
  - 3 with all three restrictions,
  - Solov'ev c = 1/3, 1, 2, 5, 17/4.

  Rank 671 for all 9 round-Hessian samples (alone, with up-down symmetry, with all restrictions).
- `axis_shape_check.txt`: the drop needs a = d AND b = 0. A rotated ellipse (a = d, b != 0) has rank 673. The drop
  persists with R0, I0 != 1, and a near-round member has rank 673.
- `axis_circular_stages.txt`: on the round stratum the excess stays 2 at L = 9, 10, 11 (nullity 60, 65, 70), on
  four samples and Solov'ev c = 4. Solov'ev c = 4 + 1/1000 is regular.
- `axis_second_engine.txt`: X25's independent cleared assembler gives the same ranks (generic 673; round and
  Solov'ev c = 4 671; c = 2 673). The seed builder is shared.
- `axis_scan_solovev.txt`: c over all of F_10007. Rank 673 except at c = 0 (rank 665: d = 0, not in T) and c = 4
  (rank 671: round). So no Solov'ev member other than c = 4 has an axis drop with a root mod this prime.
- `axis_scan_generic.txt`: a random line with b != 0, f''(0) = s over all of F_10007. Rank 673 except at s = 8759,
  which is d = 0 (rank 672, outside T). The points a = 0 (s = 0) and ad = b^2 (s = 4165, 4594) keep rank 673.
  No elliptic point drops.
- `axis_scan_updown.txt`: a random up-down symmetric line (b = 0), f''(0) = s over all of F_10007. Rank 673 except
  at s = 8759 (d = 0, rank 672) and at s = 9383, the round point a = d (rank 671): the positive control.
- What the three scans say: a codimension-1 drop component would meet a random line in about one F_p-point on
  average. None turned up off d = 0 and the round stratum, so such a component is unlikely but not excluded.
- `circular_offaxis.txt`: rank 673 at off-axis points for Solov'ev c = 4 (5 points) and X26's polynomial family with
  a round Hessian (c, d, e) = (2, 2, 0), (3, 1, 0), (1, 4, 1/24). Two primes. These round members are regular.
- `circular_ray_orders_c4.txt`: Solov'ev c = 4 along (1, t), the full cleared J_9 over F_40009[[t]]: 671 pivots at
  order 0, none at order 1, 2 at order 2.
- `round_odd_ray.txt`: the same for round members without up-down symmetry. psi = (q - 1)^2 + 4 q z^2 + f h3 with
  h3 = z (q - 1)^2 - (4/3) q z^3: Delta* h3 = 0, and h3 has zero gradient and Hessian at the axis. For f = 0, 1, -5/3
  (the output's "c" field is f) the pattern is again 671, 0, 2.
- `axis_lambda_orders.txt` (the near-axis grading: zoom x = lambda X, a symmetry of the system; pivots at
  lambda-order k involve axis data of degree <= k).
  - Generic members reach 673 at order 7, with pivots per order 561, 85, 12, 8, 0, 3, 2, 2.
  - Solov'ev c = 2: 561, 85, 12, 8, 0, 2, 3, 2.
  - Round members: 561, 85, 5, 14, 1, 1, then 2 + 2 or 4, stopping at 671.

  Roundness shows already at order 2. But the total is decided only at order 7, and there are sub-strata (c = 2
  differs from generic at orders 5-6). So a proof of "axis drop only on the round stratum" is not a small low-order
  block computation in this grading.

**Likely failure point.**
- Part 1, an exact proof for all data that the axis rank is 673 off the round stratum. In the isotropic near-axis
  grading the rank is settled only at order 7, with sub-strata. A brute-force symbolic rank in about 30 variables is
  out of reach. The lane needs a better structure: an anisotropic grading (poloidal versus toroidal), the X18
  symmetric family's own parametrisation, or a reason for the drop at round axes. Otherwise it ends with part 1
  measured (scans) but unproved.
- Part 2, the round stratum off the axis, needs formal-in-t seeds for general data. Polynomial examples cover only
  special members. X26's genericity.md Sec. 3 has the recursion.
- I expect the lane to reach an explicit reduction: E_all in T lies in the round stratum, cut down by explicit
  next-order conditions. That is honest progress. A complete "E_all does not meet T" in 4 h is possible, not likely.

**Critic's test.**
- Success: Q6's tokamak item closes. A counterexample must then lie at finite distance from every tokamak, or be
  non-analytic near one, or be near an axisymmetric equilibrium outside T (I0 = 0, P1 = 0, degenerate axis).
- What we learn about those places: nothing new, except that the near-tokamak region is clean. The lane does not
  move (AX), (AX0) or (AX_p).
- Failure gives the first explicit exceptional tokamak.

**Recommendation: launch.**
- The problem is open and well posed, and the first test localises it sharply. The axis carries the criterion for
  everything except one codimension-2 stratum, and the round examples are regular off the axis.
- What the brief changed against the problem as given:
  - the starting point is the magnetic axis (finitely many data) instead of X26's E113 or V(B) mode constructions;
  - the problem is split into off-round (part 1) and round (part 2);
  - the brief asks for exact statements uniform in the data.
- A fact to record now, independent of the lane: X26's E113 is correct but far from sharp. It comes from one fixed
  minor, which has rank 664 at the axis. The full axis Jacobian has rank 673 at generic data, as X74 showed at
  Solov'ev c = 2.
