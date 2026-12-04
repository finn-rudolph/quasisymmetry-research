# X81 brief notes (brief writer, 4 Dec)

**Closest earlier work.** X79 (round 15, Astra max) reduced the tokamak part of Q6 to one exact question
[54ffed61, cb872ec6]. It also excluded several angular sectors of a possible axis germ [6d396765]. It left open the
invariant-shear sector (lambda = 0; SHU1/2 ran out of memory at 348 GB), general lambda with a nonzero axis value, and
the tilted rotational Jordan sector. Files: `swarm/X79/REVIEW.md`, `type/`, `modes/`, `inverse/`. Earlier work: X19
found the vacuum exceptions at k^2 = 1/11 and k^2 = 1, X20 the hyperboloidal pressure exception, and X23 showed that
separable vacuum profiles are not exceptional. Nobody has studied the ED system as a system for (s, U, V) at a generic
point.

**What is new.** The ED system itself, set up in angular sectors. Each sector is a connection of rank 5 on the
meridional plane, with lambda as one parameter; the referee's formulation is a three-dimensional bundle of rank 14.
Two facts are new: the k^2 = 1/11 profile directions, and the Goursat parametrization of the straight-isotropic
subfamily.

**First test.** About 1 h of work. Every run takes seconds on one core, mod 40009, 40031 and 40039.
`brief/first_test.txt` is reproduced by `brief/run_first_test.sh`, using `brief/ed_tangent.py` and `brief/ser2.py`.
- The sector engine reproduces the known spaces. At X20's hyperboloid and at X19's k^2 = 1/11 seed, the lambda = 0
  part of V(B) is 3-dimensional (Killing 2 + mode 1); at k^2 = 1 it is 5-dimensional. At a regular Solov'ev point it
  is 2 for lambda = 0 and lambda = i, and 0 for lambda = 7. The bundle has rank 5, and the solutions' first jets span
  5, 4, 2 and then 0 dimensions at prolongation orders 3 to 6. The seed residuals are zero.
- The lambda = 0 ED system, linearized at the seeds, has a finite formal tangent space that closes by order 12. Its
  dimension is 5 at the hyperboloid and 7 at k^2 = 1. In both cases that is only the lambda = 0 part of V(B) plus
  z-translation and the additive constant in s. At k^2 = 1/11 it is 9: there are 4 extra first-order deformations,
  and every one of them switches on the profiles. They are seen in (U, U', V, V') at the centre (projection
  dimension 4). With the profiles frozen the dimension is 5; with lambda frozen it is still 9.
- What this shows: the ED system looks like finite type, with small or rigid solution families. At workstation scale
  it closes in seconds, at a generic point. It does not show that solutions with an elliptic axis are absent.

**Likely failure point.** The global step. The ED solutions are local, finite-dimensional families, and the question
is whether one of them reaches an elliptic critical point. Two outcomes would decide it: a closed-form
classification, or a structural argument at the axis. X79's attempt at the axis hit 348 GB in the lambda = 0 sector,
and that is the sector where the k^2 = 1/11 lead sits. Symbolic curvature conditions in (s, U, V) can swell. The
k^2 = 1/11 directions may be obstructed at second order, as every seed tested so far was for the nonlinear QS
problem.

**Where a counterexample could still live if the lane succeeds.** If no member of T is exceptional, the lane closes
branching from analytic tokamaks of class T. Three places stay open: finite distance from tokamaks, outside T
(I0 = 0, P'(0) = 0, degenerate or hyperbolic axes), and non-analytic fields. That is the same far-from-symmetry
unknown that (AX), (AX0) and (AX_p) address. So the payoff is a complete near-symmetry statement, not progress on
the main questions. The strategy keeps the lane anyway (P4, odds of about 30 %). If an exception is found, it is the
most interesting object the lane could produce.

**Recommendation.** Launch. The first test speaks for the approach: the system is small and closes early, and the
k^2 = 1/11 lead gives the lane a concrete first object. Changes against the problem as given:
1. I offer the sector reduction as an equivalent form of Next step 1 and leave the choice to the lane.
2. Next step 2 is restated. By hand, the subfamily exists and is large: one member for each (rho, U, V), by Goursat.
   This needs checking. On this subfamily the two-row test rests on the CLAIM sections, so the real task is to prove
   continuation Sections 2-4, or regularity of the subfamily.
3. I added the k^2 = 1/11 profile directions as a target.
4. The setup message gives both 2 GB and 3 GB. The brief uses the lane's 2 GB; I read 3 GB as mine. Please confirm.
