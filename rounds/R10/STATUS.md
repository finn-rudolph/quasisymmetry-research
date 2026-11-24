Generated; do not edit. Source: knowledge/graph/ via `swarm/sw facts render` on 2026-11-24 17:23.

# Facts: what is proved, claimed, open

Rendered from the fact graph `knowledge/graph/` (one file per fact; schema and conventions:
`knowledge/graph/README.md`) by `swarm/sw facts render`; terse, for agents. Each fact reads "#### title [id]: status",
then its statement; an evidence entry reads "[level | grade] quoted verdict" (the brackets leave out words the quote
contains), then its scope, the tools it rests on (python-flint, Singular and msolve only in `show`) and its
cross-checks; a reference reads "title [id, status]". Evidence words and referee grades as in `rules/COMMON.md`;
glossary: `reports/guide.tex`, App. A. Tools are the trust base: an exact result is exact relative to the tools it
uses. Files and verdict references: `swarm/sw facts show <id>`.

"mod p" = unit ideal at 65521 and 32003/32009 unless said otherwise (65519 for M48, M51, M52, M60). No proof here has
been read by a human. Verdicts: lanes' `REVIEW.md` ("M57 REVIEW, verdict 3" or "M57 v3"); rounds 3-7:
`swarm/ORCH/referee_round3.md` ("referee_round3 <lane>"). Requests (`M52/IIA10`): `rounds/R*/JOBS.md`, outputs
`rounds/R*/cluster_out/`. The rounds' records (from round 8): `rounds/R*/RESULTS.md`.

## Goal

#### Goal [8ecf4f4c]: open
Find an exact quasisymmetric MHD equilibrium that passes the acceptance tests of PROBLEM_STATEMENT.md, or prove that
none exists.
- Missing: Neither a solution nor a nonexistence proof is known.
- Notes: Source: `PROBLEM_STATEMENT.md`.

## Main implications

Proved = refereed ACCEPTED or accepted in outline. An implication is "proved as an implication from" its hypotheses,
which are listed with their status; the render says when all of them are proved.

### Theorem 1 (vacuum, stellarator-symmetric, elliptic axis)

#### Theorem 1 [c288533e]: proved as an implication from (AX) at finite stages
Vacuum, stellarator-symmetric, nested tori, elliptic axis: (AX) at finite stages [71997388, partial] -> no QS field
(the witness is Killing). The proof of Theorem 1 at stage 10 [80cae07b, superseded] (M27 Theorem A) applies (AX) only
to the jets of one real-analytic solution at the crossing, which satisfy the conditions of every nominal stage.
- Assumes: (AX) at finite stages [71997388, partial].
- Supersedes: Theorem 1 at stage 10 [80cae07b, superseded]
- [proved] Theorem 1 at finite stages: ACCEPTED as an implication from (AX) at finite stages, with no "in outline"
  left in its footing (M71 REVIEW, verdict 12): Theorem 1 at finite stages: ACCEPTED as an implication (X40 REVIEW,
  verdict 13), on the footing of Theorem A, ACCEPTED (as an implication) (referee_round3 M27). Footing from M25: M25's
  line system: the part Theorem 1 uses (M71) [0daabb1d, proved] (Lemma 1, Lemma 3 with (1.1), (L13), the single strain
  component on l); Fact E's necessity for the exact (AX) facts (qexp [8da8c3b8, proved]). M22 Prop. 2 and X27's Lemma
  A (graded in outline in round 3) read line by line as M26 Prop. base (c) and M26 Lemma A (M71 REVIEW verdict 12).
  Tools: M25's line system: the part Theorem 1 uses (M71).
- Notes:
  - Why any finite stage serves (X40 REVIEW verdict 13): (AX) enters Theorem A's proof once, on the jets of the given
    analytic solution at the crossing; T = D = 0 hold identically near it (M25 Lemma 1, Prop. 2), so these jets
    satisfy the conditions of every nominal stage, and each part may be taken at its own stage, per parameter point.
    The analytic version (every real-analytic germ at an axis-type point with B, F', W != 0 has s = s' = U = U' = 0)
    suffices as well; analytic (i) alone does not.
  - Supersedes Theorem 1 at stage 10 [80cae07b, superseded] (its case: every part at stage 10).
  - Only real parameters with a definite flux Hessian at the crossing occur: Scope of (AX) in Theorem 1: the elliptic
    region D_ell (M65) [6394de0d, proved].
  - Container form: (AX)(i) is not needed for a field whose data at one crossing have s0 != 0 and lie outside the real
    set pi(E_T(R)); with s0 = 0 only the (ii-a) first target is open: Theorem 1, container form: (AX)(i) replaced by
    pi(E_T(R)) [30948700, proved] (it decides no point of D_ell).

#### Scope of (AX) in Theorem 1: the elliptic region D_ell (M65) [6394de0d]: proved
In the proof of Theorem 1 [c288533e, proved] (definite transverse Hessian of psi on the axis) (AX) is applied once, to
the jets of the solution at the crossing x0, where Hess_perp psi = c diag(-v/2, -g/2), c != 0, v = g - 4h + 4s (normal
form of M27 Sec. 3), so g v > 0. Hence Theorem 1 holds with (AX) at finite stages [71997388, partial] (or its analytic
version) restricted to: (i) for real (h, g, s) in D_ell = {g s != 0, g (g - 4h + 4s) > 0}; (ii-a), (ii-b) for real (h,
g) with g (g - 4h) > 0. D_ell is the image of real first-order near-axis data; modulo (h, g, s) -> -(h, g, s) it is
the two open convex wedges {g > 0, v > 0, s > 0} and {g > 0, v > 0, s < 0}. Not needed for Theorem 1: g v < 0 and the
plane v = 0 (which contains (1, -2, 3/2)); with a strict-extremum axis instead of a definite Hessian (i) is needed on
v = 0 as well. M27's Theorem A at a general axis-type point needs (AX) for all real (h, g, s) with g != 0.
- Scope of (AX) in Theorem 1: Proposition S. ACCEPTED (proved; hand argument from refereed statements, formulas exact)
  (M65 REVIEW, verdict 1); its conclusion is Theorem 1 with a restricted hypothesis, on Theorem 1's footing, now
  ACCEPTED as an implication with no "in outline" left (M71 REVIEW, verdict 12). The scope argument itself is
  ACCEPTED; the grade is that of Theorem 1's footing, as for Theorem 1 and Theorems A0. Read against M24 Sec. 5
  (hypotheses, Lemma N (a), "instances used": Q = diag(h - t, r - h)), M27 Theorem A (proof l. 170-181, Remark 1), X39
  REVIEW verdict 14 (the Hessian), X40 REVIEW verdicts 11, 13; case table checked row by row. Uses: Theorem 1
  [c288533e].
- Notes: The restriction decides no open case: every open special locus of (i) (h0 = 0, h = s, 2h + s = 0, 4h + 5g =
  0, g = 2h, 5h + 4s = 0, h + 2s = 0, the lines (1, -2, t), M60's lines) meets D_ell in an open piece (M65 `scope.md`
  Sec. 3). It removes the hyperbolic region and v = 0, where (AX)(i) [73f54d5f, partial] has its one exact point (1,
  -2, 3/2). D_ell is the domain for real or certified-numerical methods. For a Boozer-quasisymmetric field with a
  regular axis, g v = 4 (2 pi (iota(0) - N/M)/(kappa L))^2 at the crossing: Near-axis reading of D_ell: g0 v0 = 4 (2
  pi (iota - N/M)/(kappa L))^2 (S1, M32) [5cedd853, proved].

#### Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700]: proved as an implication from (AX)(ii-a) first target, (AX)(ii-a) second target, (AX)(ii-b)
Let (chi, u) satisfy the hypotheses of Theorem 1 [c288533e, proved] and let (h0, g0, s0) be the normal-form data (M27
Sec. 3, M40 Sec. 0) of its jets at a crossing x0 of a symmetry line with the axis. (a) If s0 != 0, then (h0, g0, s0)
lies in pi(E_T(R)) and in D_ell, where E_T(R) is the set of real jets of E_T (Support of (AX)(i) at stage 10 is E_T
(M40 Theorem 2) [dd5bb762, proved]) and pi the projection to (h, g, s); no (AX) input is used. (b) If s0 = 0, then g0
(g0 - 4h0) > 0 and, by (AX)(ii-a) second target [dc3f3ff7, proved] and (AX)(ii-b) [cefabb8d, proved], nr2 != 0 at x0:
the (AX)(ii-a) first target [f55883cb, open] fails at (h0, g0) at every stage. Hence no such field has, at some
crossing, s0 != 0 and data outside pi(E_T(R)); and, given the first target at some finite stage at every real (h0, g0)
with g0 (g0 - 4h0) > 0, no such field has, at some crossing, data outside pi(E_T(R)).
- Assumes: (AX)(ii-a) first target [f55883cb, open]; (AX)(ii-a) second target [dc3f3ff7, proved]; (AX)(ii-b)
  [cefabb8d, proved].
- [no referee grade] Theorem C (a), (b) and Corollary C ... ACCEPTED (proved; a composition of ACCEPTED statements,
  checked step by step against their files), as an implication from the (ii-a) first target for the case s0 = 0; part
  (a) and the unconditional half of the corollary use no (AX) input (container theorem, verdict 1). Statement from
  STRATEGY_i.md Route A; proof by pointers written and checked by the referee: M24 Steps 0-1 (the jets of the
  solution), M40 Theorem 2 on the stage-10 jet at x0 (v(y) in Pi(y), real), M65 (F1) (D_ell); (b) by M27 Remark 3,
  Lemma F, M22 Cor. 3, Lemma K. Uses only the (chi, u) jet in (a) and only the line-system jets in (b): no dictionary
  between them. Footing: that of Theorem 1. Nothing from M40's engine, 13abce5a or a CLAIM is used. Grade none: the
  statement (from Route A's sketch, which named the mechanism and gave no proof) and the proof by pointers are the
  referee's own (container_theorem.md, header), so verdict 1's ACCEPTED is not an independent grade (README: a
  referee's own finding has grade none). A second referee's reading of Sec. 2 would give one
  (`rounds/R10/RESULTS_REVIEW.md`, grade check). Uses: Theorem 1 [c288533e]; Scope of (AX) in Theorem 1: the elliptic
  region D_ell (M65) [6394de0d]; Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762].
- Notes:
  - Not new mathematics (M40 Sec. 5; M70 REVIEW verdict 4); new as the form of Theorem 1: (AX)(i) is not needed for
    fields whose data at one crossing have s0 != 0 and avoid pi(E_T(R)); the only open input left is the (ii-a) first
    target, for s0 = 0. It decides no point of D_ell. The field is excluded as soon as one crossing avoids the set.
  - With (AX)(i) generic validity [fc3ae9bc, proved] the data of a field with s0 != 0 lie in pi(E_T(R)) cap Z(R) cap
    D_ell, of dimension <= 2 (exact, computer-assisted; container theorem verdict 2). Without the first target, s0 = 0
    forces (h0, g0) into pi(E_A(R)) (M40 Cor. 2.1 (b)), given q = 2 nr2 (identification checked by engines only;
    verdict 3).
  - The set: semialgebraic and Q-definable; explicit as a projection with a membership test at each rational point,
    not as a zero set in (h, g, s) (no equation known; 29d8475f, 902f1626); closedness open; dimension >= 1 (an arc
    through each certified real point over h = 1, E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81)
    [9afce359, proved]), <= 1 CLAIM, <= 2 for pi(E_T(R)) itself open. `rounds/R10/container_theorem.md` Sec. 3.
  - Stage 10 on the set: every certified real jet of E_T tested is excluded (Stage 10 excludes the 1464 certified real
    E_T jets over h = 1 (M81) [b439afee, proved], with the arc points in its note): they are not the stage-9 part of
    any field's crossing jet. A sample of E_T(R), not a decision; the arcs between them are numerical.

#### Theorem 1 at stage 10 [80cae07b]: superseded
Vacuum, stellarator-symmetric, nested tori, elliptic axis: (AX) -> no QS field (the witness is Killing).
- Assumes: (AX) [1ca0e753, partial].
- Superseded by: Theorem 1 [c288533e, proved]
- proved in outline: Lemma F ACCEPTED, Theorem A ACCEPTED as an implication (referee_round3 M27); its input, M25's
  line ODEs, accepted in outline (referee_round3 M25). Tools: M25's line system: the part Theorem 1 uses (M71).
- Notes: Superseded by Theorem 1 [c288533e, proved] (hypothesis: (AX) at a finite stage per part and parameter point;
  this fact is its case L = 10, X40 REVIEW verdict 13). Kept for its statement and evidence.

#### Theorem B (vacuum, stellarator-symmetric, degenerate axis) [0aaac2d6]: proved as an implication from (P_G), (U), (S), (S0), (R*)
Vacuum, stellarator-symmetric, degenerate axis: (P_G) + (U) + (S) + (S0) + (R*) -> no QS field.
- Assumes: (P_G) [be043cb0, open]; (U) [b91a9fbb, open]; (S) [d2a3a49c, open]; (S0) [0028700e, open]; (R*) [c648f532,
  open].
- [proved] ACCEPTED as an implication (referee_round3 M26).
- Notes: Its finite inputs are superseded by (AX0) where W has a zero of order <= 5 (h(x0) != 0 for order >= 2) on the
  line: Theorem A0 [881d8f5d, proved], Theorem A0^(2) [da8faea6, proved], Theorem A0^(M), M = 3..5 [f24e9594, proved].

### Theorem A0 (vacuum, stellarator-symmetric, W has a zero on the line at the crossing)

#### Theorem A0 [881d8f5d]: proved as an implication from (AX0)
Vacuum, stellarator-symmetric, W has a simple zero on the symmetry line at its crossing with the axis: (AX0) at stage
10 -> as Theorem B there (no QS field).
- Assumes: (AX0) [67940337, partial].
- [proved] Theorems A0, A0^(2), A0^(M): same footing; ACCEPTED as implications (M71 REVIEW, verdict 13): A0, A0^(M)
  ACCEPTED (as an implication) on M27 Theorem A's footing (referee_round3 M34), whose M25 part is now ACCEPTED (M71
  REVIEW, verdict 11). M34 states stage 9, where (AX0) fails; same proof. Uses: Theorem 1 [c288533e]. Tools: M25's
  line system: the part Theorem 1 uses (M71).

#### Theorem A0^(2) [da8faea6]: proved as an implication from (AX0_2)
Vacuum, stellarator-symmetric, W has a zero of order 2 on the symmetry line at its crossing with the axis, h(x0) != 0:
(AX0_2) -> as Theorem B there (no QS field).
- Assumes: (AX0_2) [946b76e8, proved]. Every hypothesis is proved: needs no further finite input.
- [proved] Theorems A0, A0^(2), A0^(M): same footing; ACCEPTED as implications (M71 REVIEW, verdict 13): A0, A0^(M)
  ACCEPTED (as an implication) on M27 Theorem A's footing (referee_round3 M34), whose M25 part is now ACCEPTED (M71
  REVIEW, verdict 11). The case M = 2 of M34's Theorem A0^(M). Uses: Theorem 1 [c288533e]. Tools: M25's line system:
  the part Theorem 1 uses (M71).

#### Theorem A0^(M), M = 3..5 [f24e9594]: proved as an implication from (AX0_M), M = 3..5
Vacuum, stellarator-symmetric, W has a zero of order M, 3 <= M <= 5, on the symmetry line at its crossing with the
axis, h(x0) != 0: (AX0_M) -> as Theorem B there (no QS field).
- Assumes: (AX0_M), M = 3..5 [17156c4e, open].
- [proved] Theorems A0, A0^(2), A0^(M): same footing; ACCEPTED as implications (M71 REVIEW, verdict 13): A0, A0^(M)
  ACCEPTED (as an implication) on M27 Theorem A's footing (referee_round3 M34), whose M25 part is now ACCEPTED (M71
  REVIEW, verdict 11). The cases M = 3..5 of M34's Theorem A0^(M). Uses: Theorem 1 [c288533e]. Tools: M25's line
  system: the part Theorem 1 uses (M71).

#### Theorem A_p (stellarator-symmetric MHS with pressure) [190c9e49]: proved as an implication from (AX_p)
Stellarator-symmetric MHS with pressure: C(p) != 0, elliptic axis (definite transverse Hessian of p), (AX_p) ->
axisymmetric.
- Assumes: (AX_p) [5120c321, open].
- [proved] ACCEPTED as an implication (M35 REVIEW, verdict 6); Lemma F_p ACCEPTED (v5); in outline: the pressure line
  system, M35 Prop. 1 (v2), and M26's pressure section (referee_round3 M26). Tools: M35's line system with pressure.

### Theorem G (general vacuum)

