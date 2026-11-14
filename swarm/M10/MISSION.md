# M10: near-axis expansion about a closed axis, continued

Follows M3 (`swarm/M3/quadratic_form.md`, `NOTES.md`) and M1 (`swarm/M1/theorem.md`, `lemma_axis_strain.md`);
referee notes in `swarm/ORCH/referee_round3.md`. Aim: decide whether a nearly circular axis survives the fourth and
fifth order of the quasisymmetric near-axis expansion, and set up the vacuum case. Protocol: `swarm/README.md`
(sections "Round 2", "Round 3", "Round 3, continued").

## What is known
- M3: a nearly circular axis (amplitude eps, mode n) needs its axisymmetric base on the bifurcation locus B_n; on
  B_n the floor is |o(z0)| eps^2, o = projection of R''[v,v]/2 onto coker J_2n (Lyapunov-Schmidt). P2's floor
  0.10 eps^2 is |o| = 0.0956 at a seed (rerun by the referee). Third order (P_4): o has regular zeros. Fourth order
  (P_5): no zero at bounded data from two seeds, |o| -> 0 only towards etabar -> 0 with data blowing up, although the
  count allows a zero set of dimension ~10 in B_2; measured codim of B_2 is 9, not 10 (unexplained). Fifth order:
  homotopy stuck at lam = 0.0081.
- M1: for vacuum fields with a regular closed axis, what survives of class (b) is exactly whether the weak-QS vacuum
  near-axis expansion about a closed axis continues to all orders; Lemma A gives the first-order relations
  (strain of u on the axis in Frenet form) without Boozer coordinates.

## Plan
1. Fourth order: Newton homotopy o(mu) = (1 - t) o(mu0) along B_n with bounded data, from several seeds (n = 1, 2, 3;
   nfp 2, 3; up-down asymmetric bases). Separate "no regular zero" from "zero far away".
2. Explain the codimension 9 of B_2 at P_5 and the etabar -> 0 limit (first-order sigma equation).
3. Fifth order: a predictor-corrector continuation from the P_5 seed to P_6 (tangent predictor, many corrector
   iterations); if a regular P_6 seed exists, compute o there.
4. Vacuum (p' = 0, and the closed-axis setting of M1): the same questions; the vacuum near-axis count.
Output: `swarm/M10/NOTES.md` (summary at the top), `result.md`, scripts. Import M3's and P2's code by path.
