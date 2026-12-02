# X67 brief notes (brief writer, 2 Dec)

**Closest earlier work.**
- X65 (`swarm/X65/lane/result.md`, `REVIEW.md`): the only use of closure in R^3 so far. Three closure moments,
  paired with level 3 in the planar limit, give h_F > 0 on an H^4 neighbourhood of planar curves that pass a test
  (ACCEPTED). Rank is lost on curves with rotational symmetry of order >= 2 and on curves of constant width.
- M126 Sec. 7c: loop identities (S4.1), the level-4 reality square S4(3), and S5 ("the constants have no sign; an
  identity proves (N) only if they cancel"). All of these are blind to closure in R^3 (the helix filter).
- X60, X63: sign theorems near spherical and planar curves; no finite-order first integral of level 3 at W != 0.
- M129 (the orchestrator's brief for the same lane, dropped after 2 min): nothing kept.

**What is new.** The question is posed at finite W and for all constants, with closure in R^3 as the input and the
helix on R^2 x S^1 as an explicit filter. Three entry points: astra's signed projection P.T = A (A = T.curl(u)/2 =
Omega cosh d, checked from M126 Thm 3(b),(d)), opus's six closure functionals against seven constants, and a pointer
of mine to the Noether currents of the Maxwell stress (six on a closed flux tube in R^3, two of them lost on the
helical quotient; plus the QS current sigma u, divergence-free by S1 of M126). The pointer is standard physics; I did
not check what it gives in the hierarchy.

**First test.** `brief/projection_test.py` (output `brief/projection_test.txt`; 5 s, core 16). It builds astra's R
in X64's quotient coordinates in a kappa-free form, Rstar = t tau^3 A' + tau Nh' - tau' Nh - tau Nh t'/(2t) with
Nh = A + t A'' + t'A'/2 (312 terms, degree 26, monomial denominator), from X64's exact field (seed-64 constants,
delta = 19325, mod 65537).
- The Frenet algebra (Rstar = tau^2 t^(1/2) (b-component of P')) is checked symbolically in
  `brief/frenet_check.py` (output `.txt`).
- Controls: Rstar = 0 at the rational Killing point (trivially, the flow is stationary there); nonzero at a random
  state; the slice lengths reproduce X64's (69 at k = 3 on (u, v, j); 654 at k = 4 on (a, u, v, j)).
- Result (exact mod 65537, one constant point, two slices): adding Rstar gives the unit ideal on both slices. R
  vanishes at none of the 69 points of {N_1 = N_2 = N_3 = 0} and none of the 654 points of {N_1 = .. = N_4 = 0}
  there.
- Meaning: astra's step "derive R = 0 from Xi_4 = const and its first three flow derivatives" fails as stated. If
  level 4 forces P.T = A at all, it does so on V only (where at generic constants every known point is Killing), so
  the statement is (R4)-strength unless a structural reason (a conserved vector) exists. The brief says this and
  points the lane to mechanisms instead of identities.

**Likely failure point.** Eliminating the seven constants at finite W. X65 succeeded only in the planar limit, where
the diverging level-3 coefficient isolates one term. At finite W each level identity carries all constants and W, and
six closure functionals may not suffice to remove seven constants plus W with a sign left over (opus's own gate). The
Noether identities hold for every vacuum field with a closed flux tube; order by order near the axis they may only
repackage closure plus the local equations, so they help only if they put the constants into a cancellable form.

**Recommendation.** Launch. The question is the one both independent panelists identified as the missing input for
(N), and each outcome answers the critic's test (a proof for all constants; a proof off a named rank-loss class; or a
precise negative saying that closure plus levels <= 4 cannot do it). What the brief changed against the problem as
given: astra's "derive R = 0 from the first three flow derivatives" is replaced by the first-test result (it is
false); opus's step 3, "construct a closed non-Killing level-4 curve with h_F < 0", is kept only as the meaning of a
negative, since such a curve would refute (R4) and is not expected in 4 hours; the Noether pointer is added as the
place where closure in R^3 enters globally.