#### Theorem G [6493f896]: proved as an implication from (AXG'_L)
General vacuum: (AXG'_L) for some L; normalised C^2 witness; closed axis with W not identically 0 -> S_u = 0 on the
axis, the axis is a round circle and Hess_perp psi is indefinite where W != 0; no closed elliptic axis.
- Assumes: (AXG'_L) [1da07e86, open].
- [proved] ACCEPTED as an implication (referee_round3 M32).

#### Theorem G for curves of jets (M66 Prop. Z) [313adedb]: proved as an implication from (AXG'_L) for curves (M66 Prop. Z)
General vacuum: (AXG'_L) for curves (M66 Prop. Z) [af717400, open] for some L; normalised C^2 witness; closed axis
with W not identically 0 -> S_u = 0 on the axis, the axis is a round circle and Hess_perp psi is indefinite where W !=
0; no closed elliptic axis. (The conclusion of Theorem G from a hypothesis that allows isolated real jets with
strain.)
- Assumes: (AXG'_L) for curves (M66 Prop. Z) [af717400, open].
- Proposition Z: if the real stage-L jets with W0 != 0, S != 0, (P, u11) != 0 contain no real-analytic curve along
  which the second jet moves, the conclusion of Theorem G holds. ACCEPTED (proved) (M66 REVIEW, verdict 13). Read line
  by line by M66's referee: the normal-form jets of an axis arc form a real-analytic curve (Frenet frame, kappa > 0),
  the second jet moves where S != 0 (v = 0 forces S = 0, M37 H.5), and M32's Corollary 4 handles P = u11 = 0 on an
  arc; the rest is Theorem G's proof (Corollary 3). The batch referee of M68, M69, M73 read the verdict and Prop. Z
  again against M32 Sec. 3 and M37 T.2: it supports the implication as stated. Uses: Theorem G [6493f896].
- Notes: A weakening of the hypothesis of Theorem G [6493f896, proved] ((AXG'_L) [1da07e86, open] implies the curve
  statement): M37's T.2 with the symmetric-type exception. Consequence: an isolated real stage-10 jet with strain
  would be fatal for the crossing statement (AX)(i) but harmless for arcs (M66 `result.md` Sec. 6.4).

### Theorem G* (general vacuum, closed axes)

#### Theorem G* [d9e8e3c6]: proved as an implication from (A*_L)
General vacuum, closed axes: (A*_L) for some L -> the conclusion of Theorem G for closed axes. (A*_L) follows from
(AXG_L), not from (AXG'_L), and contains (AX)(i) at stage L.
- Assumes: (A*_L) [2a32ce71, open].
- [proved] ACCEPTED as an implication (referee_round3 M37; M37 result.md l. 22 overstates).
- Notes: With a weight odd under the half-turn (M37 G*.1, w = exp(a x~), x~ = (P + s1)/kappa, a != 0): Theorem G* with
  an odd weight [a9af98f1, proved], whose input (A^a_L) (odd weight) [58ff8e19, open] contains no invariant jet and so
  not (AX)(i).

#### Theorem G* with an odd weight [a9af98f1]: proved as an implication from (A^a_L) (odd weight)
General vacuum, closed axes: (A^a_L) (odd weight) [58ff8e19, open] for some L and some real a != 0 -> the conclusion
of Theorem G for closed axes (M37's Theorem G* with the weight exp(a x~) of G*.1). Unlike (A*_L), (A^a_L) contains no
half-turn-invariant jet, so it does not contain (AX)(i).
- Assumes: (A^a_L) (odd weight) [58ff8e19, open].
- the implication "(A^a_L) for some L and some a -> conclusion of Theorem G* for closed axes" is ACCEPTED (proved): it
  is M37's proof with the weight exp(a x~) of G*.1 (positive, invariant under both scalings), as referee_round3 M37
  (c) noted; ... A_a = 2 a g s^3 != 0 on invariant jets checked (M66 REVIEW, verdict 12). The maximum of w E / kappa^2
  on the closed analytic axis gives D(w E / kappa^2) = 0, i.e. A + a x~' E = 0 there; x~' re-derived by M66's referee
  from M32 Lemma 2 (e). The verdict states it for some a; this fact takes a != 0, the case in which no invariant jet
  is in the hypothesis (a = 0 is Theorem G* [d9e8e3c6, proved]). The batch referee of M68, M69, M73 read the verdict
  again against M37 Sec. 4 and referee_round3 M37 (c): it supports the implication. Uses: Theorem G* [d9e8e3c6].
- Notes: Theorem G* with weight 1 (Theorem G* [d9e8e3c6, proved]) needs (A*_L) [2a32ce71, open], which contains
  (AX)(i); this variant needs (A^a_L) (odd weight) [58ff8e19, open], which does not. Neither is decided at any L (M66
  `result.md` Sec. 6.5: no exact description of the non-invariant components).

### Near-symmetry rigidity (vacuum, MHS)

#### Near-symmetry rigidity: X15, X18 Theorem 1 [795c032a]: proved
QS fields near regular symmetric points are symmetric: vacuum (X15 Theorem 1) and MHS (X18 Theorem 1).
- [proved] ACCEPTED: X15, X18 Theorem 1 (referee_round3 X15-X26).

#### Near-symmetry rigidity: formal germs (X15) [1c110d3e]: proved
Vacuum: X15's near-symmetry rigidity also holds for formal germs.
- [proved | accepted in outline] In outline: formal germs (X15) (referee_round3 X15-X26).

#### Near-symmetry rigidity: global corollary, Solov'ev c = 2 (X25) [bc834f11]: proved
Globally (X25 Theorem A): if an analytic symmetric equilibrium has an X18-regular point, every analytic equilibrium
whose jet there is close enough has one affine Euclidean symmetry on its whole connected domain, a rotation if it has
a compact regular pressure surface (so it is globally axisymmetric). The Solov'ev equilibrium c = 2 has such a point
at (R, z) = (1, 1/2).
- [proved] ACCEPTED: X25 global corollary, Solov'ev c = 2 (referee_round3 X15-X26). Uses: Near-symmetry rigidity: X15,
  X18 Theorem 1 [795c032a].

#### Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25) [fc7022a9]: proved
Solov'ev equilibria, every c > 0 (X25 Theorem G, Corollary H): every globally single-valued analytic element of V(B)
on a rotational neighbourhood containing the whole magnetic axis is Killing; hence formal parameter families of QS
solutions through such a seed stay axisymmetric. No finite-jet neighbourhood theorem for every c.
- [proved | accepted in outline] In outline: all Solov'ev c > 0 (X25) (referee_round3 X15-X26).

#### Near-symmetry rigidity: tokamak-like seeds (X26) [2abeef12]: proved
Globally: QS fields near a generic tokamak-like equilibrium (an analytic seed outside E113 = 0) are symmetric.
- [proved] ACCEPTED: X26 for seeds outside E113 = 0 (referee_round3 X15-X26). Uses: Near-symmetry rigidity: X15, X18
  Theorem 1 [795c032a]; Near-symmetry rigidity: global corollary, Solov'ev c = 2 (X25) [bc834f11].

#### Near-symmetry rigidity: genericity of the seeds (X26) [26a5016c]: proved
Generic tokamak-like seeds lie outside E113 = 0 (E113 is a non-zero condition on finitely many Taylor coefficients of
the Grad-Shafranov data).
- [proved | accepted in outline] In outline: genericity of the seeds (X26) (referee_round3 X15-X26).

### Theorems Q, K2 (MHS, actual fields)

#### Theorem Q [56696956]: proved
MHS, actual fields (M28's hypotheses): if the symmetry orbits lie on parallel planes or on concentric spheres, the
field is axisymmetric.
- [proved] ACCEPTED (referee_round3 M28).

#### Theorem K2 [68ab61b5]: proved
MHS, actual fields (M28's hypotheses): if the symmetry orbits are trigonometric of degree <= 2, the field is
axisymmetric.
- [proved] ACCEPTED (referee_round3 M28).

## Finite statements

### (AX) (the finite input of Theorem 1: at stage 10, or at finite stages)

#### (AX) [1ca0e753]: partial
(AX) at stage 10 (vacuum, stellarator-symmetric; an axis-type point of the symmetry line, normal form k0 = 1,
parameters h0, g0 != 0 (W = 2 g0), s0): every real stage-10 solution has (i) s0 = 0; (ii-a) if s0 = 0 then n2 = 0;
(ii-b) if s0 = n2 = 0 then s1 = 0 and n3 = 0. (ii-a) splits into the first target (no jet with s0 = 0 and nr2 != 0)
and the second target (s0 = nr2 = 0 implies ni2 = 0).
- Parts: (AX)(i) [73f54d5f]: partial; (AX)(ii-a) first target [f55883cb]: open; (AX)(ii-a) second target [dc3f3ff7]:
  proved; (AX)(ii-b) [cefabb8d]: proved
- Notes: Notation: M27 `theorem.md` Sec. 3, M31 `theorem.md` 1.1, `rounds/R8/RESULTS.md` (Notation for (AX)). (AX)
  asks about real jets; results over C are stronger. Theorem 1 [c288533e, proved] needs less: (AX) at finite stages
  [71997388, partial], on the real parameters of Scope of (AX) in Theorem 1: the elliptic region D_ell (M65)
  [6394de0d, proved].

#### (AX) at finite stages [71997388]: partial
(AX) at finite stages (vacuum, stellarator-symmetric; axis-type point, normal form k0 = 1, real (h0, g0, s0) with g0
!= 0; a stage-L jet is a real solution of the conditions of nominal stage <= L of M25's line system): each part of
(AX) [1ca0e753, partial] holds at some finite stage, which may depend on the part and on the parameter point: (i) for
each (h0, g0, s0) with s0 != 0 some stage has no jet; (ii-a) for each (h0, g0) some stage has n2 = 0 at every jet with
s0 = 0; (ii-b) for each (h0, g0) some stage has s1 = 0 and n3 = 0 at every jet with s0 = n2 = 0. (AX) implies it
(every stage 10).
- Parts: (AX)(i) at finite stages [f785685f]: partial
- [exact] Stage-L statements imply the finite-stage statement (truncation of stage-L' jets, L' >= L): ACCEPTED (X40
  REVIEW, verdict 13). Covers: (ii-b), and the second target of (ii-a) (s0 = nr2 = 0 => ni2 = 0), at stage 10 for all
  (h0, g0). Uses: (AX)(ii-b) [cefabb8d]; (AX)(ii-a) second target [dc3f3ff7].
- Missing: (i): (AX)(i) at finite stages [f785685f, partial]; the first target of (ii-a) at some finite stage (every
  result on (AX)(ii-a) first target [f55883cb, open] counts); over Q.
- Notes: The hypothesis of Theorem 1 [c288533e, proved] (X40 REVIEW verdict 13). Stage-10 results stay in the facts of
  (AX) [1ca0e753, partial] (one home); results at other stages are parts here. A core reduced with pivots counts only
  where its pivots are nonzero. Theorem 1 needs it only for the real parameters of Scope of (AX) in Theorem 1: the
  elliptic region D_ell (M65) [6394de0d, proved].

### (AX)(ii-b) (stage 10; all complex (h0, g0), g0 != 0)

#### (AX)(ii-b) [cefabb8d]: proved
(AX)(ii-b) at stage 10 for all complex (h0, g0) with g0 != 0: if s0 = n2 = 0 then s1 = 0 and n3 = 0.
- Part of: (AX) [1ca0e753, partial]
- [ACCEPTED] Exact over Q, all of it.
- mod p: all (h0, g0), two primes (CLAIM; referee_round3 M27). Tools: M27's engine [open].
- Missing: none (M31/LD not needed).

##### (AX)(ii-b) off 16 h0 + g0 = 0 (M31 Theorem 1) [c4a63570]: proved
(AX)(ii-b) at stage 9 for all complex (h0, g0) with g0 (16 h0 + g0) != 0: s0 = n2 = 0 => s1 = n3 = 0.
- M31 Theorem 1, ACCEPTED (exact, relative to qexp and M25) (referee_round3 M31). Exporter link: the export it reads
  equals e50's exactly (M62 REVIEW, verdict 4). Tools: qexp; M25's line system: the part Theorem 1 uses (M71); M31's
  SLP checkers. Checked by: e50 [4031ca90, partial].

##### (AX)(ii-b) on 16 h0 + g0 = 0 (M54) [1af6196b]: proved
(AX)(ii-b) at stage 10 on the line g0 = -16 h0 with h0 != 0 complex: if s0 = 0 and n2 = 0, every stage-10 jet has s1 =
0 and nr3 = ni3 = 0.
- M54, ACCEPTED (exact, computer-assisted) (M54 REVIEW, verdicts 1-3). Engines: reduction SLP, two certificates over
  Q[h0], flint + Singular. Exporter link: the export it reads equals e50's exactly (M62 REVIEW, verdict 4). Tools:
  qexp; M25's line system: the part Theorem 1 uses (M71); M31's SLP checkers; M53's certificate tools. Checked by: e50
  [4031ca90, partial].

### (AX)(ii-a) (stage 10; (h0, g0), g0 != 0)

#### (AX)(ii-a) second target [dc3f3ff7]: proved
(AX)(ii-a), second target, at stage 10 for all complex (h0, g0) with g0 != 0: every invariant vacuum stage-10 jet (k0
= 1, s0 = 0) with nr2 = 0 has ni2 = 0 (nr2 = 0 => ni2 = 0).
- Part of: (AX) [1ca0e753, partial]
- Exact over Q, all of it: M57 Theorem 2, ACCEPTED (exact, computer-assisted) (M57 REVIEW, verdict 4). Three chart-B
  certificates over Z[h0, g0] and Lemma C (v1, v3); h0 = 0 by (AX)(ii-a) second target on h0 = 0 (X37) [ec334c80,
  proved]; 16 h0 + g0 = 0 by the stage-5 row. Exporter link: the export it reads equals e50's exactly (M62 REVIEW,
  verdict 4). Tools: X37's chart B; qexp; M25's line system: the part Theorem 1 uses (M71); M57's certificate tools.
  Checked by: e50 [4031ca90, partial].
- CLAIM; M40 v6 and its Errors 1. Covers: all 8 lines tested. Primes: two primes. Independent engine (M40): the chart
  nr2 = 0, ni2 != 0 is empty at stage 10 on all 8 lines tested. Tools: M40's engine [open].
- Missing: none

##### (AX)(ii-a) second target on h0 = 0 (X37) [ec334c80]: proved
(AX)(ii-a), second target, on h0 = 0 (k0 = 1, s0 = 0, g0 != 0, stage <= 10): nr2 = 0 implies ni2 = 0 over every field
of characteristic 0.
- [exact] X37's certificate (ACCEPTED, X37 v2). Exporter link: the export it reads equals e50's exactly (M62 REVIEW,
  verdict 4). Tools: X37's chart B; qexp; M25's line system: the part Theorem 1 uses (M71). Checked by: e50 [4031ca90,
  partial].

##### (AX)(ii-a) second target off D'_1 = 0 (M57 Theorem 1) [8906f171]: proved
(AX)(ii-a), second target, at stage 10 off an irreducible curve D'_1 = 0 of degree 161: chart B is empty where h0 g0
(16 h0 + g0) D'_1 != 0.
- [exact | ACCEPTED] One certificate (M57 Theorem 1; M57 REVIEW, verdict 2). Exporter link: the export it reads equals
  e50's exactly (M62 REVIEW, verdict 4). Tools: X37's chart B; qexp; M25's line system: the part Theorem 1 uses (M71);
  M57's certificate tools. Checked by: e50 [4031ca90, partial].

##### (AX)(ii-a) second target on g0 = 6 (M53 Theorem 1) [3fa6c8e6]: proved
(AX)(ii-a), second target, on the line g0 = 6 at stage 10: for every complex h0, nr2 = 0 implies ni2 = 0.
- M53's g0 = 6, ACCEPTED (exact, computer-assisted) (M53 v2). Exporter link: the export it reads equals e50's exactly
  (M62 REVIEW, verdict 4). Uses: (AX)(ii-a) second target on h0 = 0 (X37) [ec334c80]. Tools: X37's chart B; qexp;
  M53's certificate tools. Checked by: e50 [4031ca90, partial].
- Notes: Subsumed by M57 Theorem 2 ((AX)(ii-a) second target [dc3f3ff7, proved]).

#### (AX)(ii-a) on g0 = -8 h0 at stage 9 (X37, conditional) [11bdaf28]: proved
On g0 = -8 h0 != 0 (k0 = 1, s0 = 0) at stage 9: nr2 = nr3 = 0 => ni2 = 0 (characteristic 0).
- [exact] ACCEPTED as a conditional, X37 v3. Exporter link: the export it reads (swarm/X37/runs/iia_L9.raw.json,
  QEng(9, sym, sym, 0), not in git, regenerable) equals e50's exactly, symbolic and specialised at g0 = -8 h0 (M62
  REVIEW, Addendum of 22 Nov 2026). Tools: qexp; M25's line system: the part Theorem 1 uses (M71). Checked by: e50
  [4031ca90, partial]; Singular [8940ea6a, open].

#### (AX)(ii-a) second target fails at stage 9 (M40) [d5eeb6cf]: open
At stage 9 the chart nr2 = 0, ni2 != 0 of (AX)(ii-a) is non-empty on 6 lines, at points of a curve E_q.
- CLAIM; M40 v6 and its Errors 1. Primes: two primes. Engines: M40's independent engine. Tools: M40's engine [open].

#### (AX)(ii-a) first target [f55883cb]: open
(AX)(ii-a), first target, at stage 10 for all (h0, g0) with g0 != 0: no jet with s0 = 0 and nr2 != 0.
- Part of: (AX) [1ca0e753, partial]
- CLAIM (M41 v2). Covers: every point of F_p^2 with g0 != 0, at the 25 primes 37-157 (census: nr2, ni2 in the
  radical). Tools: M41's census engines [partial]; qexp.
- CLAIM (M41 v3). Covers: every point of the lines h0 = 0, 16h0 + g0 = 0, g0 = h0, g0 = 3h0 at the 32 primes 211-397
  (the same census). Tools: M41's census engines [partial]; qexp.
- CLAIM (referee_round3 M31, M27). Covers: slices: 79 rational (65521, char 0; M31); 21 (M27). Tools: qexp; M27's
  engine [open].
- [CLAIM] no verdict (X37 REVIEW lists it). Covers: the point (0, 6). mod p (X37).
- Missing: mod p: the chart L != 0 off h0 = 1 (b9112a7a); over Q: everything beyond M31's slices.
- Notes:
  - Coverage (M52 REVIEW verdict 14 and Addendum 2026-11-21, A6): mod 65521, with 65519 as second prime, every piece
    is decided except the chart L != 0 off h0 = 1; h0 = 0 also at 32003, 8h0 + g0 = 0 also at 32009.
  - Theorem 1 needs it only for real (h0, g0) with g0 (g0 - 4h0) > 0, at some finite stage per point (Scope of (AX) in
    Theorem 1: the elliptic region D_ell (M65) [6394de0d, proved], (AX) at finite stages [71997388, partial]).
  - No answer: X37/AX11R (stage 11, plane; X37 REVIEW addendum).
  - Details: `swarm/M52/result.md`, `rounds/R8/RESULTS.md` Sec. 1, `rounds/R8/cluster_out/M52_IIA10/`,
    `rounds/R8/cluster_out/M41_CEN3/`.
  - Jet side: at s0 = 0 five coordinate functionals of Phi_6 are necessary at every invariant stage-9 jet (Stage-10
    obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]); M52's N17 and M63's Omega_0:
    CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial].

##### (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0 [80ed3538]: open
(AX)(ii-a), first target, at stage 10 on the region h0 g0 (8 h0 + g0) != 0: no jet with s0 = 0 and nr2 != 0.
- Missing: mod p: the chart L != 0 on the plane (b9112a7a); over Q (on the line g0 = 6, one-prime route: 3bf648c8).
- Notes: Split by M52 into the charts L = 0 ((AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L = 0 [ae723db4,
  open]) and L != 0 ((AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a, open]), which cover the
  region (M52 REVIEW verdict 2). Coverage of the whole first target: M52 REVIEW verdict 14. The line g0 = 6 over Q by
  M83's and M85's integral-model route: (AX)(ii-a) first target on g0 = 6 [3bf648c8, open].

###### (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L = 0 [ae723db4]: open
(AX)(ii-a), first target, at stage 10 on the region h0 g0 (8 h0 + g0) != 0 and the chart L = 0, where L = 64 h0^3 nr2
- 36 h0^2 g0 nr2 - 3 h0 g0^2 nr2 - h0 g0 s1 - 96 h0 nr2^2 - 8 g0 nr2^2 - 4 h0 nr2 (the non-unit factor of the
a3-coefficient of row c4 of M52's core): no jet with s0 = 0, nr2 != 0 and L = 0.
- CLAIM (two primes), checked: plane chart B `[1]` at 65521 and 65519 (M52 REVIEW, verdict 6). Primes: 65521, 65519.
  Engines: qexp + M52's split core; msolve 0.11 -l 44. 5 h 24 and 8 h 04, 84 GB; inputs regenerated byte-identical;
  the restrictions to h0 = 1 and g0 = 6 decided locally; pcross agrees at four F_65521-points of the curve over which
  chart B's stage-9 rows have jets. Tools: qexp; M52's split core. Checked by: pcross [ac5295d1, proved]. Requests:
  M52/IIA10.
- Missing: over Q
- Notes: Chart L != 0: (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a, open]. At stage 9 the
  chart L = 0 has jets over a curve of degree at least 1124 (K7).

###### (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a]: open
(AX)(ii-a), first target, at stage 10 on the region h0 g0 (8 h0 + g0) != 0 and the chart L != 0, where L = 64 h0^3 nr2
- 36 h0^2 g0 nr2 - 3 h0 g0^2 nr2 - h0 g0 s1 - 96 h0 nr2^2 - 8 g0 nr2^2 - 4 h0 nr2 (the non-unit factor of the
a3-coefficient of row c4 of M52's core): no jet with s0 = 0, nr2 != 0 and L != 0.
- CLAIM at points (M52 REVIEW, verdict 8). Covers: the points (3, 5), (1234, 40000), (-7, 3), (3, 6), (12345, 6),
  (777, 6) mod 65521. Tools: qexp; M52's split core. Checked by: pcross [ac5295d1, proved].
- Missing: the plane mod two primes: chart AN gave no answer at 65521 (M52/IIA10: msolve's 84000 s cap, 75 GB, F4
  degree 17) and was cancelled at 65519; the plane in a weighted order: M61/IIA10W, M84/MPLANE, M84/PCAPCK (outcomes
  in `rounds/R10/JOBS.md`, no cluster-result check yet; a master `[1]` needs a 0.11.0 run that agrees; lane M61 not
  refereed); over Q
- Notes: On the line h0 = 1: (AX)(ii-a) first target on h0 = 1 [621bd608, open]. No answer: M52/IIA10, plane chart AN
  at 65521 (M52 REVIEW verdict 9). Weighted F4 on chart AN: `rounds/R10/IDEAS.md` I12 (lane M61). The function-field
  route (`rounds/R9/IDEAS.md` I11) was set aside by M61's prior-art check: t-degree >= about 675 on a generic line.

###### (AX)(ii-a) first target on g0 = 6 [3bf648c8]: open
(AX)(ii-a), first target, at stage 10 on the line g0 = 6 with h0 (8 h0 + 6) != 0: no jet with s0 = 0 and nr2 != 0.
- Stratum (a) on the line g0 = 6 at 65521: units a3vwt, crt ACCEPTED (exact mod p and over Q(t)); nr2wt, nr3wt, a2vwt,
  cvt Accepted in outline; Bs, Bn, cut, Z2 open; the stratum as a whole CLAIM, incomplete (M83 REVIEW, verdicts 8-11).
  Covers: the stage-10 jets whose chart-N point is non-integral at a place v above 65521, over h0 = t integral at v
  with t mod v not 0, -3/4 and not a root of the list of swarm/M83/runs/lists_65521.txt, and whose valuation vector
  lies in the cones of the six closed units of swarm/M83/theorem.md Sec. 9.2 (a3vwt, a2vwt, nr3wt, nr2wt, crt, cvt).
  Engines: msolve 0.11 (families, D(t)-certificates mod p), Singular 4.4.1 (certificates, Lemma G' over Q(t)).
  Integral-model route: Lemma V/V' cover by ten units and two empty corners (ACCEPTED, verdict 6), each unit closed by
  Corollary T with (T1) mod p (Lemma C) and (T2) by Lemma G' over Q(t); rows over Q exact on the line ((H0), verdict
  5). Strata (u), (n), (c1)-(c3) are not part of this entry; (n) on this line is empty mod 65521 (verdict 7). The
  scope is residue classes at v, each holding infinitely many t (M83 REVIEW, Errors 1). Referee's second engines: own
  chart transform plus Singular (swarm/M83/review/). Uses: From a mod-p UNIT to characteristic 0: thick-boundary
  Nakayama step (M83) [cec55bc5]; Pivot independence of unit-pivot eliminations (M62) [a4731932]. Tools: M52's split
  core. Requests: M83/T1HIGH, M83/BSU, M83/QTT, M83/RECON72, M83/Z2U, M83/RECON400.
- [CLAIM] Item 3, the class t = 3 mod v (65521), per unit: Not decided (M85 REVIEW, verdict 10); a3vwt, every residue
  class: ACCEPTED; crt with theta = T, every class off the roots of its D: ACCEPTED; cvt: accepted in outline (verdict
  3); Bs at t0 = 3: ACCEPTED, at every F_p-rational class accepted in outline (verdict 5); Bn void off the roots of
  e(t): ACCEPTED (verdict 6). Covers: in family form: the stage-10 jets whose chart-N point is non-integral at a place
  v above 65521, over h0 = t integral at v with t mod v not 0, -3/4, and whose valuation vector lies in the cone of
  a3vwt (every residue class), of crt (every class off the roots of its D of degree 8; t = 3 mod v included), of cvt
  (off the roots of its D of degree 9, not t = 3 mod v), of Bs (every F_p-rational class) or of Bn (every class off
  the roots of e(t), degree 12, and its F_p-rational root). Primes: 65521 (the (T2f) halves and the Bs, Bn checks also
  at 65519). Engines: msolve 0.11 (families mod p, saturations), Singular 4.4.1 (Groebner bases over Q and Q(t),
  verification). Family form of Corollary T (2e47fe33): (T1f) by M83's certificates, (T2f) by one Groebner basis over
  Q with t a variable (a3vwt, rtT, vtT; Lemma G''), by Lemma E for Bs; Bn needs nothing off the roots of e. This
  removes the (T2) classes of M83's entry for a3vwt, crt, cvt; nr2wt, nr3wt, a2vwt rest on M83's entry until their
  (T2f) is in. t = 3 is a genuine jump over Q (a3vwt, vtT: fibre dimension 2) and a3vwt, crt, Bs are closed there all
  the same. CERTP rtP: D = 1 for theta = T Z at 65521 and 65519 (not needed for the covers). Referee's second engine:
  own chart transform, Singular (swarm/M85/review/). Uses: Family form of the thick-boundary Nakayama step; etale and
  reduced-fibre criteria (M85) [2e47fe33]; From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)
  [cec55bc5]; Pivot independence of unit-pivot eliminations (M62) [a4731932]. Tools: M52's split core. Requests:
  M85/CERTP, M85/FRECON, M85/FRECON2, M85/FRECON3, M85/RADP.
- Missing: mod p: stratum (u) rests on M52's plane chart B (CLAIM) and M61's unrefereed local runs of chart AN on g0 =
  6 (M83 REVIEW, Errors 3, 5). Over Q, on the one-prime route at 65521 (M85 REVIEW, Open ends 1-3): stratum (a): (T2f)
  of nr2wt, nr3wt, a2vwt, Z2 and of cut (M85/FRECON, FRECON2, FRECON3); cut and cvt at the roots of their D, t = 3 mod
  v included (M85/CERTP, RADP); Z2 at the two roots of its D; Bs, Bn at residues of degree > 1; strata (c1)-(c3).
- Notes:
  - The test bed of the route from a mod-p UNIT to a statement over Q: a jet over the line is sorted by its valuations
    at a place v above p into strata (`swarm/M83/theorem.md` Sec. 6): (u) integral with nr2 a unit (excluded by the
    UNIT mod p), (n) integral with v(nr2) > 0, (a) a non-integral jet coordinate, (c1) t not integral, (c2), (c3) a
    guard in the maximal ideal. Stratum (a) reduces to boundary points of charts of an integral model, excluded by
    From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5, proved] (arc form) and Family
    form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85) [2e47fe33, proved] (family form,
    t a ring variable).
  - The units and their state: `swarm/M83/REVIEW.md` verdicts 6-11, `swarm/M85/REVIEW.md` verdicts 2-10 and the
    cluster-result addendum. What a one-prime method cannot do (the special lines outside D_ell cannot be dropped) and
    the plane's prospects: `swarm/M85/REVIEW.md`, Open ends 3-4; K84.
  - The second target on this line: (AX)(ii-a) second target on g0 = 6 (M53 Theorem 1) [3fa6c8e6, proved].

##### (AX)(ii-a) first target on h0 = 1 [621bd608]: open
(AX)(ii-a), first target, at stage 10 on the line h0 = 1: no jet with s0 = 0 and nr2 != 0.
- CLAIM (two primes), checked: chart AN `[1]` (cluster) and chart B `[1]` (local) on h0 = 1 at 65521 and 65519 (M52
  REVIEW, verdict 7). Covers: g0 (g0 + 8) != 0; the point (1, -8) lies on 8h0 + g0 = 0 (c4655d1a: 65521, 32009 and
  65519). Primes: 65521, 65519. Engines: qexp + M52's split core; msolve (chart B also Singular). chart AN 629 s and
  796 s, 8.6 GB; chart B 14-35 s locally; pcross unit at three points of the line. Tools: qexp; M52's split core.
  Checked by: pcross [ac5295d1, proved]; Singular [8940ea6a, open]. Requests: M52/IIA10.
- Missing: over Q.

##### (AX)(ii-a) first target on h0 = 0 [dc3541db]: open
(AX)(ii-a), first target, at stage 10 on h0 = 0: no jet with s0 = 0 and nr2 != 0.
- CLAIM (three primes): stage-9 eliminant appended, stage 10 `[1]` by two engines sharing it; its F_p-roots equal the
  census hits at 229 and 251, and its degree is 1316 at six primes (M52 REVIEW, verdict 12 and Addendum 2026-11-21,
  A2-A3); the second engine's helper u2g0.py: Correct (A7). Primes: 65521, 32003, 65519. over the closure: chart u =
  g0^2, stage-9 eliminant of degree 1316 in u appended, stage 10 `[1]`; the two engines of CEN3 share the eliminant.
  Completeness: e's F_p-roots = CEN4's stage-9 hits at 229 and 251, none at 223 (control). Tools: M41's census engines
  [partial]; qexp. Checked by: pcross [ac5295d1, proved]. Requests: M41/CEN3, M41/CEN3c, M41/CEN3q.
- Missing: over Q.
- Notes: No answer: AXP2h (h0 = 0). The second engine is `qslib.engines.axis` (pcross), with e(u) converted to e(g0^2)
  by `u2g0.py` (record `rounds/R9/cluster_out/M41_CEN3q/u2g0.py.txt`).

##### (AX)(ii-a) first target on 8h0 + g0 = 0 [c4655d1a]: open
(AX)(ii-a), first target, at stage 10 on the line 8 h0 + g0 = 0: no jet with s0 = 0 and nr2 != 0.
- CLAIM (two primes; job rows only, outputs not in git): AXP2b `[1]`; input regenerated at both primes (M52 REVIEW,
  verdict 13). Primes: 65521, 32009. Engines: M27's engine, guard h0 only. `[1]`; generator unchanged since before
  submission, GUARDS ['h0'], 29 rows in 10 variables; pcross unit at stage 10 at three points mod 65521 and two mod
  32009 (stage 9 at (1, -8): 338 jets). Tools: M27's engine [open]. Checked by: pcross [ac5295d1, proved]. Requests:
  M27/AXP2b.
- CLAIM (two primes): X37's first chart `[1]` on the whole line at stage 10, 65521 and 65519, run by the referee of
  M52 (M52 REVIEW, verdict 13). Primes: 65521, 65519. Engines: qexp + X37's first chart (target nr2 h0); msolve 0.11
  -l 44. 771 s / 662 s, 3.15 GB, two threads; input at 65521 identical to X37's recorded one (sha256 f595bac5). Tools:
  qexp.
- Missing: AXP2b's outputs in git (M52 REVIEW, Open ends 3); over Q.

#### (AX)(ii-a) on h0 = 0 fails at stage 9 at finitely many g0 [b99154b5]: open
On h0 = 0, (AX)(ii-a) at stage 9 fails at finitely many g0; all these points are unit at stage 10.
- [CLAIM] Stage 9 fails at finitely many g0 (hits at 8 of the 15 primes 211-283), all unit at stage 10 (K7; M41 v5:
  accepted as calibration, each point mod p). Tools: M41's census engines [partial]; qexp.
- CLAIM (three primes): on h0 = 0 the stage-9 exceptional g0 are the roots of the eliminant of degree 1316 in u = g0^2
  (at most 2632 values), checked against the census at 229 and 251, and stage 10 is unit on all of them (M52 REVIEW,
  verdict 12 and Addendum 2026-11-21, A5). Primes: 65521, 32003, 65519 (the eliminant alone also at 229, 251, 223). at
  65521 its F_p-roots +-26364 are census hits, unit at stage 10 (verdict 12); none at 32003 and 65519. Tools: M41's
  census engines [partial]; qexp. Requests: M41/CEN3, M41/CEN3c, M41/CEN3q.

#### From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5]: proved
M83's thick-boundary lemmas (swarm/M83/theorem.md Sec. 2, 3, 9.1). Let O be a discrete valuation ring with p in its
maximal ideal (uniformiser pi), S = O[x_1, ..., x_n], I an ideal of S, theta in S, k >= 1 and q a maximal ideal of S
containing pi. (Corollary T) If (T1) theta^k lies in I_q + pi S_q and (T2) pi is a nonzerodivisor on S_q / (I +
theta^k S)_q, then theta^k lies in I_q, and every ring homomorphism phi from S to a reduced local ring V with phi(I) =
0 and phi^(-1)(m_V) contained in q has phi(theta) = 0. (Lemma G') Let Lambda be a local domain with maximal ideal m
and fraction field F, J an ideal of Lambda[x], and G a finite subset of Lambda[x] whose elements have leading
coefficient 1 for a monomial order. If G is a Groebner basis of the ideal it generates in F[x], every generator of J
has remainder 0 on division by G, and the image of J in (Lambda/m)[x] has the leading ideal generated by the leading
monomials of G, then J and (G) agree at every maximal ideal of Lambda[x] containing m, and Lambda[x]/J is Lambda-flat
there; both survive a local base change Lambda -> O. (Lemma C) Let Ibar be an ideal of F_p[t, zg][x] containing zg
g(t) - 1, theta and h_1, ..., h_r in F_p[x] and D in F_p[t]. If D(t) theta^k lies in Ibar + theta^(k+1) + (h_1, ...,
h_r) theta^k, then for every t0 in the algebraic closure of F_p with D(t0) g(t0) != 0, theta^k lies in the fibre ideal
Ibar(t0) locally at every point where theta = h_1 = ... = h_r = 0.
- Lemma N and Corollaries T, E, R; Lemmas F, F', G, G'; Lemma V and Lemma V'; Lemma C: read line by line, ACCEPTED
  (proved) (M83 REVIEW, verdicts 1-4). Pure commutative algebra; no computation enters. CHECKPOINT_1 verdict 2 had
  read Lemma N, Corollary T and Lemma G' with the same outcome.
- Notes:
  - Use (M83, `theorem.md` Sec. 6-9): a zero of the stage-10 rows that is non-integral at a place above p reduces, by
    Lemma V for one weight vector and Lemma V' (weighted blow-ups of the boundary loci, decided by valuations), to a
    boundary point q of a chart; Corollary T with theta = the boundary variable excludes it once (T1) (a statement
    modulo p about the k + 1 top pieces, Remark 6; checked by Lemma C) and (T2) (characteristic-0 flatness of I +
    theta^k, checked by Lemma G' with a basis reconstructed over Q(t) and verified in Singular) hold at q. Mod-p data
    alone never give (T2) (`theorem.md` Sec. 2 Remark 2). Lemma S (UNIT(B) and UNIT(AN) give UNIT(N)) is in
    `theorem.md` Sec. 0 (M83 REVIEW verdict 5).
  - The exceptions of Lemmas G' and C are residue classes t mod v, not values of t (M83 REVIEW, Errors 1).
  - Applied: (AX)(ii-a) first target on g0 = 6 [3bf648c8, open] (stratum (a)). Related: M46's Lemma E over C (K53) is
    the case k = 1 with a reduced boundary; K84.
  - Family form (t a ring variable instead of one arc at a time), which removes the (T2) residue classes: Family form
    of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85) [2e47fe33, proved].

#### Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85) [2e47fe33]: proved
M85's family form of the thick-boundary Nakayama step (swarm/M85/theorem.md Sec. 1, 3, 4). Let p be a prime, g in
Z_(p)[t], A = Z_(p)[t, 1/g] with t a ring variable, S = A[x_1, ..., x_n], I and J ideals of S, theta in S, k >= 1 and
q a maximal ideal of S containing p. (Proposition F) If (T1f) theta^k lies in I_q + p S_q and (T2f) p is a
nonzerodivisor on S_q / (I + theta^k S)_q, then theta^k lies in I_q, and every ring homomorphism phi from S to a local
domain V with phi(I) = 0 and phi^(-1)(m_V) contained in q has phi(theta) = 0; this holds for every DVR O above p and
every t_O in O with g(t_O) a unit, whatever the value of t_O. (Lemma C') If D in F_p[t] and D(t) theta^k lies in Ibar
+ theta^(k+1) + (h_1, ..., h_r) theta^k in S/pS, then (T1f) holds at every q that contains p, theta and the h_j and
not D. (Lemma G'') If G is a finite subset of Z_(p)[x, zg, t] whose elements have leading coefficient 1 for a monomial
order, G is a Groebner basis over Q, the generators of I + theta^k + (zg g - 1) have remainder 0 on division by G, and
the image of that ideal in F_p[x, zg, t] has the leading ideal generated by the leading monomials of G, then (T2f)
holds at every maximal ideal of S above p. (Lemma E) If Spec S/J -> Spec A is unramified at q and some prime P of S
with J in P in q has P ∩ A = 0, then (S/J)_q is flat over A, so p is a nonzerodivisor on it. (Lemma E') If J Q(t)[x]
is zero-dimensional, the elements of its reduced Groebner basis have coefficients in the local ring of A at pA, and J
F_p(t)[x] has the same leading ideal, then every irreducible component of V(J + pS) that dominates Spec F_p[t, 1/g]
lies in the closure of the generic fibre V(J Q(t)[x]). (Lemma R) If M = S_q / J_q, M/pM is reduced and every minimal
prime of M/pM contains a prime of M that does not contain p, then p is a nonzerodivisor on M.
- Proposition F, Lemma C', Lemma G'', Proposition P: ACCEPTED (proved); Lemma E and Lemma E': ACCEPTED (proved); Lemma
  R: ACCEPTED (proved) (M85 REVIEW, verdicts 1, 4, 7). Proposition F and Lemma G'' are M83's Lemma N and Lemma G'
  (cec55bc5) in the rings Z_(p)[t, 1/g][x] and Z_(p)[x, zg, t]; Lemma E uses EGA IV 18.4.7 (unramified = etale-locally
  a closed immersion) and the dimension formula for the strict henselisation; Lemma R is Nakayama on the p-power
  torsion. Commutative algebra; no computation enters. Uses: From a mod-p UNIT to characteristic 0: thick-boundary
  Nakayama step (M83) [cec55bc5].
- Notes:
  - What it changes (M85 REVIEW, verdicts 1-3, 8): with t a ring variable, (T2) is p-torsion-freeness of the family
    ring, which a jump of the boundary in characteristic 0 (a (t - a)-torsion) does not violate. One Groebner basis
    over Q with t a variable proves (T2f) at every residue class, special values of characteristic 0 included; the
    only exceptional classes left are the roots of the certificate D of (T1f). Lemma E (finite boundary units) and
    Lemma R (corner units with theta = the product of the boundary variables) replace the basis where it is out of
    reach.
  - Not covered: t not integral at v (stratum (c1)), guard residues ((c2), (c3)).
  - (R1) of Lemma R is sufficient, not necessary: a non-reduced special fibre does not by itself obstruct (T2f) (M85
    REVIEW, Errors 1).
  - Applied: (AX)(ii-a) first target on g0 = 6 [3bf648c8, open] (at 65521). Related: From a mod-p UNIT to
    characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5, proved] (the arc form); K84.

### (AX)(i) (no jet with s0 != 0; (h0, g0, s0); stage 10 unless the title says otherwise)

#### (AX)(i) [73f54d5f]: partial
(AX)(i) at stage 10 for all (h0, g0, s0) with g0 != 0: no jet with s0 != 0.
- Part of: (AX) [1ca0e753, partial]
- [exact] X29's model (ACCEPTED, referee_round3 X29). Covers: one point (1, -2, 3/2), exact over Q. Tools: X29's
  exporter with M34's driver [open].
- M31's model (M43 Prop. 1; ACCEPTED (exact), M43 v1). Covers: one point (1, -2, 3/2), exact over Q. Exporter link:
  the export it reads equals e50's exactly (M62 REVIEW, verdict 4). Tools: qexp; M25's line system: the part Theorem 1
  uses (M71). Checked by: e50 [4031ca90, partial].
- CLAIM (M41 v4). Covers: every point of F_p^3 with g0 s0 != 0, primes 31-73 (census; h0 = 0, s0 = -2h0 included).
  Tools: M41's census engines [partial]; qexp.
- At every point of the census the stage-10 rows of CORE10 have no common zero: (i) at stage 10 at every F_p-point
  with h0 g0 s0 != 0 at the 21 primes 29-113, relative to CORE10: CLAIM (census) (M67 REVIEW, verdict 7). Covers:
  every point of F_p^3 with h0 g0 s0 != 0, primes 29-113 (21 primes; census of the subsystem core[0..4], core[5, 6, 8,
  9] of CORE10; 29 and 41 bad primes of the stage-9 cover). Engines: census (M67, CORE10 through i24_census.py);
  Singular at every triple hit. The runs of F1..F4 have no common zero on the stage-9 cover (M67) [09dced9c, open];
  CORE10's pivots are monomials. Tools: CORE10. Checked by: Singular [8940ea6a, open]. Requests: M67/CENQ.
- CLAIM (referee_round3 M27). Covers: 34 slices. Engines: M25, M27. Tools: M25's line system: the part Theorem 1 uses
  (M71); M27's engine [open].
- Missing: (i) on D_ell = {g0 s0 != 0, g0 (g0 - 4h0 + 4s0) > 0}, which Theorem 1 needs (Scope of (AX) in Theorem 1:
  the elliptic region D_ell (M65) [6394de0d, proved]), and there only over pi(E_T(R)) (Theorem 1, container form:
  (AX)(i) replaced by pi(E_T(R)) [30948700, proved]); all real parameters for Theorem A; Z explicit; over Q.
- Notes:
  - No plane is decided at stage 10: direct F4 decides none in 3 GB (charts, rescaling, weighted, stages 11-12; M51
    v3, v8; M60 v4, v7); M25/AX, M27/AXP1: no answer in 24 h. At stage 11 the plane h0 = 3 is decided mod two 31-bit
    primes ((AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1, open], K67); such results count for Theorem 1
    through (AX)(i) at finite stages [f785685f, partial].
  - s0 = -2h0, g0 = 8h0, 16h0 + g0 = 0 are not guards of CORE10 and need no run once it is decided (AXm2h: no answer
    in 22 h in M25's form).
  - Structure: at every invariant stage-9 jet with h g s != 0, stage 10 is five explicit functions on the stage-9
    cover (Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]), none a unit
    (CLAIM); the whole obstruction tower is explicit at every stage (Fibre image at invariant crossing jets, every
    stage L >= 9 (X39) [eaaacfba, proved]). Neither gives a decision route: (i) is the emptiness of their common zeros
    on the cover (K63, K71).
  - Reading: on D_ell the conclusion s0 = 0 is the same as sigma'(x0) = 0, the first-order rotation rate of the flux
    ellipse against the Frenet frame at the crossing, sigma'(x0) = 2 A s0 (stage-3 identity, a renaming; Jet
    dictionary at an axis-type crossing: torsion, Frenet shear, flux Hessian, sigma' (S1, M32) [2126543d, proved]).

##### (AX)(i) generic validity [fc3ae9bc]: proved
(AX)(i) at stage 10 holds for all complex (h0, g0, s0) off a proper Zariski-closed Z in A^3 defined over Q (Z contains
h0 g0 s0 = 0; not explicit).
- [exact] computer-assisted, relative to qexp and CORE10. ACCEPTED, given (c) (M49 REVIEW, verdict 4); M50's referee
  drops "given (c)": (c) on two engines (M50 v3, v5). Chain, each ACCEPTED: M42 Lemma 1, M43 Lemma 2 (conditionals,
  (a) exact); M46 Lemma E, Theorems 1, 2; OCERT for (O) at O* (exact, two verifiers); L(O*(p0)) = 17 (M42 v1; M43 v2;
  M46 v2, v7, v9; M49 v1-2). Tools: qexp; CORE10; OCERT's verifiers; M25's line system: the part Theorem 1 uses (M71).
  Checked by: e50 [4031ca90, partial].

##### (AX)(i) on the line (1, -2, t) [0ffe66e9]: open
(AX)(i) at stage 10 on the line (h0, g0, s0) = (1, -2, t): no jet at any point with h0 g0 s0 != 0.
- CLAIM (M51 v1). Primes: 65521, 65519. Engines: CORE10, M50's core. `[1]`; controls. Tools: CORE10. Checked by: e50
  [4031ca90, partial].

##### (AX)(i) on four lines (M60) [1de2d8ff]: open
(AX)(i) at stage 10 on the lines (t, -7, 2), (3, t, 2), (3, -7, t) and (3 + 5t, -7 + 2t, 2 + 11t): no jet at any point
with h0 g0 s0 != 0.
- CLAIM (M60 v1-3, v5). Stage 10 (also stage 11). Engines: weighted F4; CORE10. Weighted; CORE10 at both primes; stage
  11. Second cores: M60's and M50's on (t,-7,2) (both primes); on the generic line M60's (both) and M50's (65519). No
  K64 control at the decided weights (out of reach) (M60 v2, v5). Tools: CORE10; M60's weighted F4. Checked by: e50
  [4031ca90, partial].

##### (AX)(i) on the lines (3, 6, t), (3, -12, t) (X38) [7773d0ac]: open
(AX)(i) at stage 10 on the lines (h0, g0, s0) = (3, 6, t) and (3, -12, t): no jet at any point with h0 g0 s0 != 0.
- CLAIM (two primes, two writers, two exporters) (X38 REVIEW, verdict 8). Primes: 2147483647, 2147483629. Engines:
  CORE10 and M50's e50 core; weighted F4 (Kummer weights 2,4,1,3,2 / 2,5,1,3,2). Lane: the brief writer's
  prior/wline10.py (qslib, -l 44), 5-6 s. Referee: own writer, msolve -l 2, both cores, both primes, 11-17 s; writer
  control vdim 536 for the stage-9 rows at a point. Tools: CORE10; M60's weighted F4. Checked by: e50 [4031ca90,
  partial].
- Notes: The lines g0 = 2h0 and g0 = -4h0 of the plane h0 = 3, where every X38 certificate vanishes identically; they
  close the plane of (AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1, open].

##### (AX)(i) on the guard locus h0 = 0 [344bb284]: open
(AX)(i) at stage 10 on the guard locus h0 = 0 of CORE10: no jet with s0 != 0.
- Missing: open. Route (M70): by M40 Theorem 2 it follows from the inconsistency of ET0, E_T on h = 0 in M70's exact h
  = 0 chart (24 equations in 23 unknowns), mod two primes and a second engine. Direct F4 on ET0 gave no answer,
  locally (degree 9 at 3 GB) nor on the cluster (M70/ET_H0 at both primes; `knowledge/attempts.md`, guard locus h0 =
  0), as AXh0 and M51's h0 = 0 core before.
- Notes: The route: Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762, proved] and M40's model on the
  guard plane h = 0 (M70) [841e645a, proved]. Control for ET0's answer: the h = 0 even core is consistent (26
  F_31-points carry a jet, all transversally rigid; CLAIM, M70 REVIEW verdict 5).

#### (AX)(i) at finite stages [f785685f]: partial
(AX)(i) at finite stages: for every real (h0, g0, s0) with g0 s0 != 0 there is a finite nominal stage L, which may
depend on the point, with no real invariant stage-L jet (in the sense of (AX) at finite stages [71997388, partial]).
(AX)(i) [73f54d5f, partial] implies it (L = 10).
- Part of: (AX) at finite stages [71997388, partial]
- [exact] Stage-L statements imply the finite-stage statement (truncation of stage-L' jets, L' >= L): ACCEPTED (X40
  REVIEW, verdict 13). Covers: off the proper closed set Z of the generic validity (stage 10). Uses: (AX)(i) generic
  validity [fc3ae9bc].
- Missing: The closed set Z of the generic validity (73f54d5f's parts count there at stage 10; results at other stages
  are parts here); over Q.
- Notes: Parts at stage 11: (AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1, open]. Stage-10 regions (lines,
  census, slices) stay in (AX)(i) [73f54d5f, partial] and its parts; they imply this statement there. Near the
  symmetric family (stage 11, no part of this statement: they decide no point of D_ell): Normalized Gamma11 is finite
  (X41) [a43ac028, proved] and Local rigidity at the constructed Gamma11 backgrounds (X41) [812095de, proved] restrict
  where stage-11 failures can reach s0 = 0 through finite symmetric jets (`swarm/X41/REVIEW.md` verdict 1).

##### (AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1]: open
(AX)(i) at nominal stage 11 on the plane h0 = 3: for h0 = 3 and all complex (g0, s0) with g0 s0 != 0 there is no
invariant stage-11 jet (the conditions of qexp's L = 11 export, M60).
- CLAIM (two primes; the argument ACCEPTED, items 4, 6, 10) (X38 REVIEW, verdict 11). Primes: 2147483647, 2147483629.
  Engines: M60's stage-11 core (qexp + core60); X38's line certificates, interpolation gate and closure; weighted F4.
  Three bivariate certificates (orders degasc, degasc_rev, degasc_r7; cluster, X38/plane_closure) exclude every point
  where one of them is nonzero; their common zeros off g0 = 0, 6, -12 are (-48, 0) and 2317 points of the conic 48 g0
  s0 = (g0 - 24)(g0 + 42), closed by one weighted-F4 run of the parametrised conic per prime (13-15 min, 1.3 GB); g0 =
  6, -12 by the stage-10 lines. Uses: (AX)(i) on the lines (3, 6, t), (3, -12, t) (X38) [7773d0ac]; Plane certificates
  from line certificates (X38) [72c2e645]; Fibre bound for three certificate curves (X38) [91e6b7a5]. Tools: X38's
  plane-certificate pipeline; qexp; M60's weighted F4. Checked by: e50 [4031ca90, partial]; CORE10 [73a41666, proved];
  Singular [8940ea6a, open]. Requests: X38/plane_closure.
- Missing: a second exporter on the conic and the certificates; over Q; stage 10 on this plane; other planes
- Notes: Cross-checks (X38 REVIEW verdicts 5, 7, 9, 12): the six curves agree with line certificates on four lines;
  the residual re-derived by independent code; the conic input regenerated and rebuilt independently, its run
  reproduced at 2147483647; e50 and CORE10 give `[1]` at stage 10 at eight conic points (own writer). A stage-11
  statement, so not a part of the stage-10 (AX)(i) [73f54d5f, partial]; it serves Theorem 1 as a part of (AX)(i) at
  finite stages [f785685f, partial], through Theorem 1 [c288533e, proved] (X40 REVIEW verdict 13). The residual conic
  is the plane section of the quadric cone 48 g s = (g - 8h)(g + 14h), which the orders degasc and degasc_r7 share on
  every plane and line tested (one syzygy of the support avoids the columns both leave out; an artefact of the orders,
  not of (i)): the residual of a further plane is predictable (M69, CLAIM mod p; `swarm/M69/REVIEW.md` verdicts 1-2,
  6).

#### (AX0) (the finite input of Theorem A0) [67940337]: partial
(AX0) at stage 10 (M34 `theorem.md` Sec. 3, stated there at stage 9; vacuum, stellarator-symmetric): every real
invariant jet in normal form with second jet (0, h, 1, h, 2s - h) and g_1 = [x^1] gamma != 0 (W restricted to the
symmetry line has a simple zero at the crossing with the axis) has (i) s = 0, and (ii) alpha_y = alpha_z = 0, [x^1]
varsigma = 0 and d_x^3 u_y(0) = d_x^3 u_z(0) = 0 (the five targets).
- Parts: (AX0)(i) [ea4faafd]: open; (AX0)(ii) [ec5ecdc5]: proved

### (AX0)(ii) (simple zero; stage 10; every complex h)

#### (AX0)(ii) [ec5ecdc5]: proved
(AX0)(ii) at stage 10 for every complex h (simple zero, s = 0): the five targets of M34's (AX0)(ii) vanish.
- Part of: (AX0) [67940337, partial]
- ACCEPTED (exact, computer-assisted) (M55 REVIEW, verdict 6 with its addendum M55-REFCHECK). Exact reduction over
  Q[h], four one-parameter certificates for h != 0, five point certificates for h = 0 (v1-5). System: X29's exporter
  with M34's driver. Tools: X29's exporter with M34's driver [open]; M53's certificate tools.
- mod p: h symbolic, two primes (CLAIM; referee_round3 M34, addendum 3). Tools: X29's exporter with M34's driver
  [open].
- Second engine (M35 variables) agrees on two slices (CLAIM; M55 v7). Covers: two slices. Checked by: pcross
  [ac5295d1, proved].
- Missing: none

#### (AX0)(ii) fails at stage 9 (1554 exceptional h) [c0355e38]: open
(AX0)(ii) at stage 9 is NOT enough: it fails at exceptional h, the roots of an eliminant of degree 1554 in h.
- [CLAIM] stage 9 is NOT enough (1554 exceptional h; referee_round3 M34, addendum 2). Primes: 32003. Tools: X29's
  exporter with M34's driver [open].

### (AX0)(i) (simple zero; stage 10; (h, s, g_1))

#### (AX0)(i) [ea4faafd]: open
(AX0)(i) at stage 10 (simple zero; parameters (h, s, g_1)): no jet with s != 0.
- Part of: (AX0) [67940337, partial]
- [exact] ACCEPTED, relative to X29's exporter; referee_round3 M34. Covers: the slice (1, 1, 3) at stage 9, exact over
  Q. Tools: X29's exporter with M34's driver [open].
- CLAIM (M48 v8). Covers: census p = 101-113 (27,924 points): no (h, s) in (F_p^*)^2 with a stage-10 jet. Tools: M48's
  core.
- Missing: chart Q != 0 (AN) for all (h, s, g_1) with h s g_1 != 0: no answer at 65521 (M48/C10SYM: 84000 s cap, F4
  degree 21, 46 GB; the brief's one symbolic job, not resubmitted; 65519 not run); needs a new formulation. Over Q.
- Notes: C10SYM chart AN at 65521 gave no answer (M48 REVIEW, Addendum 2026-11-20, A1); attempts:
  `knowledge/attempts.md`, (AX0)(i).

##### (AX0)(i) on the lines s = 1, s = 2, h = 1 and on h = 0 [d5c9a75c]: open
(AX0)(i) at stage 10 on the lines s = 1, s = 2 and h = 1 and on the guard locus h = 0 (the other parameters symbolic):
no jet with s != 0.
- CLAIM (M48 v4-6). Primes: 65521, 65519. Tools: M48's core.

##### (AX0)(i), chart Q = 0, all (h, s, g_1) [43c16443]: open
(AX0)(i) at stage 10 in the chart Q = 0, for all (h, s, g_1): no jet with s != 0.
- CLAIM (M48 v9). Primes: 65521. Tools: M48's core.
- CLAIM (M48 REVIEW, Addendum 2026-11-20, A2). [1] in 2720 s, 14.9 GB; input sha256 5250f2ec regenerated
  byte-identical; -l 44 at 65519 > 2^15. Tools: M48's core. Requests: M48/C10SYM.

#### (AX0)(i) fails at stage 9 (exceptional curve) [6aa2ca0d]: open
(AX0)(i) at stage 9 is NOT enough: it fails on an exceptional curve in (h, s).
- CLAIM, M48 v8 and Errors 2. Engines: census. Tools: M48's core.

### (AX0_2) (double zero; stage 10; every complex h != 0)

#### (AX0_2) [946b76e8]: proved
(AX0_2) at stage 10 (W restricted to the symmetry line has a double zero at the crossing), for every complex h != 0:
(i) no jet with s != 0, for all h s != 0; (ii) at s = 0 the eleven targets vanish.
- [ACCEPTED] Exact over Q, both parts, for X29's exporter with M34's driver (export = M34's script mod 65521, 32003).
  Tools: X29's exporter with M34's driver [open].
- Missing: h = 0 (outside Theorem A0^(2)); a second symbolic engine.

##### (AX0_2)(i) [3d436e6d]: proved
(AX0_2)(i) at stage 10: no jet with s != 0, for all complex (h, s) with h s != 0.
- M59 Theorem 2, ACCEPTED (exact, computer-assisted) (M59 REVIEW, verdict 6). Certificates over Z[h, s], a curve C7
  closed by line certificates, Lemma C: v1-5. Tools: X29's exporter with M34's driver [open]; M59's certificate tools.
- CLAIM; M59 v1. Covers: four slices. Second engine (M35 variables) agrees mod 65521 on four slices. Checked by:
  pcross [ac5295d1, proved].
- (i) mod p (AX0M2i; CLAIM, referee_round3 cluster addendum to M34, 17 Nov 13:25): superseded by M59 Theorem 2
  (exact). Tools: X29's exporter with M34's driver [open].

##### (AX0_2)(ii) [d8d1c675]: proved
(AX0_2)(ii) at stage 10 for every complex h != 0: at s = 0 (g_1 = 0, g_2 != 0) the eleven targets of M34's AX0M2
vanish.
- M53 Theorem 2, ACCEPTED (exact, computer-assisted) (M53 REVIEW, verdict 3). Tools: X29's exporter with M34's driver
  [open]; M53's certificate tools.
- CLAIM; M53 v3. Covers: one slice. Second engine (M35 variables) agrees mod 65521 on one slice. Checked by: pcross
  [ac5295d1, proved].

#### (AX0_M), M = 3..5 [17156c4e]: open
(AX0_M), M = 3..5, at stage 3M + 4 (M34 `theorem.md` Sec. 5): every real invariant stage-(3M+4) jet in normal form
with second jet (0, h, 1, h, 2s - h), [x^i] gamma = 0 for i < M and [x^M] gamma != 0, has s = 0 and s, U = O(X^(2M))
at the point.
- Slices only (M34; CLAIM; referee_round3 M34 grades M = 3). Covers: slices. Tools: X29's exporter with M34's driver
  [open].
- Missing: parameters.

### (AX_p) (pressure)

#### (AX_p) [5120c321]: open
(AX_p) (pressure; parameters h0, g0 != 0, p0, l0, s0; M47: h^ = h0 + (p0 + l0)/2, c0 = p0 + l0): for some stage L,
every real solution of the conditions of stage L at an axis-type point has (i) s0 = 0; (ii-a) n2 = 0 if s0 = 0; (ii-b)
s1 = 0 and n3 = 0 if s0 = n2 = 0 (M35 `theorem.md` Sec. 5). At stage 10 "(ii-b)" = s1, nr3, ni3 and "chart B" = the
second target of (ii-a).
- Stage 11, CLAIM (M35 REVIEW, verdict 7 and addendum; M47 v9; JOBS M35/S1). Covers: (i) on 5 slices, both primes
  (incl. h^ = 0, 16 h^ + g0 = 0), and one point on 16 h^ + g0 + 8 s0 = 0 (65521); (ii-a) on 3 slices, both primes
  (slice h^ = 0: no answer in 6 h). Tools: pcross. Requests: M35/S1.
- Missing: all four parameters (the h^ direction is the wall, K61); first target of (ii-a) (after M52/IIA10); over Q
  (exact: none).
- Notes:
  - Stage 10: `rounds/R8/RESULTS.md` Sec. 2.2.
  - No answer: four parameters, chart nr3 and chart B (M47/G4); s1 on 16 h^ + g0 = 0, chart B on 32 h^ + g0 = 0
    (M47/G4G); chart B on the (h^, g0)-plane (M47/PB); (i) on lines at stage 11 (M47/I11s, I11c).
  - Chart B on 16 h^ + g0 = 0 needs no run: the stage-5 identity (16 h^ + g0) b1 = -g0 ni2 forces ni2 = 0 there (M47
    REVIEW verdict 2; the row E4_re21 checked with all four parameters symbolic, mod 65521: M47 REVIEW, Addendum
    2026-11-21, G3).

##### (AX_p) stage 10 on the (c0, p0)-plane at (h^, g0) = (13/12, 6) [f0926ccd]: open
(AX_p) at stage 10: (ii-b) and chart B hold on the whole (c0, p0)-plane at (h^, g0) = (13/12, 6).
- CLAIM, two primes (M47 v4). Tools: pcross.

##### (AX_p) stage 10 on six (c0, p0)-planes at g0 = 6 [ca6d14b1]: open
(AX_p) at stage 10: (ii-b) and chart B hold on the (c0, p0)-planes at g0 = 6 and h^ = 0, -3/8, -3/16, 2, 15/2, -3/2.
- CLAIM, 65521 (M47 v5). Tools: pcross.

##### (AX_p) stage 10, chart B on the h^-line at (6, 1/6, 1/2) [8b5ad241]: open
(AX_p) at stage 10: chart B holds on the whole h^-line (g0, c0, p0) = (6, 1/6, 1/2).
- CLAIM, 65521 (M47 v8). Tools: pcross.

##### (AX_p) stage 10, chart B on the lines h^ = t g0 [5f36acb2]: open
(AX_p) at stage 10: chart B holds on the lines h^ = t g0 (t = 5/4, 1/3, -1/4, 1) at (c0, p0) = (1/6, 1/2).
- CLAIM, 65521 (M47 v6). Tools: pcross.

##### (AX_p) stage 10, (ii-b) on the (h^, g0)-plane at (1/6, 1/2) [081b6a11]: open
(AX_p) at stage 10: (ii-b) holds on the (h^, g0)-plane at (c0, p0) = (1/6, 1/2) off h^ g0 (16 h^ + g0) and two pivot
curves.
- CLAIM, 65521 (M47 v6). Tools: pcross.

##### (AX_p) stage 10, (ii-b) s1 for all four parameters (G4) [c3077840]: open
(AX_p) at stage 10: (ii-b) s1 and the (trivial) chart ni3 hold for all four parameters, off g0 (16 h^ + g0).
- CLAIM (two primes): s1 = 0 on every (ii-b) jet, and no (ii-b) jet with s1 = nr3 = 0, ni3 != 0, for all (h^, g0, c0,
  p0) with h^ g0 (16 h^ + g0) != 0; with G4G's h^ = 0 files (G3) this is c3077840 as stated (M47 REVIEW, Addendum
  2026-11-21, G2). Primes: 65521, 32009. G4: h^, g0 inverted, guard 16 h^ + g0; b_s1 (native target s1) `[1]`; chart
  ni3 `[1]` (the input holds a non-zero constant: decided by pgen's elimination). h^ = 0: G4G's s1 chart and chart ni3
  `[1]` (f5c137b1). Uses: (AX_p) stage 10 on h^ = 0 and on 32 h^ + g0 = 0 (G4G) [f5c137b1]. Tools: M47's G4 export
  [open]; pcross. Requests: M47/G4, M47/G4G.
- Notes: No answer for all four parameters: chart nr3 of (ii-b) and chart B (7200 s, F4 degree 16 and 20; M47 REVIEW,
  Addendum 2026-11-21, G2).

##### (AX_p) stage 10 on h^ = 0 and on 32 h^ + g0 = 0 (G4G) [f5c137b1]: open
(AX_p) at stage 10: (ii-b) and chart B hold on h^ = 0; (ii-b) holds on 32 h^ + g0 = 0 off three untested guards.
- CLAIM (two primes): (ii-b) and chart B on h^ = 0 for all (g0, c0, p0) with g0 != 0, and (ii-b) on 32 h^ + g0 = 0 off
  h^ = 0 and the three guard curves of chart nr3 (M47 REVIEW, Addendum 2026-11-21, G3). Primes: 65521, 32009.
  three-parameter statements substituted into G4's checked cache (same path, after CHECK OK at each prime); real F4
  runs: chart B on h^ = 0 (629-667 s, 13 GB) and chart nr3 on 32 h^ + g0 = 0 (5-6 s); the other five unit inputs hold
  a non-zero constant (pgen's elimination decides). Tools: M47's G4 export [open]; pcross. Requests: M47/G4G.
- Notes:
  - The three guards of chart nr3 on 32 h^ + g0 = 0, over Q (two-prime reconstruction, M47 REVIEW Addendum 2026-11-21,
    G3): 58 h^2 - 4 h^ c0 + 3, 8760 h^2 + 84 h^ c0 - 7, 19670 h^2 - 33 h^ c0 + 9. On the p0-line through one point of
    each (h^ = 1) all three (ii-b) pieces are `[1]` at 65521 and 32009 (direct generation, no guard).
  - On 16 h^ + g0 = 0 G4G decided chart nr3 (three guards) and chart ni3, not s1 (no answer, 3000 s).

#### (AX_p) fails at stage 9 [6ba22aae]: open
(AX_p) at stage 9 is not enough: (ii-b) fails at 16 isolated p0 on M35's p0-line through (1, 6, 1/2, -1/3), and chart
B of (ii-a) fails at almost every point of the h^-line (g0, c0, p0) = (6, 1/6, 1/2).
- [CLAIM] Stage 9 is not enough: (ii-b) mod 65521 (M35 v7); chart B at 100 of 101 F_q-points, census (M47 v7). Tools:
  pcross.

### (P_G), (U), (S), (S0), (R*) (inputs of Theorem B; M26 Statements 43-48; stages as computed)

#### (P_G) [be043cb0]: open
(P_G) at stage 11 (real invariant jets in normal form at a point of the symmetry line): no jet with parameters (a, h,
g, s) and s a h g k != 0 exists.
- [CLAIM] mod p: slices (guide Table 5; no verdict on the table). Covers: slices.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

#### (U) [b91a9fbb]: open
(U) at stage 9 (real invariant jets in normal form at a point of the symmetry line): no jet with s a g k != 0 and
constant direction of B along the line exists.
- [CLAIM] mod p: slices (guide Table 5; no verdict on the table). Covers: slices.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

#### (S) [d2a3a49c]: open
(S) at stage 9 (real invariant jets in normal form at a point of the symmetry line): every jet with a k g != 0 and
zero strain along the line has alpha_y = alpha_z = 0.
- ACCEPTED, exact; referee_round3, cluster addendum to M22 / X34. Covers: one second jet, for all values of its
  parameter.
- [CLAIM] mod p: slices (guide Table 5; no verdict on the table). Covers: slices.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

#### (S0) [0028700e]: open
(S0) at stage 9 (real invariant jets in normal form at a point of the symmetry line): every jet with a k != 0, zero
strain and W = 0 along the line has alpha_y = alpha_z = 0.
- Exact over Q: 20 slices. Covers: 20 slices.
- [CLAIM] mod p: slices (guide Table 5; no verdict on the table); (S0) slices read in referee_round3 M26. Covers:
  slices.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

#### (R*) [c648f532]: open
(R*) at stage 9 (real invariant jets in normal form at a point of the symmetry line): every jet with a k s != 0 and W
= 0 along the line has chi_xxz = 2(h^2 + k^2) and k chi_xxy = 2h(h^2 + k^2).
- Exact over Q: 40 second jets. Covers: 40 second jets.
- [CLAIM] mod p: slices (guide Table 5; no verdict on the table). Covers: slices.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

### (AXG'_9) and (AXG'_L) (finite input of Theorem G)

#### (AXG'_9) [57782af9]: refuted
(AXG'_9) (M32): every real stage-9 jet (chi, u) with u(0) x B(0) = 0 and W(0) != 0 has S_u(0) = 0, or P = 0 and u11 =
0 (second jet of stellarator-symmetric type).
- FALSE: real stage-9 axis-type jets with strain, W != 0, also with elliptic second jet (exact: arb certificate;
  ACCEPTED, referee_round3 M36).

#### (AXG'_L) [1da07e86]: open
(AXG'_L) for some L (M32 `theorem.md` Sec. 3): every real stage-L jet (chi, u) with u(0) x B(0) = 0 and W(0) != 0 has
S_u(0) = 0, or P = 0 and u11 = 0.
- Missing: false for L <= 9 ((AXG'_9) [57782af9, refuted]); open for L >= 10. At stage 10: the 6-jets of M36's two
  certified jets do not extend (The 6-jets of M36's certified real stage-9 jets do not extend to stage 10 (M66)
  [cdb49a21, proved]); elsewhere on M36's Y' float evidence only (M36, M37, M66 `result.md` Sec. 4.1).
- Notes: The finite input of Theorem G [6493f896, proved]. Its scope (S(0) != 0 and (P, u11) != 0) contains no
  half-turn-invariant jet (those have P = u11 = 0), so it does not contain (AX)(i) (M32 Remark 2; referee_round3 M36
  "Meaning"; M66 REVIEW verdict 12). For arcs only real-analytic curves of such jets matter, isolated jets are
  harmless: Theorem G for curves of jets (M66 Prop. Z) [313adedb, proved] from the weaker (AXG'_L) for curves (M66
  Prop. Z) [af717400, open]. Near every invariant stage-9 jet with h g s != 0 that does not extend to stage 10,
  (AXG'_10) holds, not uniformly: Stage-10 extension is relatively closed near the invariant family (M66) [1be56361,
  proved]. Stage-10 structure there: Stage-10 obstruction at general axis-type jets: nine directions, complex pivots,
  14 functionals (M66) [eed8cb38, proved].

#### (AXG'_L) for curves (M66 Prop. Z) [af717400]: open
For some L, the set E_L of real stage-L jets (chi, u) at axis-type points (u(0) x B(0) = 0) with W(0) != 0, S_u(0) !=
0 and (P, u11) != (0, 0) contains no real-analytic curve along which the second jet moves (the hypothesis of M66's
Proposition Z, `swarm/M66/result.md` Sec. 6.4). Implied by (AXG'_L) [1da07e86, open] (E_L empty).
- Missing: open for every L >= 10. At L = 9 the real counterexamples to (AXG'_9) [57782af9, refuted] are not isolated
  (M36's Y', a 3-fold at its certified smooth points), so the statement is not expected there.
- Notes: The finite input of Theorem G for curves of jets (M66 Prop. Z) [313adedb, proved]. Weaker than (AXG'_L): an
  isolated real stage-L jet with strain (for example a certified point) does not contradict it (M37 T.2; M66 REVIEW
  verdict 13). By M66's Corollary R1 the curve of jets of an actual axis is tangent to the re-centring vector, so "no
  such curve in E_L" is the statement that E_(L+1) has none (M66 `result.md` Sec. 6.4).

#### The 6-jets of M36's certified real stage-9 jets do not extend to stage 10 (M66) [cdb49a21]: proved
Let y_A, y_E be the real stage-9 jets at an axis-type point of M36 Theorems 4 and 4' (W(0) != 0, S(0) != 0, P != 0,
u11 != 0; y_E with det Hess_perp psi > 0), in the Krawczyk boxes around `swarm/M36/runs/real_jet9_{a,ell}.json`. No
stage-10 jet has the same levels <= 6 as y_A, and none has the same levels <= 6 as y_E: the coefficients of Phi_6 at
z^6, x z^5, y z^5, x^2 z^4, x y z^4, y^2 z^4 take the same values at every stage-9 jet with these levels, and none of
them is 0 (at y_A, [z^6] Phi_6 = -0.0011614248...).
- Certified non-extension of M36's two certified jets: ACCEPTED (exact, computer-assisted) (M66 REVIEW, verdict 6).
  Relative to M36 Theorems 4, 4' (referee_round3 M36, ACCEPTED; the evidence of (AXG'_9) [57782af9, refuted]), the
  fibre structure and python-flint's arb. The stage-9 jets with the 6-jet of y* are y* + ker B, Phi_6 is affine there,
  ker B is the 23 named directions (rank of B certified on the box, 12 s; also by the fibre count), none of which
  changes a coefficient with z^>=4; the six coefficients are enclosed in arb on the Krawczyk box and exclude 0.
  Independent check of the fibre at exact stage-4 jets within 1e-40 of both jets with M36's jetsys (referee). Uses:
  Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66) [eed8cb38].
- Notes: The first exact stage-10 statement on M36's component Y' (two points of a 3-fold, and by continuity a
  neighbourhood of each, not quantified). It does not make (AXG'_L) [1da07e86, open] partial: two points are no
  region, and for arcs only curves of jets matter (M66 Prop. Z, M37 T.2). Method: K21.

#### Stage-10 extension is relatively closed near the invariant family (M66) [1be56361]: proved
At an axis-type point in M36's normal form, on the real stage-9 jets with W0 sigma eta != 0 (sigma = u11 + i s2, s2 =
(u12 + u21)/2, eta = -P + i h, W0 = 4 (h - u12)), the jets whose levels <= 6 are those of a stage-10 jet form a
relatively closed set. Hence real non-invariant stage-10 jets accumulate only at half-turn-invariant stage-10 jets (an
invariant jet that extends extends invariantly), and every half-turn-invariant real stage-9 jet at the crossing with h
g s != 0 whose levels <= 6 do not extend to stage 10 has a neighbourhood, not uniform in the jet, in which (AXG'_10),
the case L = 10 of (AXG'_L) [1da07e86, open], holds.
- [exact] Closedness near the invariant family ... ACCEPTED (proved), with verdict 3 for the constancy (M66 REVIEW,
  verdict 8). Stage 9, 10. Hand argument: constant fibre dimension and image rank 7 where W0 sigma eta != 0, so the
  distance of Phi_6 to the image is continuous; averaging for invariant jets. Level exact (not proved) because it
  rests on the exact fibre count of the dependency. Not uniform: the neighbourhood shrinks towards E_10 if that is not
  empty; a "(TR_10)" would add uniformity and matters only at a counterexample to (AX)(i) (M66 REVIEW verdict 8).
  Uses: Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66)
  [eed8cb38].
- Notes: It says nothing away from the invariant family, and it is no region of (AXG'_L) [1da07e86, open] (the
  neighbourhoods are not quantified). Invariant stage-10 jets lie on H = {det M = 0} (M32 Cor. 7).

#### (AXG_10) [2d14d9a0]: open
(AXG_10) (M32): every real stage-10 jet (chi, u) with u(0) x B(0) = 0 and W(0) != 0 has S_u(0) = 0, i.e. u11 = 0 and
u12 + u21 = 0.
- [CLAIM] unrefereed; job log. Covers: M32 G9c, G9d (fixed rational second jets). Primes: 32003 only. `[1]` at stage
  9; they miss M36's 3-fold Y'.
- Missing: Exact: none. 2-parameter slices meeting Y' (M37): TS10e (both primes), TS9e no answer in 22 h at 149-261 GB
  (plain msolve); TS10h, BS10 (same size class) no result; no lane on this branch.
- Notes:
  - (AXG_10) = (AX)(i) on the invariant jets, a statement on the non-invariant jets with P = u11 = 0, and (AXG'_10) on
    (P, u11) != 0 (M66 `result.md` Sec. 6.1, REVIEW verdict 12). Theorem G [6493f896, proved] needs only the last one
    ((AXG'_L) [1da07e86, open]); brief that statement for the general case, not this one (K5).
  - If revisited: M60's weighted F4, locally first.

### (A*_L) (finite input of Theorem G*)

#### (A*_L) [2a32ce71]: open
(A*_L) for some L (M37 `theorem.md` Sec. 4): there is no real stage-L jet at an axis-type point with W(0) != 0, S(0)
!= 0 and A = 0.
- Missing: (A*_9) FALSE ((A*_9) [ab73d952, refuted]); (A*_10) open (cf. (AXG_10) [2d14d9a0, open]).
- Notes: Contains (AX)(i) (A = 0 on invariant jets, referee_round3 M37 (a)); the odd-weight variant (A^a_L) (odd
  weight) [58ff8e19, open] does not, and gives Theorem G* with an odd weight [a9af98f1, proved].

#### (A^a_L) (odd weight) [58ff8e19]: open
(A^a_L) for some L and some real a != 0 (M37 `theorem.md` G*.1 with the weight w = exp(a x~), x~ = (P + s1)/kappa, odd
under the half-turn; M66 `result.md` Sec. 6.3): there is no real stage-L jet at an axis-type point with W(0) != 0,
S(0) != 0 and A + a x~' E = 0, where E = S:S, A = kappa^2 D(E/kappa^2)(0) as in (A*_L) [2a32ce71, open] and x~' = D
x~(0) (normal form: x~' = s2 W0/2 + u11 (P + u11)).
- Missing: open for every L. At stage 9 no fixed a is expected to help: a* = -A/(x~' E) ranges over -3.0e3 .. 1.8e3 on
  44 real jets of M36's Y' (referee_round3 M37 (c); heuristic).
- Notes: The finite input of Theorem G* with an odd weight [a9af98f1, proved]. On half-turn-invariant jets A = 0 and
  x~' = g s, so A + a x~' E = 2 a g s^3 != 0: no invariant jet is in its scope, and it does not contain (AX)(i) (M66
  REVIEW verdict 12, checked there). With a = 0 it is (A*_L) [2a32ce71, open], which contains (AX)(i). At stage 10 the
  set concerned is {A_a = 0} in M36's Y', a pencil of 2-folds in a (M66 `result.md` Sec. 6.3).

#### (A*_9) [ab73d952]: refuted
(A*_9) (M37): there is no real stage-9 jet at an axis-type point with W(0) != 0, S(0) != 0 and A = 0.
- [exact | no referee grade] (A*_9) FALSE: A = 0 on every half-turn-invariant jet (referee_round3 M37 (a)); real
  invariant stage-9 jets with s != 0 exist (M32's 55, CLAIM; Krawczyk-certified in M56, ACCEPTED). No referee grade of
  its own: the referee's finding inside the ACCEPTED verdict on Theorem G* and M56's ACCEPTED certificate. Uses:
  Transversal rigidity fails over R (M56) [773c608c].

## Side results

### (W) on closed-line surfaces (side question of the user; not the Boozer form)

#### (W) closed-line corner (M44) [90e8ff87]: proved
Corner of L2's closed-line (W) branch: straight-axis axisymmetric MHS base (B_phi = 0, closed lines, B0 non-constant
with a critical point on the axis segment): no first-order deformation into MHS + (W) with closed lines (flux label
psi at eps = 0) of bending type (m = 1, A0 != 0) through order r^5.
- ACCEPTED (computer-assisted, exact over Q) (M44 REVIEW, R4; normal form R3).

#### (W) closed-line corner: inflection point of B0^(-1/2) (M44) [7ffb7d9a]: open
The obstruction of (W) closed-line corner (M44) [90e8ff87, proved] also at an inflection point of B0^(-1/2) (g'' not
identically 0).
- CLAIM, three primes (M44 REVIEW, R4b).

#### (W) closed-line corner: open cases [aab386a4]: open
The cases of the closed-line (W) branch outside M44's results: g'g'' != 0 throughout; constant B0; B_phi != 0; A0 = 0
or m >= 2; finite c_a.
- 10 slices mod p, CLAIM; R5. Covers: g'g'' != 0 throughout: 10 slices.
- M7's planar S4 undecided in float64, not a floor (R1: accepted as a numerical statement). Covers: finite c_a.
- Missing: g'g'' != 0 throughout; constant B0; B_phi != 0; A0 = 0 or m >= 2; finite c_a.

### One-torus test, linear (M28 G7; axisymmetric flux tori)

#### One-torus test: Lemmas 1-4 (M45) [4db99d57]: proved
One-torus test, linear (M28 G7; axisymmetric flux tori): at a torus with R > 0, grad psi != 0 and mode k != 0, the
linearised one-torus system is a regular 5-dim ODE along the poloidal circuit, kernel = ker(M_k - 1); up-down symmetry
puts kernels in codimension one.
- [proved] Lemmas 1-4 ACCEPTED (M45 REVIEW, verdicts 1-3, 8).
- Notes: Not a route to Q5 (K48).

#### One-torus test: Solov'ev c = 2, 2 <= k <= 9 (M45) [1b4e9340]: open
Solov'ev c = 2, 2 <= k <= 9: the linearised one-torus system is injective on generic tori, so there is no mode-k V(B)
element on any shell; no axis needed.
- accepted in outline, numerical input; M45 v12. Uses: One-torus test: Lemmas 1-4 (M45) [4db99d57].

#### One-torus test: exceptional torus k = 2 (M45) [076c6e13]: open
Exceptional tori with a non-Killing kernel exist: k = 2, s* = 0.04697407367...
- numerical to 1e-31, three engines; v6.

#### One-torus test: 25 more exceptional tori (M45) [aae3be07]: open
25 more exceptional tori with a non-Killing kernel.
- CLAIM, float64; v7.

#### One-torus test: no kernel extends to second order (M45) [a9f7a164]: open
None of the non-Killing kernels of the exceptional tori extends to second order (Conjecture R2).
- CLAIM, float64; v8; Conjecture R2.

### Early constructions (rounds 1-3)

#### Exact non-symmetric toroidal equilibria exist [8c2d990e]: proved
Exact non-symmetric toroidal equilibria exist (Landreman; Issan et al.; López vacuum field).
- [proved | no referee grade] published; rounds 1-3 (`reports/quasisymmetry.tex`). Published results; no referee of
  this project graded them.

#### No tested exact non-symmetric equilibrium is QS [796115d9]: open
None of the exact non-symmetric toroidal equilibria tested (Landreman; Issan et al.; López vacuum field) is QS.
- rounds 1-3 (`reports/quasisymmetry.tex`; knowledge K13: numerical + proved by hand).

#### Exact QS fields that are not answers [fd225ecb]: proved
Exact QS, not answers: a helical (symmetric) equilibrium, a sheared theta-pinch (isodynamic, open lines).
- [exact | no referee grade] rounds 1-3 (`reports/quasisymmetry.tex`). Constructions of rounds 1-3 (the helical
  equilibrium is classical); no referee grade.

### Physical reading of the crossing data (S1, the user's question; near-axis, M32)

#### Jet dictionary at an axis-type crossing: torsion, Frenet shear, flux Hessian, sigma' (S1, M32) [2126543d]: proved
At an axis-type point x0 of the symmetry line l in the normal form of (AX) (B(0) = u(0) = e_y, k0 = 1, a0 = 0;
parameters (h, g, s), v = g - 4h + 4s), every real jet (chi, u) of stage >= 3 that satisfies the equations of level <=
3 has, in the Frenet frame (t, n, b) = (e_y, e_x, -e_z) of the field line through x0: (a) curvature 1 and torsion tau
= g/2 - h; (b) transverse linearisations of the flows of B and u, in the moving frame, M_B = h K + tau J and M_u =
[[0, 0], [2s, 0]] (K = [[0, 1], [1, 0]], J = [[0, 1], [-1, 0]]); (c) transverse Hessian of psi (grad psi = B x u) Q =
diag(-v/2, -g/2), M_u - M_B = J Q, det Q = g v/4; (d) dQ_nb/dl (x0) = g s along the field line, so where g v > 0 the
function sigma := Q_nb/sqrt(det Q) has sigma(x0) = 0 and sigma'(x0) = 2 A s, A = sqrt(g/v) (ratio of the n- to the
b-semi-axis of the flux ellipse): s = 0 iff sigma'(x0) = 0; (e) on s = 0, g v = 4 (tau^2 - h^2), and jets with s = 0,
tau = 0 (g = 2h) have g v = -4 h^2; (f) the reflection z -> -z maps such jets over (h, g, s) to such jets over -(h, g,
s).
- D1: ACCEPTED (exact); D2: ACCEPTED (exact); D3/D4 algebra: ACCEPTED (exact); (AX)(i) and sigma': ACCEPTED as an
  exact identity, with a corrected sign and a precise scope (S1 REVIEW, verdicts 1-4); D5 (a), (b), (c): ACCEPTED (S1
  REVIEW, verdict 7); the sign symmetry is the reflection z -> -z: ACCEPTED (exact) (S1 REVIEW, verdict 10). Hand
  derivations in the REVIEW (transport law of Q along the field line, frame rotation, classification of Euclidean
  Killing fields for (e)), every identity checked symbolically by the referee's engine, which takes no formula from
  M71 Lemma 3 or S1: general sigma-odd harmonic cubic chi, general degree-2 u, the 13 level <= 3 equations solved, (h,
  g, s) from their definitions, field line by Picard iteration. Sign of sigma: M23/M32/LS19 orientation (s_psi s_G =
  +1); the opposite orientation gives sigma'(x0) = -2 A s (S1's result.md). Prior statements: tau = g/2 - h in M40
  Lemma 1 (ACCEPTED, swarm/M40/REVIEW.md verdict 1); (a), (d) in M32 Sec. 2 (second entry). Level exact: verdicts 1-4,
  7 (a), (c) and 10 grade (a)-(f) as exact identities; the "proved" items of verdict 7 ((b), (d)) are not in the
  statement.
- [proved] Near-axis dictionary: accepted in outline. ... It rests on the formal first-order expansion, i.e. holds for
  fields that admit it. The intrinsic form of (AX)(i), s = 0 <=> Hess_perp chi = (|B|/2)[J, Hess_perp psi] at x0, is
  plain algebra: ACCEPTED. (referee_round3, M32). Covers: (a) and (d), with sigma Landreman-Sengupta's sigma, for
  fields that admit the first-order near-axis expansion.
- Notes: Read: on D_ell = Scope of (AX) in Theorem 1: the elliptic region D_ell (M65) [6394de0d, proved] the
  conclusion of (AX)(i) [73f54d5f, partial] is sigma'(x0) = 0 (a renaming, stage-3 data). The physical value of g v
  for actual fields: Near-axis reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2 (S1, M32) [5cedd853,
  proved].

#### Near-axis reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2 (S1, M32) [5cedd853]: proved
Let B be a vacuum field with a normalised quasisymmetry witness of helicity (M, N), M != 0, whose flux surfaces are
nested tori around a closed magnetic axis of length L on which the toroidal flux psi_t is regular (Boozer coordinates
near the axis), iota(0) the rotational transform on the axis, and x0 a point where the axis crosses a symmetry line,
with (AX) parameters (h0, g0, s0) at x0 and kappa = kappa(x0). Then g0 v0 = 4 mu^2, v0 = g0 - 4h0 + 4s0, mu = 2 pi
(iota(0) - N/M)/(kappa L). Hence g0 v0 >= 0, g0 v0 > 0 iff iota(0) != N/M, g0 v0 = 0 only with g0 = v0 = 0, and g0 v0
kappa(x0)^2 takes the same value at every such point.
- [exact] mu = 2 pi (iota - N/M)/(kappa L), g0 v0 = 4 mu^2: identity at every crossing for a Boozer-quasisymmetric
  vacuum field with nested tori around a regular closed axis, by the referee's hand derivation; Accepted in outline
  (hand derivation; Boozer coordinates regular at the axis are a hypothesis, not part of Theorem 1's statement) (S1
  REVIEW, verdict 5). Steps: M26 Remark boozer (iii) (Hess_perp psi = ((iota(0) M - N)/(M G0)) Hess_perp psi_t for the
  normalised witness); det Hess_perp psi_t = B0^2 at a regular axis (flux normalisation); G0 = B0 L/(2 pi) in vacuum;
  the normal form sets B0 = 1 and scales Hess psi by 1/kappa; det Q = g v/4 from the jet dictionary. Consistent with
  M32 Sec. 2 (nu etabar^2 = -g/2, nu/etabar^2 = -v/2) and with M23 Lemma 1 through T = -h (nu = -mu kappa). kappa(x0)
  != 0 forces M = 1. Sign: nu = 2 pi (iota - N)/L = -mu kappa in the M23/LS19 orientation, mu := sign(g) sqrt(g v)/2.
  For a bare jet mu is only the rotation rate of the linearised flow of u - B/|B|^2; the reading as a transform is an
  interpretation. Level exact, not proved: the hand derivation uses det Q = g v/4 of the jet dictionary, which is
  exact (level propagation from 2126543d). Uses: Jet dictionary at an axis-type crossing: torsion, Frenet shear, flux
  Hessian, sigma' (S1, M32) [2126543d].
- Notes: So for such fields the single faces g0 = 0, v0 = 0 of Scope of (AX) in Theorem 1: the elliptic region D_ell
  (M65) [6394de0d, proved] and the region g0 v0 < 0 never occur; g0 = v0 = 0 is iota(0) = N/M (a degenerate axis, M26
  Remark boozer (iii)). Theorem 1's own hypotheses (a normalised witness, nested tori, a definite flux Hessian) do not
  include Boozer coordinates regular at the axis.

## Open questions (guide Sec. 7 numbering)

### Q2. Proof of (AX)

#### Q2. Proof of (AX) [8fed9423]: open
Q2 (guide Sec. 7): a proof of (AX) [1ca0e753, partial] at stage 10 for all parameters.
- Notes: State: (AX) [1ca0e753, partial] and its parts. Theorem 1 [c288533e, proved] needs only (AX) at finite stages
  [71997388, partial] (each part at some finite stage per parameter point; stage-10 results count there), and only on
  the real parameters of Scope of (AX) in Theorem 1: the elliptic region D_ell (M65) [6394de0d, proved]; for (i), only
  over pi(E_T(R)) (Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700, proved]). Topics: `swarm/sw
  facts render --group` "Q2 E_T" (the container E_T, its real points), "Q2 invariant" (structure of the conditions at
  invariant jets), "Q2 symmetric" (near the symmetric jets).

#### Re-centring mechanism (M40 Theorem 2) [ae63ff29]: proved
If an invariant stage-9 jet y at the crossing is the truncation of a stage-10 jet, then v(y) = (q + 4hs, -q + (g -
4h)s) lies in Pi(y) (M40 Theorem 2, Cor. 2.1; Pi(y): M40 `theorem.md` Sec. 0); q = 2 nr2 (identification, M40 v4).
- [proved] ACCEPTED, M40 REVIEW, verdict 2.
- Notes: With the whole re-centring vector xi(y) instead of v(y) the test is equivalent to stage 10 at invariant jets:
  Invariant stage 10 is the re-centring condition (M63) [d23b8cb5, proved].

#### M40 Theorem 3: (R) gives (AX)(i) and (AX)(ii-a) [0e3b3ff8]: proved as an implication from (R): M40's stage-9 conditions (R_A), (R_B)
M40 Theorem 3: (R_A)(h, g, s) for all s != 0 gives (AX)(i) at (h, g); (R_A)(h, g, 0), which by Re-centring mechanism
(M40 Theorem 2) [ae63ff29, proved] excludes nr2 != 0, together with (R_B)(h, g) gives (AX)(ii-a) at (h, g). Only these
directions are proved.
- Assumes: (R): M40's stage-9 conditions (R_A), (R_B) [accd84a5, refuted].
- [proved] Theorem 3, v3 (ACCEPTED as an implication, M40 REVIEW, verdict 3). Uses: Re-centring mechanism (M40 Theorem
  2) [ae63ff29].

#### (R): M40's stage-9 conditions (R_A), (R_B) [accd84a5]: refuted
(R) (M40 `theorem.md` Sec. 3), for all (h, g, s) with g != 0: (R_A)(h, g, s): every invariant stage-9 jet y over (h,
g, s) with v(y) != 0 has v(y) not in Pi(y); (R_B)(h, g): every invariant stage-9 jet y over (h, g, 0) with q(y) = 0
has r(y) = 0. Transversal rigidity (TR) is a stronger sufficient condition for (R_A).
- (R) on 20 slices, every jet transversally rigid, chart B empty: CLAIM (two primes) (M40 v5). Covers: 20 slices.
  Stage 9. Primes: 32003, 65521. Tools: M40's engine [open].
- E_T(R) is not empty: a real invariant stage-9 jet over (1, 2.98762817159572731809..., 1.15386001185080222168...)
  with v in Pi, so (R_A)(1, g, s) fails there; ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine)
  (M65 REVIEW, verdict 4). Stage 9. Tools: M40's engine [open]. Checked by: CORE10 [73a41666, proved].
- Notes: Refuted through its part (R_A) over R [45dd7b17, refuted] (M65): a certified real counterexample to (R_A),
  where stage 10 still holds. M40 Theorem 3: (R) gives (AX)(i) and (AX)(ii-a) [0e3b3ff8, proved] stays a proved
  implication (a filter at points, K28); M40 Sec. 3 expected (R) to fail on a curve for (i).

##### (R_A) over R [45dd7b17]: refuted
(R_A) over R: E_T(R), the set of real invariant stage-9 jets with g s != 0 and v(y) in Pi(y), is empty (M40 Sec. 3;
M56 REVIEW, verdict 4).
- E_T(R) is not empty: a real invariant stage-9 jet over (1, 2.98762817159572731809..., 1.15386001185080222168...), in
  D_ell, with v in Pi; ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine) (M65 REVIEW, verdict 4).
  Stage 9. Krawczyk on the 56 x 56 system (y, w, g, s) at h = 1 (margin 5.2e-143), rerun from git with the Q-model
  rebuilt; its Jacobian checked against central differences (1e-601); v in Pi re-derived from the full odd matrix by
  singular values (gap 360 orders); second engines: JetSys (numerical, 2400 bits, levels <= 8, v_P r_P + v_u r_u = 0
  to 645 digits) and CORE10 (the same jet to 361 digits, Stage 10 excludes the real E_T jet (M65) [13aaadad, proved]).
  By the implicit function theorem E_T(R) is a real curve through the point. Tools: M40's engine [open]. Checked by:
  CORE10 [73a41666, proved].
- Notes: (R_A) fails over R on a real curve inside D_ell, the region Theorem 1 uses (Scope of (AX) in Theorem 1: the
  elliptic region D_ell (M65) [6394de0d, proved]); stage 10 still excludes the jet (Stage 10 excludes the real E_T jet
  (M65) [13aaadad, proved]). The stronger transversal rigidity fails over R as well (Transversal rigidity fails over R
  (M56) [773c608c, proved]). Certified real points of E_T over h = 1: E_T(R) meets h = 1 in at least 1464 points, 572
  in D_ell (M79, M81) [9afce359, proved]; stage 10 excludes each: Stage 10 excludes the 1464 certified real E_T jets
  over h = 1 (M81) [b439afee, proved].

#### (R) fails at exceptional parameters [c9108d5f]: open
(R) fails at exceptional parameters (E_q for (ii-a), two primes; (1, 3, 39) mod 53 for (i)), where stage 10 still
holds (K7).
- CLAIM; M40 v6, v8. Stage 9 (stage 10 holds there). No all-parameter route. Tools: M40's engine [open].
- (R_A) fails at (23, 26, 11) mod 43 (one F_43-rational jet with dim Pi = 1, v in Pi) and stage 10 excludes all 536
  jets there. CLAIM (one prime) (M70 REVIEW, verdict 8). Covers: (i) at (23, 26, 11) mod 43, a second prime (asked for
  by M40 REVIEW verdict 8). Stage 9 (stage 10 holds there). Engines: M40's engine (slice test, pointwise stage 10);
  E_T membership also in M16's Jacobian and JetSys. Tools: M40's engine [open].
- At both E_T jets each F_i is non-zero (M40's engine), ACCEPTED (exact mod 43 and mod 53, relative to M40's engine)
  (verdict 2); CORE10's row values give F1..F4 equal to M40's: CLAIM (exact mod 43 and mod 53 at two points, two
  engines for F1..F4; F5 in one engine) (M73 REVIEW, verdicts 2-3). Covers: stage 10 at the E_T jets over (23, 26, 11)
  mod 43 and (1, 3, 39) mod 53, in a second engine (CORE10). Stage 10 at the stage-9 E_T jets. Primes: 43, 53.
  Engines: M40's engine (M63's F1..F5); CORE10's rows 5, 6, 8, 9, 17 with M63's identification (e5_core10_match).
  Uses: Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d]. Tools: M40's engine
  [open]; CORE10.
- Notes: Over R, at a certified real point of D_ell (another point than the ones above): (R_A) over R [45dd7b17,
  refuted] and Stage 10 excludes the real E_T jet (M65) [13aaadad, proved].

#### Transversal rigidity fails over R (M56) [773c608c]: proved
Over R transversal rigidity fails: det S = 0 at two real invariant stage-9 jets over (h, g) = (1, 6).
- [exact] Krawczyk; ACCEPTED, M56 REVIEW, verdict 1. Krawczyk on M40's model lifted to Q. Tools: M40's engine [open].

#### No sign statement for det S gives (AX)(i) (M56) [1c454826]: proved
No sign statement for det S gives (AX)(i).
- [exact] no sign statement for det S gives (i) (v4: ACCEPTED, with this scope). Uses: Transversal rigidity fails over
  R (M56) [773c608c].

#### At the non-rigid real jets v is not in Pi (M56) [b7c9bea6]: proved
At the two real invariant stage-9 jets over (1, 6) with det S = 0, v is not in Pi, so stage 10 excludes them.
- [exact] accepted in outline, v2. Uses: Transversal rigidity fails over R (M56) [773c608c].
- the gap "ker S(y*) = Pi(y*) needs rank C(y*) = 26" is closed ... M56's result 2 ... is now ACCEPTED (exact,
  computer-assisted, on M56's Q-model) (M70 REVIEW, verdict 1). M56's certificate gives det C_{J,I} != 0 (26 columns
  of full rank) and v not in ker S at both jets (t8_vPi.py, rerun by M56's referee); rank C <= 26 at every jet makes
  ker S = Pi there. Uses: Transversal rigidity fails over R (M56) [773c608c]; rank C <= 26 at every jet (M70)
  [bcdabf6c]. Tools: M40's engine [open].

#### Real common zeros of three stage-10 rows in D_ell (M65) [d3459ac5]: proved
On CORE10's real stage-9 cover, in the region g s != 0, g (g - 4h + 4s) > 0, three informative stage-10 rows have
regular isolated real common zeros: core[8], core[6], core[5] at a point over (h, g, s) = (1.3421813525...,
11.6265047482..., 0.265847879138...), where core[9] and core[17] are non-zero; core[8], core[17], core[6] at a point
over (0.624914812888..., 4.48604450999..., 0.272087943969...), where core[5] and core[9] are non-zero. Also regular
real zeros of core[8] alone (three over (1, 6, s)) and of the pairs (core[8], core[17]), (core[8], core[6]) over h = 1
(M65 `result.md` Sec. 3.2).
- Real common zeros of CORE10 rows in D_ell: ACCEPTED (exact, computer-assisted) (M65 REVIEW, verdict 2). Stage 10.
  Engines: CORE10 (m65_core, arb); referee: mpmath iv. Krawczyk in arb on CORE10 (the lane's code, rerun: 7 of 7
  PASS); the two triples also by the referee's interval Krawczyk in mpmath (own reading of CORE10 and own derivatives)
  and exact values of all 19 rows at the stored points. Tools: CORE10.
- Notes: Reading through CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial] (core[8] = c
  F1, core[5] = c F2, span(core[5], core[6], core[8], core[9]) = span(F1..F4)): the first triple is three independent
  constant-coefficient functionals, the fourth (core[9]) is non-zero there; the second uses CORE10's fifth row. So no
  criterion from these triples gives (i) over R on D_ell, as M64's count predicts (triples vanish at isolated points).
  The quadruple core[5], core[6], core[8], core[9] (span F1..F4): F1..F4 have no common zero on the stage-9 cover
  (M67) [09dced9c, open] (census at 21 primes; both triples have isolated F_p-hits there). A further row (core[9]) has
  a real zero over D_ell by a parity argument (M65 REVIEW verdict 3, CLAIM).

#### F1..F4 have no common zero on the stage-9 cover (M67) [09dced9c]: open
On CORE10's stage-9 cover (the common zeros of core[0..4] in (s1v, s2v, nr2, nr3, ni2) over (h0, g0, s0)), the rows
core[5], core[6], core[8], core[9] have no common zero over any (h0, g0, s0) in C^3 with h0 g0 s0 != 0. (Their span is
that of the four constant-coefficient stage-10 functionals F1..F4: CORE10's and M52's stage-10 rows as jet functionals
(M63) [c6e4bc52, partial].)
- No common zero of core[0..4], core[5], core[6], core[8], core[9] at any F_p-point with h0 g0 s0 != 0 at the 21
  primes 29-113: CLAIM (census) (M67 REVIEW, verdict 5). Covers: every F_p-point with h0 g0 s0 != 0 at the 21 primes
  29-113 (census; 29 and 41 are bad primes of the cover). Stage 10. Primes: 29, 31, 37, 41, 43, 47 (prior-art check);
  53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113. Engines: i24_census.py (msolve -g 1 through qslib);
  Singular vdim(std) at every triple hit and its mirror. Exhaustive over the half h0 <= (p-1)/2 (K55's sign symmetry,
  checked exactly in the script): 5 197 744 points (10 395 488 of F_p^3). Controls: pairs core[5], core[8] 723 hits,
  about p/2 per prime (a curve); triples (8, 5, 6) 7 and (8, 5, 9) 10 isolated hits, each seen at 7 of the 21 primes;
  the quadruple, run at all 17 triple hits, unit at each (M67 REVIEW, verdicts 2-6). Reading (heuristic, verdict 5):
  no curve of common zeros, no recurring point; one generic sign-symmetric Galois orbit would be missed at all 21
  primes with probability about 3e-5 (K54), 2e-4 at the one-in-three rate measured on the triples; blind to orbits
  whose Galois group rarely fixes a point. Tools: CORE10. Checked by: Singular [8940ea6a, open]. Requests: M67/CENQ.
- Notes:
  - Meaning: these are 9 of CORE10's 19 rows, so the statement gives (AX)(i) at stage 10 off h0 g0 s0 = 0 without the
    jet-dependent fifth functional ((AX)(i) [73f54d5f, partial], whose census entry of M67 rests on the same runs).
    Proving it is the same three-parameter elimination as (i) (K63); it drops core[17] (R10 IDEAS I17).
  - Triples of the four rows do vanish together at isolated points: Real common zeros of three stage-10 rows in D_ell
    (M65) [d3459ac5, proved] over R, the census's triple hits mod p; most hits of the triple (8, 5, 6) lie in the
    escape locus of the cover (R10 IDEAS U19).

#### The h0 = s0 escape goes to the cusp z5 (M46 Prop. 5) [322e3b60]: proved
For generic (h0, g0), the h0 = s0 escape of the stage-9 core goes to the cusp z5; stage 10 has no escaping branch at
that order.
- [proved] M46 Prop. 5; ACCEPTED, M46 v10. Tools: CORE10.

#### E_10 of (AX)(i), (ii-a) has no component over Q (M41) [ca81d136]: open
E_10 of (AX)(i) and of (AX)(ii-a) has no component defined over Q.
- E_10 of (i), (ii-a): no F_p-point at any tested prime (M41, CLAIM). Covers: no F_p-point at any tested prime
  (censuses). The censuses: (AX)(ii-a) first target [f55883cb, open], (AX)(i) [73f54d5f, partial]. Tools: M41's census
  engines [partial]; qexp.
- Heuristic (M41 v7). One generic Galois orbit missed with probability ~4e-6 ((ii-a)), ~0.4 % ((i)); orbits with a
  rarely-fixing Galois action not excluded.

### Q2: E_T, the container of the failure set of (AX)(i) at stage 10 (M40 Theorem 2): size, real points

#### Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762]: proved
Let E_T be the set of invariant stage-9 jets y over (h, g, s) with g s != 0 and v(y) in Pi(y) (M40 `theorem.md` Sec.
0, 2). For every (h, g, s) with g s != 0, h = 0 included, the stage-9 truncation of an invariant stage-10 jet over (h,
g, s) lies in E_T. Hence (AX)(i) holds if and only if no jet of E_T is the truncation of an invariant stage-10 jet,
and (AX)(i) holds at every (h, g, s) with g s != 0 over which E_T has no jet.
- The container reading ... ACCEPTED (proved) (M70 REVIEW, verdict 4). Theorem 2 with Corollary 2.1 (a) (s != 0 gives
  v != 0); M40 `theorem.md` Sec. 5 ("reduction of the support"), M40 REVIEW Errors 3. Theorem 2 has no hypothesis on
  h. It is about the true failure set, not about generic validity's Z. Uses: Re-centring mechanism (M40 Theorem 2)
  [ae63ff29].
- Notes: Not conversely: every E_T jet tested so far is excluded by stage 10 (Stage 10 excludes the real E_T jet (M65)
  [13aaadad, proved]; Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved]; (R)
  fails at exceptional parameters [c9108d5f, open]). E_T's structure: Odd core N of M40's model (M70) [e5f61417,
  proved], Even core EC9 and K45 for Pi (M70) [176699ef, proved]; its size: E_T mod 43, 53: smooth points on
  components of degree >= 126 (M70) [29d8475f, proved], E_T has more than 10^4 points over h = 1 (M79) [902f1626,
  proved], E_T's component through M65's jet meets h = 1 in >= 183889 points (M79) [edc3b52d, open]; at h = 0: M40's
  model on the guard plane h = 0 (M70) [841e645a, proved].

#### Stage 10 excludes the real E_T jet (M65) [13aaadad]: proved
At the real invariant stage-9 jet y_T of M40's model over (h, g, s) = (1, 2.98762817159572731809...,
1.15386001185080222168...) with v(y_T) in Pi(y_T) (the point refuting (R_A) over R [45dd7b17, refuted]), the CORE10
stage-9 point with nr2 = q/2, ni2 = -r/2 exists and the five informative stage-10 rows core[8], core[5], core[9],
core[6], core[17] are non-zero there (signs +, +, -, +, +): stage 10 excludes y_T although M40's stage-9 test is
silent.
- Stage 10 excludes the E_T jet: ACCEPTED (exact, computer-assisted), with the referee's parametric certificate (M65
  REVIEW, verdict 5). Engines: CORE10 (referee: mpmath iv; lane: m65_core at the midpoint parameters). Parametric
  Krawczyk (mpmath iv) on CORE10's stage-9 core with the parameters in a box of relative radius 2^-480 around the
  stored E_T parameters (it contains the true ones); certified signs of the five rows on X x P; nr2 - q/2 and ni2 +
  r/2 are 1e-361 with q, r exact from the Q-model at the stored jet (the dictionary q = 2 nr2, ni2 = -r/2 confirmed to
  361 digits at this jet). Tools: CORE10; M40's engine [open].
- Notes: Over R at a certified point of D_ell: M40's stage-9 mechanism fails ((R_A), (R_A) over R [45dd7b17, refuted])
  and stage 10 still excludes the jet, the pattern of K7 and of (R) fails at exceptional parameters [c9108d5f, open].
  M65's numerical walk along E_T(R) (h in [0.405, 1.807], all in D_ell) keeps the five signs except core[6], which
  changes sign near h = 0.45 (numerical, M65 REVIEW verdict 7). Extended to every certified real point of E_T over h =
  1 (this jet is one of them): Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved].

#### E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81) [9afce359]: proved
In M40's model (M56's lift to Q), E_T(R) has at least 1464 points over h = 1, at least 572 of them in D_ell = {g (g -
4h + 4s) > 0}: real invariant stage-9 jets y over (1, g, s) with g s != 0 and v(y) in Pi(y), each a regular real zero
of M65's 56 x 56 system in (y, w, g, s) at h = 1, with rank C = 26.
- Supersedes: E_T(R) meets h = 1 in at least 1237 points, 544 in D_ell (M79, M81) [141d5b89, superseded]
- 227 new real points of E_T over h = 1, 28 of them in D_ell; E_T(R) meets h = 1 in at least 1464 certified points,
  572 in D_ell ... ACCEPTED (exact, computer-assisted, on M56's Q-model) (M81 REVIEW, cluster-result check, verdict
  C1). Stage 9. The 1237 of 141d5b89 and 227 more: crossings of h = 1 of the cluster arcs M81/ARCS (all 1127 starts,
  no stop at D_ell's boundary, up to 20000 steps) away from the 1237, certified by the M81 referee's ref81_newpts.work
  unchanged (the arc re-tracked from its certified start; complex Krawczyk on 'ET' in the M79 referee's engine, 400
  bits, box 2^-120, two at 1000 bits, 2^-300; real midpoint; g s != 0 and the D_ell sign on the box; det C_{J,I} != 0
  on the box). The certified (g, s) agree with the cluster's float64 crossing to <= 6.4e-8; distinct: scaled distance
  >= 2.5e-3 from each other, >= 3.5e-4 from the 1127, >= 5.8e-3 from the 110. Three further crossings (outside D_ell)
  were not reproduced by re-tracking and stay numerical. That the points lie on the component through M65's jet is
  numerical (M79's monodromy, M81's arcs). Uses: rank C <= 26 at every jet (M70) [bcdabf6c]. Tools: M40's engine
  [open]. Requests: M81/ARCS.
- 110 new real points of E_T over h = 1, all in D_ell; E_T(R) meets h = 1 in at least 1237 certified points, 544 in
  D_ell ... ACCEPTED (exact, computer-assisted, on M56's Q-model) (M81 REVIEW, verdict 3). Covers: 1237 of the points,
  544 of them in D_ell (141d5b89). Stage 9. Uses: rank C <= 26 at every jet (M70) [bcdabf6c]. Tools: M40's engine
  [open].
- (d) "1130 real points over h = 1, 434 in D_ell" ... ACCEPTED (exact, computer-assisted, on M56's Q-model) for 1127
  real points, 434 of them in D_ell (M79 REVIEW, verdict 6). Covers: 1127 of the points, 434 of them in D_ell
  (b86eef18). Stage 9. Uses: rank C <= 26 at every jet (M70) [bcdabf6c]. Tools: M40's engine [open].
- Notes: Restates E_T(R) meets h = 1 in at least 1237 points, 544 in D_ell (M79, M81) [141d5b89, superseded] with the
  227 points of the cluster arcs. Stage 10 excludes every one of the 1464: Stage 10 excludes the 1464 certified real
  E_T jets over h = 1 (M81) [b439afee, proved]. E_T's complex points over h = 1: E_T has more than 10^4 points over h
  = 1 (M79) [902f1626, proved]. The real fibre over h = 1 is larger than 1464 by an unknown amount: 2004 half-arcs of
  up to 20000 steps gave 230 new crossings, 203 of them on half-arcs from starts outside D_ell (M81 REVIEW,
  cluster-result check).

#### Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee]: proved
At each of the 1464 real points of E_T over h = 1 of E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79,
M81) [9afce359, proved] (572 of them in D_ell), the CORE10 stage-9 point with nr2 = q/2, ni2 = -r/2 exists and the
five informative stage-10 rows core[8], core[5], core[9], core[6], core[17] are all non-zero there: stage 10 excludes
each of these real jets. On the points in D_ell each row takes both signs, and all 32 sign patterns of the five rows
occur.
- Supersedes: Stage 10 excludes the 1237 certified real E_T jets over h = 1 (M81) [9ce2c912, superseded]
- Stage 10 excludes all 1464 certified real points of E_T over h = 1 ... ACCEPTED (exact, computer-assisted), relative
  to M40's engine through M56's Q-model, CORE10 and the identification of the CORE10 point by (nr2, ni2) = (q/2,
  -r/2): the standard of 13aaadad and 9ce2c912 (M81 REVIEW, cluster-result check, verdict C2). Engines: CORE10
  (referee's FastPoly and Krawczyk at all 1464; lane's c10.py, arb, at 1237 + 225 of the 227). The 1237 of 9ce2c912
  and the 227 new points of 9afce359: at each, the M81 referee's ref81_newpts.work unchanged (CORE10 candidates by
  M81's elimination continued in arb; exactly one keeper of (nr2, ni2) at all 227; parametric Krawczyk on M65's
  FastPoly with the E_T box as parameter box; the five rows on X x P, all certified; 400 bits, two at 1000 bits).
  Second engine: the lane's refine.py (c10.py's own Krawczyk and rows) at 225 of the 227 (its E_T driver fails at one
  point near s = 0; one needs the old tangent rule), signs equal at all 225. Identification as in 13aaadad and
  9ce2c912 (the CORE10 box's (nr2, ni2) overlap the E_T box's (q/2, -r/2); one keeper among the candidates; dictionary
  nr2 = q/2 (M40), ni2 = -r/2 (CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial], CLAIM)).
  Ten further real E_T jets, at the smallest minima of N on the cluster arcs (dyadic h*), are excluded the same way,
  with certified N = 1e-12.4 .. 1e-15.0, at the nine minima equal to the float64 arc values within 0.06 decades
  (`swarm/M81/review/ref81_newpts_cl.txt`); 23 arc points in all with verdict 5's thirteen. Uses: E_T(R) meets h = 1
  in at least 1464 points, 572 in D_ell (M79, M81) [9afce359]. Tools: CORE10; M40's engine [open]. Requests: M81/ARCS.
- Stage 10 excludes all 1237 certified real points of E_T over h = 1 ... ACCEPTED (exact, computer-assisted), relative
  to M40's engine through M56's Q-model, CORE10 and the identification of the CORE10 point by (nr2, ni2) = (q/2,
  -r/2): the standard of 13aaadad, now at 1237 points (M81 REVIEW, verdict 1). Covers: the 1237 points of 141d5b89
  (9ce2c912). Engines: CORE10 (lane: c10.py, arb; referee: M65's FastPoly with the referee's Krawczyk, all 1127 +
  110). Uses: E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81) [9afce359]. Tools: CORE10; M40's
  engine [open].
- Notes:
  - Adds the 227 points of the cluster arcs M81/ARCS to the 1237 of the superseded fact. Extends Stage 10 excludes the
    real E_T jet (M65) [13aaadad, proved] (M65's jet is point 167796 of M79's 1127, signs + + - + +). For Theorem 1's
    exceptional set (Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700, proved]) these jets are
    removed: none of them is the stage-9 part of a field's crossing jet.
  - A sample of E_T(R), not a decision. The arcs between the points are numerical: along the 2004 cluster half-arcs
    (9.8e6 float64 steps, h in [0.0002, 108]) every row changes sign and no common near-zero of the five rows shows
    away from g s ~ 0 and h ~ 0 (N >= 1e-13.7 where |g|, |s|, |h| > 0.1; N < 1e-14 only at |g| < 0.08 or |s| or |h| <
    0.05; M81 REVIEW, cluster-result check).
  - No row and no product of a row with the signs of g, s, g - 4h + 4s, q, r is sign-definite on the sample (M81
    REVIEW verdict 4, on the 1237). The rows' size falls with |g| (slope about 2; along the cluster arcs log10 N =
    -8.8 + 2.0 log10|g| - 1.0 log10|h|, scatter 1.7 decades): a fit, not a structural law (M81 REVIEW verdict 7;
    `rounds/R10/IDEAS.md` U28).

#### E_T has more than 10^4 points over h = 1 (M79) [902f1626]: proved
In M40's model (M56's lift to Q), E_T has more than 10000 points over h = 1: invariant stage-9 jets y over (1, g, s)
with g s != 0 and v(y) in Pi(y), each a regular zero of M65's 56 x 56 system in (y, w, g, s) at h = 1, with rank C =
26. At each of them E_T is a smooth curve transversal to the planes h = const.
- E_T has more than 10^4 points over h = 1 ... ACCEPTED (exact, computer-assisted, on M56's Q-model) (M79 REVIEW,
  verdict 2). Stage 9. The referee's complex Krawczyk certificates (python-flint acb, 400 bits, boxes of relative
  radius 2^-120) of 5200 uniform random points of M79's numerical union (seed 2611), all passed: one zero per box, g
  and s bounded away from 0 and det C_{J,I} != 0 on the box (rank C = 26 with bcdabf6c), pairwise distinct; with the
  conjugate zeros (h = 1 and the coefficients are real) 10219 distinct points; 61 more at 700 bits. The system is
  M65's 'ET' (accepted with 45dd7b17) over C; the referee's evaluation agrees with M65's at M65's certified point to
  4e-88. Every certified point was found by M79's numerical monodromy in M70's kernel form (a second formulation),
  within 2.5e-7 of its certified zero. Which components of E_T the points lie on is not certified (E_T's component
  through M65's jet meets h = 1 in >= 183889 points (M79) [edc3b52d, open]). Uses: rank C <= 26 at every jet (M70)
  [bcdabf6c]. Tools: M40's engine [open].
- Notes: Route 1 of the round-10 panel (one section h = c of E_T lifted along h; kill line D_T > ~5000) is priced out
  (M79 REVIEW verdict 4). Compare the mod-p lower bound E_T mod 43, 53: smooth points on components of degree >= 126
  (M70) [29d8475f, proved].

#### E_T's component through M65's jet meets h = 1 in >= 183889 points (M79) [edc3b52d]: open
The irreducible component over C of E_T (M40's model) through M65's certified real E_T jet over (1, 2.98762817...,
1.15386001...) (the point of 45dd7b17) meets the plane h = 1 in at least 183889 distinct points.
- (a) D_h >= 183889 ... ACCEPTED (numerical) as a lower bound on the number of points of E_T over h = 1; for the
  component through M65's jet accepted in outline (numerical) (M79 REVIEW, verdict 1; verdict 3). Numerical monodromy
  of E_T -> h-line in M70's 11 x 11 kernel form (float64), local runs and the cluster request M79/ORBIT (its outputs
  as M79 merged them): 183952 distinct points (closest pair at scaled distance 2.9e-3, closed under conjugation),
  183889 re-verified (residual <= 1e-14 relative to the term scale, scaled condition < 1e13); recount by the referee's
  code. Membership in E_T: 5240 uniform random points certified exactly by the referee, none failed (E_T has more than
  10^4 points over h = 1 (M79) [902f1626, proved]). The component: every point ends a recorded chain of continuations
  from M65's jet; 18 of 40 random edges re-tracked in another system land on the recorded child, the others took
  detours in one tracker or failed in the referee's, none contradicts; no loop sends two points to one in seed 13's
  final run (356854 tasks); 54193 points were reached by two or more independent runs. Size (heuristic): pooled
  overlaps 2.3e5, one orbit's saturation 2.5e5, both rising with the sample; no upper bound. Uses: Even core EC9 and
  K45 for Pi (M70) [176699ef]; Odd core N of M40's model (M70) [e5f61417]. Tools: M40's engine [open]. Requests:
  M79/ORBIT.
- Notes: Exact part: E_T has more than 10^4 points over h = 1 (M79) [902f1626, proved]. Route 1 of the round-10 panel
  (one section h = c lifted along h, 7-30 core-min a point) would cost 2e4-9e4 core-h on this component alone. Other
  components of E_T: no complex start point is known.

#### E_T mod 43, 53: smooth points on components of degree >= 126 (M70) [29d8475f]: proved
In M40's model, E_T has a regular F_p-point over (h, g, s) = (23, 26, 11) mod 43 and over (1, 3, 39) mod 53: the
square system EC9 and N [w; v] = 0 in (e3_1, e3_2, e3_3, e4_2, e4_4, w, g, s) over h has an invertible Jacobian there,
so E_T is locally a smooth curve transversal to h = const; and the image in (h, g, s) of the component of E_T through
each point is a curve of degree at least 126 over the algebraic closure of F_p (no polynomial of total degree <= 125
in h and g + 7s vanishes on its branch).
- E_T at its two known F_p-points: smooth, transversal to h = const, on components of degree >= 126 ... ACCEPTED
  (exact mod 43 and mod 53, relative to M40's engine); over C it is a CLAIM (M70 REVIEW, verdict 6). Exact mod p:
  Newton lifting in power series in t = h - h0 to t^8192, and the rank of the 8192 x 8001 matrix of the monomials of
  total degree <= 125 in (h, g + 7s) on the branch (et_newton.py, rerun at both primes); both branches checked by
  flint's compose to t^8192, the Jacobian by flint's derivatives; controls: a planted curve of degree 120 (lane) and
  125 (referee) is found at its degree. Over C a CLAIM: needs 43 and 53 to be primes of good reduction for E_T. Only
  the components through these two points. Uses: Even core EC9 and K45 for Pi (M70) [176699ef]; Odd core N of M40's
  model (M70) [e5f61417]. Tools: M40's engine [open].
- Notes: A general plane meets each of these components in >= 126 points; every F4 form of E_T on a line or a plane
  died, locally at 3 GB and on the cluster (M70/ET_LINES, M70/ET_PLANES; K63). The mod-p analogue of M65's certified
  real point ((R_A) over R [45dd7b17, refuted]). Over C the bound is far from the truth: E_T has more than 10^4 points
  over h = 1 (M79) [902f1626, proved] (exact), E_T's component through M65's jet meets h = 1 in >= 183889 points (M79)
  [edc3b52d, open] (numerical).

#### E_T(R) meets h = 1 in at least 1237 points, 544 in D_ell (M79, M81) [141d5b89]: superseded
In M40's model (M56's lift to Q), E_T(R) has at least 1237 points over h = 1, at least 544 of them in D_ell = {g (g -
4h + 4s) > 0}: real invariant stage-9 jets y over (1, g, s) with g s != 0 and v(y) in Pi(y), each a regular real zero
of M65's 56 x 56 system in (y, w, g, s) at h = 1, with rank C = 26.
- Supersedes: E_T(R) meets h = 1 in at least 1127 points, 434 in D_ell (M79) [b86eef18, superseded]
- Superseded by: E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81) [9afce359, proved]
- 110 new real points of E_T over h = 1, all in D_ell; E_T(R) meets h = 1 in at least 1237 certified points, 544 in
  D_ell ... ACCEPTED (exact, computer-assisted, on M56's Q-model) (M81 REVIEW, verdict 3). Stage 9. The 1127 of M79's
  referee (b86eef18; recertified by M81 and by M81's referee, ref81_all.txt) and 110 more, found by M81 where its
  numerical arcs through the 434 cross h = 1 away from M79's union, certified by M81 (refine.py) and by the referee in
  their own driver of the M79 referee's engine (complex Krawczyk on 'ET', 400 bits, box 2^-120; real midpoint,
  conjugation-symmetric box; g s != 0 and the D_ell sign on the box; det C_{J,I} != 0 on the box). Distinct: certified
  (g, s) at scaled distance >= 3.06e-4 from the 1127 and >= 1.28e-2 from each other. Rank C = 26 is also implied by
  the Krawczyk PASS (the w-columns of the Jacobian are [0; C_I]) with bcdabf6c. That the points lie on the component
  through M65's jet is numerical (M79's monodromy, M81's arcs). Uses: rank C <= 26 at every jet (M70) [bcdabf6c].
  Tools: M40's engine [open].
- (d) "1130 real points over h = 1, 434 in D_ell" ... ACCEPTED (exact, computer-assisted, on M56's Q-model) for 1127
  real points, 434 of them in D_ell (M79 REVIEW, verdict 6). Covers: 1127 of the points, 434 of them in D_ell
  (b86eef18). Stage 9. Uses: rank C <= 26 at every jet (M70) [bcdabf6c]. Tools: M40's engine [open].
- Notes: Adds M81's 110 points, found where its numerical arcs through the 434 cross h = 1 (M81 REVIEW, verdict 3);
  one new point per 7 truncated half-arcs, so the real fibre over h = 1 was known to be larger (M81 `result.md` Sec.
  8).

#### Stage 10 excludes the 1237 certified real E_T jets over h = 1 (M81) [9ce2c912]: superseded
At each of the 1237 real points of E_T over h = 1 of E_T(R) meets h = 1 in at least 1237 points, 544 in D_ell (M79,
M81) [141d5b89, superseded] (544 of them in D_ell), the CORE10 stage-9 point with nr2 = q/2, ni2 = -r/2 exists and the
five informative stage-10 rows core[8], core[5], core[9], core[6], core[17] are all non-zero there: stage 10 excludes
each of these real jets. On the points in D_ell each row takes both signs, and all 32 sign patterns of the five rows
occur.
- Superseded by: Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved]
- Stage 10 excludes all 1237 certified real points of E_T over h = 1 ... ACCEPTED (exact, computer-assisted), relative
  to M40's engine through M56's Q-model, CORE10 and the identification of the CORE10 point by (nr2, ni2) = (q/2,
  -r/2): the standard of 13aaadad, now at 1237 points (M81 REVIEW, verdict 1). Engines: CORE10 (lane: c10.py, arb;
  referee: M65's FastPoly with the referee's Krawczyk, all 1127 + 110). Per point: the E_T certificate rerun; CORE10's
  stage-9 point found by elimination with nr2, ni2 fixed (core[0], core[2], core[3] linear in s2v; one resultant in
  s1v) and kept only if Newton on all five rows, all five unknowns free, keeps (nr2, ni2); parametric Krawczyk with
  the E_T box's (g, s) as parameter box; certified signs of the five rows on X x P (signs equal in the referee's code
  at all 1237). Identification as in 13aaadad: match >= 106 digits; the match is unique among the real fibre points at
  31 of the referee's 32 sample points (M65's construction: msolve's real fibre continued to the target; the 32nd,
  next to g = s = 0, not completed) and among the elimination candidates at 241 points (audit, in arb). Rests on the
  dictionary nr2 = q/2 (M40), ni2 = -r/2 (CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52,
  partial], CLAIM) like 13aaadad. Thirteen further real E_T jets on arcs (dyadic h*) are excluded the same way
  (verdict 5; `swarm/M81/refine.txt`). Uses: E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81)
  [9afce359]. Tools: CORE10; M40's engine [open].
