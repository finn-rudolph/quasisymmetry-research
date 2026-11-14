# M14: C4's Conjecture T (twisted, curved strong quasisymmetry is Killing)

After M8 (`swarm/M8/result.md`, refereed in `swarm/ORCH/referee_round3.md`, section M8): P1's rank criterion has no
further hidden condition in class (b); the P-failure set Z_2 is the order-8 shadow of the defining equations, and
every non-symmetric solution is its own witness. What remains is the original system. Without force balance, in
the twisted case it is C4's Conjecture T. Aim: prove it, or construct a counterexample (which would then be tested
against force balance). Protocol: `swarm/README.md` (sections "Round 2", "Round 3", "Round 3, continued").

## Statement (C4, `swarm/C4/NOTES.md` "OPEN", `swarm/C4/lemmas.md`)
Strong QS for a unit direction field n (= B/|B|): a vector field u with div u = 0, [u, n] = 0 (after normalising
the label so that L_u n^flat = 0) and (sym grad u) n = 0. Conjecture T: if n.curl n != 0 (twist), kappa != 0
(curvature) and div n != 0, then u is Killing. In that class (n, nu = (n x kappa)/(n.curl n), [n, nu]) is a frame built
without the metric, so the symmetry algebra is at most 3-dimensional and u exists iff the structure functions of
that frame have rank <= 2. In the twisted case u = (c curl n + n x grad c)/(n.curl n) (C4 Lemma L7), so the system
is (curl n).grad c = 0, div u_c = 0, [u_c, n] = 0 for (n, c): 4 equations, 3 unknowns (M8 4.4).
- Known: non-Killing u commuting with a direction field exist only with n.curl n = 0, or kappa = 0, or div n = 0
  (C4; P1, P2, poloidal, pinch, screw pinch, isodynamic). C4 found non-Killing u with div u = 0, [u, B] = 0, S B = 0
  locally (all with J.B = 0); `verify_families.py`.
- M8: P-failure is codim 9 in direction-field 7-jets (irreducible), parametrised by witnesses zeta with
  div zeta = 0, det S_zeta = 0, n = ker S_zeta (Burby et al.'s admissibility).

## Plan
1. C4's first step: in the frame (n, nu, u) only P = |nu|^2, Q = nu.u depend on s; write the six flatness equations
   for (P, Q) and eliminate; or compute the structure functions of the metric-free frame and impose rank <= 2.
2. Formal analysis (exact mod p, two primes): jets of (n, c) satisfying the four equations with twist, curvature and
   div n non-zero at the base point; does the solution space contain only Killing u to all orders, or is there a
   non-Killing family? Use M8's witness parametrisation (`swarm/M8/zj.py`, `zpoint.py`) as a starting point.
3. If a proof emerges: write it in `swarm/M14/theorem.md` (hypotheses: regularity, the three non-vanishing
   conditions, local vs global). If a counterexample family emerges: record it exactly, then check whether a
   compatible |B| and force balance can be added (M9 works on force balance in the chart).
Output: `swarm/M14/NOTES.md` (summary at the top), scripts, exact outputs. Your cores are 4-7.
