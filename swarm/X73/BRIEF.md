# X73: is every solution of the near-axis levels <= 5 Killing? (R5)

Brief by the brief writer (2 Dec). The user chose this lane from the proposals of M132's two referees
(`swarm/M132/REVIEW.md`, Open questions 1 and the addendum at its end), and added M128's referee's question about
excess components (`swarm/M128/REVIEW.md`, Open questions 2, Next steps 3), posed at level 5.

## The problem

Definitions: `statements/N_closed_axis.md` (QS germ, constants, "Level n") and M126 `lane/result.md` Sec. 1, 4.1.
A **solution of levels <= 5** is the axis data (K, g, Q) of M126's Bishop frame on an arc, with W != 0 there,
together with twelve constants (h_F, h_FF, omega_F, omega_G; h_FFF, l_FF, l_FG, l_GG; h_FFFF and the third
derivatives m_FFF, m_FFG, m_FGG, m_GGG of log w), such that (H - h(F,G))_m = 0 for m <= 4 and (W - w(F,G))_m = 0 for
m <= 3 along the arc, the multipoles c_3, c_4, c_5 being eliminated by Lemma 4.2.

**(R5).** Is every solution of levels <= 5 Killing (kappa, tau and the Frenet quadrupole constant; M126 Lemma
6.1(ii))? Real data are what (N) needs; say whether your answer holds over C as well.

Equivalent form: every helical-axis germ satisfying the level-5 W-equation is Killing, at all constants (M132 REVIEW
addendum: the x^7 coefficient of [W - w]_3 on the helical family is the number 5760). With M126 Cor. 3.1, (R5) is
equivalent to "every solution of levels <= 5 has a helical axis".

Scope: the reduced flow below divides by Q. Q identically 0 on an elliptic arc is M126 Thm 6 (Killing already at
level 4); isolated zeros of Q can be avoided on a subarc, since Killing on a subarc is Killing on the germ. State
what you use.

## Why it matters, and the critic's test (`rounds/R14/critic.md`), answered in advance

- **If (R5) holds**, every QS vacuum germ with W != 0 is Killing, and (N) [2f15dd88] and (N_sigma) [7f470209] follow
  for all constants and all W by M126 Cor. 3.1: the vacuum closed-axis question is closed. A counterexample to the
  original problem could then live only with pressure, at W = 0 on the axis, or outside the QS notion of the
  statement. Write in `result.md` which hypotheses you used.
- **If a proof works off an explicit locus** (see the first test: a degeneracy set Delta, and places at infinity not
  excluded), name that locus exactly and say what is known about it. It is defined by the equations, not by sampled
  constants, so a counterexample there is a concrete object to test.
- **If it fails** with an explicit non-Killing solution of levels <= 5 (exact): level 5 is not rigid either. Then
  (N) needs level 6 or closure of the axis.
- A result for a class of ansatzes (one-parameter families, near Killing jets, near the circle) or at generic or
  sampled constants does not answer the test. P* below is exactly what such results miss: a rigid solution at four
  special constant points.

## What is known (pointers; do not re-derive)