- Notes: M81's exclusion at the 1237 points (M81 REVIEW, verdicts 1-4, 7; `swarm/M81/result.md` Sec. 1-4); its
  findings on the sample are carried by Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee,
  proved].

#### E_T(R) meets h = 1 in at least 1127 points, 434 in D_ell (M79) [b86eef18]: superseded
In M40's model (M56's lift to Q), E_T(R) has at least 1127 points over h = 1, at least 434 of them in D_ell = {g (g -
4h + 4s) > 0}: real invariant stage-9 jets y over (1, g, s) with g s != 0 and v(y) in Pi(y), each a regular real zero
of M65's 56 x 56 system in (y, w, g, s) at h = 1, with rank C = 26.
- Superseded by: E_T(R) meets h = 1 in at least 1237 points, 544 in D_ell (M79, M81) [141d5b89, superseded]
- (d) "1130 real points over h = 1, 434 in D_ell" ... ACCEPTED (exact, computer-assisted, on M56's Q-model) for 1127
  real points, 434 of them in D_ell (M79 REVIEW, verdict 6). Stage 9. The referee's complex Krawczyk certificates
  (acb, 400 bits, boxes 2^-120 relative) of M79's 1130 numerically real points: 1127 certified with real midpoints and
  conjugation-symmetric boxes (so the unique zero in each is real), the sign of g (g - 4 + 4s) certified on each box
  (434 positive); three points near g = s = 0 (|g|, |s| < 0.03) not certified (float64 start fails). Every point is
  from M79's numerical monodromy of the component through M65's jet; that they lie on that component is not certified.
  Seeds for I56 (stage 10) and the real atlas. Uses: rank C <= 26 at every jet (M70) [bcdabf6c]. Tools: M40's engine
  [open].
- Notes: Extends (R_A) over R [45dd7b17, refuted] (one certified real E_T jet) to 1127 points over the plane h = 1,
  all from M79's numerical monodromy of the component through M65's jet.

### Q2: structure of the stage-L conditions of (AX) (invariant crossing jets, M31's line rows)

#### Invariant stage 10 is the re-centring condition (M63) [d23b8cb5]: proved
Let y be an invariant stage-9 jet at the crossing over (h, g, s) (M40 `theorem.md` Sec. 0) and Phi_6 its stage-10
obstruction (M18 Lemma 1). (a) The even level-9 kernel coordinates enter only the three invariant coefficients of
Phi_6 at monomials without z, and map onto them, for all (h, g, s). (b) For the nine invariant monomials x^a y^b z^c
of Phi_6 with c >= 1, c [Phi_6(y)]_(a,b,c) = [D Phi_5(y)[xi(y)]]_(a,b,c-1), where xi(y) = (d_z + rho) y is the
re-centring vector (M32 Lemma 5, M37 Prop. T; rho the infinitesimal rotation that keeps the normal form). Hence the
levels <= 8 of y extend to an invariant stage-10 jet iff M(y) xi(y) = 0, with M(y) M40's linearised odd system.
- Symbol kernel and first-generation transfer: ACCEPTED (proved; exact) (M63 REVIEW, verdict 1); invariant stage 10 is
  the re-centring condition: ACCEPTED (proved) (M63 REVIEW, verdict 2). Hand proofs (M63 NOTES H0-H2) re-derived by
  the referee: T on the level-9 kernel from M18 Remark 2; translation and rotation covariance of Delta(u.grad|grad
  chi|^2); the z-free rows are met by the even level-9 stream coordinates. (a) also exact over Q (e7, the referee's
  engine).
- The engine check e9_theta.py ... tests the 2-jet projection only. CLAIM (M63 REVIEW, verdict 2). Covers: (b) inside
  M40's engine: solving M(y) x = (0; c [Phi_6]_z-type) gives (x_P, x_u11) = v(y), at 5 of the 7 orbits of (3, 5, 7)
  mod 65521, two random fibre points each. Tools: M40's engine [open].
- Notes:
  - The converse of Re-centring mechanism (M40 Theorem 2) [ae63ff29, proved] with the whole re-centring vector instead
    of its second-jet part v(y): the three z-free conditions never obstruct, so the invariant stage-10 problem is
    exactly M(y) xi(y) = 0 (K28). v in Pi uses two of the five obstruction dimensions (Stage-10 obstruction at
    invariant crossing jets: five functionals (M63) [f306189d, proved]; the factorisation accepted in outline, M63
    REVIEW verdict 3).
  - At every axis-type jet, without symmetry and at every stage: General re-centring identity at axis-type jets (M66)
    [c437be02, proved].

#### Fibre directions are triangular in the z-exponent, stages 9-11 (M63) [584ee5f0]: proved
For L = 9, 10, 11 and n = L - 2, at every invariant stage-(L-1) jet at the crossing over (h, g, s), the coefficients
of Phi_(L-4) at the invariant monomials x^a y^b z^c with c >= 1 along the fibre directions G = g(Im zeta^n), SH = s(Re
zeta^n), SB = s(x^n), K = kk(Re zeta^(n-1)) + s(-(h+s)(x^2+y^2) Re zeta^(n-2)) of level n and X0 = (2h+s) g(Im
zeta^(n-1)) - s s(Re zeta^(n-1)) of level n-1, each completed to a tangent direction (zeta = x + iy; canonical kernel
elements s, g, kk of M63 `result.md` Sec. 2), are: G: 8 s f_xxy z with f = Im zeta^n; SH, SB: (-8 (2h+s) psi_xyy - g
d_x Delta_2 psi) z with psi = Re zeta^n, x^n; K: -8 h k_xxy z^2 plus terms in z with k = Re zeta^(n-1); X0: (8/3) h s
f_xxxy z^3 plus terms in z^2 and z with f = Im zeta^(n-1); (2h+s) G - s SH: zero; no term with c >= 4. Hence for h g s
!= 0 these five columns have rank 4.
- Second-generation columns: ACCEPTED (exact; three engines) (M63 REVIEW, verdict 4); third-generation column X0:
  ACCEPTED (exact; two independent symbolic engines) (verdict 5); stages 9 and 11: ACCEPTED (exact) for the identities
  and the counts (verdict 7). Stage 9, 10, 11. Engines: the referee's engine (python-flint over Q; h, g, s, 3-jet and
  4-jet symbolic), M40's engine (e3). The referee's engine proves every identity over Q in 2-5 s, with four negative
  controls. M40's engine gives the same integer polynomials with (h, g, s) and the low jet symbolic (stage 10 at
  67108859 and 67108837, stages 9 and 11 at 67108859); e7 (sympy over Q) gives the level-n columns at stage 10; hand
  proofs H3, H4 for the z-free directions. Checked by: M40's engine [388e24d8, open]; Dictionary between M31's line
  rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711, proved].
