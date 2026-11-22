Generated; do not edit. Source: knowledge/graph/ via `swarm/sw facts render` on 2026-11-22 09:46.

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
- [proved] Theorem 1 at finite stages: ACCEPTED as an implication (X40 REVIEW, verdict 13), on the footing of Theorem
  A, ACCEPTED as an implication (referee_round3 M27), and of M25's line ODEs, accepted in outline (referee_round3
  M25). Tools: M25's line system.
- Notes:
  - Why any finite stage serves (X40 REVIEW verdict 13): (AX) enters Theorem A's proof once, on the jets of the given
    analytic solution at the crossing; T = D = 0 hold identically near it (M25 Lemma 1, Prop. 2), so these jets
    satisfy the conditions of every nominal stage, and each part may be taken at its own stage, per parameter point.
    The analytic version (every real-analytic germ at an axis-type point with B, F', W != 0 has s = s' = U = U' = 0)
    suffices as well; analytic (i) alone does not.
  - Supersedes Theorem 1 at stage 10 [80cae07b, superseded] (its case: every part at stage 10).
  - Only real parameters with a definite flux Hessian at the crossing occur: Scope of (AX) in Theorem 1: the elliptic
    region D_ell (M65) [6394de0d, proved].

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
  (M65 REVIEW, verdict 1); its conclusion is Theorem 1 with a restricted hypothesis, on Theorem 1's footing: M25's
  line system, accepted in outline: proved in outline overall (X40 REVIEW, verdict 13). The scope argument itself is
  ACCEPTED; the grade is that of Theorem 1's footing, as for Theorem 1 and Theorems A0. Read against M24 Sec. 5
  (hypotheses, Lemma N (a), "instances used": Q = diag(h - t, r - h)), M27 Theorem A (proof l. 170-181, Remark 1), X39
  REVIEW verdict 14 (the Hessian), X40 REVIEW verdicts 11, 13; case table checked row by row. Uses: Theorem 1
  [c288533e].
- Notes: The restriction decides no open case: every open special locus of (i) (h0 = 0, h = s, 2h + s = 0, 4h + 5g =
  0, g = 2h, 5h + 4s = 0, h + 2s = 0, the lines (1, -2, t), M60's lines) meets D_ell in an open piece (M65 `scope.md`
  Sec. 3). It removes the hyperbolic region and v = 0, where (AX)(i) [73f54d5f, partial] has its one exact point (1,
  -2, 3/2). D_ell is the domain for real or certified-numerical methods.

#### Theorem 1 at stage 10 [80cae07b]: superseded
Vacuum, stellarator-symmetric, nested tori, elliptic axis: (AX) -> no QS field (the witness is Killing).
- Assumes: (AX) [1ca0e753, partial].
- Superseded by: Theorem 1 [c288533e, proved]
- proved in outline: Lemma F ACCEPTED, Theorem A ACCEPTED as an implication (referee_round3 M27); its input, M25's
  line ODEs, accepted in outline (referee_round3 M25). Tools: M25's line system.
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
- [accepted in outline] proved in outline: A0, A0^(M) ACCEPTED as implications (referee_round3 M34) on M27's footing
  (M25 in outline). M34 states stage 9, where (AX0) fails; same proof. Uses: Theorem 1 [c288533e]. Tools: M25's line
  system.

#### Theorem A0^(2) [da8faea6]: proved as an implication from (AX0_2)
Vacuum, stellarator-symmetric, W has a zero of order 2 on the symmetry line at its crossing with the axis, h(x0) != 0:
(AX0_2) -> as Theorem B there (no QS field).
- Assumes: (AX0_2) [946b76e8, proved]. Every hypothesis is proved: needs no further finite input.
- [accepted in outline] proved in outline: A0, A0^(M) ACCEPTED as implications (referee_round3 M34) on M27's footing
  (M25 in outline). The case M = 2 of M34's Theorem A0^(M). Uses: Theorem 1 [c288533e]. Tools: M25's line system.

#### Theorem A0^(M), M = 3..5 [f24e9594]: proved as an implication from (AX0_M), M = 3..5
Vacuum, stellarator-symmetric, W has a zero of order M, 3 <= M <= 5, on the symmetry line at its crossing with the
axis, h(x0) != 0: (AX0_M) -> as Theorem B there (no QS field).
- Assumes: (AX0_M), M = 3..5 [17156c4e, open].
- [accepted in outline] proved in outline: A0, A0^(M) ACCEPTED as implications (referee_round3 M34) on M27's footing
  (M25 in outline). The cases M = 3..5 of M34's Theorem A0^(M). Uses: Theorem 1 [c288533e]. Tools: M25's line system.

#### Theorem A_p (stellarator-symmetric MHS with pressure) [190c9e49]: proved as an implication from (AX_p)
Stellarator-symmetric MHS with pressure: C(p) != 0, elliptic axis (definite transverse Hessian of p), (AX_p) ->
axisymmetric.
- Assumes: (AX_p) [5120c321, open].
- [proved] ACCEPTED as an implication (M35 REVIEW, verdict 6); Lemma F_p ACCEPTED (v5); in outline: the pressure line
  system, M35 Prop. 1 (v2), and M26's pressure section (referee_round3 M26). Tools: M35's line system with pressure.

#### Theorem G (general vacuum) [6493f896]: proved as an implication from (AXG'_L)
General vacuum: (AXG'_L) for some L; normalised C^2 witness; closed axis with W not identically 0 -> S_u = 0 on the
axis, the axis is a round circle and Hess_perp psi is indefinite where W != 0; no closed elliptic axis.
- Assumes: (AXG'_L) [1da07e86, open].
- [proved] ACCEPTED as an implication (referee_round3 M32).

#### Theorem G* (general vacuum, closed axes) [d9e8e3c6]: proved as an implication from (A*_L)
General vacuum, closed axes: (A*_L) for some L -> the conclusion of Theorem G for closed axes. (A*_L) follows from
(AXG_L), not from (AXG'_L), and contains (AX)(i) at stage L.
- Assumes: (A*_L) [2a32ce71, open].
- [proved] ACCEPTED as an implication (referee_round3 M37; M37 result.md l. 22 overstates).
- Notes: With a weight odd under the half-turn (M37 G*.1, w = exp(a x~), x~ = (P + s1)/kappa) the same proof needs
  instead (A^a_L): no real stage-L jet with W(0) != 0, S(0) != 0 and A + a x~' E = 0; on invariant jets A + a x~' E =
  2 a g s^3, so no invariant jet is in its scope and (AX)(i) is not needed (referee_round3 M37 (c); M66 `result.md`
  Sec. 6.3, REVIEW verdict 12, ACCEPTED as an implication there; not a separate fact).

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
  equals e50's exactly (M62 REVIEW, verdict 4). Tools: qexp [partial]; M25's line system; M31's SLP checkers. Checked
  by: e50 [4031ca90, partial].

##### (AX)(ii-b) on 16 h0 + g0 = 0 (M54) [1af6196b]: proved
(AX)(ii-b) at stage 10 on the line g0 = -16 h0 with h0 != 0 complex: if s0 = 0 and n2 = 0, every stage-10 jet has s1 =
0 and nr3 = ni3 = 0.
- M54, ACCEPTED (exact, computer-assisted) (M54 REVIEW, verdicts 1-3). Engines: reduction SLP, two certificates over
  Q[h0], flint + Singular. Exporter link: the export it reads equals e50's exactly (M62 REVIEW, verdict 4). Tools:
  qexp [partial]; M25's line system; M31's SLP checkers; M53's certificate tools. Checked by: e50 [4031ca90, partial].

### (AX)(ii-a) (stage 10; (h0, g0), g0 != 0)

#### (AX)(ii-a) second target [dc3f3ff7]: proved
(AX)(ii-a), second target, at stage 10 for all complex (h0, g0) with g0 != 0: every invariant vacuum stage-10 jet (k0
= 1, s0 = 0) with nr2 = 0 has ni2 = 0 (nr2 = 0 => ni2 = 0).
- Part of: (AX) [1ca0e753, partial]
- Exact over Q, all of it: M57 Theorem 2, ACCEPTED (exact, computer-assisted) (M57 REVIEW, verdict 4). Three chart-B
  certificates over Z[h0, g0] and Lemma C (v1, v3); h0 = 0 by (AX)(ii-a) second target on h0 = 0 (X37) [ec334c80,
  proved]; 16 h0 + g0 = 0 by the stage-5 row. Exporter link: the export it reads equals e50's exactly (M62 REVIEW,
  verdict 4). Tools: X37's chart B; qexp [partial]; M25's line system; M57's certificate tools. Checked by: e50
  [4031ca90, partial].
- CLAIM; M40 v6 and its Errors 1. Covers: all 8 lines tested. Primes: two primes. Independent engine (M40): the chart
  nr2 = 0, ni2 != 0 is empty at stage 10 on all 8 lines tested. Tools: M40's engine [open].
- Missing: none

##### (AX)(ii-a) second target on h0 = 0 (X37) [ec334c80]: proved
(AX)(ii-a), second target, on h0 = 0 (k0 = 1, s0 = 0, g0 != 0, stage <= 10): nr2 = 0 implies ni2 = 0 over every field
of characteristic 0.
- [exact] X37's certificate (ACCEPTED, X37 v2). Exporter link: the export it reads equals e50's exactly (M62 REVIEW,
  verdict 4). Tools: X37's chart B; qexp [partial]; M25's line system. Checked by: e50 [4031ca90, partial].

##### (AX)(ii-a) second target off D'_1 = 0 (M57 Theorem 1) [8906f171]: proved
(AX)(ii-a), second target, at stage 10 off an irreducible curve D'_1 = 0 of degree 161: chart B is empty where h0 g0
(16 h0 + g0) D'_1 != 0.
- [exact | ACCEPTED] One certificate (M57 Theorem 1; M57 REVIEW, verdict 2). Exporter link: the export it reads equals
  e50's exactly (M62 REVIEW, verdict 4). Tools: X37's chart B; qexp [partial]; M25's line system; M57's certificate
  tools. Checked by: e50 [4031ca90, partial].

##### (AX)(ii-a) second target on g0 = 6 (M53 Theorem 1) [3fa6c8e6]: proved
(AX)(ii-a), second target, on the line g0 = 6 at stage 10: for every complex h0, nr2 = 0 implies ni2 = 0.
- M53's g0 = 6, ACCEPTED (exact, computer-assisted) (M53 v2). Exporter link: the export it reads equals e50's exactly
  (M62 REVIEW, verdict 4). Uses: (AX)(ii-a) second target on h0 = 0 (X37) [ec334c80]. Tools: X37's chart B; qexp
  [partial]; M53's certificate tools. Checked by: e50 [4031ca90, partial].
- Notes: Subsumed by M57 Theorem 2 ((AX)(ii-a) second target [dc3f3ff7, proved]).

#### (AX)(ii-a) on g0 = -8 h0 at stage 9 (X37, conditional) [11bdaf28]: proved
On g0 = -8 h0 != 0 (k0 = 1, s0 = 0) at stage 9: nr2 = nr3 = 0 => ni2 = 0 (characteristic 0).
- [exact] ACCEPTED as a conditional, X37 v3.

#### (AX)(ii-a) second target fails at stage 9 (M40) [d5eeb6cf]: open
At stage 9 the chart nr2 = 0, ni2 != 0 of (AX)(ii-a) is non-empty on 6 lines, at points of a curve E_q.
- CLAIM; M40 v6 and its Errors 1. Primes: two primes. Engines: M40's independent engine. Tools: M40's engine [open].

#### (AX)(ii-a) first target [f55883cb]: open
(AX)(ii-a), first target, at stage 10 for all (h0, g0) with g0 != 0: no jet with s0 = 0 and nr2 != 0.
- Part of: (AX) [1ca0e753, partial]
- CLAIM (M41 v2). Covers: every point of F_p^2 with g0 != 0, at the 25 primes 37-157 (census: nr2, ni2 in the
  radical). Tools: M41's census engines [partial]; qexp [partial].
- CLAIM (M41 v3). Covers: every point of the lines h0 = 0, 16h0 + g0 = 0, g0 = h0, g0 = 3h0 at the 32 primes 211-397
  (the same census). Tools: M41's census engines [partial]; qexp [partial].
- CLAIM (referee_round3 M31, M27). Covers: slices: 79 rational (65521, char 0; M31); 21 (M27). Tools: qexp [partial];
  M27's engine [open].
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
- Missing: mod p: the chart L != 0 on the plane (b9112a7a); over Q.
- Notes: Split by M52 into the charts L = 0 ((AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L = 0 [ae723db4,
  open]) and L != 0 ((AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a, open]), which cover the
  region (M52 REVIEW verdict 2). Coverage of the whole first target: M52 REVIEW verdict 14.

###### (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L = 0 [ae723db4]: open
(AX)(ii-a), first target, at stage 10 on the region h0 g0 (8 h0 + g0) != 0 and the chart L = 0, where L = 64 h0^3 nr2
- 36 h0^2 g0 nr2 - 3 h0 g0^2 nr2 - h0 g0 s1 - 96 h0 nr2^2 - 8 g0 nr2^2 - 4 h0 nr2 (the non-unit factor of the
a3-coefficient of row c4 of M52's core): no jet with s0 = 0, nr2 != 0 and L = 0.
- CLAIM (two primes), checked: plane chart B `[1]` at 65521 and 65519 (M52 REVIEW, verdict 6). Primes: 65521, 65519.
  Engines: qexp + M52's split core; msolve 0.11 -l 44. 5 h 24 and 8 h 04, 84 GB; inputs regenerated byte-identical;
  the restrictions to h0 = 1 and g0 = 6 decided locally; pcross agrees at four F_65521-points of the curve over which
  chart B's stage-9 rows have jets. Tools: qexp [partial]; M52's split core. Checked by: pcross [ac5295d1, proved].
  Requests: M52/IIA10.
- Missing: over Q
- Notes: Chart L != 0: (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a, open]. At stage 9 the
  chart L = 0 has jets over a curve of degree at least 1124 (K7).

###### (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a]: open
(AX)(ii-a), first target, at stage 10 on the region h0 g0 (8 h0 + g0) != 0 and the chart L != 0, where L = 64 h0^3 nr2
- 36 h0^2 g0 nr2 - 3 h0 g0^2 nr2 - h0 g0 s1 - 96 h0 nr2^2 - 8 g0 nr2^2 - 4 h0 nr2 (the non-unit factor of the
a3-coefficient of row c4 of M52's core): no jet with s0 = 0, nr2 != 0 and L != 0.
- CLAIM at points (M52 REVIEW, verdict 8). Covers: the points (3, 5), (1234, 40000), (-7, 3), (3, 6), (12345, 6),
  (777, 6) mod 65521. Tools: qexp [partial]; M52's split core. Checked by: pcross [ac5295d1, proved].
- Missing: the plane mod two primes: chart AN gave no answer at 65521 (M52/IIA10: msolve's 84000 s cap, 75 GB, F4
  degree 17) and was cancelled at 65519; the plane in a weighted order: M61/IIA10W (lane M61, not refereed); over Q
- Notes: On the line h0 = 1: (AX)(ii-a) first target on h0 = 1 [621bd608, open]. No answer: M52/IIA10, plane chart AN
  at 65521 (M52 REVIEW verdict 9). Weighted F4 on chart AN: `rounds/R10/IDEAS.md` I12 (lane M61). The function-field
  route (`rounds/R9/IDEAS.md` I11) was set aside by M61's prior-art check: t-degree >= about 675 on a generic line.

##### (AX)(ii-a) first target on h0 = 1 [621bd608]: open
(AX)(ii-a), first target, at stage 10 on the line h0 = 1: no jet with s0 = 0 and nr2 != 0.
- CLAIM (two primes), checked: chart AN `[1]` (cluster) and chart B `[1]` (local) on h0 = 1 at 65521 and 65519 (M52
  REVIEW, verdict 7). Covers: g0 (g0 + 8) != 0; the point (1, -8) lies on 8h0 + g0 = 0 (c4655d1a: 65521, 32009 and
  65519). Primes: 65521, 65519. Engines: qexp + M52's split core; msolve (chart B also Singular). chart AN 629 s and
  796 s, 8.6 GB; chart B 14-35 s locally; pcross unit at three points of the line. Tools: qexp [partial]; M52's split
  core. Checked by: pcross [ac5295d1, proved]; Singular [8940ea6a, open]. Requests: M52/IIA10.
- Missing: over Q.

##### (AX)(ii-a) first target on h0 = 0 [dc3541db]: open
(AX)(ii-a), first target, at stage 10 on h0 = 0: no jet with s0 = 0 and nr2 != 0.
- CLAIM (three primes): stage-9 eliminant appended, stage 10 `[1]` by two engines sharing it; its F_p-roots equal the
  census hits at 229 and 251, and its degree is 1316 at six primes (M52 REVIEW, verdict 12 and Addendum 2026-11-21,
  A2-A3); the second engine's helper u2g0.py: Correct (A7). Primes: 65521, 32003, 65519. over the closure: chart u =
  g0^2, stage-9 eliminant of degree 1316 in u appended, stage 10 `[1]`; the two engines of CEN3 share the eliminant.
  Completeness: e's F_p-roots = CEN4's stage-9 hits at 229 and 251, none at 223 (control). Tools: M41's census engines
  [partial]; qexp [partial]. Checked by: pcross [ac5295d1, proved]. Requests: M41/CEN3, M41/CEN3c, M41/CEN3q.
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
  qexp [partial].
- Missing: AXP2b's outputs in git (M52 REVIEW, Open ends 3); over Q.

#### (AX)(ii-a) on h0 = 0 fails at stage 9 at finitely many g0 [b99154b5]: open
On h0 = 0, (AX)(ii-a) at stage 9 fails at finitely many g0; all these points are unit at stage 10.
- [CLAIM] Stage 9 fails at finitely many g0 (hits at 8 of the 15 primes 211-283), all unit at stage 10 (K7; M41 v5:
  accepted as calibration, each point mod p). Tools: M41's census engines [partial]; qexp [partial].
- CLAIM (three primes): on h0 = 0 the stage-9 exceptional g0 are the roots of the eliminant of degree 1316 in u = g0^2
  (at most 2632 values), checked against the census at 229 and 251, and stage 10 is unit on all of them (M52 REVIEW,
  verdict 12 and Addendum 2026-11-21, A5). Primes: 65521, 32003, 65519 (the eliminant alone also at 229, 251, 223). at
  65521 its F_p-roots +-26364 are census hits, unit at stage 10 (verdict 12); none at 32003 and 65519. Tools: M41's
  census engines [partial]; qexp [partial]. Requests: M41/CEN3, M41/CEN3c, M41/CEN3q.

### (AX)(i) (no jet with s0 != 0; (h0, g0, s0); stage 10 unless the title says otherwise)

#### (AX)(i) [73f54d5f]: partial
(AX)(i) at stage 10 for all (h0, g0, s0) with g0 != 0: no jet with s0 != 0.
- Part of: (AX) [1ca0e753, partial]
- [exact] X29's model (ACCEPTED, referee_round3 X29). Covers: one point (1, -2, 3/2), exact over Q. Tools: X29's
  exporter with M34's driver [open].
- M31's model (M43 Prop. 1; ACCEPTED (exact), M43 v1). Covers: one point (1, -2, 3/2), exact over Q. Exporter link:
  the export it reads equals e50's exactly (M62 REVIEW, verdict 4). Tools: qexp [partial]; M25's line system. Checked
  by: e50 [4031ca90, partial].
- CLAIM (M41 v4). Covers: every point of F_p^3 with g0 s0 != 0, primes 31-73 (census; h0 = 0, s0 = -2h0 included).
  Tools: M41's census engines [partial]; qexp [partial].
- CLAIM (referee_round3 M27). Covers: 34 slices. Engines: M25, M27. Tools: M25's line system; M27's engine [open].
- Missing: (i) on D_ell = {g0 s0 != 0, g0 (g0 - 4h0 + 4s0) > 0}, which Theorem 1 needs (Scope of (AX) in Theorem 1:
  the elliptic region D_ell (M65) [6394de0d, proved]); all real parameters for Theorem A; Z explicit; over Q.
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

##### (AX)(i) generic validity [fc3ae9bc]: proved
(AX)(i) at stage 10 holds for all complex (h0, g0, s0) off a proper Zariski-closed Z in A^3 defined over Q (Z contains
h0 g0 s0 = 0; not explicit).
- [exact] computer-assisted, relative to qexp and CORE10. ACCEPTED, given (c) (M49 REVIEW, verdict 4); M50's referee
  drops "given (c)": (c) on two engines (M50 v3, v5). Chain, each ACCEPTED: M42 Lemma 1, M43 Lemma 2 (conditionals,
  (a) exact); M46 Lemma E, Theorems 1, 2; OCERT for (O) at O* (exact, two verifiers); L(O*(p0)) = 17 (M42 v1; M43 v2;
  M46 v2, v7, v9; M49 v1-2). Tools: qexp [partial]; CORE10; OCERT's verifiers; M25's line system. Checked by: e50
  [4031ca90, partial].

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
- Missing: open (AXh0; M51's h0 = 0 core: degree-12 wall at 3 GB).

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
  census, slices) stay in (AX)(i) [73f54d5f, partial] and its parts; they imply this statement there.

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
  plane-certificate pipeline; qexp [partial]; M60's weighted F4. Checked by: e50 [4031ca90, partial]; CORE10
  [73a41666, proved]; Singular [8940ea6a, open]. Requests: X38/plane_closure.
- Missing: a second exporter on the conic and the certificates; over Q; stage 10 on this plane; other planes
- Notes: Cross-checks (X38 REVIEW verdicts 5, 7, 9, 12): the six curves agree with line certificates on four lines;
  the residual re-derived by independent code; the conic input regenerated and rebuilt independently, its run
  reproduced at 2147483647; e50 and CORE10 give `[1]` at stage 10 at eight conic points (own writer). A stage-11
  statement, so not a part of the stage-10 (AX)(i) [73f54d5f, partial]; it serves Theorem 1 as a part of (AX)(i) at
  finite stages [f785685f, partial], through Theorem 1 [c288533e, proved] (X40 REVIEW verdict 13).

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
  harmless (M37 T.2; M66 Prop. Z, REVIEW verdict 13). Near every invariant stage-9 jet with h g s != 0 that does not
  extend to stage 10, (AXG'_10) holds, not uniformly: Stage-10 extension is relatively closed near the invariant
  family (M66) [1be56361, proved]. Stage-10 structure there: Stage-10 obstruction at general axis-type jets: nine
  directions, complex pivots, 14 functionals (M66) [eed8cb38, proved].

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
- Notes: Contains (AX)(i) (A = 0 on invariant jets, referee_round3 M37 (a)); the odd-weight variant (A^a_L) does not:
  note at Theorem G* [d9e8e3c6, proved].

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

## Open questions (guide Sec. 7 numbering)

### Q2. Proof of (AX)

#### Q2. Proof of (AX) [8fed9423]: open
Q2 (guide Sec. 7): a proof of (AX) [1ca0e753, partial] at stage 10 for all parameters.
- Notes: State: (AX) [1ca0e753, partial] and its parts. Theorem 1 [c288533e, proved] needs only (AX) at finite stages
  [71997388, partial] (each part at some finite stage per parameter point; stage-10 results count there), and only on
  the real parameters of Scope of (AX) in Theorem 1: the elliptic region D_ell (M65) [6394de0d, proved]. Structure of
  the conditions: `swarm/sw facts render --group "Q2 invariant"`.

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
  (M56) [773c608c, proved]).

#### (R) fails at exceptional parameters [c9108d5f]: open
(R) fails at exceptional parameters (E_q for (ii-a), two primes; (1, 3, 39) mod 53 for (i)), where stage 10 still
holds (K7).
- CLAIM; M40 v6, v8. Stage 9 (stage 10 holds there). No all-parameter route. Tools: M40's engine [open].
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
  changes sign near h = 0.45 (numerical, M65 REVIEW verdict 7).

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
  The quadruple core[5], core[6], core[8], core[9] (span F1..F4) has no common zero on the cover at p = 29-47
  (exhaustive census, 331 032 points; the two triples: 12 isolated hits; CLAIM, M67's prior-art check, unrefereed:
  `swarm/M67/PRIOR_ART.md`, `rounds/R9/IDEAS.md` I24). A further row (core[9]) has a real zero over D_ell by a parity
  argument (M65 REVIEW verdict 3, CLAIM).

#### The h0 = s0 escape goes to the cusp z5 (M46 Prop. 5) [322e3b60]: proved
For generic (h0, g0), the h0 = s0 escape of the stage-9 core goes to the cusp z5; stage 10 has no escaping branch at
that order.
- [proved] M46 Prop. 5; ACCEPTED, M46 v10. Tools: CORE10.

#### E_10 of (AX)(i), (ii-a) has no component over Q (M41) [ca81d136]: open
E_10 of (AX)(i) and of (AX)(ii-a) has no component defined over Q.
- E_10 of (i), (ii-a): no F_p-point at any tested prime (M41, CLAIM). Covers: no F_p-point at any tested prime
  (censuses). The censuses: (AX)(ii-a) first target [f55883cb, open], (AX)(i) [73f54d5f, partial]. Tools: M41's census
  engines [partial]; qexp [partial].
- Heuristic (M41 v7). One generic Galois orbit missed with probability ~4e-6 ((ii-a)), ~0.4 % ((i)); orbits with a
  rarely-fixing Galois action not excluded.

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
  (M64) [d3987f71]. Tools: M25's line system.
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
  div u = -D are M25 Lemma 1 (b). Tools: qexp [partial].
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
  proportionality (chk_flint.py), Singular on e50's exports. Tools: qexp [partial]; e50 [partial].
- U6 and the redundant rows: ACCEPTED (proved; exact checks) (M64 REVIEW, verdict 5). Covers: qexp's exports (its
  c-jet pivot rows T[1,0,1], T[0,2,1] make the partners vanish), all parameters. The degree-1 and degree-2 parts of
  the syzygy of T and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71, proved],
  re-derived by the referee: on qexp's rows before normalisation D[1,1,0] = h0 D[0,0,1] and 12 D[0,3,0] = -(8h0 - g0)
  D[0,0,1] for all parameters (normalisation turns -(8h0 - g0)/12 into 8h0 - g0); u6.py checks both on the symbolic
  rows. Uses: T and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71]. Tools: qexp
  [partial].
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
  by 3) rejected. Tools: qexp [partial]. Checked by: e50 [4031ca90, partial].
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
  qexp [partial].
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
  obstruction at invariant crossing jets: five functionals (M63) [f306189d]. Tools: M52's split core; qexp [partial].
  Checked by: e50 [4031ca90, partial].
- Notes:
  - l_i, Omega: Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]. The k-span
    of a row set depends on the generating set: CORE10 holds a fifth functional F5 + c Omega F3 other than F5, and the
    two spans together have dimension 6.
  - core[8] = c [x z^5] Phi_6 and core[5] = c [x y z^4] Phi_6 on V9. M52's non-unit factor N17 (the a6v-coefficient of
    row c17) is Omega_0 times a factor in (h0, g0), modulo the stage-5 condition, off 8h0 + g0 = 0 (in chart AN's
    rescaled form Omega_0 / nr2): the coefficient with which the level-7 fibre direction enters the z^1 rows at s = 0
    (`rounds/R9/IDEAS.md` U3; M64 REVIEW, verdict 8). M52's chart rows themselves are not constant combinations of the
    five functionals (its pivots depend on nr2, s1v).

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