- **The hierarchy.** M126 `lane/result.md`: Thm 3 (level 2; Killing germs are the constant curves z(s)), Sec. 5
  (levels 3-4, Remark 5.2: every condition says that a Taylor coefficient of h or log w does not depend on s),
  Lemma 6.1, Prop. 7.1 (levels <= 4: integral curves of a vector field X on W = {(K, g, Q, Q', J)}, 9 real
  dimensions, 7 constants, along which Xi_4 = h_FFF is constant; facts 7f4c1a9f, 64f35a61). Near nondegenerate
  Killing jets level 4 is rigid (Thm 5, 07a01a20); symmetric Killing jets are isolated (Thm 7, fca6d7dc).
- **Level 4 is not rigid: P*.** A real elliptic stellarator-symmetric non-Killing solution of levels <= 4 over
  Q(sqrt D); its axis is a helix (M132 `result.md`, Theorem A; ACCEPTED). The non-Killing helical-axis solutions of
  levels <= 4 at all constants are exactly four points (ACCEPTED). None extends to level 5, and no helical-axis germ
  satisfies the level-5 W-equation unless Killing: at the pole of the Riccati solution x' = C - x^2 the leading
  coefficient of [W - w]_3 is a pure number (M132 `REVIEW.md` verdict 2b and addendum; exact, two engines).
- **Evidence, level 4.** Censuses of the symmetric class at p = 13, 17, 29: the only non-Killing F_p-points are the
  helical ones (CLAIM per prime); Job S and rung R1: all Killing at generic constants (CLAIM). M132 resumes on cores
  4-7 with the level-4 census and ladder; do not duplicate them.
- **What stopped the argument at infinity at level 4** (`swarm/X68/BRIEF_NOTES.md`): it needs the orbits to be
  algebraic, and at level 4 nothing makes them so (X63: no finite-order first integral of level 3 at W != 0,
  7fe43306). Even for algebraic orbits, ends at the complex zeros of Q survive at leading order with families of
  balances. In the degenerate-axis limit X59 and X62 closed the same gap: algebraicity from first integrals, then a
  Newton polygon at a place at infinity (fact 409e2084; `swarm/X62/REVIEW.md`, Tools and techniques).
- **The angle of M128's referee.** Every hypothetical counterexample lies on an excess component of the prolonged
  system. Do the equations force an algebraic relation along every orbit? Posed here at level 5.
- **First test (brief writer, exact mod p; `brief/rank_test.py`, outputs `brief/rank_test_*.txt`).** Along a
  solution of levels <= 4 the level-5 conditions are linear in the five new constants. At one point of W the seven
  complex components (two of [W - w]_3 after c_5 is eliminated, five of [H - h]_4) have rank 5 and are consistent,
  at every point tested. So each new constant is a rational function on W, and level 5 says that these five
  functions are constant along the orbit. With W and Xi_4 that gives seven functions Phi on W, all invariant under
  the frame rotation U(1). Measured:
  - d Phi has rank 7 at random complex points of W, the most U(1) allows. A nonzero 7x7 minor at one F_p-point
    gives generic rank 7 over Q as well.
  - Hence: wherever d Phi has rank 7 at one point of an orbit, the orbit modulo U(1) is an algebraic curve, a
    component of a level set of Phi. The exceptions lie in the set Delta where the rank drops.
  - Delta contains the symmetric fixed set (rank 6 there, explained by parity: two of the m's are odd).
    Symmetric orbits meet that set only at their symmetry points: at points of P*'s orbit off it the rank is 7.
  - Internally checked: the level-4 residuals vanish identically on W at h_FFF = Xi_4; U(1)-invariance holds; P*
    fails level 5 as the referees found.
  - Inputs: the level-5 residuals of M132's first referee's engine, exported to `brief/res_L45.json` by
    `brief/export_L5.py`, and the flow X of `swarm/X64/lane/r4_exact.json`.
  - Not shown: what Delta's X-invariant part is, and whether the places at infinity of these curves survive level 5.

## What is wanted

A proof of (R5), or an exact non-Killing solution of levels <= 5, or a theorem that confines every hypothetical
counterexample to an explicit locus defined by the equations, with that locus described. Every step at its evidence
level (`rules/COMMON.md`). `result.md` answers the critic's test as above.

## Angle

The user prefers geometric and structural reasoning to computer algebra. Use computation for exact checks and for
measurements that decide between routes, not as the route. Avoid Taylor patchwork and case lists. A statement on
slices or sample points says nothing about isolated exceptional values (P* is one).

## Setup

- Agent: astra (gpt-6.2-astra), effort xhigh, in the repository (`swarm/ORCH/codex_lane.sh`). Rules:
  `rules/LANE.md`, `rules/COMMON.md`.
- Cores 0-3 (`swarm/sw run X73 ...`). Memory 2 GB (`SW_MEM_GB=2`).
- Time limit: 4 hours from the start (the orchestrator adds the start time below).
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).

## Reading

`rounds/R14/critic.md`; `statements/N_closed_axis.md`; M126 `lane/result.md` Sec. 1, 4, 5, 6.1, 7, 7b; M132
`result.md` (main finding, Theorem A) and `REVIEW.md` verdict 2b and the addendum; `swarm/X68/BRIEF_NOTES.md`;
`swarm/M128/REVIEW.md` Open questions 2; this lane's `brief/rank_test.py`.