- Notes:
  - Values for L = 9, 10, 11: G -> 1680, 2688, 4032 s Re zeta^(n-3); SB -> -210, -336, -504 g x^(n-3); K -> 960, 1680,
    2688 h Im zeta^(n-4) z^2; X0 -> 960, 2240, 4480 h s Re zeta^(n-5) z^3.
  - Every stage L >= 9, with the whole image: Fibre image at invariant crossing jets, every stage L >= 9 (X39)
    [eaaacfba, proved]. In qexp's line rows at stages 5-11 (a third engine for these formulas): Dictionary between
    M31's line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711, proved]. Pivots of CORE10: Source of
    CORE10's monomial pivots (M64) [cf78fbd6, proved].
  - At general axis-type jets the same columns carry complex constants (sigma, eta, nu), and the factors 2(h+2s),
    12(h+2s) and 8/3 are traces of a shear by lambda = eta + 2 sigma (Stage-10 obstruction at general axis-type jets:
    nine directions, complex pivots, 14 functionals (M66) [eed8cb38, proved]); a hand derivation is open
    (`rounds/R10/IDEAS.md` U17).

#### Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d]: proved
Let y be an invariant stage-9 jet at the crossing over (h, g, s) with h g != 0. The invariant stage-9 jets with the
same levels <= 6 as y form an affine space of dimension 5 (levels 7-8; K45); on it times the 7 even level-9 kernel
coordinates the 12 invariant stage-10 conditions are affine. If s != 0, their matrix has rank 7 and its left kernel is
spanned by l1 = [x z^5], l2 = [x y z^4], l3 = 3[x^3 z^3] + [x y^2 z^3], l4 = [x^3 y z^2] + [x y^3 z^2] - 12(h+2s)[x^3
z^3] and l5 = [x^3 y^2 z] + 2[x y^4 z] - 2(h+2s)([x^3 y z^2] - [x y^3 z^2]) - Omega(y) / (2240 h s) [x^3 z^3]
(brackets: coefficients of Phi_6; Omega(y), affine in the 3-jet: M63 `result.md` Sec. 5), so an invariant stage-10 jet
with the levels <= 6 of y exists iff l_i(Phi_6(y)) = 0 for i = 1, ..., 5. If s = 0, the rank is 7 iff Omega(y) != 0
(else 6), and [x z^5], [x y z^4], [x^3 z^3], [x y^2 z^3], [x^3 y z^2] + [x y^3 z^2] lie in the left kernel at every
jet (and span it where the rank is 7).
- Rank 7, cokernel 5 and the five functionals at EVERY invariant stage-9 jet with h g s != 0; the s = 0 case; the
  kernel of A: ACCEPTED (exact). This is proved as an identity in the jet, not sampled (M63 REVIEW, verdict 6). Stage
  10. A_9 maps onto the three z-free rows; the five fibre directions have rank <= 4 on the z-type rows ((2h+s) G - s
  SH vanishes) and a block-triangular minor (2240 h s)(6720 h)(336 . 13440 g s); l1..l5 annihilate all columns
  identically; the fibre directions of levels 7-8 form a 5-dimensional space by the stage-9 structure. Prime factors
  of the minor are <= 7, so the same holds mod every census prime. Computer-assisted (exact identities over Q). Uses:
  Invariant stage 10 is the re-centring condition (M63) [d23b8cb5]; Fibre directions are triangular in the z-exponent,
  stages 9-11 (M63) [584ee5f0]. Checked by: M40's engine [388e24d8, open].