- **M25's line system** [7a77245e]: proved. [proved] Lemma 1, Proposition 2, Lemma 3, Proposition 4, Proposition 5:
  ACCEPTED in outline (exact checks rerun) (referee_round3 M25).
- **qexp** [8da8c3b8]: partial. [proved | accepted in outline] Fact E in outline (referee_round3 M31) (covers: Fact
  E). Exporter cross-check (Sec. 1.3): adequate evidence, CLAIM level (referee_round3 M31). qexp's exports behind the
  exact (AX) facts equal e50's (qexp's c-jet pivot labels), polynomial by polynomial up to units: (A1) ACCEPTED
  (exact, two checkers); Part B ACCEPTED (exact, two checkers), as an exporter identity per call (M62 REVIEW, verdicts
  1, 4) (covers: the calls QEng(10, sym, sym, sym) (CORE10), (10, 1, -2, 3/2) (M43 Prop. 1), (9, sym, sym, 0, n2zero),
  (9, 0, sym, 0, n2zero), (9, sym, *-16, 0, n2zero) (M31 charts A-D2), (10, sym, *-16, 0, n2zero) (M54), (10, sym,
  sym, 0) and its h0 = 0, g0 = 6 specialisations (X37, M52, M53, M57)).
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
  through nr2 = q/2, ni2 = -r/2 (361 digits)).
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
  independence of unit-pivot eliminations (M62) [a4731932]. Tools: CORE10; e50 [partial]; qexp [partial]; M62's
  identity checkers.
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