- The five functions on V9 in M40's engine ... CLAIM (M63 REVIEW, verdict 8). Covers: at every Galois orbit of (3, 5,
  7) mod 65521, (2, -3, 5) mod 65519, (61513, 34525, 11447) mod 65497 and (s = 0) (1, 6, 0) mod 65521, (1, 7, 0) mod
  65519: rank A = 7, the F_i do not depend on the fibre or level-9 coordinates, and "all F_i = 0" agrees with M40's
  rank test rank [A | b] = rank A; no F_i vanishes there. Stage 10. Primes: 65521, 65519, 65497. Tools: M40's engine
  [open].
- Notes:
  - F_i := l_i(Phi_6) (F5 written as 2240 h s l5(Phi_6), a polynomial): five functions on the stage-9 cover; four have
    jet-independent coefficients. At s = 0 the five coordinate functionals are necessary at every jet: with V9 they
    form a necessary subsystem of the first target of (AX)(ii-a) first target [f55883cb, open] without M52's row c17
    (`rounds/R9/IDEAS.md` I17).
  - No single F_i is a unit on the cover (F_1, F_2 vanish at some F_p-points mod 43, 47; CLAIM, M63 REVIEW verdict
    11): (AX)(i) is the emptiness of their common zeros on the cover, the elimination of K63 (K71).
  - In CORE10 and M52's chart AN: CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial].
  - l1-l4 are d_x-lifts of the stage-9 functionals; l5 is one iff (5h+4s)(g-4h+4s) = 0: Line and axis lifts of the
    frozen obstruction tower (X39) [7ba570a5, proved] (c).

#### Fibre image at invariant crossing jets, every stage L >= 9 (X39) [eaaacfba]: proved
For every L >= 9, with m = L - 7 and n = L - 2, at every invariant stage-(L-1) jet y at the crossing over (h, g, s)
with h g != 0: the invariant stage-(L-1) jets with the same levels <= L-4 as y form an affine space whose directions,
modulo the level-(L-1) symbol kernel, are spanned by the level-n directions G, SH, SB, K and the level-(n-1) direction
X0 of Fibre directions are triangular in the z-exponent, stages 9-11 (M63) [584ee5f0, proved] (with this n), each
completed (dimension 5). If s != 0, their columns on the invariant rows of Phi_(L-4) with z span the space spanned by
A_m = z R_(m+2), B_m = z x^(m+2), C_m = -2H z r R_m + z^2 S_(m+1) and D_m = z (36 h (2h+s) y^2 R_m + c_m r R_m) - 6H
z^2 y R_m + z^3 R_m, where R_j + i S_j = (x + iy)^j, r = x^2 + y^2, H = h + 2s, c_m = (4 alpha + 30 (s-h)(5h+4s) + 3
(m-3)(5h+4s)(g-4h+4s)) / (m+1) and alpha = -Omega / (17920 h s) - 3 H^2 / 2 (Omega: Stage-10 obstruction at invariant
crossing jets: five functionals (M63) [f306189d, proved]). If s = 0 and Omega != 0, they span the space spanned by z
R_(m+2), z x^(m+2), z r R_m and z^2 S_(m+1).
- Canonical image at every stage and sliding-fibre exhaustion: ACCEPTED (exact, computer-assisted; the exhaustion by
  hand) (X39 REVIEW, verdict 2). Stage every L >= 9. Engines: X39's symbolic-degree engine (N indeterminate); checked
  by the referee's pooled-kernel engine. allstage_symbolic.py: identities over Q(i)(N)[h, g, s, 3-jet, 4-jet] with the
  stage degree N = L - 3 indeterminate (no interpolation; poles only at N = -1, 0, 1, 2; 9 s), on the M63 referee's
  invariant 4-jet; the exhaustion is a hand proof (allstage_work.md). Second engine (K57): the referee's ref_pooled.py
  (no shared code; whole linear block, no named directions) exact over Q at 90 (L, point) pairs, L = 9-31, incl. 5h+4s
  = 0, g-4h+4s = 0, h = s, 2h+s = 0, s = 0; also canonical.py (M63 referee's engine, L = 9-19, symbolic) and
  independent_admissible.py (L = 9-17, points). Uses: Invariant stage 10 is the re-centring condition (M63)
  [d23b8cb5].
- Notes:
  - Generalises Fibre directions are triangular in the z-exponent, stages 9-11 (M63) [584ee5f0, proved] to every
    stage: G, SH -> 8 s (N+1)N(N-1) A_m, 8 (2h+s)(N+1)N(N-1) A_m; SB -> -g (N+1)N(N-1) B_m; K -> 8 h N(N-1)(N-2) C_m +
    (A_m); X0 -> (8/3) h s N(N-1)(N-2)(N-3) D_m + (C_m, A_m), N = L - 3. The low jet enters only through alpha.
  - The left kernel of this image is the stage-L obstruction space at every invariant stage-(L-1) jet with h g s != 0
    (the rows without z are met by the top level, M63 verdict 1): Line and axis lifts of the frozen obstruction tower
    (X39) [7ba570a5, proved], Finite generation of the frozen obstruction tower, and its failure on h = s (X39)
    [97381efd, proved]. Not covered: h = 0.

#### Line and axis lifts of the frozen obstruction tower (X39) [7ba570a5]: proved
Let K_L (L >= 9) be the space of functionals on the invariant rows of Phi_(L-4) with z that annihilate the image of
Fibre image at invariant crossing jets, every stage L >= 9 (X39) [eaaacfba, proved] at a fixed invariant crossing jet
with h g s != 0, and for a constant-coefficient operator d let the lift of a functional lambda be lambda o pi d (pi
deletes the terms without z). Put P = 5h + 4s and v = g - 4h + 4s. (a) The functionals of K_(L-1) whose d_x-lift lies
in K_L form a subspace of codimension 1 if P v != 0 and all of K_(L-1) if P v = 0 (L >= 10); the same holds for the
d_xx-lifts of K_(L-2) (L >= 11); for the d_yy-lifts of K_(L-2) it holds with P in place of P v; the d_yz- and
d_zz-lifts of K_(L-2) all lie in K_L. (b) If P v != 0, the sum of the lifts by d_x, d_xx, d_yy, d_yz, d_zz that lie in
K_L is a proper subspace of K_L for every L >= 11. (c) The functional on the invariant stage-9 rows with z whose
d_x-lift is 2240 h s l5 (l5: M63's fifth stage-10 functional, Stage-10 obstruction at invariant crossing jets: five
functionals (M63) [f306189d, proved]) takes the values 0, 0, 0, 0 and 4300800 h^2 s^2 P v on the stage-9 columns of G,
SH, SB, K and X0.
- The x-transfer defect of M63's fifth functional: ACCEPTED (exact) (X39 REVIEW, verdict 1); derivative-transfer lemma
  (D) and the line/axis table: ACCEPTED (proved, given verdict 2) (verdict 3); the sum of the individually admissible
  lifts misses p_m at every L >= 11: ACCEPTED (proved, given verdict 2) (verdict 4). Stage every L >= 9 (L >= 10 for
  d_x, L >= 11 for the second-order lifts). (a), (b): hand proofs on the canonical image (structure.md Sec. 3-4),
  re-derived by the referee and checked by review/ref_frozen.py for m <= 12 (sympy, parameters symbolic); level exact
  because the image is an exact computer-assisted result. (c): identity over Q in (h, g, s, 3-jet, 4-jet) with the M63
  referee's engine (defect.py), also from (a) and the image by hand (REVIEW verdict 1) and at a point with X39's
  sparse engine. Frozen statement: one fixed low jet; d_x leaves a = 0 unless g - 4h + 4s = 2a'(0) = 0. Uses: Fibre
  image at invariant crossing jets, every stage L >= 9 (X39) [eaaacfba]; Stage-10 obstruction at invariant crossing
  jets: five functionals (M63) [f306189d].
- Its exact codimension 2 at L = 11 and 1 at L = 12-17 at (2,3,5) and on s = -2h: exact at rational points, two
  engines, reruns identical: CLAIM (points) (X39 REVIEW, verdict 4). Covers: (b) with the exact codimension: 2 at L =
  11, 1 at L = 12-17, at (h, g, s) = (2, 3, 5) and on s = -2h. Stage 11-17. Engines: the M63 referee's engine
  (check_admissible.py), X39's sparse engine (independent_admissible.py).
- Notes:
  - Answers I1 for the frozen tower: four of M63's five stage-10 functionals are d_x-derivatives of the stage-9 ones,
    all five on (5h+4s)(g-4h+4s) = 0; the prior test's "six generators" was weak containment (X39 REVIEW, Errors 1).
  - The plane 5h + 4s = 0 has no known meaning (`rounds/R9/IDEAS.md` U9).

#### Finite generation of the frozen obstruction tower, and its failure on h = s (X39) [97381efd]: proved
Identify a functional on the invariant rows with z with the polynomial in (xi, eta, zeta) whose coefficient at xi^a
eta^b zeta^c is its value at x^a y^b z^c divided by a! b! c! (lifts by constant-coefficient operators become
multiplications), and let K be the sum of the spaces K_L, L >= 9, of Line and axis lifts of the frozen obstruction
tower (X39) [7ba570a5, proved] at a fixed invariant crossing jet with h g s != 0, over a field k of characteristic 0.
(a) If h != s, K is a finitely generated module over k[q, r, w] with q = g xi^2 + (g - 4h + 4s) eta^2, r = (xi^2 +
eta^2)^2 and w = zeta^2; it has generators in stages <= 14 and a presentation with relations in stages <= 16. (b) If h
= s, K is not finitely generated over any algebra of constant-coefficient operators that maps K into itself.
- [exact] Finite presentation over k[Q, R, Z] on h g s (h-s) != 0: ACCEPTED (proved, given verdict 2) (X39 REVIEW,
  verdict 5); no finite constant-operator generation on h = s, h g != 0: ACCEPTED (proved, given verdict 2) (verdict
  6). Stage every L >= 9. Hand proofs (finite_presentation.md; allstage_work.md, last section; structure.md Sec. 4a),
  checked step by step by the referee; level exact because they rest on the exact canonical image. Minimal counts at
  (h, g, s, alpha) = (2, 3, 5, 7): 14 generators over k[q, r, w] (5, 5, 2, 2 at stages 9-12), 12 with eta zeta, at
  every stage (bound plus exact count); the same at five more points (CLAIM, review/ref_frozen.py). On h = s: 3 (2
  with eta zeta) new generators at every stage 11-30 at two points. Frozen statement: not about moving operators or
  nonlinear closure. Uses: Fibre image at invariant crossing jets, every stage L >= 9 (X39) [eaaacfba]; Line and axis
  lifts of the frozen obstruction tower (X39) [7ba570a5].
- Notes:
  - q is the symbol of g d_xx + (g - 4h + 4s) d_yy = -2 cof(Hess_perp psi) : Hess_perp (X39 `plane_audit.md` (G4)); on
    h = s the flux Hessian is scalar and q a multiple of xi^2 + eta^2. h = s is also M31's stage-9 degree-drop plane
    (The h0 = s0 escape goes to the cusp z5 (M46 Prop. 5) [322e3b60, proved]); no causal link is known
    (`rounds/R9/IDEAS.md` U10).
  - No bearing on the deciding stage: a single constraint can fail at any order (X39 REVIEW, verdict 9; K71).

#### Bounded stage-9 continuation at smooth crossing fibres (X40) [e6dbe69f]: proved
At an axis-type point of the symmetry line (vacuum, stellarator-symmetric; k0 = 1, (h0, g0, s0) fixed, g0 != 0) the
ideal of the invariant stage-9 conditions of M25's line system, in its 43 jet coordinates and a0 (a1 by (E0)), is
generated near a0 = 0 by the 28 T rows and the 9 D rows free of the B0-direction (T-D syzygy). Hence where the a0 = 0
fibre is smooth of dimension 6, the family is smooth over the a0-line: such a stage-9 jet has formal (over R or C
analytic) continuations in a0 with every coordinate bounded and six free parameters, and is a limit of stage-9 jets
with a0 != 0.
- Bounded full-jet closure at smooth crossing fibres: ACCEPTED (proved; relative to M25's line system and M64's
  syzygy) (X40 REVIEW, verdict 1). Stage 9. Uses: T and D as residuals of the slaved field u = N/W, and their syzygy
  (M64) [d3987f71]. Tools: M25's line system: the part Theorem 1 uses (M71); M25's line system: the rest.
- Notes:
  - The hypothesis holds at every sheet and top value of the fibres (3,5,7), (3,5,3), (4,3,-5), (3,-16,7), (3,5,-6)
    mod 65521 (536, 535, 536, 536, 534 reduced sheets; Singular and msolve; CLAIM, X40 REVIEW verdict 2); not checked
    at s0 = 0, h0 = 0 or nonreduced fibres.
  - The closure is that of pointwise jets with (h, g, s) frozen, not of re-centred solutions (which move h, g, s and
    obey the contact identities): it excludes no sheet, and stage 10 is again the five functions of Stage-10
    obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved] (K71, K72).

#### T and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71]: proved
For every harmonic chi, with B = grad chi, F = |B|^2, G = B.grad F, H = B.grad G, N = grad F x grad G, W = N.B, T =
N.grad H and D = N.grad W (M25's chi-only equations), A' = B x grad F and u := N / W on W != 0: u.B = 1, u.grad F =
u.grad G = 0, W^2 [u, B] = T A', W^2 div u = -D, and A'.grad(T / W^2) = B.grad(D / W^2). Hence in qexp's (AX) exports
(M31's frame; the c-jet pivot rows count as zero), for every stage w >= 5 and every monomial x^i y^j z^k of degree w -
5 with j + k even, 2 (k+1) T[i,j,k+1] + (j+1) D[i,j+1,k] lies in the ideal generated over Q[h0, g0, s0, 1/g0] by the
rows of the stages < w; in particular, on the stage-w Taylor coefficients before normalisation, D[1,1,0] = h0 D[0,0,1]
and 12 D[0,3,0] = -(8 h0 - g0) D[0,0,1].
- The line model in the gauge u = N/W, and the syzygy: ACCEPTED (proved; exact check) (M64 REVIEW, verdict 1); U6 and
  the redundant rows: ACCEPTED (proved; exact checks) (verdict 5). Stage every stage (the identity); exact checks at
  stages 5-11. Hand proof re-derived by the referee (degree-1 and degree-2 parts of the syzygy for the two identities
  on D[0,0,1]). syz.py checks the identities as polynomials for a random harmonic chi of degree 4 without symmetry
  (degree 43, negative control); u6.py: every relation is free of the stage's top unknowns at stages 5-11, ideal
  membership at (3, 5, 7) at stages 6, 7, and the two identities on qexp's symbolic rows. The gauge u = N/W and W^2
  div u = -D are M25 Lemma 1 (b). Tools: qexp.
- Notes:
  - Raw rows minus these relations: 1, 1, 4, 4, 9, 9, 16 at w = 5..11, the number of z-type rows of Phi_(w-4): label
    counts of the line system overcount by about a factor 2 (K9).
  - Explains [[383be15b|D[1,1,0] and D[0,3,0] are multiples of D[0,0,1] (M62)]] (`rounds/R9/IDEAS.md` U6). At stage 10
    the relations give rank 14 - 9 = 5 modulo I_9 (M51's rank 5); which of CORE10's rows lie in I_9 is not derived.

#### D[1,1,0] and D[0,3,0] are multiples of D[0,0,1] (M62) [383be15b]: proved
In qexp's symbolic exports of (AX)(i) (QEng(10, sym, sym, sym)), (ii-a) (QEng(10, sym, sym, 0)) and (ii-b) (QEng(9,
sym, sym, 0, n2zero)), the stage-6 condition D[1,1,0] equals h0 D[0,0,1] and the stage-7 condition D[0,3,0] equals
(8h0 - g0) D[0,0,1] (D[0,0,1] the stage-5 condition), identically in the jets; the same holds in e50's (i) exports
with its own and with qexp's c-jet pivot rows.
- Side identity. ACCEPTED (exact) (M62 REVIEW, verdict 7). Engines: Singular division (struct_rows.py), flint
  proportionality (chk_flint.py), Singular on e50's exports. Tools: qexp; e50 [partial].
- U6 and the redundant rows: ACCEPTED (proved; exact checks) (M64 REVIEW, verdict 5). Covers: qexp's exports (its
  c-jet pivot rows T[1,0,1], T[0,2,1] make the partners vanish), all parameters. The degree-1 and degree-2 parts of
  the syzygy of T and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71, proved],
  re-derived by the referee: on qexp's rows before normalisation D[1,1,0] = h0 D[0,0,1] and 12 D[0,3,0] = -(8h0 - g0)
  D[0,0,1] for all parameters (normalisation turns -(8h0 - g0)/12 into 8h0 - g0); u6.py checks both on the symbolic
  rows. Uses: T and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71]. Tools: qexp.
- Notes: So 8h0 - g0 is not a guard of the (AX)(i) eliminations (M50's content of D[0,3,0] leaves a duplicate), the
  two rows qexp drops at points are these multiples, and on h0 = 0 the ideals of qexp's and e50's plane exports agree
  although e50 strips the factor h0 of D[1,1,0]. Explained (`rounds/R9/IDEAS.md` U6): both are the lowest parts of the
  T-D syzygy, which makes about half of the raw rows of every stage redundant modulo the lower stages (T and D as
  residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71, proved]).

#### Dictionary between M31's line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711]: proved
Let 5 <= w <= 11, n = w - 3, N = w - 5, kap = (w-2)(w-3)(w-4), (h, g, s) = (h0, g0, s0) and zeta = x + i y in M40's
frame (x the symmetry line, z the axis; M31's (x, y, z) is M40's (x, z, -y)). For a polynomial Phi of degree w - 4 let
E be the polynomial of degree w - 3 with Delta E = d_z Phi, [x^(w-3)] E = 0, and E vanishing at the monomial x^i y^k
z^(j+1) of every c-jet pivot row T[i,j,k] and x^i y^(k+1) z^j of every c-jet pivot row D[i,j,k] of qexp; let rho(Phi)
give the row T[i,j,k] the value (-1)^k (j+1) W0 [x^i y^k z^(j+1)] E and the row D[i,j,k] the value (-1)^k 2 W0 (k+1)
[x^i y^(k+1) z^j] E, W0 = 2 g0. Then on qexp's stage-w Taylor coefficients of T and D after its c-jet solution (before
normalisation): the columns of a_n, ni_n and s_(n-1) are rho(-G/(n+1)), rho((2 SB - SH - G)/(n+1)) and rho(-2 (SH -
SB)/(n (n+1))) with G = 8 s kap Re zeta^N z, SH = 8 (2h+s) kap Re zeta^N z and SB = -g kap x^N z; for w >= 7 the
column of nr_n on the rows T[.,0,.] and D[.,1,.] is -rho(8 h (w-3)(w-4)(w-5) Im zeta^(w-6) z^2), and (w-3) [(w-4) s
c(s_(w-5)) - 2 h c(a_(w-4)) - s c(ni_(w-4))], c the column, is rho((8/3) h s (w-3)(w-4)(w-5)(w-6) Re zeta^(w-7) z^3)
on the rows T[.,1,.] and D[.,2,.].
- The dictionary and the row map: ACCEPTED (exact; two independent engines) at stages 5-11; accepted in outline for
  all stages (M64 REVIEW, verdict 2); the third-generation pivot in line coordinates: ACCEPTED (exact) (verdict 3).
  Stage 5-11. Engines: qexp with (h0, g0, s0) symbolic over Q (dict.py, dict2.py); e50 at two rational points with the
  referee's own c-jet elimination and row map (ref_dict.py), also with another set of c-jet pivot rows. No fitted
  constant (W0 read from the engines). At w = 10 the nr_7 column on all 18 rows is -rho(K) - 8 (h+s)(c(ni_7) - c(a_7))
  + 42 (h+s) c(s_6) with M63's full K column (both engines). Negative control of ref_dict.py (SB with +g, 8/3 replaced
  by 3) rejected. Tools: qexp. Checked by: e50 [4031ca90, partial].
- Notes:
  - With Fibre directions are triangular in the z-exponent, stages 9-11 (M63) [584ee5f0, proved] and Fibre image at
    invariant crossing jets, every stage L >= 9 (X39) [eaaacfba, proved], G, SH, SB, K's pivot and X0's pivot are
    M63's columns at L = w >= 9; at w = 5..8 the line rows confirm the continued formulas. So the line unknowns are a
    parameter-free change of basis of the jet directions: d/da_n = -G/(n+1), d/dni_n = (2 SB - SH - G)/(n+1),
    d/ds_(n-1) = -2 (SH - SB)/(n (n+1)), d/dnr_n = -K + stream terms; M63's invisible (2h+s) G - s SH is the dependent
    column (w-3) s0 c(s_(w-4)) = 2 h0 c(a_(w-3)) + s0 c(ni_(w-3)).
  - Not proved: the row map for every stage (hand derivation, M64 `result.md` Sec. 1.3; re-derived at leading order by
    the referee). At the 2-jet the strain enters: [xy]u_x = 2 s1 + 2 ni2 - 2 s0 (M64 REVIEW, Errors 6).
  - Use: Source of CORE10's monomial pivots (M64) [cf78fbd6, proved].

#### Source of CORE10's monomial pivots (M64) [cf78fbd6]: proved
In M43's elimination of qexp's (AX)(i) export to CORE10 (`rounds/R8/cluster_out/M43_CORE10/core10.log`), the exponent
vector in (h0, g0, s0) of each of the 18 pivots equals that of its block entry, plus the sum over the earlier
eliminations of (degree of the pivot row in the unknown eliminated) times (exponent vector of that pivot), minus the
exponents of the guard factors stripped from the pivot row. The block entry is the coefficient of the unknown in its
raw pivot row (qexp's normalised rows), and for ni_n (n = 4, ..., 7) the 2 x 2 minor of the raw (a_n, ni_n) block with
the pivot row of a_n, times pivot(a_n) over that row's raw a_n-coefficient; the raw block entries are constants times
s0 g0^k (a_n on rows D[.,0,.], and the minors) or h0 g0^k (nr_n on rows T[.,0,.]; s_(w-5) and ni3 on rows T[.,1,.]).
So the pivots are monomials because the block entries are.
- U3 for CORE10: ACCEPTED (exact) (M64 REVIEW, verdict 4). Stage 9, 10. piv18.py replays M43's elimination with labels
  and histories; its 18 pivots equal core10.log's, constants included (rerun by the referee, byte-identical history);
  piv18_table.py checks the exponent vectors of all 18. The degrees and stripped guards are read from the replay: an
  exact decomposition, not an independent prediction of the stage-10 exponents (M64 REVIEW, Errors 2). Tools: CORE10;
  qexp.
- Notes:
  - By Dictionary between M31's line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711, proved] the
    block entries are single 2-jet entries (s, g, h, h s) times powers of g0 (from W0 = 2 g0 and the c-jet pivots):
    the per-stage block is triangular with monomial leading entries, and the linear forms g0 + 8m(h0+s0), g0 +
    8m(2h0+s0) (m = (l+1)/2 on a row of transverse level l) are other entries of the same block, met only by other
    pivot orders. This answers `rounds/R9/IDEAS.md` U3 for CORE10; for M48's and M52's cores it is a reading.
  - At s0 = 0 the a-columns vanish; 8h0 + g0 and 16h0 + g0 are forced only at stages 5-6 (single rows), 24h0 + g0 is
    not special (CLAIM, M64 REVIEW verdict 7).

#### CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52]: partial
On the invariant stage-9 points over a parameter point with h0 g0 s0 != 0, identified between M40's engine and CORE10
through nr2 = q/2, ni2 = -r/2, CORE10's stage-10 normal forms span the same 5-dimensional space of functions as
l1(Phi_6), ..., l4(Phi_6) and 2240 h s l5(Phi_6) + c Omega l3(Phi_6) for some constant c (l_i, Omega: M63 `result.md`
Sec. 5), with core[8] and core[5] constant multiples of l1(Phi_6) and l2(Phi_6); and on M52's chart AN on h0 = 1, s0 =
0, nr2 N17 is a constant multiple of Omega(y) on the stage-9 points.
- CORE10 identification (Sec. 6, e5_core10_match.py). CLAIM (M63 REVIEW, verdict 9). Covers: the CORE10 part, at (3,
  5, 7) mod 65521, (2, -3, 5) mod 65519, (61513, 34525, 11447) mod 65497. Stage 10. Primes: 65521, 65519, 65497.
  Engines: CORE10 (Singular normal forms) against M40's engine, through the minimal polynomial of nr2 + 7 ni2. Tools:
  CORE10; M40's engine [open].
- M52 identification (Sec. 6, e10_m52_match.py). CLAIM (M63 REVIEW, verdict 10). Covers: the M52 part (nr2 N17 = const
  Omega), at (1, 6) mod 65521 and (1, 7) mod 65519, both on h0 = 1. Stage 10. Primes: 65521, 65519. Engines: M52's
  chart AN (Singular normal forms) against M40's engine at s = 0, through the minimal polynomial of nr2. Tools: M52's
  split core; M40's engine [open].
- M52's N17 is M63's Omega_0: ACCEPTED (exact) (M64 REVIEW, verdict 8). Covers: the M52 part, as a polynomial
  identity: at s0 = 0, with Omega_0 written in M31's line coordinates, Omega_0 = 26880 h0 N17 / (8h0 + g0) modulo the
  stage-5 condition, for all (h0, g0) with 8h0 + g0 != 0 (N17 as in M52 REVIEW verdict 2; in chart AN's ratio form nr2
  N17 = -(8h0 + g0) Omega_0 / (26880 h0)). Stage 10. Inputs: Omega_0 = -6720 h (2 [x^2]u_y + 3 [xy]u_x - 20 h q) (M63,
  f306189d); the 2-jet dictionary at s0 = 0, [x^2]u_y = -ni2, [xy]u_x = 2 s1 + 2 ni2, q = 2 nr2 (M40 frame), exact
  from qexp's fields with h0, g0 symbolic (ref_u2jet_sym.py) and checked in e50 at rational points (ref_u2jet.py);
  qexp's stage-5 condition; the algebra in sympy (ref_n17.py). Relative to the frame map M31 -> M40 of Dictionary
  between M31's line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711, proved]. Uses: Stage-10
  obstruction at invariant crossing jets: five functionals (M63) [f306189d]. Tools: M52's split core; qexp. Checked
  by: e50 [4031ca90, partial].
- Notes:
  - l_i, Omega: Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]. The k-span
    of a row set depends on the generating set: CORE10 holds a fifth functional F5 + c Omega F3 other than F5, and the
    two spans together have dimension 6.
  - core[8] = c [x z^5] Phi_6 and core[5] = c [x y z^4] Phi_6 on V9. M52's non-unit factor N17 (the a6v-coefficient of
    row c17) is Omega_0 times a factor in (h0, g0), modulo the stage-5 condition, off 8h0 + g0 = 0 (in chart AN's
    rescaled form Omega_0 / nr2): the coefficient with which the level-7 fibre direction enters the z^1 rows at s = 0
    (`rounds/R9/IDEAS.md` U3; M64 REVIEW, verdict 8). M52's chart rows themselves are not constant combinations of the
    five functionals (its pivots depend on nr2, s1v).

#### rank C <= 26 at every jet (M70) [bcdabf6c]: proved
In M40's model (M56's Q-model of M40's engine), the linearised odd matrix C(y) (28 x 30: the odd conditions of stages
4-9 against the odd kernel coordinates of levels 3-8) has rank at most 26 at every jet y and every (h, g, s). Kernel
vectors: e(o8_0) (a zero column); a basis of ker B8, B8 the parameter-only 3 x 5 block of the rows 19, 20, 23 on
o8_1..o8_5 (rank 3); and x = (2h + s, s, 6s, -20s, 6s) on o7_0..o7_4, annihilated by the other eight rows that see
level 7 (their parameter-only 8 x 5 block has all 5 x 5 minors identically zero), extended by a level-8 vector y with
B8 y = -(rows 19, 20, 23 on o7_0..o7_4) x.
- (S1) rank C <= 26 at every jet and every (h, g, s) ... ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's
  engine) (M70 REVIEW, verdict 1). The four vectors checked as C k = 0 over Q[jet, h, g, s] (rankC_cert.py, rerun);
  the referee: all 56 5 x 5 minors of A7 expanded to zero by sympy, M40's engine mod 33554393 (not a CRT prime) equal
  to the Q-model in all 521 odd entries, rank C = 26 at random points (25 at h = 0). Second engine (CLAIM, mod p):
  JetSys gives rank C = 26 at 16 F_p-rational stage-9 jets of 8 slices and 25 at 4 jets over h = 0 mod 31 (comparable
  only at stage-9 jets). Tools: M40's engine [open].
- Notes:
  - Closes the gap of M56 REVIEW verdict 2: At the non-rigid real jets v is not in Pi (M56) [b7c9bea6, proved].
  - The odd analogue of K45's free even directions (odd 3 + 1, even 4 + 1). The rest of C: Odd core N of M40's model
    (M70) [e5f61417, proved].

#### Odd core N of M40's model (M70) [e5f61417]: proved
In M40's model (M56's Q-model), with (h, g, s) symbolic: 22 pivots, each an integer times h^a s^b (a <= 6, b <= 4),
with removed row contents that are integers or monomials in h, s, reduce the linearised odd matrix M = [C | c_P | c_u]
(28 x 32) on h s != 0 by invertible row operations to a block triangular form whose rows without pivot are 12, 16, 18
(stage 8) and 21, 22, 27 (stage 9). On these rows the C columns o7_4, o8_0, o8_4, o8_5 vanish identically, and the 6 x
6 odd core N on the columns o3_0, o3_2, o3_3, o4_2, Pp, q11 gives, at every jet y with h s != 0: rank C(y) = 22 + rank
C'(y) (C' = the first four columns of N), rank M(y) = 22 + rank N(y), and Pi(y) = (dP, du11)(ker N(y)).
- (S2) the odd core N ... ACCEPTED (exact, computer-assisted, on M56's Q-model) (M70 REVIEW, verdict 2). oddcore_q.py
  over Z with fmpz_mpoly, rerun from git (identical log; sha256 of N 23fa5a4f...). Bad primes {2, 3, 5} (with the even
  core {2, 3, 5, 7}): the core reduces correctly mod every p >= 11. Cross-checks (CLAIM): M40's full M at 99 Galois
  orbits of 14 slices (same engine; tests the elimination code), M16's full Jacobian at 22 F_p-rational jets (shares
  the equation writer), JetSys at 16 F_p-rational jets (independent engine; rank C, dim Pi, v in Pi agree). Tools:
  M40's engine [open].
- Notes:
  - E_T on the chart h s != 0 is {rank [C' | v_P N_P + v_u N_u] = rank C'} on the stage-9 cover: two conditions.
  - With the even core: Even core EC9 and K45 for Pi (M70) [176699ef, proved]; at h = 0: M40's model on the guard
    plane h = 0 (M70) [841e645a, proved]. Why these columns survive (staircase counts, heuristic reading):
    `swarm/M70/result.md` Sec. 1.3.

#### Even core EC9 and K45 for Pi (M70) [176699ef]: proved
In M40's model (M56's Q-model), on h g s != 0: the 28 even invariant stage-9 conditions reduce with 23 pivots, each an
integer times h^a g^b s^c, to five equations EC9 in (e3_1, e3_2, e3_3, e4_2, e4_4), the coordinates e7_4, e8_0, e8_2,
e8_5, e8_6 being free; the odd core N of Odd core N of M40's model (M70) [e5f61417, proved] composed with EC9's
substitution depends only on these five unknowns and (h, g, s); and v(y) = (-2 e3_3, 2 e3_3 + g s), since q = 2 u2_200
= -2 e3_3 - 4hs. Hence Pi(y) and "v(y) in Pi(y)" are constant on every 5-dimensional free family of invariant stage-9
jets, and E_T is a union of whole free families.
- (S3) EC9, K45 closed for Pi on h g s != 0, and v = (-2 e3_3, 2 e3_3 + g s) ... ACCEPTED (exact, computer-assisted,
  on M56's Q-model) (M70 REVIEW, verdict 3). evencore_q.py and --compose rerun from git (identical; sha256 EC9
  a9099964..., composed N 88922cc7...); the referee's entry-by-entry check of the composition mod 33554393 (composed N
  = raw N x row scale; raw N unchanged when the free coordinates change). EC9's jets = CORE10's stage-9 jets through
  nr2 = -e3_3 - 2hs, ni2 = -e3_1 at 14 slices (CLAIM; the form -e3_3 - 2s fails where h != 1). Uses: Odd core N of
  M40's model (M70) [e5f61417]. Tools: M40's engine [open]. Checked by: CORE10 [73a41666, proved].
- Notes: Closes the K45 quantifier gap of M40 REVIEW verdict 3 for Pi and (R_A) on h g s != 0 (not at h = 0: M40's
  model on the guard plane h = 0 (M70) [841e645a, proved]). The five free directions are M63's (Fibre directions are
  triangular in the z-exponent, stages 9-11 (M63) [584ee5f0, proved]).

#### M40's model on the guard plane h = 0 (M70) [841e645a]: proved
In M40's model (M56's Q-model) at h = 0, on g s != 0: the 28 even invariant stage-9 conditions reduce with 17 pivots
(integers times g^a s^b) to 11 equations in the 10 unknowns e3_1, e3_2, e3_3, e4_2, e4_3, e4_4, e5_3, e5_4, e6_4,
e6_5, with the six free coordinates e7_4, e7_5, e8_0, e8_2, e8_5, e8_6; the linearised odd matrix reduces with 16
pivots (integers times s^b) to 12 rows on which the C columns o7_4, o7_5, o8_0, o8_4, o8_5 vanish, leaving a 12 x 11
core N0 on o3_0, o3_2, o3_3, o4_2, o4_3, o5_3, o5_4, o6_3, o6_4, Pp, q11. So rank C <= 25 there and Pi(y) = (dP,
du11)(ker N0(y)); N0 composed with the substitution contains the free coordinate e7_5.
- Structure: ACCEPTED (exact, computer-assisted, on M56's Q-model), on h = 0, g s != 0 (M70 REVIEW, verdict 5).
  h0_chart.py and h0_rigid.py rerun from git (identical). JetSys agrees at 4 jets over h = 0 mod 31 (rank C = 25, dim
  Pi = 0; CLAIM). That Pi itself depends on e7_5 is not shown (rank N0 constant in e7_5 at all 26 census jets). Tools:
  M40's engine [open].
- Notes:
  - With Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762, proved]: (AX)(i) on h0 = 0 follows from the
    inconsistency of ET0 (the even core, N0 [w; v] = 0 with all nine w and e7_5 as unknowns, g s z = 1: 24 equations
    in 23 unknowns): (AX)(i) on the guard locus h0 = 0 [344bb284, open].
  - Census of h = 0 mod 31 (CLAIM, one prime; M70 REVIEW verdict 5): 26 of the 900 points carry an invariant stage-9
    jet, exactly one each, all transversally rigid. The even system is overdetermined by one (C0 a curve: heuristic).

#### Odd stage-10 block of M40's model (M74) [049269e1]: open
In M40's model at stage 10 (the odd rows of stages 4-10: 44 rows; columns the 37 odd coordinates of levels 3-9 and Pp,
q11; M10 = [C10 | c_P | c_u], Pi10(y) = (dP, du11)(ker M10(y))), on h s != 0: (a) the rows of stages <= 9 are the rows
of M of Odd core N of M40's model (M70) [e5f61417, proved] and do not involve the level-9 odd coordinates, so Pi10(y)
lies in Pi9 of the stage-9 truncation of y; (b) at generic points rank C10 = 33 and rank M10 = 35 (44 rows: the block
is overdetermined by nine, and Pi10 = 0); (c) no combination of the rows that annihilates C10 has a nonzero (Pp, q11)
part depending on (h, g, s) alone: no jet-independent row in (dP, du11) exists; (d) at the two E_T jets of E_T mod 43,
53: smooth points on components of degree >= 126 (M70) [29d8475f, proved] no value of the coordinates that the stage-9
jet leaves free puts v in Pi10.
- M74: shape and staircase of the odd stage-10 block ... CLAIM (exact mod p, one engine; reproduced) (CHECKS_REVIEW,
  verdict 1). No jet-independent row in (dP, du11); I42's alternative (b) refuted ... CLAIM (exact mod p, one engine;
  reproduced and strengthened) (verdict 2). Pi10 in Pi9 and the E_T jets ... CLAIM (exact mod p, one engine;
  reproduced) (verdict 3). Primes: 67108859 (shape, staircase with (h, g, s) symbolic, slice (1234567, 7654321,
  3141592)); 43, 53 (E_T jets). Engines: M40's engine at LTOP = 10 (validate() passes); M70's staircase rule
  (swarm/M70/oddcore_q.py). (c): at three points y* of the coordinate space over the slice the unreduced 44 x 39
  matrix has Pi10(y*) = span(v(y*)) with the three v pairwise independent, so a (Pp, q11) part depending on (h, g, s)
  alone vanishes. (d): the nine stage-10 core rows at the jet's (w, v) are affine in the twelve free coordinates
  (random check), only e7_4 and e8_6 enter, rank 2, augmented rank 3. Tools: M40's engine [open].
- Missing: Everything over Q: a second engine (JetSys) for the stage-10 odd rows, or the staircase over Z (M70's bad
  primes {2, 3, 5, 7} suggest the shape holds over Q; unchecked at stage 10); (d) at further E_T points (I44's plane
  pipeline).
- Notes: The stage-10 analogue of Odd core N of M40's model (M70) [e5f61417, proved] and rank C <= 26 at every jet
  (M70) [bcdabf6c, proved]: M70's staircase plus seven monomial pivots (integers times h^a s^b, all on top-level
  columns) leaves a 15 x 6 core on (o3_0, o3_2, o3_3, o4_2 | Pp, q11), every row full; the nine excess rows are the
  nine odd functionals of Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14
  functionals (M66) [eed8cb38, proved] (a reading). Closes I42 (no identity gives (AX)(i) at stage 11); K71. With
  Theorem 2 one stage up (unrefereed in this form), the stage-11 support of (i) lies over E_T, cut there by M63's even
  system and the 9 x 2 odd system of (d).

#### Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68) [13abce5a]: proved
The stage-9 cover of (AX)(i) (invariant stage-9 jets over (h0, g0, s0) with h0 g0 s0 != 0, given by CORE10's
core[0..4], generically finite of degree 536) has monodromy group S_536 over Q(h0, g0, s0), and its geometric
monodromy group is S_536 as well: the cover is geometrically irreducible and primitive, with no intermediate cover, no
rational sheet and no deck transformation.
- Monodromy of the stage-9 cover is S_536, arithmetic and geometric (T1). ... Accepted in outline (exact mod p, two
  engines at the deciding elements) (M68 REVIEW, verdict 1). Primes: 65521, 65519, 32003 (referee), 1009, 47, 43;
  M40's model mod 53. Engines: CORE10 with msolve -P 1 (all points); Singular std + characteristic polynomial
  (deciding elements). Frobenius cycle types at about 200 F_p-points per prime (reduced fibres, squarefree eliminant
  of a fixed linear form): transitive by subset sums, a prime cycle in (268, 533] (Jordan), both signs at each prime
  (so the geometric group is not in A_536). The group mod p is a subgroup of the group over Q: the sound direction.
  Missing for ACCEPTED: the specialisation step written out with its hypotheses (verdict 1). Tools: CORE10. Checked
  by: Singular [8940ea6a, open]; M40's engine [388e24d8, open].
- Notes: Consequence for briefs: (i) cannot be split by sheets, blocks or intermediate covers; any statement about
  "which sheets" is symmetric in all 536. By Chebotarev an F_p-point carries an F_p-rational stage-9 jet with
  probability about 1 - 1/e (K54). The cover's escape locus is a cone of degree about 184 on a line plus a branch
  locus (CLAIM, census level; `swarm/M68/REVIEW.md` verdicts 2-5); the odd degeneracy H is not in its ramification
  locus (verdict 6).

### Q2: the conditions of (AX) near the symmetric jets L (normalized first-order resonances, X41)

#### Normalized Gamma11 is finite (X41) [a43ac028]: proved
Let J11(h0, g0, a) be the linear part, along the symmetric jets L = {s0 = s_j = nr_j = ni_j = 0} with the background a
= (a2, ..., a8) free, of qexp's raw conditions of nominal stage <= 11 in the normal variables (s0, s_j, nr_j, ni_j)
(`swarm/X41/prior/jL.py`). Let Gamma11 be the set of (h0, g0) in C^2 with g0 != 0 such that J11(h0, g0, a) v = 0 has a
solution v with v_s0 = 1 for some a in C^7 (normalized first-order resonances). Then Gamma11 is finite, and it does
not meet h0 = 0 nor the lines g0 = -16 h0, -8 h0, 2 h0, 8 h0.
- Main LEMMA: the full normalized Gamma11 is finite over Qbar for all g0 != 0; it is empty on h0 = 0 and on g0/h0 =
  -16, -8, 2, 8: accepted in outline (exact, computer-assisted, relative to qexp) (X41 REVIEW, verdict 3); the
  reduction from qexp's J to X41's systems: ACCEPTED (exact, relative to qexp) (verdict 2). Stage 11. Engines: qexp;
  X41's guarded reductions; Singular, python-flint, msolve for the case certificates. Exhaustive case cover on the
  chart z r (r+8)(r+16)(r-2)(r-8) != 0 (r = g0/h0, z = 1/h0^2): zero offsets (finite by two 26 x 26 Macaulay
  determinants); nonzero offsets: T = 0 | A18 = 0 | 7r + z - 24 = 0 or r = 3 | the rest (four Sylvester determinants,
  global z-degree 379, coprime pencils at r = 5 and z = 1), each with finite projection; h0 = 0 and the four lines by
  finite/proper models over Z_(65521). The referee's fork re-derived the last step independently; e50 finds the
  normalized fibre empty on h0 = 0, the four lines, g0 = -6 h0 and at controls; censuses mod 43, 47 (REVIEW verdict
  14). Missing for ACCEPTED: replays of the T-branch Qc/Lambda models, the h0 = 0 W47 model and the guard-line trees.
  Finite containers only: no non-constructed point is located. Tools: qexp. Checked by: e50 [4031ca90, partial]; sympy
  [da8923c5, open].
- Notes: What it says about (AX)(i) (REVIEW verdict 1): at stage 11 (a stage Theorem 1 accepts, (AX)(i) at finite
  stages [f785685f, partial]) and with the v_s0 = 0 half of J11 injective, J11 is injective at every finite symmetric
  jet over (h0, g0) outside Gamma11 with h0 != 0, so no non-symmetric stage-11 jet lies near such a point
  (neighbourhoods not uniform in a). Stage-11 failures of (i) can then reach s0 = 0 through finite points of L only
  over Gamma11, and there not over its constructed part (Local rigidity at the constructed Gamma11 backgrounds (X41)
  [812095de, proved]); on h0 = 0 all this is modulo the top tail (-8 e_s7 + e_ni8), an exact symmetry of the stage-11
  conditions there (M64's identity). Nothing is said inside D_ell at s0 != 0, about jets escaping to infinity or
  converging to non-symmetric jets at s0 = 0, or at stage 10. Its constructed part: Constructed Gamma11: 1612 pairs in
  one Galois orbit (X41) [3806c377, proved].

#### Constructed Gamma11: 1612 pairs in one Galois orbit (X41) [3806c377]: proved
The constructed part of the normalized Gamma11 of Normalized Gamma11 is finite (X41) [a43ac028, proved], i.e. the
normalized resonances that satisfy X41's three low-normal relations (`swarm/X41/parameter_structure.md` (C);
equivalently F = G = H1new = H2new = 0 for X41's four polynomials in (h0, g0, a2, a3), g0 != 0), consists of exactly
1612 pairs (h0, g0): g0^2 runs over the roots of an irreducible integer polynomial P of degree 806, and h0/g0, a2/g0,
a3/g0 are fixed rational functions of g0^2 (`swarm/X41/rational_rur.md`), so the 1612 pairs form one Galois orbit over
Q. Each pair carries exactly one constructed background (a2, ..., a7), a8 free. Exactly 68 of the pairs are real, and
38 of these satisfy g0 (g0 - 4 h0) > 0.
- The constructed component, explicitly: an irreducible P(t) of degree 806 and rational maps, one Galois orbit of 1612
  pairs: accepted in outline (exact) (X41 REVIEW, verdict 4). Completeness, exactly 1612: accepted in outline (exact)
  (verdict 5). One constructed background per pair: ACCEPTED (proved, given verdict 5) (verdict 6). 68 real pairs, 38
  elliptic: ACCEPTED (exact, interval arithmetic) (verdict 7). Stage 11. Engines: qexp; X41's reductions; integer
  polynomial arithmetic (FLINT); Singular, msolve for the norm algebra. Four exact source identities over Q (X41, 1529
  s, 4.7 GB; their cluster rerun makes the construction ACCEPTED: the entry below); irreducibility by modular
  factorizations. Count: ten norm determinants P_0..P_9 in Z[r, z], finite over Z_(65521) with Newton-face
  integrality, special-fibre length 828 = 806 + 22 boundary lengths. Referee: e50 reproduces the RUR's F_p-points with
  a single reduced background in the FULL fibre at six points mod 47, 100003, 100019; the norm ideal has length 828
  mod 1000003; Arb isolation of all 806 roots gives 72 real (34 positive) and 19 positive roots with 1 - 4H > 0, i.e.
  68 real and 38 elliptic pairs (REVIEW verdict 14). The real pairs are listed in
  `swarm/X41/real_constructed_points.md`. Missing for ACCEPTED of the whole: Verdict 5's independent recomputation of
  the ten norm determinants and of the Newton-face integrality table (the count "exactly 1612"); the footing a43ac028
  (Verdict 3, accepted in outline). Uses: Normalized Gamma11 is finite (X41) [a43ac028]. Tools: qexp. Checked by: e50
  [4031ca90, partial].
- Verdict 4 is now ACCEPTED (exact, relative to qexp and X41's reduction, Verdict 2): the 1612 pairs of the RUR exist
  as constructed normalized resonances and form one Galois orbit (X41 REVIEW, Addendum 2026-11-23). Covers: the
  construction: for every root t of P and both square roots g0 of t, the RUR's maps give a constructed normalized
  resonance (h0, g0, a2, a3); 1612 distinct pairs in one Galois orbit (P and P(g^2) irreducible over Q). Not the
  completeness ("exactly 1612", verdict 5) nor the uniqueness of the background (verdict 6). Stage 11. Engines: X41's
  rur_exact_source.py (integer division by P after clearing D = C P'), on X41's workstation and on the cluster
  (X41/rur_exact_source_rerun); the checker's own modular evaluator and modular factorizations (python-flint
  nmod_poly). Rests on X41's reduction (Verdict 2, ACCEPTED) and the four source identities, not on the finiteness of
  a43ac028. Cluster rerun: SOURCE_CERTIFIED 0-3, same five input hashes, same degrees and heights of the cleared
  values as X41's run. Checker: the four source polynomials vanish in F_q[t]/(P) at six random 62-bit primes (a
  planted fault rejected at each); the subset sums of factor degrees give {0, 806} for P (mod 13-43) and {0, 1612} for
  P(g^2) (mod 19-43). e50 (no qexp code) finds the RUR's points as single reduced points of the full fibre at six
  F_p-points (verdict 4). Tools: qexp. Checked by: e50 [4031ca90, partial]; sympy [da8923c5, open]. Requests:
  X41/rur_exact_source_rerun.
- Notes: Its points are the only located points of Normalized Gamma11 is finite (X41) [a43ac028, proved]; the
  nonzero-offset part is finite but unlocated. At every point the full stage-11 germ is symmetric: Local rigidity at
  the constructed Gamma11 backgrounds (X41) [812095de, proved]. The prior-art census hits (1, 19), (-1, -19) mod 37
  are the reduction of this orbit at its 37-adic root (t = 28).

#### Local rigidity at the constructed Gamma11 backgrounds (X41) [812095de]: proved
At each of the 1612 constructed backgrounds of Constructed Gamma11: 1612 pairs in one Galois orbit (X41) [3806c377,
proved] and every a8, the germ of the zero set of qexp's raw stage-11 conditions at the symmetric jet is the symmetric
family, with (h0, g0) and the background allowed to move: no formal, analytic or Puiseux arc of stage-11 jets with
(s0, s_j, nr_j, ni_j) != 0 ends at such a point.
- Local nonlinear rigidity at all 1612 constructed backgrounds, every a8, with (h0, g0) and the background moving:
  accepted in outline (exact) ... The grade stays "in outline" only because it rests on Verdict 4 (the orbit itself);
  the local argument is ACCEPTED (X41 REVIEW, verdict 8); Verdict 4 is now ACCEPTED (exact, relative to qexp and X41's
  reduction, Verdict 2) (X41 REVIEW, Addendum 2026-11-23); conditional local lemma ACCEPTED (proved) (verdict 11); the
  newest background a_n as a product coordinate ACCEPTED (proved, relative to M64's identity) (verdict 12). Stage 11.
  Primes: 37 (the 37-adic root of P); referee: 47. Engines: qexp and e50 (X41, at 37); qexp (referee, prior/second.py,
  at 47). rank J11 = 21, rank [J | D_a J v | D_hg J v] = 29 = 21 + dim (h0, g0, a2..a7), rank with Q(v, v) = 30 at the
  37-adic point; the smoothness hypothesis of the lemma is then automatic; Galois transport along the irreducible P;
  a8 by M64's product identity. Referee: the same ranks 21/22, 27/28, 29/30 at the orbit's reduction (2, 12) mod 47
  (qexp through prior/second.py, background from e50; `swarm/X41/review/second_L11_2_12_p47.txt`). Footing: the
  construction (the orbit) of Constructed Gamma11: 1612 pairs in one Galois orbit (X41) [3806c377, proved], ACCEPTED
  since the cluster rerun of its source identities (X41 REVIEW, Addendum 2026-11-23); the completeness (verdict 5) is
  not used. Uses: Constructed Gamma11: 1612 pairs in one Galois orbit (X41) [3806c377]. Tools: qexp. Checked by: e50
  [4031ca90, partial].
- Notes: Answers I43 (a), (b) of `rounds/R10/IDEAS.md` for the constructed points, the 38 elliptic real ones included:
  the first-order resonance there is obstructed at second order, with (h0, g0) and a8 moving.

#### Generic normalized stage-10 resonances: nine reduced points (X41) [90646929]: proved
Over Q(h0, g0), the scheme of normalized stage-10 resonances {J10(h0, g0, a) v = 0, v_s0 = 1} (J10 as J11 of
Normalized Gamma11 is finite (X41) [a43ac028, proved] at nominal stage 10; a7 is a free product coordinate) is reduced
of degree 9 in (a2, ..., a6) and equals X41's constructed family F = G = 0 (a cubic and a quartic in (a2, a3)), which
is finite locally free of rank 9 over Q[h0, g0, 1/(g0 (6 h0 + g0)(2 h0 - g0))]. The cubic is a genus-one curve on
which the nine resonances are the zeros of G, with pole divisor 5P + 4Q, and the monodromy group of the nine over
Q(h0, g0) is S9.
- Generic stage 10: the full normalized Sigma10 equals the reduced degree-nine F/G family, finite free of rank 9 on
  the guarded ring: accepted in outline (exact) (X41 REVIEW, verdict 9). Genus one and the divisor 5P + 4Q: ACCEPTED
  (proved); S9: accepted in outline (verdict 10). Engines: qexp; X41's reductions; Singular; specialisation over Z[r,
  z]_(65521, r - 6, z - 1). Referee: e50 gives vdim 9 for the normalized stage-10 fibre at four generic points mod
  100003, and vdim 8 for the FULL fibre at (5, -30) (g0 = -6 h0) and (4, 8) (g0 = 2 h0), the constructed lengths there
  (REVIEW verdict 9). Open: full equals constructed at special (h0, g0) (T/Qc/E branches, h0 = 0 extra charts: CLAIM).
  Tools: qexp. Checked by: e50 [4031ca90, partial].
- Notes: Stage 10 gives no first-order local statement near L (nine resonant backgrounds over every (h0, g0)); the
  local stage-10 germ is symmetric at the nine over (1, 6) (X41 turn 1, REVIEW verdict 13). The quadratic obstruction
  on this nine-sheeted cover: The stage-10 second-order class has no zero on the normalized resonances (M77)
  [bb4140b9, open].

#### The stage-10 second-order class has no zero on the normalized resonances (M77) [bb4140b9]: open
Let J10 and Q be the linear and the quadratic part along the symmetric jets of qexp's raw conditions of nominal stage
<= 10 (normal variables x, background a = (a2, ..., a7)), and Sigma10 the normalized resonances {J10 v = 0, v_s0 = 1}
of Generic normalized stage-10 resonances: nine reduced points (X41) [90646929, proved]. For every (h0, g0) with h0 g0
(g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0)(g0 + 6h0) != 0 and every point of Sigma10 over (h0, g0) (a7 fixed), the
class of Q(v, v) in the cokernel of [J10 | D_y J10 v], y = (h0, g0, a2, ..., a6), is nonzero.
- M77: the census of the stage-10 second-order class ... CLAIM (census, one engine: qexp; reproduced) (CHECKS_REVIEW,
  verdict 4). Covers: the F_p-rational sheets over every guarded (h0, g0) in F_p^2, p = 101-127 (68214 sheets, 668
  branch points). Stage 10. Primes: 101, 103, 107, 109, 113, 127. Engines: qexp's 1- and 2-jets along L
  (swarm/M77/prior/q2build.py), ranks mod p (prior/q2census.py). Also with (h0, g0) fixed; kernel one-dimensional with
  v_s0 != 0 and rank D R = 5 at every sheet. Cross-check at a sheet over (7, -13) mod 65521 by X41's prior/second.py
  (same ranks). Blind spots (K20, K54): zero curves over the excluded lines, and curves whose components Frobenius
  fixes at none of the six primes. Tools: qexp.
- M77: points, smoothness, special lines, full = constructed ... CLAIM (mod p, pointwise or census). Each [1] decides
  its point over F_p-bar, every sheet included, not the plane (CHECKS_REVIEW, verdict 5). Covers: the full normalized
  fibre over (3, 5), (7, -13) mod 65521 and (1, 6) mod 65519 and mod 101. Stage 10. Primes: 65521, 65519, 101.
  Engines: swarm/M77/prior/q2ms.py (J v = 0, J w + sum beta_m d_m J v + Q(v, v) = 0); msolve -g 2. Control without
  Q(v, v): not unit. Hypotheses of X41's local lemma at the same level: {F = G = 0} smooth over the guards (msolve [1]
  at 65521, 65519; prior/fgsing.txt); full = constructed at all 9500 guarded points mod 101 (prior/vdim_L10_p101.txt).
  Off the chart: [1] at (1, -6), (1, 2), (2, -16) mod 65521; special lines obstructed at 40 points each
  (prior/special_lines_L10_p65521.txt). Tools: qexp.
- Missing: All (h0, g0) at once: the plane system with (h0, g0) symbolic (cluster M77/Q2PLANE, two primes) or a
  reduced formulation (swarm/M77/MISSION.md); anything over Q; the special lines g0/h0 = -6, 2, -8, -16, 8 and h0 = 0
  modulo the tail beyond 40 points each.
- Notes: If it holds (with full = constructed and smoothness on the chart, and The v_s0 = 0 half of J10 is injective
  on X41's chart (M75/LEAVES) [b1f6d4ba, partial]), X41's local lemma makes the stage-10 germ symmetric at every
  finite symmetric stage-10 jet over the chart, hence the stage-11 local statement at every finite point of L over the
  chart, the non-constructed points of Gamma11 included, and closes M75's a7-lowest escape regime there (CHECKS_REVIEW
  verdict 6, accepted in outline). I48 asked for a zero curve; the census shows none. Components:
  `swarm/M77/prior/components_L10_p101_h0-19.txt`.

#### The v_s0 = 0 half of J11 along the symmetric jets is injective [5dcb6653]: proved
For every (h0, g0) with g0 != 0 and every finite background a, the restriction of J11(h0, g0, a) of Normalized Gamma11
is finite (X41) [a43ac028, proved] to the normal columns other than s0 is injective; on h0 = 0 modulo the direction -8
e_s7 + e_ni8, which is an exact symmetry of the raw stage-11 conditions there.
- Consequence: fact 5dcb6653 ... ACCEPTED: the statement is proved (exact, relative to qexp and X41's chart and line
  reductions) (M80 REVIEW, verdict 7). Stage 11. Engines: the three parts: M76's line eliminations (the five lines),
  M76's chart eliminations (off F), M80's certificate (on F); python-flint. For g0 != 0: X41's chart off F by
  b10530d6, on F by 2b24f666 (points on decided curves by M76's line results), the lines g0 = -16h0, -8h0, 2h0, 8h0
  and h0 = 0 (modulo the tail) by eae5508f. The first-order local reading with a43ac028 (off Gamma11 J11 injective at
  every finite symmetric jet) is at that fact's level (accepted in outline). Tools: qexp.
- First turn at (1, 6): ... a left inverse of the stage-9 normal block at (1, 6) for all a: accepted in outline
  (exact) (X41 REVIEW, verdict 13). Covers: (h0, g0) = (1, 6), stages 9-11, every background. Stage 9-11. Polynomial
  left inverse of degree 5 of the stage-9 normal block, checked in FLINT and Singular by X41. Tools: qexp.
- The v_s0 = 0 half: census over F_43^2 and samples on h0 = 0 modulo the tail (X41 REVIEW, verdict 14 (f); CLAIM).
  Covers: every (h0, g0) in F_43^2 with g0 != 0 (census: kernels only on h0 = 0, the tail, at all 42 points); h0 = 0
  modulo the tail at g0 = 1, 5, 17, 1234, 40000 mod 65521 and 3, 777 mod 65519; X41's prior-art check at (3, 5), (1,
  6), (-2, 7) mod 65521. Stage 11. Primes: 43 (census), 65521, 65519. Engines: qexp's J (prior/jL.py) with msolve;
  random normalisation of v. Tools: qexp.
- Exact point and chart results over Q: (a) at (h0, g0) = (3, 5), (1, 6), (-2, 7), (2, 10), (5, -3) no kernel with
  v_s0 = 0 at any background: ACCEPTED (exact, relative to qexp and X41's reduction); (b) no kernel of the form (0, 0,
  v_nr3) over any point of the chart: ACCEPTED (exact) (M75 REVIEW, verdict 4). Covers: the five points (h0, g0)
  above, every background (rows of stage <= 10, so also J10's half there); on the whole chart D != 0, the kernel
  vectors with v_s1 = v_nr2 = 0. Stage 10-11. Engines: X41's reduced rows, scaled (swarm/M75/iiscaled.py); Singular
  std over Q on the three charts of U. Tools: qexp.
- On h0 = 0, no kernel with v_ni2 = 0 other than the tail ... accepted in outline (exact): the footing is X41's h0 = 0
  line reduction, which X41's referee read in logic only (M75 REVIEW, verdict 4 (c)). Covers: h0 = 0, g0 != 0, every
  background: kernel vectors with v_ni2 = 0 (modulo the tail). Stage 11. Engines: X41's line reduction guard11_hzero
  (swarm/M75/guardii2.py); Singular std over Q. Tools: qexp.
- CLAIMs mod p: the five lines outside the chart ... [1] with tau symbolic at 65521 and 65519 ... CLAIM; kernels with
  v_s1 = 0 on the whole chart ... CLAIM; leaves 1-17 (degree <= 9) [1] at 65521 and 65519 ... by the referee, leaves
  18 (degree 23) at 65521 and 65519, 19 (degree 29) and 28 (degree 38) at 65521: [1] (V6): CLAIM; two-way line census
  mod 251 and 241 ... CLAIM; e50 ... CLAIM (M75 REVIEW, verdict 5). Covers: the lines g0/h0 = -16, -8, 2, 8 (h0 != 0)
  and h0 = 0 modulo the tail, whole punctured lines (two primes); on the chart: kernels with v_s1 = 0 (four primes),
  kernels with v_s1 != 0 over the surfaces phi_k = 0 (of 28 that contain them) k = 1-18 at two primes and k = 19, 28
  at 65521, every F_p-line r = r0 and z = z0 (p = 251, 241); e50 at 19 points mod 65521 (guard lines, r = -4, 1, 3,
  -6, 4, the conic 18 r^2 - 30 r - z + 16 = 0, 7 r + z - 24 = 0). Stage 10-11. Primes: 65521, 65519 (lines, leaves);
  251, 241 (census, charts). Engines: X41's chart and line reductions with msolve (M75); e50 (raw J11, independent of
  qexp and of X41's reduction). Tools: qexp. Checked by: e50 [4031ca90, partial].
- M75/LEAVES, all 20 jobs UNIT, the whole chart (leaf 0) at 65521 and 65519 included ... with the charts v_s1 = 0 and
  the five lines (Verdict 5 (a), (b)): the statement of 5dcb6653 for every (h0, g0), g0 != 0, every finite background:
  CLAIM (two primes) (M75 REVIEW, Addendum 2026-11-23); the five lines and the charts v_s1 = 0: CLAIM (M75 REVIEW,
  verdict 5). Stage 10 (the chart: rows of stage <= 10 suffice), 11 (the five lines). Primes: 65521, 65519 (the chart
  with v_s1 != 0, the lines); also 251, 241 (the chart with v_s1 = 0). Engines: X41's reduced rows, scaled
  (swarm/M75/review/leaf_gen.py, swarm/M75/iiscaled.py) and X41's line reductions (swarm/M75/guardii2.py), msolve -g
  1. Chart D != 0, v_s1 != 0: leaf 0 = {23 scaled residual rows of stage <= 10, U1 = v_s1/h0^2 = 1, w z delta(r) = 1}
  in 11 variables, UNIT at 65521 (232 s) and 65519 (170 s), 16 threads, 2.3 GB; input sha256 = the referee's hashes,
  regenerated byte-identical by the checker and UNIT again locally at 65521 (13.7 min, 4 threads). Leaves 19-28
  (contained in leaf 0) UNIT too. Chart, v_s1 = 0 and the five lines: the verdict 5 entry above. Since the chart part
  uses stage <= 10 rows only, it also gives The v_s0 = 0 half of J10 is injective on X41's chart (M75/LEAVES)
  [b1f6d4ba, partial]. Tools: qexp. Checked by: e50 [4031ca90, partial]. Requests: M75/LEAVES.
- Missing: none
- Notes: Proved (M80 REVIEW, verdict 7) from three parts: The v_s0 = 0 half of J11 on the five lines outside X41's
  chart (M76) [eae5508f, proved], The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76)
  [b10530d6, proved] (which supersedes The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75)
  [f835a25f, superseded]) and The v_s0 = 0 half of J11 at the finite set F of X41's chart (M80) [2b24f666, proved];
  the CLAIM entries above (mod p, also e50) and the point entries came first and now serve as cross-checks. At stage 9
  the half fails (The v_s0 = 0 half fails at stage 9 (M75) [a2ecf21b, open]). With Normalized Gamma11 is finite (X41)
  [a43ac028, proved]: off Gamma11 (h0 != 0; on h0 = 0 modulo the tail) J11 is injective at every finite symmetric jet,
  at that fact's level. The tail on h0 = 0 is an exact symmetry by M64's identity 8 s0 d_s7 F = 2 h0 d_a8 F + s0 d_ni8
  F (`swarm/X41/REVIEW.md` verdict 1).

##### The v_s0 = 0 half of J11 on the five lines outside X41's chart (M76) [eae5508f]: proved
For every tau != 0, every c in {-16, -8, 2, 8} and every finite background a, the restriction of J11(h0, g0, a) of
Normalized Gamma11 is finite (X41) [a43ac028, proved] at (h0, g0) = (tau, c tau) to the normal columns other than s0
is injective; at (h0, g0) = (0, tau) the kernel of that restriction is exactly the span of -8 e_s7 + e_ni8.
- Part A, Theorem (the five lines): ... ACCEPTED (exact, relative to qexp) (M76 REVIEW, verdict 3); footing, X41's
  five line reductions replayed from qexp's J: ACCEPTED (exact, relative to qexp) (verdict 1); Lemmas 1-4 and Prop. 1
  on a line: ACCEPTED (proved) (verdict 2). Stage 11. Engines: qexp's J on each punctured line through X41's line
  reductions, replayed exactly from J by M76 (replay.py); a2 linearised by Macaulay rows (K = 2; K = 1 and 2 on h0 =
  0); fraction-free eliminations over Z[tau] (uelim.py) and exact rank tests over Q(tau0) (rootcheck.py),
  python-flint. Per line and active normal u, eliminations of the Macaulay rows a2^k row_i end in a constant times
  e_(0,u), so c(tau) e_(0,u) lies in the Q[tau]-row module (c = product of the recorded content factors); the factors
  common to all orders (14, degree <= 2) pass exact rank tests at their roots; M75's Prop. 1 then excludes any kernel
  with u != 0, and the triangular unit pivots give u = 0 => v = 0 (on h0 = 0: v in the span of the tail, an exact
  kernel vector). Referee: rerun byte-identical; independent derivation (own construction of N, own elimination with
  per-row factor sets, other orders and pivot rule) leaves no common factor on g0 = -16h0, -8h0, 8h0, only 18 tau^2 +
  1 on g0 = 2h0 and 3 tau^2 - 4 on h0 = 0, which pass in Singular over Q(tau0); Singular also confirms all 14 lane
  factors; mod p the Singular quotient over F_p[tau] is a pure tau-power on all lines (65521, 65519, 32003; CLAIM,
  corroboration only). Tools: qexp. Checked by: Singular [8940ea6a, open]; sympy [da8923c5, open].
- Missing: none
- Notes: The part of The v_s0 = 0 half of J11 along the symmetric jets is injective [5dcb6653, proved] outside X41's
  chart. With Normalized Gamma11 is finite (X41) [a43ac028, proved] (Gamma11 empty on these lines) it gives: on the
  four guard lines J11 is injective at every finite symmetric jet, on h0 = 0 modulo the tail. First order along L and
  the edge s0 = 0 only. Method: knowledge K77 (one-parameter form). `swarm/M76/REVIEW.md` verdicts 1-3, 6.

##### The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76) [b10530d6]: proved
There is a finite set F of points of C^2 such that for every complex (h0, g0) with D = h0 g0 (g0 + 8h0)(g0 + 16h0)(g0
- 2h0)(g0 - 8h0) != 0 and (g0/h0, 1/h0^2) not in F, and every finite background a, the restriction of J11(h0, g0, a)
of Normalized Gamma11 is finite (X41) [a43ac028, proved] to the normal columns other than s0 is injective.
- Supersedes: The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75) [f835a25f, superseded]
- Theorem B (the chart off a finite set F) ... ACCEPTED (exact, relative to qexp and X41's chart reduction) (M76
  REVIEW, verdict 4); chart curves and lines decided exactly by the one-parameter method: ACCEPTED (exact, relative to
  qexp and X41's chart reduction) (verdict 5). Stage 11. Engines: X41's guarded chart reduction (ACCEPTED, X41 REVIEW
  verdict 2) as M75's scaled N (51 x 29 over Q[r, z, A2]); A2 linearised by Macaulay rows (K = 2, 153 rows);
  fraction-free eliminations over Z[r, z] with per-row factor sets (chart2_elim.py), the common curves by the
  one-parameter method (uelim.py, rootcheck.py); python-flint. Eight pivot orders end in a constant times e_(0,U_m)
  for m = 1, 2, 3; their final-row factor sets share exactly r - 3, 7r + z - 24 and 18r^2 - 30r - z + 16 (already with
  four orders); along each of these curves Prop. 1's hypothesis holds at every chart point and every A2 (one-parameter
  eliminations, exact rank tests at the common factors' roots). Off the curves the multipliers of each U_m have no
  common factor in Q[r, z], so their common zeros are finite. Referee: rerun identical (factor sets, flags, curve
  files byte-identical, all root checks pass); common factors recomputed by a GCD test; independent derivation with
  the referee's own elimination (another pivot rule): three orders share only the lines r = 3, -4, 4/5, on each of
  which the referee's one-parameter eliminations leave no common factor, so finiteness holds with the referee's code
  alone. Tools: qexp. Checked by: Singular [8940ea6a, open].
- Missing: none
- Notes: Sharpens The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75) [f835a25f, superseded] from
  "off a curve" to "off finitely many points" (Theorem B of `swarm/M76/theorem.md`). F is not located (mod 65521 about
  30 F_p-points per U_m) and need not be: every point of F passes, The v_s0 = 0 half of J11 at the finite set F of
  X41's chart (M80) [2b24f666, proved] (rank 96 at every point of F off the decided curves; no point of F on the lines
  r = 1, 4, 5, 40, -6, -4, 4/5, 20/3 can fail either, M76). With The v_s0 = 0 half of J11 on the five lines outside
  X41's chart (M76) [eae5508f, proved] this proves The v_s0 = 0 half of J11 along the symmetric jets is injective
  [5dcb6653, proved]. The three common curves are X41's content curve (H = 7r + z - 24 = 0 or r = 3) and M75's conic
  (U24, U25 of `rounds/R10/IDEAS.md`). Method: knowledge K77 (and K80 for F). `swarm/M76/REVIEW.md` verdicts 4-5;
  `swarm/M80/REVIEW.md` verdicts 6-7.

##### The v_s0 = 0 half of J11 at the finite set F of X41's chart (M80) [2b24f666]: proved
Let F be the finite set of The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76)
[b10530d6, proved] (M76's Theorem B: the points (r, z) = (g0/h0, 1/h0^2) of X41's chart at which, for some U_m, an
element of each of the eight final-row factor sets of chart2_elim.py 2 0..7 vanishes, off r = 3, 7r + z = 24 and 18r^2
- 30r - z + 16 = 0). For every complex (h0, g0) with D = h0 g0 (g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0) != 0 and
(g0/h0, 1/h0^2) in F, and every finite background a, the restriction of J11(h0, g0, a) of Normalized Gamma11 is finite
(X41) [a43ac028, proved] to the normal columns other than s0 is injective; at every point of F off the curves decided
in M76's review (verdicts 4-5) the A2-Macaulay matrix A_2 of M75's scaled N (K = 2, 153 rows) has rank 96, its generic
rank.
- Theorem C ... ACCEPTED (exact, relative to qexp, X41's chart reduction and M76's Theorem B) (M80 REVIEW, verdict 6);
  rho = 96 ... ACCEPTED (exact) (verdict 1); Lemmas R, P, V and the axis complement ... ACCEPTED (proved) (verdict 2);
  integrality ... ACCEPTED (exact) (verdict 3); enumeration and ranks ... ACCEPTED (exact) (verdict 4); the five
  low-rank orbits and the blow-up ... ACCEPTED (exact) (verdict 5). Stage 11. Primes: 2^61 - 1 (the certificate); 2^62
  - 57 and 10^18 + 9 (reruns). Engines: M75's scaled N (X41's chart reduction) with A2 Macaulay-linearised (K = 2);
  M76's eight factor sets; rho by fraction-free elimination over Z[r, z] (rho.py); l-adic Newton polygons with unit
  coefficients (tropint.py, Lemma V) and local tests in toric charts and one blow-up; all reductions enumerated by
  resultants and gcds over F_l and F_(l^k) (floc.py), ranks by regular representation; python-flint. Not located point
  by point: rank 96 at every reduction mod l of a point of F off the decided curves gives rank 96 at the point (Lemma
  P), hence Prop. 1's hypothesis (Lemma R). Every point is integral above l: a point with l in a denominator would lie
  on a common ray of all eight orders with a common edge root mod l; only four structural points at infinity have one,
  excluded by local tests. Low rank only at five non-chart points ((-8, 40), (0, -1), (0, 16), (0, 24), (2, 0)), to
  which no chart point of F reduces. Referee: certify.sh at a third prime (True); own integrality and local tests at
  three primes, own enumeration (r eliminated, rank over F_(l^k) directly) identical for U1, U3; an exact point of F
  (r0 = (2 +- 4i)/5, z0 = -2/55 + 192 r0/55) decided over Q(i) directly (rank 96); rho = 96 again with two orders and
  with the referee's own code. Uses: The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart
  (M76) [b10530d6]. Tools: qexp.
- Missing: none
- Notes: Theorem C of `swarm/M80/theorem.md`. With The v_s0 = 0 half of J11 is injective off finitely many points of
  X41's chart (M76) [b10530d6, proved] the half is injective on all of X41's chart; with The v_s0 = 0 half of J11 on
  the five lines outside X41's chart (M76) [eae5508f, proved] this completes The v_s0 = 0 half of J11 along the
  symmetric jets is injective [5dcb6653, proved]. Method: knowledge K80 (the finite set certified without locating
  it). `swarm/M80/REVIEW.md` verdicts 1-6.

##### The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75) [f835a25f]: superseded
There is a nonzero d in Q[r, z] such that for every complex (h0, g0) with D = h0 g0 (g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0
- 8h0) != 0 and d(g0/h0, 1/h0^2) != 0, and every finite background a, the restriction of J11(h0, g0, a) of Normalized
Gamma11 is finite (X41) [a43ac028, proved] to the normal columns other than s0 is injective.
- Superseded by: The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76) [b10530d6,
  proved]
- Proposition 2 (generic injectivity, exact over Q) ... ACCEPTED (exact, relative to qexp and X41's reduction) (M75
  REVIEW, verdict 3); the footing, X41's reduced rows with the s0 column dropped: ACCEPTED (exact, relative to qexp)
  (verdict 1). Stage 11. Engines: X41's guarded reduction (reduce.py, X41 REVIEW verdict 2) on the scaled chart;
  python-flint. Rows bilinear in U and monomials of a3..a7 over Q[r, z, A2] (r = g0/h0, z = 1/h0^2, A2 = a2/h0^3): N Y
  = 0, 51 x 29; for m = 1, 2, 3 eight fraction-free eliminations with U_m last end in e_Um, and their removed content
  factors have no common factor involving A2 (polynomial gcds); Gauss and Bezout in Q(r, z)[A2]. Referee: rerun
  identical; own construction of N with Singular module std over Q[A2] at 10 rational (r, z), both common A2-free
  factors (r + 4 and 18 r^2 - 30 r - z + 16) included: e_U1, e_U2, e_U3 in the module; hence the set of (r, z, A2)
  over which a kernel can exist has dimension <= 1 (verdict 3). Tools: qexp. Checked by: Singular [8940ea6a, open];
  e50 [4031ca90, partial].
- Missing: d is not computed.
- Notes: The first exact statement of the v_s0 = 0 half beyond single points: generic (h0, g0), every background. Off
  Gamma11 and d = 0 it completes the first-order local statement of Normalized Gamma11 is finite (X41) [a43ac028,
  proved] (J11 injective at every finite symmetric jet). Prop. 1 of `swarm/M75/theorem.md` (the row-space criterion)
  is the tool; method: knowledge K77. M76 sharpened "off a curve" to "off finitely many points".

#### The v_s0 = 0 half fails at stage 9 (M75) [a2ecf21b]: open
Let J9(h0, g0, a) be the linear part along the symmetric jets of qexp's raw conditions of nominal stage <= 9, as J11
of Normalized Gamma11 is finite (X41) [a43ac028, proved]. Its restriction to the normal columns other than s0 is not
injective at every finite symmetric jet over X41's chart D != 0: on the line g0 = 6 h0 there are finitely many nonzero
values of 1/h0^2 (170 with multiplicity) over each of which some finite background a carries a kernel vector v != 0
with v_s0 = 0.
- Stage 9 alone fails: on g0 = 6 h0 the stage <= 9 block has a kernel with v_s0 = 0, v_s1 != 0 over a zero-dimensional
  set of (1/h0^2, a2..a5) of degree 170 ... CLAIM (two primes, two lines) (M75 REVIEW, verdict 5 (f)). Primes: 65521,
  65519 (referee); g0 = 7h0/2: vdim 171 at 65521. Engines: X41's reduced rows of stage <= 9 (the reduction of J9),
  scaled; msolve. Charts U1 = 0 are [1]; at (h0, g0) = (1, 6) the block is injective (X41's left inverse). Tools:
  qexp.
- Notes: The v_s0 = 0 analogue of U2 (`rounds/R10/IDEAS.md`): stage 9 fails on a curve of (h0, g0), stage 10 repairs
  it on the whole chart D != 0, mod p (The v_s0 = 0 half of J10 is injective on X41's chart (M75/LEAVES) [b1f6d4ba,
  partial]). It matters for escape along L with a6 the lowest growing background (`swarm/M75/REVIEW.md` verdict 11).

#### The v_s0 = 0 half of J10 is injective on X41's chart (M75/LEAVES) [b1f6d4ba]: partial
Let J10(h0, g0, a) be the linear part along the symmetric jets of qexp's raw conditions of nominal stage <= 10, as J11
of Normalized Gamma11 is finite (X41) [a43ac028, proved]. For every (h0, g0) on X41's chart D = h0 g0 (g0 + 8h0)(g0 +
16h0)(g0 - 2h0)(g0 - 8h0) != 0 and every finite background a, the restriction of J10(h0, g0, a) to the normal columns
other than s0 is injective.
- (a) At (h0, g0) = (3, 5), (1, 6), (-2, 7), (2, 10), (5, -3) no kernel with v_s0 = 0 at any background (Singular std
  over Q, all three charts of U, rows of stage <= 10): ACCEPTED (exact, relative to qexp and X41's reduction) ...
  Since only stage <= 10 rows are used, this holds for the v_s0 = 0 half of J10 at these points as well (M75 REVIEW,
  verdict 4). Covers: the five points (h0, g0) above, every background. Stage 10. Engines: X41's reduced rows of stage
  <= 10, scaled (swarm/M75/iiscaled.py); Singular std over Q. Tools: qexp.
- J10's v_s0 = 0 half is injective on the whole chart D != 0 at every background (mod 65521 and 65519): CLAIM (M75
  REVIEW, Addendum 2026-11-23); kernels with v_s1 = 0 on the whole chart ... CLAIM (M75 REVIEW, verdict 5 (b)). Stage
  10. Primes: 65521, 65519 (v_s1 != 0); 65521, 65519, 251, 241 (v_s1 = 0). Engines: X41's reduced rows of stage <= 10,
  scaled (swarm/M75/review/leaf_gen.py, swarm/M75/iiscaled.py); msolve -g 1. By M75 REVIEW verdict 1 the residual and
  pivot rows of stage <= k of X41's reduction are the reduction of J_k (k >= 7): the 23 scaled residual rows of stage
  <= 10 are J10's half. v_s1 != 0: M75/LEAVES leaf 0 (U1 = 1, chart guard, no phi), UNIT at both primes; v_s1 = 0:
  charts (0, 1, *) [1] at four primes, (0, 0, *) exact. Implies the chart part of The v_s0 = 0 half of J11 along the
  symmetric jets is injective [5dcb6653, proved] (the stage-11 columns are pivoted by chart units). Tools: qexp.
  Requests: M75/LEAVES.
- Missing: Exactly (over Q): everything but the five points below; the linear criterion of M75 (K77) fails at stage 10
  (rank difference 2), so the route of The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75)
  [f835a25f, superseded] does not apply as it stands. Off the chart (the lines g0/h0 = -16, -8, 2, 8 and h0 = 0) not
  tested at stage 10.
- Notes: The stage-10 step of the pattern in The v_s0 = 0 half fails at stage 9 (M75) [a2ecf21b, open]: stage 9 fails
  on a curve, stage 10 repairs it on the whole chart (mod p). It removes, on the chart and mod p, the second
  alternative of the a7-lowest escape regime along L (`swarm/M75/REVIEW.md` verdict 11, Errors 2): what remains there
  is I48.

#### Exact-background domination along L at stage 11 (M78 Lemma D) [edcba67e]: proved
Let F_i(h0, g0, a, x) be qexp's raw conditions of nominal stage <= 11 with h0, g0, s0 symbolic (87 conditions), x =
(s0, s_j, nr_j, ni_j) the normal and a = (a2, ..., a8) the background variables, and G_i = F_i / s0 = f_i(a, xi) + s0
N_i(a, xi, s0) after x' = s0 xi for the normals x' other than s0 (f_i: the face rows). (a) Every monomial a^A x^B of
normal degree >= 2 of every F_i has an exact dominator: a monomial a^A x_j of normal degree 1 of the same F_i, with
x_j dividing x^B, whose coefficient is a nonzero polynomial in (h0, g0). (b) Let Z_D be the set of (h0, g0) at which,
for some monomial of (a), the coefficients of all its exact dominators vanish. Along every Puiseux arc of stage-11
solutions with s0 != 0, s0 -> 0, every x' -> 0, arbitrary backgrounds and (h0, g0) -> (h0*, g0*), g0* != 0, (h0*, g0*)
not in Z_D, every term of s0 N_i has strictly lower order than some term of f_i; hence the leading form of G_i at the
arc's weight is that of f_i, for every i.
- M78: Lemma D ... ACCEPTED (proved; the domination computation exact over Q, relative to qexp) (CHECKS_REVIEW,
  verdict 7). M78: the failure set ... The complete list has 2964 curves besides g0 = 0 ... exact, ACCEPTED (as a
  containing list) (verdict 8). Stage 11 (also 9, 10 at (3, 5)). Engines: qexp over Q[h0, g0]
  (swarm/M78/prior/dominance_sym.py, gcds and factors by python-flint). (a): 116358 nonlinear monomials of 87
  conditions, all with an exact dominator; at (3, 5) 116339 of 85 (dominance.py); the referee's own code
  (swarm/M78/review/ref_mydom.py) finds none undominated at (7/3, -5), (4, 1), eight at (1, 4). Z_D lies in 2964
  irreducible curves besides g0 = 0 (the factors of the dominator gcds; complete log regenerable, sha256 in
  swarm/M78/review/ref_reruns.txt) and a finite set of points (not listed). On Z_D: g0 = 2h0 (13 monomials), h0 = 0
  (9), g0 = 4h0 (8), g0 = 8h0 (7), g0 = 6h0 (4), g0 = 3h0, -8h0 (2), g0 = -6h0 (1); not on it: U24's conic, g0 =
  -16h0. Tools: qexp.
- Notes: Consequences (CHECKS_REVIEW verdict 9): in qexp's raw coordinates the generator-level leading systems along L
  with the quadratic and higher terms are the face leading systems at every admissible weight off Z_D, so adding N to
  a leading-system scan changes nothing (I52's method is void), and a raw face cone whose leading system has no torus
  zero excludes escape arcs of that weight. Not shown: the same for X41's reduced rows (S, R2, R3, A, B), where M75's
  classes live (Errors 2). K78.

#### Q3. Crossing with W = 0 [1c24dc9b]: open
Q3 (guide Sec. 7): the crossing of the axis with the symmetry line where W = 0.
- Missing: order >= 6, h(x0) = 0 with M >= 2, g == 0 on the line.
- Notes:
  - Done as Theorem A0 [881d8f5d, proved], Theorem A0^(2) [da8faea6, proved] and Theorem A0^(M), M = 3..5 [f24e9594,
    proved] for zeros of order <= 5 with h(x0) != 0 (in outline).
  - Open finite input: (AX0)(i) [ea4faafd, open]; (AX0_M), M = 3..5 [17156c4e, open].

#### Q4. Pressure [4b61b244]: open
Q4 (guide Sec. 7): a stellarator-symmetric quasisymmetric equilibrium with pressure and an elliptic axis is
axisymmetric.
- Missing: Not covered: W = 0 crossings, C(p_axis) = 0.
- Notes: Reduced to (AX_p) [5120c321, open] (Theorem A_p [190c9e49, proved]).

#### Q5. General case far from symmetry [b4e9106f]: open
Q5 (guide Sec. 7): is there a real stage-10 jet with strain at a point of U?
- Numerical only (referee_round3, cluster addendum to M38). M38 + MS10a (142k runs), MS10u (umbilic starts, 121k),
  MS10w (weaker walls, 110k): no zero; MS10a covers about 40 % of the basin mass; planted isolated zeros with small
  basins (5 of 20) were never hit, so isolated zeros are not excluded; MS10w's lowest values are unconverged near W0 =
  0.
- Notes: Exact at stage 10 so far: M36's two certified real stage-9 jets do not extend (The 6-jets of M36's certified
  real stage-9 jets do not extend to stage 10 (M66) [cdb49a21, proved]); the stage-10 conditions at general axis-type
  jets: Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66)
  [eed8cb38, proved]. The finite input of Theorem G is (AXG'_L) [1da07e86, open].

### Q5: structure of the stage-L conditions at general axis-type jets (behind (AXG'_L), (A*_L))

#### General re-centring identity at axis-type jets (M66) [c437be02]: proved
Let y be a stage-(k+4) jet (k >= 0) at an axis-type point in M36's normal form (B(0) = u(0) = e_z; any second jet, no
symmetry), Phi_j = [Delta(u.grad|grad chi|^2)]_j (M18 Lemma 1), and xi(y) = d_z y + a.y with a in the Lie algebra of
rotations, dilations and the scaling (chi, u) -> (chi/mu, mu u) (for instance the re-centring vector of M32 Lemma 5,
M37 Prop. T). (a) For every monomial x^a y^b z^c with c >= 1: c [Phi_(k+1)(y)]_(a,b,c) = [D
Phi_k(y)[xi(y)]]_(a,b,c-1). (b) Adding a level-(k+4) stream direction s(psi), psi in P_(k+4)(x, y), keeps y a
stage-(k+4) jet and changes Phi_(k+1)(y) by 2 d_y Lap_2 psi, which is free of z and fills all coefficients without z.
Hence y extends to a stage-(k+5) jet after a change of its level-(k+4) stream coordinates iff D Phi_k(y)[xi(y)] = 0,
i.e. iff xi(y), truncated to levels <= k+3, lifts to a Zariski tangent vector of the stage-(k+4) scheme at y.
- General re-centring identity, Proposition R and the first generation: ACCEPTED (proved) (M66 REVIEW, verdict 1);
  Corollary R1: ACCEPTED (proved) (verdict 2). Stage every L >= 4. Hand proof (translation covariance and equivariance
  of Delta(u.grad|grad chi|^2); harmonicity of the top level kills the only extra term) re-derived by the referee; (b)
  is M63 NOTES H1, written for every axis-type second jet. Exact checks: (T) and (E) at random rational polynomial
  pairs (four seeds, negative controls), the first generation with the second jet symbolic at n = 6..9 (engine G1).
- Notes: Generalises Invariant stage 10 is the re-centring condition (M63) [d23b8cb5, proved] to every axis-type jet
  (no symmetry): its proof is the case a = rho. The 7 z-free rows of stage 10 that K28 left open never obstruct.
  Reading (M66 `result.md` Sec. 2.1, 6.4): stage L+1 is the prolongation of stage L along xi, and M37's tangency tower
  (T.2, T.4) with the whole xi is the stage tower (accepted in outline, M66 REVIEW verdict 2).

#### Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66) [eed8cb38]: proved
Let L be 10 or 11, n = L - 2, zeta = x + i y, and y a real stage-(L-1) jet at an axis-type point in M36's normal form
with second jet (P, h, u11, u12, u21) (h = -T); sigma = u11 + i s2 with s2 = (u12 + u21)/2, eta = -P + i h, nu = -i
(sigma + 2 eta), W0 = 4 (h - u12). The level-n directions G(c) = g(Re(c zeta^n)), SH(c) = s(Re(c zeta^n)), SB =
s(x^n), K(c) = kk(Re(c zeta^(n-1))) + stream and the level-(n-1) direction X(c) = g(Re(nu c zeta^(n-1))) - s(Re(sigma
c zeta^(n-1))) + compensation (c complex; M66 `result.md` Sec. 1), completed to the stage-(L-1) jets with the levels
<= L-4 of y, change the coefficients of Phi_(L-4) with z^1, z^2, z^3 by: G(c): 8n(n-1)(n-2) Re(sigma c zeta^(n-3)) z;
SH(c): the same with nu; SB: -(W0/2) n(n-1)(n-2) x^(n-3) z; K(c): -8(n-1)(n-2)(n-3) Re(eta c zeta^(n-4)) z^2 + terms
in z; X(c): (8/3)(n-1)(n-2)(n-3)(n-4) Re(-i sigma eta c zeta^(n-5)) z^3 + terms in z^2 and z; none of them changes a
coefficient with z^c, c >= 4, and G(nu c) - SH(sigma c) changes no coefficient with z. If W0 sigma eta != 0, these
nine directions and the level-(L-1) symbol kernel span all directions of the stage-(L-1) jets with the levels <= L-4
of y, their image on the coefficients of Phi_(L-4) with z has rank 7, and the stage-L conditions on these jets are
(L-4)(L-3)/2 - 7 linear functionals of the z-part of Phi_(L-4) (14 at L = 10). At L = 10, with p_k the coefficient of
z^k and lambda = eta + 2 sigma = lam_r + i lam_i, they are: the six coefficients with z^>=4, Lap_2 p_3 (2), Lap_2 p_2
+ 12 (lam_r d_x + lam_i d_y) p_3 (3), and three on p_1 (M66 `result.md` Sec. 2.5: one with E_C = (eta - sigma)(5 eta +
4 sigma), two with a 3-jet number A0).
- The nine fibre directions, their columns and pivots; the fibre is the symbol kernel plus the nine directions where
  W0 sigma eta != 0: ACCEPTED (exact) (M66 REVIEW, verdict 3); the 14 functionals: ACCEPTED (exact) (verdict 4). Stage
  10, 11 (columns also at 9). Engines: engine G1 (m66lib.py, symbolic); the pooled engine (prior/general_pooled.py);
  M36's jetsys (referee). Columns, invisibility of G(nu c) - SH(sigma c) and the shear law: identities over Q in the
  2-, 3- and 4-jet (G1, L = 9, 10, 11). Span of the nine columns = the pooled engine's image (no named directions) at
  8 rational points; the 11 functionals of the first three kinds and the three on p_1 annihilate the pooled image at 8
  and 4 points (controls fail); at M36's two certified jets the referee's jetsys-based check gives fibre 23 and
  filtration 7, 4, 2, 0. The fibre statement is the referee's count from the stage-(L-1) pivots (REVIEW verdict 3).
  The explicit A0 (a 3-jet polynomial over sigma eta) is G1-only symbolically. Uses: General re-centring identity at
  axis-type jets (M66) [c437be02].
- Notes: The invariant obstruction with complex constants: on half-turn-invariant jets (sigma = i s, eta = i h, W0 =
  2g) it is Fibre directions are triangular in the z-exponent, stages 9-11 (M63) [584ee5f0, proved] and Stage-10
  obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved] (5 of the 14; the other 9 are
  odd). The non-harmonic factors 2(h+2s), 12(h+2s) of the invariant columns are the trace of the shear Z -> Z - 2
  Re(conj(lambda) zeta) (`rounds/R9/IDEAS.md` U7); the third-order term carries 5 eta + 4 sigma (U9). Over R the
  structure changes only on W0 = 0, eta = 0, S = 0 (fibre 10, 11, 9 there; cokernel 14 at the points tested, CLAIM);
  over C also on u11^2 + s2^2 = 0 and P^2 + h^2 = 0 (guards for exact runs). The all-stage general form is a
  conjecture (M66 `result.md` Sec. 2.4).

### Q6-Q9

#### Q6. Exceptional symmetric data [f67de93b]: open
Q6 (guide Sec. 7): exceptional symmetric data (X22, X23, X26).

#### Q7. Finite trigonometric degree >= 3 [7d3c277d]: open
Q7 (guide Sec. 7): finite trigonometric degree >= 3 (M28).

#### Q8. Near-axis closed non-planar curves at third order [4b1dee36]: open
Q8 (guide Sec. 7): near-axis closed non-planar curves at third order (M23, X28, X30, X31).

#### Q9. Cases outside every theorem [06d4c149]: open
Q9 (guide Sec. 7): cases outside every theorem (degenerate axis with u.B = 0, class (c) away from certified seeds,
non-analytic fields, shells without axis).

## Tools and engines (the trust base)

An exact result is exact relative to the exporters, engines and checkers it uses; `swarm/sw facts revoke <id>
--dry-run` lists what a bug in one of them would affect.

### Exporters and engines

- **M25's line system: the part Theorem 1 uses (M71)** [0daabb1d]: proved. Statement 1 of the split: ACCEPTED (proved;
  every computational step an exact symbolic identity in a second engine, with a third check at sample points) (M71
  REVIEW, verdict 11); Proposition L13: ACCEPTED (exact symbolic identity in an independently written engine, with a
  written reduction to it; proved) (verdict 6); the single strain component: re-derived, correct (verdict 12).
- **M25's line system: the rest** [e3024e53]: proved. [proved] Lemma 1, Proposition 2, Lemma 3, Proposition 4,
  Proposition 5: ACCEPTED in outline (exact checks rerun) (referee_round3 M25); Theorem L: ACCEPTED in outline
  (referee_round3 M25). Lemmas S, R and Proposition E (Fact E in full); M25 Prop. 2 (i) for all n: ACCEPTED (proved)
  (M71 REVIEW, verdict 9) (covers: Proposition 2 (i) for all n (the pivot of gamma_(n+4), no conjugate) at every point
  of l with B, k, W != 0). Props. 4 (a) (S1, (E1)), 4 (b), 5 (a)-(c) as identities on the certified (L13) polynomials:
  accepted in outline (exact) (M71 REVIEW, verdict 15) (covers: Proposition 4 (a) (S1, (E1)), 4 (b), Proposition 5
  (a)-(c), up to monomials in k).
- **M25's line system** [7a77245e]: superseded. [proved] Lemma 1, Proposition 2, Lemma 3, Proposition 4, Proposition
  5: ACCEPTED in outline (exact checks rerun) (referee_round3 M25).
- **qexp** [8da8c3b8]: proved. qexp [8da8c3b8]: Fact E. Necessity for every call, Fact E in full for every call:
  ACCEPTED (proved) (M71 REVIEW, verdict 14); Proposition N: ACCEPTED (proved) (verdict 8); Lemmas S, R and
  Proposition E: ACCEPTED (proved) (verdict 9). Exporter cross-check (Sec. 1.3): adequate evidence, CLAIM level
  (referee_round3 M31). qexp's exports behind the exact (AX) facts equal e50's (qexp's c-jet pivot labels), polynomial
  by polynomial up to units: (A1) ACCEPTED (exact, two checkers); Part B ACCEPTED (exact, two checkers), as an
  exporter identity per call (M62 REVIEW, verdicts 1, 4) (covers: the calls QEng(10, sym, sym, sym) (CORE10), (10, 1,
  -2, 3/2) (M43 Prop. 1), (9, sym, sym, 0, n2zero), (9, 0, sym, 0, n2zero), (9, sym, *-16, 0, n2zero) (M31 charts
  A-D2), (10, sym, *-16, 0, n2zero) (M54), (10, sym, sym, 0) and its h0 = 0, g0 = 6 specialisations (X37, M52, M53,
  M57)).
- **M27's engine** [c708dfbd]: open. [CLAIM] the independent (chi, u) model of X29 / M22 agrees on three axis-type
  second jets (referee_round3 M27).
- **CORE10** [73a41666]: proved. [exact] (c) for CORE10: CORE10 log (qexp + M43's elimination): all 18 pivots
  constants times monomials, s6v free; one engine (M46 REVIEW, verdict 9; M49 REVIEW, verdict 7). CORE10 is the second
  engine's core, exactly: e50 with qexp's c-jet pivot labels writes qexp's 55 conditions (54 identical, D[1,1,0] by
  h0), and M50's Singular elimination of them returns CORE10 polynomial by polynomial up to sign (C_14 = (2h0 - g0)
  C_2 merged), with the same 18 pivots. ACCEPTED (exact, two checkers) (M62 REVIEW, verdicts 1-2).
- **e50** [4031ca90]: partial. [exact] e50 is an independently written exporter; its coordinate map is right.
  ACCEPTED, with a caveat on independence (M50 REVIEW, verdict 1) (covers: independence from qexp and the coordinate
  map on l). (A1), (A2) and Part B: e50 with qexp's c-jet pivot labels reproduces qexp's (AX)(i) symbolic export and
  the exports behind the exact (ii-b), (ii-a) facts and M43 Prop. 1 polynomial by polynomial up to units, and M50's
  elimination of the (i) rows returns CORE10 up to sign. ACCEPTED (exact, two checkers) (M62 REVIEW, verdicts 1, 2, 4)
  (covers: agreement with qexp's exports (the calls of M62 REVIEW verdict 4) and with CORE10, with qexp's pivot
  labels). ACCEPTED (exact), as a statement about e50's system (M50 REVIEW, verdict 3) (covers: e50's own elimination,
  on h0 g0 s0 (8h0 - g0) != 0).
- **X29's exporter with M34's driver** [dbdb7d35]: open. Second engine (M35 adapted variables) agrees on slices mod p:
  CLAIM (M55 v7; M53 v3; M59 v1). Trust base of every exact (AX0) result: X29's exporter with M34's driver (one
  engine), python-flint, Singular (M55 v6) (covers: slices).
- **M35's line system with pressure** [992e4afc]: proved. [proved] Proposition 1 (free line functions = vacuum's + two
  profiles): accepted in outline (M35 REVIEW, verdict 2). [proved] Normalised system (S): ACCEPTED (re-derived by
  hand) (M35 REVIEW, verdict 1) (covers: (S)).
- **pcross** [ac5295d1]: proved. [exact] Engine: Cartesian residuals through level 10 (M35 REVIEW; M47 v1: pcross2
  ACCEPTED as a tool).
- **M48's core** [57feea1d]: proved. [exact] ACCEPTED as a construction mod p, M48 REVIEW, verdict 1.
- **M52's split core** [80e146af]: proved. ACCEPTED (exact), as a construction relative to qexp; the charts ACCEPTED
  as a construction mod p: sound for a `[1]`, not for a non-unit (M52 REVIEW, verdicts 1-2).
- **M47's G4 export** [6610a882]: open. the export is validated at CLAIM level at both primes: degree measured (this
  review) and checked off the grid at two points per prime (job logs), as K62 asks (M47 REVIEW, Addendum 2026-11-21,
  G1; design: verdict 10) (primes: 65521, 32009).
- **M41's census engines** [1bc2b0bf]: partial. [exact] What a census point tests: Correct (M41 REVIEW, verdict 1)
  (covers: census.py).
- **M60's weighted F4** [7ec0b7a5]: proved. [proved] Soundness of the Kummer substitution for unit tests: ACCEPTED
  (re-derived) (M60 REVIEW, verdict 1).
- **M40's engine** [388e24d8]: open. [CLAIM] Identifications: ACCEPTED as identifications: exact mod p on one slice in
  two engines, plus one slice over Q (M40 REVIEW, verdict 4) (covers: the identifications q = 2 nr2 (the slice (1, 6,
  0) mod 32003, against M31's engine) and r = -2 ni2 (the 55 real jets of (1, 6, 1), against M32's list)). The 536
  jets of the two engines agree through nr2 = q/2, ni2 = -r/2 ... This also supports the identification ni2 = -r/2,
  which M40 had from one engine only. CLAIM (M63 REVIEW, verdict 9) (covers: the identification of its invariant
  stage-9 points with CORE10's through nr2 = q/2, ni2 = -r/2 (equal minimal polynomials of nr2 + 7 ni2, degree 536) at
  (3, 5, 7) mod 65521, (2, -3, 5) mod 65519, (61513, 34525, 11447) mod 65497, and with M52's chart AN through nr2
  (degree 338) at (1, 6) mod 65521, (1, 7) mod 65519; primes: 65521, 65519, 65497). Second engine JetSys
  (`s12_jetsys.py`, rerun, identical, 184 s): residuals of levels <= 8 below 1e-697, rank A_odd = 332, v_P r_P + v_u
  r_u = 0 to 645 digits with an O(1) control: numerical (2400 bits) (M65 REVIEW, verdict 4); the two models carry the
  same jet to 361 digits (verdict 5) (covers: M56's Q-model of this engine at the real E_T jet over (1, 2.98762817...,
  1.15386001...): the same jet as M36's JetSys at levels <= 8 (645 digits) and as CORE10's certified stage-9 point
  through nr2 = q/2, ni2 = -r/2 (361 digits)). EC9's jets = CORE10's stage-9 jets through nr2 = -e3_3 - 2hs, ni2 =
  -e3_1 (equal characteristic polynomials of nr2 + 7 ni2) at 14 slices: CLAIM (mod p, slices) (M70 REVIEW, verdict 3)
  (covers: the identification of its invariant stage-9 jets (through M70's exact even core EC9) with CORE10's at 14
  slices mod 37, 43, 53, 65521 (534-536 jets each); control: with nr2 = -e3_3 - 2s instead, the polynomials differ at
  (3, 5, 7), (2, -3, 5) mod 65521 and (23, 26, 11) mod 43; primes: 37, 43, 53, 65521). JetSys (mine, 16 jets + 4 over
  h = 0) ... rank C, dim Pi and "v in Pi" agree with N at all 20 jets: the independent engine. CLAIM (mod p, sample
  jets) (M70 REVIEW, verdict 2) (covers: its odd sector at 16 F_p-rational invariant stage-9 jets of 8 slices mod 37,
  43, 53, 65521 and 4 over h = 0 mod 31: the transported jets solve JetSys (qslib.engines.jetsys) at all levels <= 9,
  and rank C, dim Pi and "v in Pi" agree; primes: 31, 37, 43, 53, 65521).
- **X37's chart B** [f54f8dbc]: proved. [exact] Trust base, as for M31's certificates: qexp, the M25/M27 line system,
  and the reduction code (read) (X37 REVIEW, verdict 2); 'M31's qexp and X37's chart-B construction, as read by X37's
  referee' (M53 REVIEW, verdict 2); formulation read (X37 REVIEW, verdict 1).
#### Pivot independence of unit-pivot eliminations (M62) [a4731932]: proved
Pivot independence (M62 Lemmas 1-2). Let R be a localisation of Q[h0, g0, s0] and I the ideal of R[x, c] generated by
finite families F_w of rows (w = 5, ..., L; c = (c_5, ..., c_L)). Suppose a run treats w = 5, ..., L in turn: after
the solutions phi_v in R[x] of the c_v, v < w, are substituted, every row f of F_w equals A_f c_w + b_f with A_f over
R and b_f in R[x]; a block P_w of k_w = dim c_w rows with Delta = det A_P a unit of R is solved for c_w; every other
row becomes a unit of R times Delta b_f - A_f adj(A_P) b_P. Then these outputs generate I ∩ R[x], whatever the blocks
P_w. Likewise, when variables y_1, ..., y_m are eliminated one at a time, each from a row c y + rho with c a unit of R
and rho free of y, every other row h of degree d in y being replaced by a unit times c^d h(y = -rho/c), the rows left
generate the elimination ideal.
- Lemmas 1 and 2, read line by line: ACCEPTED (proved) (M62 REVIEW, verdict 5).
- Notes:
  - Pivot runs met so far: e50's c-jet elimination over Q[h0, g0, s0][1/(h0 g0 s0)] ((H1)-(H3) asserted in the code);
    qexp's over Q[h0, g0, s0][1/g0] (Lemma 2, nothing pending); CORE10's and M50's core eliminations (Lemma 2,
    monomial pivots; M50's after its contents, see M50's own core and CORE10 generate the same ideal (M62) [ec89daa4,
    proved]).
  - Use: two eliminations of the same raw rows with logged unit pivots give the same ideal, so they can be compared at
    the ideal level without sampling (K57).

#### M50's own core and CORE10 generate the same ideal (M62) [ec89daa4]: proved
M50's core (e50 with its own c-jet pivot rows, then M50's Singular elimination swarm/M50/elim_line.py; 19 polynomials,
swarm/M50/runs/elim_sym.core.out, sha256 415b9ca9) and the 19 polynomials of CORE10 generate the same ideal of R[s1v,
s2v, nr2, nr3, ni2], R = Q[h0, g0, s0][1/(h0 g0 s0)]; so do their stage-9 parts (7 and 5 polynomials).
- ACCEPTED (proved, relative to (A1), the code checks of verdict 5, M50 REVIEW v3 and the CORE10 log). It holds over
  R_e as well (referee's addition) (M62 REVIEW, verdict 6). The lane proved it over R[1/(8h0 - g0)] (lemma_pivot.md,
  Corollary). Over R: M50's only non-monomial content, 8h0 - g0 in raw row D[0,3,0] = (8h0 - g0) D[0,0,1], leaves a
  duplicate (referee, `swarm/M62/review/own_d030.py`). Stage 9: pass 10 touches no stage-9 row (referee's pass-9-only
  run). M50's core is git-ignored; it regenerates from git byte-identically (`swarm/M62/review/rerun.sh`). Uses: Pivot
  independence of unit-pivot eliminations (M62) [a4731932]. Tools: CORE10; e50 [partial]; qexp; M62's identity
  checkers.
- Notes: Consequence: OCERT's verifier on M50's own core (M62 prior test T1) checks another generating set of the same
  ideal; the chain of (AX)(i) generic validity [fc3ae9bc, proved] does not need it.

### Certificate checkers

- **M31's SLP checkers** [c7158985]: proved. [exact] python-flint and Singular checkers on A, B, C, D2: all VERIFIED;
  fault injection: both checkers reject (referee_round3 M31).
- **M53's certificate tools** [8f6ac40d]: proved. [exact] The tool (cert_line.py, verify2_sing.py, converters):
  ACCEPTED as a tool (M53 REVIEW, verdict 1). [exact] Tool (result 6): ACCEPTED as a tool (M54 REVIEW, verdict 6)
  (covers: M54's copies). [exact] Both checkers check the full identity including D and rhs, independent of the
  reconstruction; verify2_sing.py shares no code with cert_line.py: ACCEPTED (conditional) (M55 REVIEW, verdict 3;
  condition lifted by the addendum M55-REFCHECK) (covers: M55's copies).
- **M57's certificate tools** [83929bb4]: proved. [exact] Tool (biv_cert.py, recon_biv.py): accepted as a tool (M57
  REVIEW, verdict 5).
- **M59's certificate tools** [a521a1ae]: proved. [exact] Tools: accepted as tools (M59 REVIEW, verdict 8).
- **X38's plane-certificate pipeline** [eb84e467]: proved. [exact] Implementation accepted in outline (X38 REVIEW,
  verdict 4).
#### Plane certificates from line certificates (X38) [72c2e645]: proved
Let k be a field and A(g, s) a matrix over k[g, s] whose entries have g-degree <= a, and e0 a vector over k. Suppose
that at L + a distinct values c_j in k there are polynomial vectors n_j(s) and polynomials d_j(s) with A(c_j, s)
n_j(s) = d_j(s) e0 in k[s], and that the Lagrange interpolants N(g, s), D(g, s) of the pairs (n_j, d_j) at the first L
values (g-degree <= L - 1) take the values (n_j, d_j) at the other a values as well. Then A N = D e0 in k[g, s].
- [proved] From line certificates to a plane certificate: Lemma ACCEPTED (X38 REVIEW, verdict 4).
- Notes: Proof: A N - D e0 has g-degree <= L - 1 + a and L + a roots. The identities must be complete (all coefficient
  rows, untruncated) and the samples scaled by one constant per line. Used by (AX)(i) at stage 11 on the plane h0 = 3
  (X38) [97c10cc1, open] with a = 20, L = 1399 / 1406.

#### Fibre bound for three certificate curves (X38) [91e6b7a5]: proved
Let k be a field, A, B, C in k[g, s] of positive s-degree, M = C + lambda B, and R0 = Res_s(A, B), R1 = Res_s(A, M)
the formal Sylvester resultants, both nonzero, G = gcd(R0, R1). Every common zero of A, B, C over the algebraic
closure of k lies above a root of G. If q in k[g] is irreducible and divides none of the formal s-leading coefficients
of A, B, M, then the gcd of A, B, C mod q in (k[g]/(q))[s] has degree <= v_q(G).
- [proved] Resultant and fibre lemmas: ACCEPTED (X38 REVIEW, verdict 6).
- Notes: Proof: Smith form of the Sylvester matrix over k[g]_(q); without formal degree drops the reduced kernel has
  dimension deg gcd. With v_q(G) = 1, one exhibited common root is the whole fibre (X38's residual: 2317 conic
  points).

- **OCERT's verifiers** [5883af2c]: proved. ACCEPTED (exact; two independently written verifiers; faults injected)
  (M49 REVIEW, verdict 1).
- **M62's identity checkers** [a2adde55]: proved. ACCEPTED as checkers of these identities (exact) (M62 REVIEW,
  verdict 3).

### External tools

- **python-flint** [e6534b44]: open, external tool.
- **Singular** [8940ea6a]: open, external tool.
- **msolve** [cf2727dc]: open, external tool.
- **sympy** [da8923c5]: open, external tool.
