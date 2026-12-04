Generated; do not edit. Source: knowledge/graph/ via `swarm/sw facts render` on 2026-12-03 21:19.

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
  - Regularity (X53 REVIEW, verdict 4): a C^1 normalised witness suffices (W != 0 on the axis makes u analytic near
    it), and definiteness of the transverse Hessian at one point of the axis suffices (the B-flow carries it along the
    axis by congruence).
  - Without (AX) the conclusion is (N_sigma): (N) for stellarator-symmetric fields [7f470209, partial], proved on the
    classes listed there (M126, X60).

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
  pi (iota - N/M)/(kappa L))^2 (S1, M32) [5cedd853, proved]. On v = 0, (i) at stage 10 holds on a dense open subset
  ((AX)(i) at stage 10 at three points and on dense open subsets of two planes and a line (M119) [f8db61a8, proved])
  and on the rays of (1, -2, 3/2) and (1, 1, 3/4) ((AX)(i) at stage 10 on eight lines through the origin (M123)
  [5be0037f, proved]); at stage 17 on the line (0, 2s, -s/2) ((AX)(i) at stage 17 on three lines (M120) [84837dc3,
  proved]). (i) at stage 10 on v = 0 off h0 g0 s0 = 0, mod two primes: (AX)(i) at stage 10 on nine planes through the
  origin, mod two primes (M123) [997e8979, open]. The line h0 = 0 of v = 0, (0, -4u, u), belongs to (AX)(i) on the
  guard locus h0 = 0 [344bb284, partial].

#### Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700]: proved as an implication from (AX)(ii-a) first target at finite stages, (AX)(ii-a) second target, (AX)(ii-b)
Let (chi, u) satisfy the hypotheses of Theorem 1 [c288533e, proved] and let (h0, g0, s0) be the normal-form data (M27
Sec. 3, M40 Sec. 0) of its jets at a crossing x0 of a symmetry line with the axis. (a) If s0 != 0, then (h0, g0, s0)
lies in pi(E_T(R)) and in D_ell, where E_T(R) is the set of real jets of E_T (Support of (AX)(i) at stage 10 is E_T
(M40 Theorem 2) [dd5bb762, proved]) and pi the projection to (h, g, s); no (AX) input is used. (b) If s0 = 0, then g0
(g0 - 4h0) > 0 and, by (AX)(ii-a) second target [dc3f3ff7, proved] and (AX)(ii-b) [cefabb8d, proved], nr2 != 0 at x0:
the (AX)(ii-a) first target [f55883cb, open] fails at (h0, g0) at every stage. Hence no such field has, at some
crossing, s0 != 0 and data outside pi(E_T(R)); and, given the first target at some finite stage at every real (h0, g0)
with g0 (g0 - 4h0) > 0, no such field has, at some crossing, data outside pi(E_T(R)).
- Assumes: (AX)(ii-a) first target at finite stages [97361f4f, proved]; (AX)(ii-a) second target [dc3f3ff7, proved];
  (AX)(ii-b) [cefabb8d, proved]. Every hypothesis is proved: needs no further finite input.
- Theorem C (a), (b) and Corollary C ... ACCEPTED (proved; a composition of ACCEPTED statements, each pointer read
  against its file), as an implication from the (ii-a) first target for the case s0 = 0; (a) and the unconditional
  half of the corollary use no (AX) input (container theorem, second reading, SR1). From STRATEGY_i.md Route A;
  statement and proof by pointers by the first referee (verdict 1: its author's grade). Second reading by another
  referee, who wrote neither (SR1): every step read against its file, the normal forms of M40 and M27 compared entry
  by entry. Steps: M24 Steps 0-1 (the jets of the solution), M40 Theorem 2 on the stage-10 jet at x0 (v(y) in Pi(y),
  real), M65 (F1) (D_ell); (b) by M27 Remark 3, Lemma F, M22 Prop. 2 and Cor. 3, Lemma K. Uses only the (chi, u) jet
  in (a) and only the line-system jets in (b): no dictionary between them beyond M25 Lemma 3's for (h, g, s). Footing:
  that of Theorem 1 (M71 v12), with only the necessity direction of M25's line system (Lemma 1, Fact E's necessity).
  Nothing from M40's engine, 13abce5a or a CLAIM is used. Uses: Theorem 1 [c288533e]; Scope of (AX) in Theorem 1: the
  elliptic region D_ell (M65) [6394de0d]; Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762].
- Notes:
  - All assumptions proved (round 15: (AX)(ii-a) first target at finite stages [97361f4f, proved] by (AX)(ii-a) first
    target at stage 17 on the whole plane (M120 part (b)) [7be14893, proved]). Unconditionally, no field as in Theorem
    1 has, at any crossing, data outside pi(E_T(R)) (cap D_ell); in particular s0 != 0 at every crossing (M120 REVIEW,
    Addendum 2026-12-03, What it means 1). The only finite input of Theorem 1 without an exact proof is (AX)(i), and
    only on pi(E_T(R)) cap D_ell.
  - Not new mathematics (M40 Sec. 5; M70 REVIEW verdict 4); new as the form of Theorem 1: (AX)(i) is not needed for
    fields whose data at one crossing have s0 != 0 and avoid pi(E_T(R)); the only open input left was the (ii-a) first
    target, for s0 = 0 (proved in round 15, bullet above). It decides no point of D_ell. The field is excluded as soon
    as one crossing avoids the set.
  - With (AX)(i) generic validity [fc3ae9bc, proved] the data of a field with s0 != 0 lie in pi(E_T(R)) cap Z(R) cap
    D_ell, of dimension <= 2 (exact, computer-assisted; container theorem verdict 2). Without the first target, s0 = 0
    forces (h0, g0) into pi(E_A(R)) (Remark C2): Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R)) x
    {0}) [4fdfb117, proved], with no open input. E_A is not computed.
  - The set: semialgebraic and Q-definable; explicit as a projection with a membership test at each rational point,
    not as a zero set in (h, g, s) (no equation known; 29d8475f, 902f1626); closedness open; dimension >= 1 (an arc
    through each certified real point over h = 1, E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81)
    [9afce359, proved]), <= 1 CLAIM, <= 2 for pi(E_T(R)) itself open. `rounds/R10/container_theorem.md` Sec. 3.
  - Stage 10 on the set: every certified real jet of E_T tested is excluded (Stage 10 excludes the 1464 certified real
    E_T jets over h = 1 (M81) [b439afee, proved], with the arc points in its note): they are not the stage-9 part of
    any field's crossing jet. A sample of E_T(R), not a decision; the arcs between them are numerical.
  - The first target at some finite stage at every real (h0, g0) with g0 (g0 - 4h0) > 0: (AX)(ii-a) first target at
    finite stages [97361f4f, proved].

#### Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R)) x {0}) [4fdfb117]: proved as an implication from (AX)(ii-a) second target, (AX)(ii-b)
Let (chi, u) satisfy the hypotheses of Theorem 1 [c288533e, proved] and let (h0, g0, s0) be the normal-form data of
its jets at a crossing x0 of a symmetry line with the axis, as in Theorem 1, container form: (AX)(i) replaced by
pi(E_T(R)) [30948700, proved]. Then (h0, g0, s0) lies in (pi(E_T(R)) cap D_ell) cup ((pi(E_A(R)) cap D_ell,0) x {0}),
where E_T(R), D_ell and pi are as in 30948700, E_A is the set of invariant stage-9 jets y over (h, g, 0) with g != 0,
q(y) != 0 and (1, -1) in Pi(y) (q = d_x^2 u_z(0) and Pi(y) as in M40 `theorem.md` Sec. 0), E_A(R) its real jets,
pi(E_A(R)) their (h, g), and D_ell,0 = {g (g - 4h) > 0}. Hence no such field has, at some crossing, data outside
pi(E_T(R)) cup (pi(E_A(R)) x {0}).
- Assumes: (AX)(ii-a) second target [dc3f3ff7, proved]; (AX)(ii-b) [cefabb8d, proved]. Every hypothesis is proved:
  needs no further finite input.
- Remark C2: ACCEPTED (exact, computer-assisted, relative to qexp), through the dictionary at s0 = 0 (M64 verdict 8).
  ... With (a): Theorem 1 holds, with no open finite input, for every field whose data at one crossing lie outside
  pi(E_T(R)) cup (pi(E_A(R)) x {0}) (container theorem, second reading, SR2); Theorem 1, restricted container form ...
  ACCEPTED (exact, relative to qexp; a composition of ACCEPTED statements, each step read against its source), with
  the (ii-a) second target and (ii-b) as its only finite inputs, both proved (M89 REVIEW, verdict 2). s0 != 0: Theorem
  C (a) of the container theorem (no (AX) input). s0 = 0: Theorem C (b) gives D_ell,0 and nr2 != 0 at x0 (by the two
  assumed facts, Lemma F, Lemma K); the stage-9 truncation y of the field's stage-10 jet is real and invariant over
  (h0, g0, 0), v(y) = q(y)(1, -1) lies in Pi(y) (M40 Theorem 2, Cor. 2.1 (b)), and q(y) = 2 nr2 != 0 (the dictionary
  at s0 = 0, M64 v8), so (1, -1) in Pi(y): this is Remark C2. The dictionary for s0 != 0 (M89 v1) is not used. Exact,
  not proved, through the dictionary (computer-assisted, relative to qexp). Uses: Theorem 1, container form: (AX)(i)
  replaced by pi(E_T(R)) [30948700]; Re-centring mechanism (M40 Theorem 2) [ae63ff29]; Identification nr2 = q/2, ni2 =
  -r/2 (M40's jets and the line coordinates) [e78f3c05].
- Missing: pi(E_A(R)) cap D_ell,0 is not empty (E_A(R) meets D_ell,0: a certified real E_A jet, end of a real arc of
  E_T(R) (M92) [5b284e96, proved]) and E_A is large (of the order of 1e4-1e5 complex points, heuristic; K88), so the
  first target is needed at real points, and no complete list of them is in reach (E_T's plane-section wall, K63, K79;
  M92 REVIEW). M40's census of 913 of the 2756 points of s = 0 mod 53 saw none (CLAIM, one prime; sizes nothing, K54).
- Notes:
  - Implied by Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700, proved] now that (AX)(ii-a) first
    target at finite stages [97361f4f, proved] is proved: the s0 = 0 piece is empty for fields as in Theorem 1 (M120
    REVIEW, Addendum 2026-12-03, What it means 1). The "Missing" above concerns this fact's own form only.
  - Theorem 1 needs the (AX)(ii-a) first target [f55883cb, open] only over pi(E_A(R)) cap D_ell,0 and (AX)(i) only
    over pi(E_T(R)) cap D_ell; with the first target, Theorem 1, container form: (AX)(i) replaced by pi(E_T(R))
    [30948700, proved] in full. One crossing suffices: a field is excluded as soon as the data at one crossing avoid
    the set.
  - It decides no point: neither set is computed as a zero set. Stage 10 at the jets of E_A(R), as M81 did on E_T(R)
    (Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved]), would shrink the failure
    set.
  - E_A is the trace of E_T's closure on {s = 0, g q != 0} where the cover is smooth, rank C = 26 and E_A is finite
    modulo the free directions (accepted in outline; M92 REVIEW verdict 2): real arcs of E_T(R) end at its real
    points.
  - At s = 0, F1 = F2 = F3 = 0 with q != 0 forces E_A, and where Omega_0 != 0 and rank L' = 2 the first target over
    E_A is three functions on E_A (Odd system and Cramer rule on the face s = 0 (M101) [634ee970, proved]; outline,
    M101 REVIEW verdict 9). This sharpens the localisation but lists no point of E_A (K88).
  - Before round 15: the s0 = 0 piece shrinks: the first target is exact at finite stages on h0 = 0, g0 = -2h0, g0 =
    8h0 and off an implicit Z' ((AX)(ii-a) first target at finite stages [97361f4f, proved]), so data with s0 = 0 lie
    in pi(E_A(R)) cap D_ell,0 cap Z' minus those lines (M120 REVIEW, Relation 7). No point of pi(E_A(R)) is decided
    elsewhere.

#### Theorem 1 at stage 10 [80cae07b]: superseded
Vacuum, stellarator-symmetric, nested tori, elliptic axis: (AX) -> no QS field (the witness is Killing).
- Assumes: (AX) [1ca0e753, partial].
- Superseded by: Theorem 1 [c288533e, proved]
- proved in outline: Lemma F ACCEPTED, Theorem A ACCEPTED as an implication (referee_round3 M27); its input, M25's
  line ODEs, accepted in outline (referee_round3 M25). Tools: M25's line system: the part Theorem 1 uses (M71).
- Notes: Superseded by Theorem 1 [c288533e, proved] (hypothesis: (AX) at a finite stage per part and parameter point;
  this fact is its case L = 10, X40 REVIEW verdict 13). Kept for its statement and evidence.

### Theorem B (vacuum, stellarator-symmetric, degenerate axis)

#### Theorem B [0aaac2d6]: proved as an implication from (P_G), (U), (S), (S0), (R*)
Vacuum, stellarator-symmetric, degenerate axis: (P_G) + (U) + (S) + (S0) + (R*) -> no QS field.
- Assumes: (P_G) [be043cb0, open]; (U) [b91a9fbb, open]; (S) [d2a3a49c, partial]; (S0) [0028700e, open]; (R*)
  [c648f532, partial].
- [proved] ACCEPTED as an implication (referee_round3 M26).
- Notes: Its finite inputs are superseded by (AX0) where W has a zero of order <= 5 (h(x0) != 0 for order >= 2) on the
  line: Theorem A0 [881d8f5d, proved], Theorem A0^(2) [da8faea6, proved], Theorem A0^(M), M = 3..5 [f24e9594, proved].
  Its regularity hypotheses can be weakened: it holds with a C^1 normalised witness and the axis only a strict local
  extremum set of psi (no regular levels, no parity of u assumed): u is then analytic and anti-invariant on a tube (W
  is not the zero germ near a strict-extremum closed axis (X53; extends M26 Lemma 21) [a3061058, proved]) and M26's
  second version (B2'), (B4') applies (X53 REVIEW, verdict 3).

#### C^1 normalised vacuum witnesses are analytic where W is not the zero germ (X53) [e3a277c0]: proved
Let B = grad chi be a vacuum field on an open set N and u a C^1 normalised witness of B (div u = 0, [u, B] = 0, u.B =
1). At every point x0 of N where dF and d chi are linearly independent and W = B.(grad F x grad G) is not the zero
germ (W may vanish at x0, for example on the symmetry line or on the axis), u is real-analytic near x0. Hence on a
connected N with W not identically 0, u is real-analytic on the open set where dF and d chi are independent.
- Analytic regularity of a C^1 witness across zeros of W. ACCEPTED (proved) (X53 REVIEW, verdict 1). Proof:
  coordinates (F, eta, chi); u = d_chi + v d_eta; u(W) = 0 makes W on the slice chi = chi(x0) a non-zero germ; on a
  line in the slice where W has a finite-order zero, v = d eta(grad F x grad G)/W is analytic (N = W u, v continuous);
  div u = 0 integrates v analytically over the slice; [u, B] = 0 transports u along the analytic B-flow (B(chi) = F >
  0). Not a standard theorem: the witness system is not elliptic (B = e_z, u = (f(y), 0, 1), f in C^1).
- Notes: Weakens the witness regularity in Theorem B [0aaac2d6, proved] (C^infinity) and Theorem A0 [881d8f5d, proved]
  (C^infinity) to C^1; with W is not the zero germ near a strict-extremum closed axis (X53; extends M26 Lemma 21)
  [a3061058, proved] it makes a C^1 witness analytic near such an axis. M34 Lemma 1 (a) gave only the restriction to
  the line.

#### W is not the zero germ near a strict-extremum closed axis (X53; extends M26 Lemma 21) [a3061058]: proved
Let B be a vacuum field with a C^1 normalised witness u near a closed axis Gamma (M26 Def. 4 (a): B != 0 tangent to
Gamma and u x B = 0 on Gamma) that is a strict local extremum set of the flux function psi (grad psi = B x u); the
level sets of psi need not be regular. Then W does not vanish identically on any neighbourhood of Gamma, and u is
real-analytic on a neighbourhood of Gamma (by C^1 normalised vacuum witnesses are analytic where W is not the zero
germ (X53) [e3a277c0, proved]: on Gamma, dF != 0 is normal and d chi = B^flat is tangent).
- W is not the zero germ near a strict-extremum closed axis. ACCEPTED (proved) (X53 REVIEW, verdict 2). M26 Lemma 21
  assumed regular nested tori. Here: G = phi(F) near Gamma if W = 0; on the compact B-invariant levels {|psi -
  psi(Gamma)| = c} inside a closed tube, the maxima of F exceed F0, tend to F0 and have G = 0, so phi = 0; then grad
  psi is parallel to grad F and psi is constant on {F = F0} near an axis point, which contains points off Gamma. Uses:
  C^1 normalised vacuum witnesses are analytic where W is not the zero germ (X53) [e3a277c0].
- Notes: With it Theorem B [0aaac2d6, proved] holds with a C^1 witness and a strict extremum set (X53 REVIEW, verdict
  3).

#### Zero strain to second order along a symmetry line propagates (M22 Lemma 1, Corollary 3) [02049d54]: proved
Analytic vacuum QS witness (chi harmonic, B = grad chi, [u, B] = 0, u.B = 1, div u = 0), stellarator symmetric about a
line l (chi odd, u anti-invariant under the half-turn about l). If F' != 0 on a dense subset of l and the strain of v
in V(B) vanishes to second order on l (S_v = O(rho^2)), it vanishes to infinite order on l; for analytic solutions u
is then Killing. The statement fails at first order and where F' = 0 (explicit examples): zero strain at a point
cannot be excluded pointwise, it needs propagation along the line.
- [proved] Lemma 1 / Corollary 3 (inductive step): if F' != 0 on a dense subset of l and the strain of v in V(B)
  vanishes to second order on l (S_v = O(rho^2)), then it vanishes to infinite order on l; for analytic solutions u is
  Killing: ACCEPTED (hand proof; exact checks rerun). Fails at first order and when F' = 0 (explicit examples)
  (referee_round3 M22).
- Notes: Used by M24's Theorem 1 and M26's Theorems A, B (Theorem B [0aaac2d6, proved]). With pressure: M22's Lemma 1
  carries over with F' replaced by P' (P = p + B^2/2), giving u = a(p) K (accepted in outline, referee_round3 M24),
  and every real zero-strain second jet has an analytic stellarator-invariant symmetric continuation (accepted in
  outline, referee_round3 X32), so there too pointwise zero strain cannot be excluded.

### Theorem A0 (vacuum, stellarator-symmetric, W has a zero on the line at the crossing)

#### Theorem A0 [881d8f5d]: proved as an implication from (AX0)
Vacuum, stellarator-symmetric, W has a simple zero on the symmetry line at its crossing with the axis: (AX0) at stage
10 -> as Theorem B there (no QS field).
- Assumes: (AX0) [67940337, partial].
- [proved] Theorems A0, A0^(2), A0^(M): same footing; ACCEPTED as implications (M71 REVIEW, verdict 13): A0, A0^(M)
  ACCEPTED (as an implication) on M27 Theorem A's footing (referee_round3 M34), whose M25 part is now ACCEPTED (M71
  REVIEW, verdict 11). M34 states stage 9, where (AX0) fails; same proof. Uses: Theorem 1 [c288533e]. Tools: M25's
  line system: the part Theorem 1 uses (M71).
- Notes: Its hypothesis (AX0)(i) is proved over Q in model J on h = 0 and on h s g_1 != 0 off a curve D(h, s) = 0
  ((AX0)(i) on h = 0 over Q (X47) [23824c47, proved], (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c,
  proved]); open: piece A over D(h, s) = 0 (X47 REVIEW, verdict 10). Regularity and scope (X53 REVIEW, verdicts 3, 5):
  A0, A0^(2), A0^(M) hold with a C^1 normalised witness (u is analytic near the crossing: C^1 normalised vacuum
  witnesses are analytic where W is not the zero germ (X53) [e3a277c0, proved]). For the conclusion "no QS field" at a
  strict-extremum axis, a simple zero forces h0 != s0 (Hess_perp psi = diag(2(h0 - s0), 0) has rank one; Q = 0 would
  make W = O(|x|^2)), so (AX0)(i) is needed only for real (h, s) with h != s; the local implication (u Killing) still
  needs all (h, s, g_1).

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

### Theorem A_p (stellarator-symmetric MHS with pressure)

#### Theorem A_p [190c9e49]: proved as an implication from (AX_p)
Stellarator-symmetric MHS with pressure: C(p) != 0, elliptic axis (definite transverse Hessian of p), (AX_p) ->
axisymmetric.
- Assumes: (AX_p) [5120c321, open].
- Theorem A_p as assembled (theorem_Ap.md): (AX_p), and a real-analytic stellarator-symmetric one-system solution on
  connected N with B != 0, C(p) != 0, at x0 in l with grad p(x0) = 0, F'(x0) != 0 and Lap_perp p(x0) != 0. Then u_o =
  a(p) K with K Killing, and B, p are K-invariant. The corollary covers the closed C^2 axis invariant under sigma,
  with definite transverse Hessian. ACCEPTED (proved, as an implication from (AX_p)). Every step points to verdicts
  1-12 (M134 REVIEW, verdict 13). The footing, all ACCEPTED: M35 Prop. 1 (necessity of the conditions at every level,
  with the hand proof that the q_n-pivot is 2 n i K at every even n; M134 REVIEW verdict 4), Lemma F_p (M35 REVIEW v5,
  M134 REVIEW v6), M26 Lemma P1, Prop. base, Lemma 1G, Cor. 3P and "The axis" (M134 REVIEW v7-10; they never use curl
  B = 0), W = 2 k g b^6 on the line (v11: W(x0) != 0 iff Lap_perp p(x0) != 0 when F'(x0) != 0), and the normalisation
  by similarity (v12). M26's "in outline" grade concerns Theorem P (X32's jet model), which A_p does not use. Replaces
  the entry graded accepted in outline by footing (M35 REVIEW verdicts 2, 5, 6). Tools: M35's line system with
  pressure.
- Notes: Only the real elliptic region with p0 != 0 enters, and each part at its own stage: Scope of (AX_p) in Theorem
  A_p: the elliptic pressure region (X53) [4b2a142b, proved]. Precise form (M134 REVIEW, verdict 13): (AX_p) and a
  real-analytic stellarator-symmetric solution of the one-system on a connected open N with B != 0, C(p) != 0; at a
  point x0 of the symmetry line with grad p(x0) = 0, F'(x0) != 0 and Lap_perp p(x0) != 0 (equivalently W(x0) != 0
  there), u_o = a(p) K with K a Killing field and B, p K-invariant. Corollary: a closed C^2 magnetic axis invariant
  under sigma with definite transverse Hessian of p gives axisymmetry. An alternative scalar target for the conclusion
  on regular shells of actual equilibria (not a part): on a Euclidean full-profile equilibrium with F != 0 and |B|
  nonconstant on a dense set of tori, K is Killing iff K(|K|^2) = 0 (Torus-area criterion for the symmetry of a
  full-profile equilibrium (X77) [6628b8e7, proved]); open: The area condition with pressure: does flatness force
  K(|K|^2) = 0? (X77) [5c4e1065, open]. The profile identity of Period normalization: a free circle action and the
  profile identity D = (1/tau) d(tau C)/dp (X76) [cd3e43ce, proved] predicts a(p) = C(p) exp(-int D/C dp) up to a
  constant factor.

#### Scope of (AX_p) in Theorem A_p: the elliptic pressure region (X53) [4b2a142b]: proved
In the proof of Theorem A_p [190c9e49, proved] (C(p) != 0, definite transverse Hessian of p on the closed axis) (AX_p)
is applied once, to the jets of the solution at a crossing x0 of the axis with l. There, with K(x0) = 1 (M35 Sec. 0,
5; psi = int dp/C), Hess_perp psi = diag(-a_1, -g0/2) with a_1 = g0/2 - 2 h^ + 2 s0, and p0 = C(p_axis)/b(x0)^2 != 0.
Hence Theorem A_p holds with (AX_p) restricted to real parameters with p0 != 0 and: (i) g0 (g0 - 4 h^ + 4 s0) > 0;
(ii-a), (ii-b) g0 (g0 - 4 h^) > 0; each part at its own finite stage (the jets of an analytic solution satisfy the
conditions of every stage). C(p) != 0 is needed only near the axis.
- Elliptic scope of (AX_p) in Theorem A_p. ACCEPTED (proved) as a computation; as a statement about Theorem A_p
  accepted in outline (X53 REVIEW, verdict 6); Theorem A_p as assembled ... ACCEPTED (proved, as an implication from
  (AX_p)) (M134 REVIEW, verdict 13). X53 graded it in outline only by Theorem A_p's footing (M35 Proposition 1, then
  in outline); M134 made the footing ACCEPTED (M134 REVIEW, Relation to the graph). Checked against M35 Sec. 0 (a =
  -psi', q = Lap_perp psi / 4, g = -8 K q at a = 0, (E0_p)) and Sec. 5 (a_1); psi_xy = 0 by parity, the axis tangent
  is in the kernel. The pressure analogue of Scope of (AX) in Theorem 1: the elliptic region D_ell (M65) [6394de0d,
  proved]. Uses: Theorem A_p [190c9e49].
- Notes: It decides no open case of (AX_p) [5120c321, open] by itself; it tells a campaign which real parameters
  matter. The elliptic hypothesis enters only through Lap_perp p(x0) = Q(e_perp, e_perp) != 0 (M134 REVIEW, verdict 10
  (d)). A closed magnetic axis of any type with Q(e_perp, e_perp) != 0 at one of its two crossings with l therefore
  gives axisymmetry from (AX_p) on its own region; for a hyperbolic axis that is g0 (g0 - 4h^ + 4s0) < 0 (ACCEPTED as
  a reading of verdicts 10, 13; M134 REVIEW, Relation to the graph; no new computation).

### Theorem G (general vacuum)

#### Theorem G [6493f896]: proved as an implication from (AXG'_L)
General vacuum: (AXG'_L) for some L; normalised C^2 witness; closed axis with W not identically 0 -> S_u = 0 on the
axis, the axis is a round circle and Hess_perp psi is indefinite where W != 0; no closed elliptic axis.
- Assumes: (AXG'_L) [1da07e86, open].
- [proved] ACCEPTED as an implication (referee_round3 M32).
- Notes:
  - W is constant on the axis (u(W) = 0 and u = B/F0 there; X53 REVIEW, verdict 7): "W not identically 0 on Gamma"
    means W != 0 on all of Gamma, so the qualifier "where W != 0" is void (Hess_perp psi is indefinite on all of
    Gamma), and a C^1 witness suffices. The same holds for Theorem G for curves of jets (M66 Prop. Z) [313adedb,
    proved].
  - Without (AXG'_L) the closed-axis conclusion is (N): no exactly QS vacuum field with a closed elliptic axis
    [2f15dd88, partial]; near circles it is proved without (AXG'), under their hypotheses (a field bounded on a fixed
    tube; formal or finite-dimensional analytic families with bounded sextupole and octupole), in (N) near the circle
    for fields bounded on a fixed tube (M126 Theorem 13) [bebcf961, proved] and (N) near the circle in formal and
    finite-dimensional families (M126 Theorems 9-11) [58c23834, proved], both in outline (M126 REVIEW, Relation to the
    graph).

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
  would be fatal for the crossing statement (AX)(i) but harmless for arcs (M66 `result.md` Sec. 6.4). Its input is
  equivalent to finiteness of the second-jet image of E_L (Nash cells: X55 REVIEW, verdict 2; the direction "finite
  suffices": X53 REVIEW, verdict 7). A weaker input suffices as well: for every value c0 of the first integral c =
  d^3/W^2 (constant on an axis), only finitely many (x~, y~) on E_L with c = c0 (X55 REVIEW, verdict 3). Both fail at
  stage 9 ((AXG'_9) for curves [395fa4f1, refuted]). Regularity: as in the note of Theorem G [6493f896, proved].

### Theorem G* (general vacuum, closed axes)

#### Theorem G* [d9e8e3c6]: proved as an implication from (A*_L)
General vacuum, closed axes: (A*_L) for some L -> the conclusion of Theorem G for closed axes. (A*_L) follows from
(AXG_L), not from (AXG'_L), and contains (AX)(i) at stage L.
- Assumes: (A*_L) [2a32ce71, open].
- [proved] ACCEPTED as an implication (referee_round3 M37; M37 result.md l. 22 overstates).
- Notes:
  - With a weight odd under the half-turn (M37 G*.1, w = exp(a x~), x~ = (P + s1)/kappa, a != 0): Theorem G* with an
    odd weight [a9af98f1, proved], whose input (A^a_L) (odd weight) [58ff8e19, open] contains no invariant jet and so
    not (AX)(i).
  - Without (A*_L) the conclusion is (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial].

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
- Notes:
  - Theorem G* with weight 1 (Theorem G* [d9e8e3c6, proved]) needs (A*_L) [2a32ce71, open], which contains (AX)(i);
    this variant needs (A^a_L) (odd weight) [58ff8e19, open], which does not. Neither is decided at any L (M66
    `result.md` Sec. 6.5: no exact description of the non-invariant components).
  - Variants with the same proof (X55 `realgeom.md` Sec. 3-4; X55 REVIEW, verdicts 3-5):
  - the weight may depend on the axis through the first integral c = d^3/W^2: it suffices that for every c0 some a !=
    0 works on the strained jets with c = c0; with w = exp(a x~ + b y~) each strained jet excludes one line of (a, b),
    so a finite image of (A/E, x~', y~') at each c0 suffices (ACCEPTED, proved);
  - the non-negative weight f = (P/kappa)^2 + (s1/kappa)^2: its positive maximum lies in E_L (the scope of (AXG'_L)
    for curves (M66 Prop. Z) [af717400, open]), so "no jet of E_L with f A + E Df = 0" suffices; with the further
    factor (P^2 + T^2)/kappa^2 the maximum lies in M66's regular chart W0 sigma eta != 0 unless P = T = 0 on the whole
    axis (ACCEPTED as an implication; the normal-form polynomial of Df is not written out);
  - a closed axis with W != 0 and P = T = 0 identically is elliptic (periodic Riccati, ACCEPTED) and then excluded by
    M23 Lemma 5 through an analytic Boozer chart built from (F, G, chi) and the isochore Morse lemma (accepted in
    outline: M23 Lemmas 1, 5 are accepted in outline, referee_round3 M23).

### Near-symmetry rigidity (vacuum, MHS)

#### Near-symmetry rigidity: X15, X18 Theorem 1 [795c032a]: proved
QS fields near regular symmetric points are symmetric: vacuum (X15 Theorem 1) and MHS (X18 Theorem 1).
- [proved] ACCEPTED: X15, X18 Theorem 1 (referee_round3 X15-X26).
- Notes:
  - At axis points (G = 0), which X15 does not cover, the analogue is (N) near nondegenerate Killing axis jets (M126
    Theorem 5, Corollary 5.1) [07a01a20, proved] (M126 REVIEW, Relation to the graph).
  - Non-symmetric tails near Sym: Tail branch: non-symmetric stage-10 jets arbitrarily close to symmetry (X15)
    [226f63e0, proved].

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
- Notes: X18's stage-L criterion (nullity of the full one-system Jacobian = 5L + 13) holds at Solov'ev c = 2 also off
  X18's (H): at four midplane points (G = 0), at the magnetic axis (dp = 0), and at 69 further points (64 random
  points with psi < 0.95; L = 9, and L = 9, 10, 11 on 10 points), exact mod 40009 and 40031 (X74 first test, refereed:
  `swarm/X74/brief/rank_scan.txt`, `rank_sample.txt`; `swarm/X74/REVIEW.md` verdict 1, ACCEPTED (exact)). Rigidity at
  those points follows in outline (verdict 2; missing: that the real set Sym_L fills a neighbourhood of the reference
  jet in M, not one side of the non-(H) set). The smooth (non-analytic) neighbourhood theorem at this reference would
  follow from the criterion on all of {psi <= psi_b}, by compactness: open, a certificate (verdict 4, CLAIM: a plan).
  iota of Solov'ev c = 2 falls strictly from 4 sqrt 2 on the axis (verdict 3, ACCEPTED), so no shell is free of
  rational surfaces, and the pointwise route needs no divisors. Every positive Solov'ev tokamak psi = a(R^2 - R0^2)^2
  + c R^2 z^2 (all a, c, R0 > 0, I != 0 constant) has a regular centre next to its axis, so this corollary applies to
  all of them: All positive Solov'ev tokamaks have a regular centre next to the axis (X79) [b7775a90, proved].

#### All positive Solov'ev tokamaks have a regular centre next to the axis (X79) [b7775a90]: proved
For all a, c, R0 > 0 and real I != 0, the Solov'ev equilibrium psi = a (R^2 - R0^2)^2 + c R^2 z^2 with I constant and
P' = -(8a + 2c) has a stage-9 X18-regular centre arbitrarily close to its magnetic axis: off c = 4a the axis itself
has rank 673; on c = 4a a moving midplane centre has rank 673, transported to guarded centres by analytic continuation
of a nonzero minor. Hence the global corollary of X25 Theorem A (Near-symmetry rigidity: global corollary, Solov'ev c
= 2 (X25) [bc834f11, proved]) applies to every such seed: an analytic QS equilibrium whose jet at that centre is close
enough and which has a compact regular pressure surface is axisymmetric.
- Positive Solov'ev tokamaks are regular ... Grade: ACCEPTED (exact). I read the certificate code ...: pivots and row
  divisions only by units on ac(c - 4a) != 0 (resp. recorded irreducible factors, each re-ranked exactly over its
  residue field); all minors of the two residual blocks; resultants in k = a^2 and fibre gcds over Q[x]/(h) for each
  factor h of the resultant gcd. The logic is sound. Reran both: PASS (X79 REVIEW, verdict 9). Cross-check of the
  lane's pencil with two independent engines (the referee's vjet.py and X18's Jacobian) at 12 sample points, two
  primes: 8 random (a, c) axes (nullity 58), round axis c = 4a (60), round moving centres rho = 2, 3/2, 5/4 (58). The
  characteristic-zero elimination runs on the lane's pencil only; its equations agree with both engines at all 24
  evaluations. Extends the c = 2 point of X25. Uses: Near-symmetry rigidity: global corollary, Solov'ev c = 2 (X25)
  [bc834f11]; Near-symmetry rigidity: X15, X18 Theorem 1 [795c032a].
- Notes: Every positive Solov'ev tokamak now has X25/X26's finite-jet axisymmetry neighbourhood; not quantified (no
  size of the neighbourhood). Formal families: Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem
  G) [95164b5b, proved].

#### Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem G) [95164b5b]: proved
Solov'ev equilibria, every c > 0 (X25 Theorem G, Corollary H): every globally single-valued analytic element of V(B)
on a rotational neighbourhood containing the whole magnetic axis is Killing; hence formal parameter families of QS
solutions through such a seed stay axisymmetric.
- Supersedes: Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25) [fc7022a9, superseded]
- [proved | accepted in outline] In outline: all Solov'ev c > 0 (X25) (referee_round3 X15-X26).
- Notes: Restates the old fact without its last sentence "No finite-jet neighbourhood theorem for every c.", out of
  date since X79 (X79 REVIEW, Important): every positive Solov'ev tokamak has a regular centre and hence the
  finite-jet neighbourhood theorem, All positive Solov'ev tokamaks have a regular centre next to the axis (X79)
  [b7775a90, proved].

#### Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25) [fc7022a9]: superseded
Solov'ev equilibria, every c > 0 (X25 Theorem G, Corollary H): every globally single-valued analytic element of V(B)
on a rotational neighbourhood containing the whole magnetic axis is Killing; hence formal parameter families of QS
solutions through such a seed stay axisymmetric. No finite-jet neighbourhood theorem for every c.
- Superseded by: Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem G) [95164b5b, proved]
- [proved | accepted in outline] In outline: all Solov'ev c > 0 (X25) (referee_round3 X15-X26).
- Notes: Superseded by Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem G) [95164b5b, proved]:
  its last sentence is out of date since X79 (X79 REVIEW, Important).

#### Near-symmetry rigidity: tokamak-like seeds (X26) [2abeef12]: proved
Globally: QS fields near a generic tokamak-like equilibrium (an analytic seed outside E113 = 0) are symmetric.
- [proved] ACCEPTED: X26 for seeds outside E113 = 0 (referee_round3 X15-X26). Uses: Near-symmetry rigidity: X15, X18
  Theorem 1 [795c032a]; Near-symmetry rigidity: global corollary, Solov'ev c = 2 (X25) [bc834f11].

#### Near-symmetry rigidity: genericity of the seeds (X26) [26a5016c]: proved
Generic tokamak-like seeds lie outside E113 = 0 (E113 is a non-zero condition on finitely many Taylor coefficients of
the Grad-Shafranov data).
- [proved | accepted in outline] In outline: genericity of the seeds (X26) (referee_round3 X15-X26).
- Notes: X79: E_all = E_15, and a member of class T is exceptional iff it carries an actual analytic non-Killing V(B)
  germ (Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B) germ (X79) [54ffed61,
  proved]); E_all has unbounded codimension in the data if nonempty (Non-Killing strain germs at the axis of class T:
  angular spectrum, continuation, data (X79) [8e514852, proved] (c), accepted in outline; for round axes conditional
  on the continuation).

#### Tail branch: non-symmetric stage-10 jets arbitrarily close to symmetry (X15) [226f63e0]: proved
Stage-10 vacuum jets on U with no Euclidean Killing symmetry exist arbitrarily close to the symmetric locus Sym: they
are non-symmetric only in their top two levels and have S_u(0) = 0, and they fail stage 11 ([y^6 z] Phi_7 = -20160 t
at X15's exact example). Non-symmetry of a finite jet must be read from its low part (base-point strain, Killing
minors of low jets).
- Tail branch: ACCEPTED (exact). Stage-10 jets on U with no Euclidean Killing symmetry exist arbitrarily close to Sym
  (non-symmetric only in the top two levels; S_u(0) = 0), but they fail stage 11 ([y^6 z] Phi_7 = -20160 t)
  (referee_round3 X15). `tail_example.py` rerun by the referee: EXACT TAIL BRANCH CERTIFICATE PASSED (G0 = -2, W0 =
  -24).
- Notes: A clarification, not a change of any earlier result (same verdict). With pressure the right guard is the
  strain of u/a(p) (referee_round3 X24). The float precursor at symmetric seeds: Truncated jets at symmetric seeds
  look non-symmetric up to about the 10-jet of B (rounds 1-2) [c317f52e, open].

#### Truncated jets at symmetric seeds look non-symmetric up to about the 10-jet of B (rounds 1-2) [c317f52e]: open
A truncated jet solution at a generic symmetric seed is a symmetric solution plus free top-degree coefficients, so it
looks non-symmetric (and rank counts look flexible) until the obstruction appears, at about the 10-jet of B.
- [numerical] In that symmetric-seed calculation the spurious non-symmetric jets die only at about the 10-jet of B ...
  This is not a universal cutoff for class (b) (reports/quasisymmetry.tex, P1 Theorem A, 'accepted by P2'). Float64
  prolongation counts at symmetric seeds (C2, C5); P1's ranks at six Solov'ev and four helical seeds are exact mod p.
  No referee grade of the four; P2 read P1's mechanism (reports/quasisymmetry.tex). Method lesson (old K26): test
  symmetry on degrees <= n - 2 only and prolong counts to N >= 10.
- Notes: Exact version near regular symmetric data: Near-symmetry rigidity: X15, X18 Theorem 1 [795c032a, proved]
  ((R_L) at L = 9-11) and the exact tail branch Tail branch: non-symmetric stage-10 jets arbitrarily close to symmetry
  (X15) [226f63e0, proved].

#### Vacuum QS rigidity near every torus of revolution, in the flux-torus topology (X72 Section 12) [3a5d9eb7]: proved
Let Omega_0 be a solid torus of revolution (a smooth closed meridional disk in {R > 0} rotated about the z-axis).
There is a C^80-neighbourhood U of the inclusion among embeddings of closed(Omega_0) into R^3 such that: if Omega =
F(Omega_0) with F in U carries a vacuum field B (curl B = 0, div B = 0, tangent to the boundary, nonzero) that is
quasisymmetric on an inner collar of the boundary (a Boozer helical generator or a (W) generator, nonzero and tangent,
with the boundary a regular leaf), then B = c grad(phi) about a straight line and Omega is a solid of revolution about
it. Equivalently: a vacuum field harmonic on the solid torus bounded by a regular flux torus T, QS on an inner collar
of T, with T C^80-close (in this reference-dependent sense) to a torus of revolution, is c grad(phi) on its connected
vacuum region. No magnetic axis, no nested tori inside the collar, no analyticity in parameters. The neighbourhood is
not uniform in the reference (it may shrink as the cross-section thins or approaches the axis).
- [proved] Section 12, Theorem (vacuum, neighbourhood of every torus of revolution) ... then B is the azimuthal field
  about a straight line and Omega is rotationally symmetric about it. The identities hold if B has a Boozer helical
  generator or a weak generator, nonzero and tangent, throughout Omega (or on an inner collar, by analyticity) with
  the boundary a regular leaf. accepted in outline (X72 REVIEW, verdict 1). Checked line by line; formulas re-derived
  in `review/sec12_formulas.py`. Missing for ACCEPTED: the uniform analytic constants written out (uniform Sobolev
  extension and interpolation on the family Omega_*, the analytic dependence of the Neumann field in H^63).
  Quantitative form (22a), I + J^2 >= c E^(10/3) M^(-8/3): accepted in outline; the improvement c E^(5/2) M^(-1) for a
  strictly convex cross-section: CLAIM (verdict 2).
- Notes:
  - Every symmetric vacuum field on a solid torus is c grad(phi) on a torus of revolution, so this is a neighbourhood
    theorem around all symmetric vacuum solutions. It supersedes Section 9 (analytic families and divergent normalized
    deviations; X72 REVIEW, verdict 8), which reproduces M126 Theorem 8'' in No analytic family of (N)-pairs starts at
    an axisymmetric field (M126 Theorems 8-8'') [eb26a91d, proved].
  - Hypothesis on the domain bounded by a flux torus, not on the field: a field C^k-close to c grad(phi) on a fixed
    solid torus whose flux tori are not close to tori of revolution (thin tubes round an axis) is not covered; that is
    M126's formulation (Vacuum QS rigidity near c grad(phi) in the field topology (M126 open question 5, X72 open
    question 1) [f9b10ec8, open]). Different hypotheses from (N) near the circle for fields bounded on a fixed tube
    (M126 Theorem 13) [bebcf961, proved]: X72 needs no axis and covers (W); M126 needs no flux torus near a torus of
    revolution.
  - Section 11 (accepted in outline, verdict 9): near any circular torus there are exact Neumann vacuum domains with
    (I + J^2)/E^2 arbitrarily small and E > 0 (helical modes), so the quadratic gap has no uniform constant.
  - Open: uniformity in the reference (aspect ratio; a thin version after rescaling the cross-section would bear on
    (N) near the circle without a tube bound (thin tubes; M126 open question 3) [9ff16166, open]; X72 REVIEW, open
    question 2).

#### Vacuum QS rigidity near c grad(phi) in the field topology (M126 open question 5, X72 open question 1) [f9b10ec8]: open
Is there a C^k-neighbourhood of c grad(phi) on a fixed solid torus free of non-symmetric QS vacuum fields with nested
tori, when the flux tori are not assumed close to tori of revolution?
- Notes:
  - X72's theorem needs one flux torus C^80-close to a torus of revolution: Vacuum QS rigidity near every torus of
    revolution, in the flux-torus topology (X72 Section 12) [3a5d9eb7, proved]. Analytic families through c grad(phi):
    No analytic family of (N)-pairs starts at an axisymmetric field (M126 Theorems 8-8'') [eb26a91d, proved] (M126
    open question 5 is this question).
  - Thin tubes round an axis are the case left out; compare (N) near the circle without a tube bound (thin tubes; M126
    open question 3) [9ff16166, open] (X72 REVIEW, open questions 1, 2).

#### Analytic pressure branches out of the toroidal vacuum are axisymmetric (X72 Section 10) [fff33442]: proved
Let (B, p) be jointly real-analytic on a neighbourhood of {0} x closed(Omega_0), Omega_0 a solid torus of revolution,
magnetostatic equilibria tangent to smooth solid tori Omega_t -> Omega_0, with B(0) = c grad(phi), and QS as in Vacuum
QS rigidity near every torus of revolution, in the flux-torus topology (X72 Section 12) [3a5d9eb7, proved] throughout
Omega_t with regular boundary leaf for a sequence t_j -> 0. Then, after a t-dependent rigid motion, B(t) and p(t) are
axisymmetric for all small t. For smooth branches all Taylor coefficients are axisymmetric (defect O(|t|^N) for all
N). On a fixed axisymmetric domain every smooth family of equilibria through c grad(phi) has axisymmetric Taylor
coefficients, without QS.
- [proved] Section 10, analytic pressure branches ... Then, after a t-dependent rigid motion, B(t) and p(t) are
  axisymmetric for all small t. accepted in outline. ... Smooth branches: all Taylor coefficients axisymmetric ...
  accepted in outline. Fixed axisymmetric domain: every smooth family of equilibria through c grad(phi) has
  axisymmetric Taylor coefficients, without QS. accepted in outline (X72 REVIEW, verdict 3). The order count of case B
  checked symbolically with generic lower coefficients for l = 1, k = 2 (`review/sec5_sec10_orders.py`). The
  finite-dimensional curve-selection version and (15a) for pressure: CLAIM.
- Notes: Compare Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem G) [95164b5b, proved] (formal
  families through Solov'ev seeds); the toroidal vacuum is a degenerate seed (LH = 0) not covered there. Open: QS
  rigidity near axisymmetric equilibria with poloidal field, flux-torus topology (X72 open question 3) [0b1d2410,
  open].

#### Estimate (23): QS equilibria near the toroidal vacuum deviate mainly by an axisymmetric poloidal field (X72) [89b7aa3e]: proved
For a smooth QS equilibrium (Boozer helical or (W) generator, as in X72 Section 12) close in high norms to (c
grad(phi), Omega_0), Omega_0 a solid torus of revolution, with a regular pressure boundary, after fitting four rigid
parameters and the amplitude: ||b - (mean b_R e_R + mean b_z e_z)||_2 <= C A M^(1/5) (b the deviation, A its size, M
its high norm). Corollary: a QS equilibrium in that neighbourhood whose fitted deviation has zero mean poloidal part
is c grad(phi).
- [proved] Section 13, estimate (23). For a smooth QS equilibrium close in high norms to (c grad(phi), Omega_0) with a
  regular pressure boundary, after fitting four rigid parameters and the amplitude, ||b - (mean b_R e_R + mean b_z
  e_z)||_2 <= C A M^(1/5). accepted in outline (X72 REVIEW, verdict 4). Checked: P - mean P and j - mean j of order
  delta^2, the div-curl estimate, the mean azimuthal part through I = R mean(b_phi). Missing as in Section 12: the
  uniform constants written out.
- Notes: Open (X72 REVIEW, open question 4): does any non-symmetric QS equilibrium exist there at all, that is, must
  the nonaxisymmetric remainder, of relative size M^(1/5), vanish?

#### QS rigidity near axisymmetric equilibria with poloidal field, flux-torus topology (X72 open question 3) [0b1d2410]: open
Does the mechanism of X72 Section 12 extend to a neighbourhood of an axisymmetric equilibrium with poloidal field
(Solov'ev, generic Grad-Shafranov data), in the flux-torus topology: is every QS equilibrium on a solid torus bounded
by a regular flux torus C^k-close to the reference's boundary axisymmetric?
- Notes:
  - The linearized operator on toroidal mode n has the divisor n + m iota(s); the resonant surfaces are the obstacle
    (X72 REVIEW, open question 3). Proved only at the degenerate toroidal-vacuum seed: Vacuum QS rigidity near every
    torus of revolution, in the flux-torus topology (X72 Section 12) [3a5d9eb7, proved] and Analytic pressure branches
    out of the toroidal vacuum are axisymmetric (X72 Section 10) [fff33442, proved].
  - Formal families through Solov'ev seeds: Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem G)
    [95164b5b, proved].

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
- Parts: (AX)(i) at finite stages [f785685f]: partial; (AX)(ii-a) first target at finite stages [97361f4f]: proved
- [exact] Stage-L statements imply the finite-stage statement (truncation of stage-L' jets, L' >= L): ACCEPTED (X40
  REVIEW, verdict 13). Covers: (ii-b), and the second target of (ii-a) (s0 = nr2 = 0 => ni2 = 0), at stage 10 for all
  (h0, g0). Uses: (AX)(ii-b) [cefabb8d]; (AX)(ii-a) second target [dc3f3ff7].
- [exact] [7be14893] can move to proved ... so [97361f4f] is proved as well. ... [71997388] (AX) at finite stages:
  "Missing" keeps only (i), [f785685f] (M120 REVIEW, Addendum 2026-12-03, What it means 1; Theorem B ACCEPTED, grade
  1). Covers: (ii-a), both targets: the first at stage 17, the second at stage 10, for all (h0, g0) with g0 != 0.
  Uses: (AX)(ii-a) first target at finite stages [97361f4f]; (AX)(ii-a) second target [dc3f3ff7].
- Missing: Only (i): (AX)(i) at finite stages [f785685f, partial], over Q; Theorem 1 needs it only on pi(E_T(R)) cap
  D_ell (Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700, proved]).
- Notes:
  - The hypothesis of Theorem 1 [c288533e, proved] (X40 REVIEW verdict 13). Stage-10 results stay in the facts of (AX)
    [1ca0e753, partial] (one home); results at other stages are parts here. A core reduced with pivots counts only
    where its pivots are nonzero. Theorem 1 needs it only for the real parameters of Scope of (AX) in Theorem 1: the
    elliptic region D_ell (M65) [6394de0d, proved].
  - Mod p on the whole domain: (i) by (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open] and (AX)(i) at stage
    11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967, open] (stage 11, two primes), (ii-a) first target by
    (AX)(ii-a) first target at stage 17 on the whole plane (M120 part (b)) [7be14893, proved] (stage 17, one prime;
    exact since CERT21F, M120 REVIEW, Addendum 2026-12-03); with the exact parts this was Theorem 1's hypothesis at
    CLAIM on all of D_ell (`swarm/ORCH/review_R14_composed_claim.md`, verdicts 1, 2, 4).

### (AX)(ii-b) (stage 10; all complex (h0, g0), g0 != 0)

#### (AX)(ii-b) [cefabb8d]: proved
(AX)(ii-b) at stage 10 for all complex (h0, g0) with g0 != 0: if s0 = n2 = 0 then s1 = 0 and n3 = 0.
- Part of: (AX) [1ca0e753, partial]
- [ACCEPTED] Exact over Q, all of it.
- mod p: all (h0, g0), two primes (CLAIM; referee_round3 M27). Tools: M27's engine [open].
- Missing: none (M31/LD not needed).
- Notes: An independent derivation at stage 15: the astra-AX experiment's (ii-b) proof reruns cleanly in its own jet
  code (M112 REVIEW verdict 3; not new).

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
- Notes: Stage 9 does not decide the line: (AX)(ii-b) on 16 h0 + g0 = 0 fails at stage 9 at finitely many h0
  (eliminant of degree 248) [e9425eaf, open].

#### (AX)(ii-b) on 16 h0 + g0 = 0 fails at stage 9 at finitely many h0 (eliminant of degree 248) [e9425eaf]: open
On the line 16 h0 + g0 = 0 (g0 != 0), (AX)(ii-b) at stage 9 holds except at finitely many h0: the stage-9 exceptional
h0 are the roots of an even eliminant of degree 248 (at most 248 values), at each of which a stage-9 jet with s1 != 0
exists; stage 10 holds on the whole line ((AX)(ii-b) on 16 h0 + g0 = 0 (M54) [1af6196b, proved]).
- Sec. 4.2 (s_1 = 0 on the line at stage 10): CLAIM (reproduced). ... From the stage-9 dump alone four polynomials
  remain ...; with s1 h0 inverted their GB mod 65521 and 32009 is in shape position: h0 is a root of an even
  polynomial of degree 248. So stage 9 already forces s_1 = 0 on the line except at <= 248 values of h0 (mod p)
  (referee_round3 M31). Primes: 65521, 32009. The referee's own computation, in the error paragraph of the verdict on
  M31's Sec. 4.2: the grade CLAIM there is for Sec. 4.2's stage-10 claim, not for the eliminant (the section's Status
  line: "mod p already at stage 9 off <= 248 values of h0"). At h0 = 1, 3/5 the stage-9 ideal is the linear ideal
  (Singular std over Q; same verdict). Tools: qexp.
- [CLAIM] Positive controls. Accepted as calibration (each point mod p). (ii-b), stage 9, line g0 = -16 h0, 143
  primes: 140 hits at 56 primes, always +-h0 pairs, all through the core route of the (ii-b) export and confirmed by
  the raw route (M41 REVIEW, verdict 5). Covers: census hits at 56 of 143 primes (each point mod p). Hits = F_p-roots
  of the eliminant checked at 101, 107, 109 (none), 32009, 65521 and 113 (roots t = 27, 86 = the census hits; degree
  248, even, factors 1, 1, 2, 2, 10, 10, 222); the rate fits a generic Galois group C2 wr S_124 (M41 REVIEW, the
  referee's reruns and verdict 5). Tools: M41's census engines [partial]; qexp.
- [CLAIM] Positive control (result 4). Reproduced (10 s): the stage-9 eliminant (degree 248 mod p) divides both D mod
  p and their gcd (M54 REVIEW, verdict 5). Covers: divisibility of M54's certificate denominators, one prime.
  Reproduced by the referee, no grade word: "measured at one prime, as a control: it shows the gcd test sees genuine
  exceptional values" (same verdict).
- Notes: Stage 9 does not decide the line, so stage 10 is both the right stage and the stage needed (M54 REVIEW,
  verdict 2). Calibration for line certificates at stage L - 1 (old K64, K65).

### (AX)(ii-a) ((h0, g0), g0 != 0; stage 10 unless the title says otherwise)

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
- Missing: over Q: everything beyond M31's slices.
- Notes:
  - Coverage (M52 REVIEW verdict 14 and Addendum 2026-11-21, A6; M84 REVIEW, Addenda 2026-11-24 and 2026-11-25): every
    piece is decided mod 65521 and mod 65519 (CLAIM; the chart L != 0 on the plane by M61/IIA10W, msolve 0.11.0,
    master agreeing, checked at both primes); h0 = 0 also at 32003, 8h0 + g0 = 0 also at 32009.
  - Theorem 1 needs it only for real (h0, g0) with g0 (g0 - 4h0) > 0, at some finite stage per point (Scope of (AX) in
    Theorem 1: the elliptic region D_ell (M65) [6394de0d, proved], (AX) at finite stages [71997388, partial]).
  - No answer: X37/AX11R (stage 11, plane; X37 REVIEW addendum).
  - Details: `swarm/M52/result.md`, `rounds/R8/RESULTS.md` Sec. 1, `rounds/R8/cluster_out/M52_IIA10/`,
    `rounds/R8/cluster_out/M41_CEN3/`.
  - Jet side: at s0 = 0 five coordinate functionals of Phi_6 are necessary at every invariant stage-9 jet (Stage-10
    obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]); M52's N17 and M63's Omega_0:
    CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial].
  - At finite stages, proved at stage 17 on the whole plane g0 != 0: (AX)(ii-a) first target at finite stages
    [97361f4f, proved] by (AX)(ii-a) first target at stage 17 on the whole plane (M120 part (b)) [7be14893, proved]
    (CERT21F); this does not decide stage 10 (M120 REVIEW, Addendum 2026-12-03, What it means 2).

##### (AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0 [80ed3538]: open
(AX)(ii-a), first target, at stage 10 on the region h0 g0 (8 h0 + g0) != 0: no jet with s0 = 0 and nr2 != 0.
- Missing: over Q (on the line g0 = 6, one-prime route: 3bf648c8).
- Notes: Split by M52 into the charts L = 0 ((AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L = 0 [ae723db4,
  open]) and L != 0 ((AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0 [b9112a7a, open]), which cover the
  region (M52 REVIEW verdict 2). Coverage of the whole first target: M52 REVIEW verdict 14. The line g0 = 6 over Q by
  M83's and M85's integral-model route: (AX)(ii-a) first target on g0 = 6 [3bf648c8, open]. The plane by the one-prime
  route at 65521 (R11 I65; X43's lane, paused and unrefereed): stratum (n) of M83's skeleton is void on the region
  (M83's (n1) `[1]` mod 65521 by msolve and Groebner.jl, mod 65519 by msolve), and a3vwt's (T1f) holds with D = 1 on
  the whole region mod 65521 (two engines); CLAIM (`swarm/X43/REVIEW.md`, Check, verdicts 1-2).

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
  (777, 6) mod 65521. pcross ran at the first three points (`swarm/M52/runs/engine_pts.txt`); at the three points of
  g0 = 6 M52's chart AN only (pcross on g0 = 6: M61 REVIEW verdict 10). Tools: qexp; M52's split core. Checked by:
  pcross [ac5295d1, proved].
- b9112a7a mod 65521: CLAIM (one prime), checked (M84 REVIEW, Addendum 2026-11-24, item 4). Engines: M61's generator
  (gen.sh, chart61.py: M52's chart AN on the plane, Kummer weights (a2v, a3v, s1v, nr2, nr3) = (4, 8, 2, 2, 4));
  msolve 0.11.0 -g 2 -l 44, with -m 300 (M61/IIA10W) and without a pair cap (M84/PCAPCK); msolve master 0ae16f24 -m
  300 (M84/MPLANE) agreeing. Three `[1]` on one input (sha256 8b94098f, regenerated byte-identical by the checker;
  lint clean; 24 polynomials in 8 variables, one inverse zt nr2 h0 g0 (8h0 + g0) L' - 1): 0.11.0 -m 300 in 22 h 59 /
  111 GB (one restart, same commit), 0.11.0 without a cap in 6 h 26 / 129 GB (another F4 run), master in 7 h 22 / 183
  GB. The checker's recomputation of the chart over Q reduces to the input's rows. M61's referee (M61 wrote the
  generator): the restrictions to h0 = 1, g0 = 6 and two generic lines are `[1]` in separate runs at both primes, the
  g0 = 6 inputs being this input restricted (M61 REVIEW, verdicts 5, 7, 8). Second engine at points: pcross unit at
  stage 10 at (3, 5), (1234, 40000), (-7, 3) (M52 REVIEW verdict 8) and at seven further points mod 65521 (M61 REVIEW
  verdict 10). Tools: qexp; M52's split core; M60's weighted F4. Checked by: pcross [ac5295d1, proved]. Requests:
  M61/IIA10W, M84/PCAPCK, M84/MPLANE.
- b9112a7a mod 65519: CLAIM, checked (msolve 0.11.0, master agreeing) (M84 REVIEW, Addendum 2026-11-25, item 4).
  Engines: M61's generator (as in the 65521 entry); msolve 0.11.0 -g 2 -l 44 -m 300 (M61/IIA10W 65519d); msolve master
  0ae16f24 -m 300 (M84/MPLANE) agreeing. Two `[1]` on one input (sha256 276258d6, regenerated byte-identical by M84's
  checker; lint clean; the same rational system as the 65521 input by the checker's chart over Q): 0.11.0 in 37 h 16 /
  111 GB (no restart; its F4 statistics are 0.11.0's, not master's), master in 6 h 09 / 185 GB. Second engine at
  points: pcross unit at stage 10 at (5203, 17306), (777, 4321) and three points of g0 = 6 mod 65519 (M61 REVIEW
  verdict 10). Tools: qexp; M52's split core; M60's weighted F4. Checked by: pcross [ac5295d1, proved]. Requests:
  M61/IIA10W, M84/MPLANE.
- Missing: over Q
- Notes: On the line h0 = 1: (AX)(ii-a) first target on h0 = 1 [621bd608, open]. In DRL, chart AN on the plane gave no
  answer at 65521 (M52/IIA10, M52 REVIEW verdict 9); the weighted order decides it (the entries above, K70). The
  function-field route (`rounds/R9/IDEAS.md` I11) was set aside by M61's prior-art check: t-degree >= about 675 on a
  generic line. Calibration mod 65521 (two more formulations, the same engine, so no second check): the input 8b94098f
  with zt -> zt^4 and zt -> zt^8 (sha256 795a9829, 9492698d, the substitutions checked by the referee's parser) gave
  `[1]` in 21 min / 11.8 GiB and 66 min / 21.5 GiB against MPLANE's 7 h 22 / 184 GB (M104/P3; `swarm/M104/REVIEW.md`
  verdict 3; K70).

###### (AX)(ii-a) first target on g0 = 6 [3bf648c8]: open
(AX)(ii-a), first target, at stage 10 on the line g0 = 6 with h0 (8 h0 + 6) != 0: no jet with s0 = 0 and nr2 != 0.
- Item 6, deliverable 1: the first target on g0 = 6 with h0 (8h0 + 6) != 0, mod 65521 and 65519 (chart AN weighted
  `[1]`, chart B `[1]`, the same E0 and L'): CLAIM (two primes), reproduced (M61 REVIEW, verdict 7). Primes: 65521,
  65519. Engines: M61's chart61.py (M52's charts B and AN on the line, chart AN in the Kummer weights (2, 5, 1, 1, 2)
  and (4, 8, 2, 2, 4)); msolve 0.11.0 -g 2 -l 44 -m 300. Chart AN `[1]` at 65521 (322 s; (4,8,2,2,4) 232 s) and 65519
  (330 s), 2.5 GB, rerun by the referee ((2,5,1,1,2) at both primes, (4,8,2,2,4) at 65519; identical F4 profiles);
  chart B `[1]` at both primes (M52's inputs 1d757b93, 7757d34b); both charts split on E0 = c4 with the same L' (K59).
  The line inputs are the plane inputs of b9112a7a and ae723db4 with g0 = 6 substituted, row by row up to unit factors
  (the referee's check), so the checked plane `[1]`s decide the same systems in separate F4 runs, and M84's checker's
  chart over Q covers these inputs. Second engine at points: pcross (another exporter, no split) unit at stage 10 at
  (3, 6), (12345, 6), (40000, 6) mod 65521 and 65519 (M61 REVIEW verdict 10). This is the UNIT of charts B and AN over
  the line that stratum (u) of the route below uses (Lemma U with Lemma S, `swarm/M83/theorem.md` Sec. 0-1). Tools:
  qexp; M52's split core; M60's weighted F4. Checked by: pcross [ac5295d1, proved].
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
- Item 3: the class t = 3 mod v at 65521: CLAIM (decided: yes; the decisive mod-p steps M86 added also at 65519) (M86
  REVIEW, verdict 10); cut and cvt there: accepted in outline (verdict 6); nr2wt: accepted in outline (verdict 7);
  nr3wt: accepted in outline (verdict 8); a2vwt accepted in outline, Z2 CLAIM (verdict 9). Covers: the class t = 3 mod
  v: the stage-10 jets with s0 = 0, nr2 != 0 over h0 = t algebraic and integral at a place v above 65521 with t = 3
  mod v, h0 = 3 included: stratum (a) by the ten units of swarm/M83/theorem.md Sec. 9.2 (M86), strata (u) and (n) by
  the entries above; (c1)-(c3) do not occur in this class. Primes: 65521 (the mod-p steps M86 added also at 65519, as
  a consistency check). Engines: msolve 0.11.0 and Singular 4.4.1 (families mod p, bad sets, ideal quotients, Groebner
  bases over Q and Q(t)), python-flint (characteristic polynomials over F_p(t)). Per unit over t0 = 3: a3vwt, crt, Bs
  closed and Bn void (M85); a2vwt and Z2 by bases over Q with t a variable (M85/FRECON2, cluster-result checked, M86
  REVIEW verdict 11) with M83's certificates; cut and cvt by theta = T off the bad set and by Proposition K with theta
  = T U at its 4 + 8 points (bad set, (B1), (K1) reproduced in Singular alone on the referee's transform at both
  primes; (B2) by Lemma S); nr2wt by Corollary V0 (no (t - 3)-torsion mod p) with M83's basis over Q(t); nr3wt by
  Proposition V (VERT, VERT2: vertical torsion on y2^2 = -(9/2) y3, order 1 there) with Lemma W. Weakest inputs: Z2's
  (T1f) certificate (one engine, 65521), M83's nr2wt, nr3wt, a2vwt data (in outline), VERT/VERT2 (one engine pair).
  The class holds infinitely many t; no other class is covered by this entry, but a2vwt is closed at every class and
  Z2 off the two roots of its D (FRECON2 with M83's certificates). Uses: Corner and thick units at one residue:
  Propositions K and V (M86) [0a191581]; Lemma R with lengths: p-torsion is seen at the associated primes of the
  special fibre (M86) [0ccb5a02]; Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria
  (M85) [2e47fe33]; From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5]; Pivot
  independence of unit-pivot eliminations (M62) [a4731932]. Tools: M52's split core. Requests: M85/FRECON2,
  M85/FRECON3, M86/VERT, M86/VERT2.
- Missing: Over Q, on the one-prime route at 65521: stratum (a) at the other exceptional classes: cut, cvt at the
  other roots of their D (cut at 6, 19300 CLAIM in M86 REVIEW verdict 13; 27/5 and two quadratic factors open), crt at
  the roots of its D, Z2 at the two roots of its D, nr2wt and nr3wt at the roots of M83's lists where no torsion test
  was run, Bs and Bn at residues of degree > 1; strata (c1)-(c3); then every class at the same prime. Stratum (u)
  rests on the mod-p entry below (M61 REVIEW, verdict 7), a CLAIM like every mod-p `[1]`.
- Notes:
  - The test bed of the route from a mod-p UNIT to a statement over Q: a jet over the line is sorted by its valuations
    at a place v above p into strata (`swarm/M83/theorem.md` Sec. 6): (u) integral with nr2 a unit (excluded by the
    UNIT mod p), (n) integral with v(nr2) > 0, (a) a non-integral jet coordinate, (c1) t not integral, (c2), (c3) a
    guard in the maximal ideal. Stratum (a) reduces to boundary points of charts of an integral model, excluded by
    From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5, proved] (arc form) and Family
    form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85) [2e47fe33, proved] (family form,
    t a ring variable).
  - The units and their state: `swarm/M83/REVIEW.md` verdicts 6-11, `swarm/M85/REVIEW.md` verdicts 2-10 and the
    cluster-result addendum, `swarm/M86/REVIEW.md` verdicts 6-11 (the class t = 3 mod v, closed with Corner and thick
    units at one residue: Propositions K and V (M86) [0a191581, proved]); M85's entry above says "not decided" for
    that class: it is superseded there by M86's entry. What a one-prime method cannot do (the special lines outside
    D_ell cannot be dropped) and the plane's prospects: `swarm/M85/REVIEW.md`, Open ends 3-4; K84.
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
  by `u2g0.py` (record `rounds/R9/cluster_out/M41_CEN3q/u2g0.py.txt`). Exact at stage 15 on the whole line: (AX)(ii-a)
  on h0 = 0 at stage 15 (M120 Theorem A) [1656a3b7, proved]; stage 10 here stays open.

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
- Notes: At stage 15 the points (-1, 8), (1, -8) lie off Z' of (AX)(ii-a) at stage 15, generic (astra-AX, M112)
  [dfb7c033, proved] (exact).

#### (AX)(ii-a) on h0 = 0 fails at stage 9 at finitely many g0 [b99154b5]: open
On h0 = 0, (AX)(ii-a) at stage 9 fails at finitely many g0; all these points are unit at stage 10.
- [CLAIM] Stage 9 fails at finitely many g0 (hits at 8 of the 15 primes 211-283), all unit at stage 10 (K7; M41 v5:
  accepted as calibration, each point mod p). Tools: M41's census engines [partial]; qexp.
- CLAIM (three primes): on h0 = 0 the stage-9 exceptional g0 are the roots of the eliminant of degree 1316 in u = g0^2
  (at most 2632 values), checked against the census at 229 and 251, and stage 10 is unit on all of them (M52 REVIEW,
  verdict 12 and Addendum 2026-11-21, A5). Primes: 65521, 32003, 65519 (the eliminant alone also at 229, 251, 223). at
  65521 its F_p-roots +-26364 are census hits, unit at stage 10 (verdict 12); none at 32003 and 65519. Tools: M41's
  census engines [partial]; qexp. Requests: M41/CEN3, M41/CEN3c, M41/CEN3q.

#### (AX)(ii-a) first target at finite stages [97361f4f]: proved
(AX)(ii-a) first target at finite stages: for every real (h0, g0) with g0 != 0 there is a finite nominal stage L,
which may depend on the point, such that every real invariant stage-L jet over (h0, g0, 0) has nr2 = 0 (in the sense
of (AX) at finite stages [71997388, partial]). (AX)(ii-a) first target [f55883cb, open] implies it (L = 10).
- Part of: (AX) at finite stages [71997388, partial]
- [exact] [7be14893] can move to proved. [7be14893] gives L = 17 at every real (h0, g0) with g0 != 0. That is the
  statement of [97361f4f] (first target at finite stages) with a uniform stage, so [97361f4f] is proved as well (M120
  REVIEW, Addendum 2026-12-03, What it means 1; Theorem B ACCEPTED, grade 1). Stage 17. One stage, L = 17, for the
  whole plane g0 != 0, h0 = 0 included.
- Notes: With (AX)(ii-a) second target [dc3f3ff7, proved] (stage 10, all (h0, g0)) and truncation, nr2 = 0 gives n2 =
  0. This is the (ii-a) hypothesis of Theorem 1, container form: (AX)(i) replaced by pi(E_T(R)) [30948700, proved] at
  finite stages on D_ell,0 = {g0 (g0 - 4h0) > 0} (M120 REVIEW, addendum 2026-11-30). Stage-10 results stay in
  (AX)(ii-a) first target [f55883cb, open] and its parts; results at other stages are parts here.

##### (AX)(ii-a) first target at stage 17 on the whole plane (M120 part (b)) [7be14893]: proved
For every real (h0, g0) with g0 != 0, every real invariant stage-17 jet over (h0, g0, 0) has nr2 = 0.
- CERT21F: part (b) is proved. kappa^2 g^17 r2 lies in the kappa-homogenised ideal of the 47 selected stage-17
  equations with b and g free (`lane/raw_m7.json`), degree 21. ... Theorem B (`PROOF_B.md`) with A = 2, I = 0, C = 17,
  D = 21: ACCEPTED (exact, computer-assisted). For every real (h0, g0) with g0 != 0, h0 = 0 included, every chi in
  J_17(h0, g0, 0) has nr2 = 0 (M120 REVIEW, Addendum 2026-12-03, grade 1). The identity DEN * kappa^2 g^17 r2 = sum of
  359834 terms NUM_i m_i F_(j_i) on `swarm/M120/lane/raw_m7.json` (sha256 0242d497..), 44 of 47 generators used, DEN
  379038 bits; at kappa = 1, g^17 nr2 lies in the ideal of the 47 equations over Q. Certificate: M135/CERT21F (job
  31411073; CERT21D's lifting continued with M135's blocked code); on the cluster,
  `../out/M120/LUPROBE21B/cert_D21_k_2_g_17_r2.cert`, 34.1 GB, sha256 c1323f72..e628, not in git (kept; a durable copy
  with the same sha256 is in the pool, ORCH/CERTCOPY, `rounds/R15/JOBS.md` 12-03 13:44). Checked by maccert.py's exact
  check on all 720379 columns and certcheck.py in the job, and by the referee's refcheck.py (FLINT) and certcheck.py
  in M120/REFCHK21 (job 31478324), exit 0 each. Relative to M112's selected equations at cutoff 7 with two exporters,
  the footing of (AX)(ii-a) first target on g0 = -2 h0 and g0 = 8 h0 at stage 17 (M120 Theorems A', A'') [c7ef351f,
  proved]. `swarm/M120/PROOF_B.md` marked proved on 3 Dec (4f41b8b; M120 REVIEW, Addendum 2026-12-03, Important 2).
  Tools: astra-AX's selected stage-15/17 equations (M112; second exporter M120); M120's certificate pipeline and
  checkers (maccert.py, dixon_abcd.c; certcheck.py, refcheck.py); M135's blocked lifting for M120's certificate
  pipeline (dixon_abcd.c, maccert.py). Requests: M120/LUPROBE21B, M120/CERT21D, M135/CERT21F, M120/REFCHK21.
- P1-P5 (mod p). CLAIM (one prime, 2147483647, unless two are named). ... All four: CLAIM (mod p, one prime) (M120
  REVIEW, verdict 11 and Addendum 2026-11-30); UNIVPURE7: K_18 = 0 for the universal stage-17 ideal is now found by
  two engines ... Still CLAIM (mod p, one prime) (Addendum 2026-12-03, grade 3). Engines: M120's probe (luprobe.py,
  dixon_abcd.c, ABCD_S32 for degree 21); Singular for UNIVPURE8 and UNIVPURE7. Universal pure degree of the 47
  selected stage-17 equations (b, g free, homogenised with kappa): no form phi(kappa, b, g) with phi r2 in the
  degree-D piece for D = 18, 19, 20 (LUCERT18, LUCERT19, LUCERT20B; both parities); at D = 21 kappa^2 g^17 r2 lies in
  it (LUPROBE21B, parity 1: K_21 of dimension 82, 63 monomials, all with g^3 and kappa). At stage 19 (M = 8;
  UNIVPURE8, Singular) the line b = g has its first forms at degree 18 and the universal ideal none at 17-18. K_18 = 0
  also by Singular (M120/UNIVPURE7: the same dim I_18 = 88909 / 89076 per parity; degree 19 timed out, no answer; M120
  REVIEW, Addendum 2026-12-03, grade 3), so the universal pure degree 21 is minimal mod p (one prime). Tools:
  astra-AX's selected stage-15/17 equations (M112; second exporter M120); M120's certificate pipeline and checkers
  (maccert.py, dixon_abcd.c; certcheck.py, refcheck.py). Checked by: Singular [8940ea6a, open]. Requests:
  M120/LUCERT18, M120/LUCERT19, M120/LUCERT20B, M120/LUPROBE21B, M120/UNIVPURE8, M120/UNIVPURE7.
- Notes:
  - Proved by one universal identity (CERT21F, entry above), so the parts below are now special cases: E2, E3 of
    (AX)(ii-a) first target on g0 = -2 h0 and g0 = 8 h0 at stage 17 (M120 Theorems A', A'') [c7ef351f, proved] are
    instances; E1, stage 15 on h0 = 0, is stronger there and stands. (AX)(ii-a) first target [f55883cb, open] (stage
    10) stays open: this does not decide stage 10 (M120 REVIEW, Addendum 2026-12-03, What it means 2). Exact on parts:
    (AX)(ii-a) at stage 15, generic (astra-AX, M112) [dfb7c033, proved] (stage 15 off Z'), (AX)(ii-a) on h0 = 0 at
    stage 15 (M120 Theorem A) [1656a3b7, proved] (stage 15), (AX)(ii-a) first target on g0 = -2 h0 and g0 = 8 h0 at
    stage 17 (M120 Theorems A', A'') [c7ef351f, proved]. Sub-families of jets on the whole plane (they decide no
    point; M120 REVIEW verdicts 4, 6, ACCEPTED, exact): for t_{2,1} = t_{3,1} = 0 the target holds at stage 15 at
    every (h0, g0) with g0 != 0, by one identity kappa^3 g^13 r2 (MODELCERT); for t_{2,1} = .. = t_{6,1} = 0 also by
    kappa^2 g^13 r2 at degree 17 (E4). Why the universal degree is the line degree plus 3 (18 -> 21) is open (M120
    REVIEW, open question 2). The gap of 3 (pure-g target against the line b = g) recurs in every weighting tested on
    the models: D, M123's weights with beta = 0 and beta = 1 (3 or 4). It is a property of the ideal, not of M120's
    weights (M127 REVIEW verdict 8, mod p).
  - M123's weights transported to M112's unknowns (M127; CLAIM (mod p) and heuristic, M127 result.md Section 3, M127
    REVIEW verdicts 7, 8):
  - In the lane's transport (beta = 0: r_k 2k, i_k 2k-1, b_k 2k+1, t_k1 2k-3, eps 2) there is no cheaper certificate.
    The lines b = 0 and b = g have their first r2-forms at degree 31 and 32 (Singular, mod 2^31-1; b = g also mod
    2^31-19; none at 20-28 by M127's probe as well). So no pure-g target exists below 32 (dense block 428 GB), and the
    gap of 3 predicts about 35 (about 2.9 TB), against 578 GB at D = 21.
  - In the equally consistent transport beta = 1 (r_k 2k-2, b_k 2k-1, i_k 2k+1, t_k1 2k+1) the line b = g starts at 30
    (b = 0 at 29). The gap predicts a universal pure-g target at 33-34, with a block of 226-410 GB. Untested; mod p
    only >= 30 is known (M127 REVIEW, open question 1).

###### (AX)(ii-a) at stage 15, generic (astra-AX, M112) [dfb7c033]: proved
Let rho = h0^2 and gamma = -g0/(2 h0). The (h0, g0)-plane has a proper Zariski-closed set Z', containing h0 g0 = 0 and
given by a rank condition in (rho, gamma) (not explicit), such that for every complex (h0, g0) off Z' every invariant
stage-15 jet over (h0, g0, 0) has n2 = 0 (nr2 = ni2 = 0). Off Z' lie (-1, 2), (1, -2), the points of
`swarm/M112/review/membership_ii-a.txt` and their images under (h0, g0) -> (-h0, -g0); real points off Z' are dense.
- Verdict 4, (ii-a) at stage 15 on a nonempty Zariski-open set: ACCEPTED, exact, computer-assisted. ... Verdict 5,
  (ii-a) at (h0, g0) = (-1, 2) and (1, -2): ACCEPTED, exact (M112 REVIEW, Addendum 2026-11-28, which replaces
  "accepted in outline" in verdicts 4-5). Engines: FLINT fraction-free elimination (parameter_rank.c); Singular over
  Q(p, g) (symII.sing). Rank of the 17 polynomials' Macaulay matrix A (4812 x 4430) over Q(rho, gamma): upper bound
  |O| - nu = 813 on two engines (FLINT fraction-free elimination; Singular over Q(p, g)) with three runs (cluster job
  30779733, a clean workstation rerun, the experiment's own), lower bound by one rank mod 32003 at (7, 5); then the
  kernel lies on O and r2, t2,1 are in the ideal, (6) gives i2 = 0. Divisions only by monomials in rho, gamma.
  Membership of a rational point: one rank mod p (`review/membership.py`), exact given the bound. Relative to the
  experiment's jet code (M112 v1-2), which M120's exporter2 reproduces (M120 v10). Tools: astra-AX's selected
  stage-15/17 equations (M112; second exporter M120). Checked by: Singular [8940ea6a, open]. Requests: M112/AXREPRO.
- Notes:
  - The experiment (an agent that saw only its `STATEMENT.md`) stopped at h0 = 0 (no constant pivots there), which
    (AX)(ii-a) on h0 = 0 at stage 15 (M120 Theorem A) [1656a3b7, proved] closes. Making Z' explicit is open (M112
    REVIEW, Ideas 1); the points of Z' in pi(E_A(R)) cap D_ell,0 are what Theorem 1 would still need from this route.
  - On 8h0 + g0 = 0 the points (-1, 8), (1, -8) lie off Z' (membership run), so (ii-a) holds there at stage 15; the
    stage-10 line is (AX)(ii-a) first target on 8h0 + g0 = 0 [c4655d1a, open].
  - The same method for (i) at stage 15 (M112 verdicts 6-7, ACCEPTED, one engine) is evidence on (AX)(i) at finite
    stages [f785685f, partial].

###### (AX)(ii-a) on h0 = 0 at stage 15 (M120 Theorem A) [1656a3b7]: proved
For every real g0 != 0, every invariant stage-15 jet over (0, g0, 0) has nr2 = 0; with (AX)(ii-a) second target
[dc3f3ff7, proved] (stage 10, hence stage 15 by truncation) n2 = 0. So (ii-a) holds at stage 15 on the whole line h0 =
0.
- E1, Theorem A (part (a)). For every real g0 != 0, every chi in J_15(0, g0, 0) has nr2 = 0 (no exceptional set). ...
  ACCEPTED (exact, computer-assisted; relative to M112's recursion, PROOF.md Sec. 1-2, as M112's own result) (M120
  REVIEW, verdict 1). Identity: g^5 nr2 lies in the ideal of the 29 selected stage-15 equations at b = 0 over Q
  (homogenised DEN kappa^11 s^5 r2, degree 18, 25388 terms, DEN 27480 bits). Certificate 176 MB, not in git: sha256
  aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399, rebuild command in `swarm/M120/PROOF_A.md`.
  Equations by two exporters, certificate by both checkers. Uses: (AX)(ii-a) second target [dc3f3ff7]. Tools:
  astra-AX's selected stage-15/17 equations (M112; second exporter M120); M120's certificate pipeline and checkers
  (maccert.py, dixon_abcd.c; certcheck.py, refcheck.py).
- Notes: The stage-10 statement on this line, (AX)(ii-a) first target on h0 = 0 [dc3541db, open], stays open (CLAIM):
  this does not decide stage 10. It fills the h0 = 0 gap of (AX)(ii-a) at stage 15, generic (astra-AX, M112)
  [dfb7c033, proved] (Z' contains h0 = 0).

###### (AX)(ii-a) first target on g0 = -2 h0 and g0 = 8 h0 at stage 17 (M120 Theorems A', A'') [c7ef351f]: proved
For every real h0 != 0, every invariant stage-17 jet over (h0, -2 h0, 0) or over (h0, 8 h0, 0) has nr2 = 0 (so n2 = 0
with (AX)(ii-a) second target [dc3f3ff7, proved]).
- E2, Theorem A' (line g0 = -2 h0, stage 17). ... ACCEPTED (exact, relative to M112's recursion at cutoff M = 7). ...
  E3, Theorem A'' (line g0 = 8 h0, stage 17). As E2 on b = -g/4 ... ACCEPTED (same footing) (M120 REVIEW, verdicts 2,
  3). Identities DEN * kappa^13 s^3 r2 on raw_m7_bg (27649 terms, DEN 45909 bits; sha256 fc2e6b09..) and on
  raw_m7_b-g4 (27507 terms, DEN 48328 bits; sha256 c237dd59..), certificates not in git; both checkers; systems by two
  exporters. Truncation at M = 7 checked at one point (M120 v2). Uses: (AX)(ii-a) second target [dc3f3ff7]. Tools:
  astra-AX's selected stage-15/17 equations (M112; second exporter M120); M120's certificate pipeline and checkers
  (maccert.py, dixon_abcd.c; certcheck.py, refcheck.py).
- Notes: Both lines lie in D_ell,0 (g0 (g0 - 4h0) = 12 h0^2, 32 h0^2); g0 = 8 h0 is not the line of (AX)(ii-a) first
  target on 8h0 + g0 = 0 [c4655d1a, open]. Any rational line of the plane is a 20-45 min workstation certificate
  (`swarm/M120/lane/linechain.sh`); lines do not add up to a region.

#### E_A(R) meets D_ell,0: a certified real E_A jet, end of a real arc of E_T(R) (M92) [5b284e96]: proved
In M40's model (M56's lift to Q), E_A(R) cap D_ell,0 is not empty (E_A, D_ell,0, q, Pi as in Theorem 1, restricted
container form: pi(E_T(R)) cup (pi(E_A(R)) x {0}) [4fdfb117, proved]): there is a real invariant stage-9 jet y over
(h, g, 0), h = 0.53923353998100440129..., g = -0.38080194651378758724..., with g (g - 4h) = 0.96637484906983... > 0,
q(y) = 0.10462246365251336217... != 0, (1, -1) in Pi(y) and rank C(y) = 26; it is a regular zero of E_A's 56 x 56
system at s = 0 in the free set of s = 0 (e7_0 = 0.33056767246119617 held, e8_* = 0), and the limit, as s -> 0 from
either side, of a real-analytic arc of E_T(R) inside D_ell.
- E_A(R) cap D_ell,0 is not empty. ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine) for the
  point; heuristic for the 24 further half-arcs ... The certified point is the s -> 0 end of two real half-arcs of
  E_T(R) (M92 REVIEW, verdict 1). Stage 9. Engines: the prior-art check's float64 Newton (ea_newton0.py); the
  referee's ball system AcbS0 (ea_cert.py). Found by the prior-art check (Newton at s = 0 from the end of M81's arc
  16779, minus); rerun digit for digit. Krawczyk at 512 bits on a box of relative radius 2^-120 around a real midpoint
  (margin 4.1e-29; conjugation-symmetric box, so the zero is real), the Jacobian checked against central differences
  (K24), a 26 x 26 minor of C excluding 0 (with bcdabf6c). The arc: E_T's system with s free has a Jacobian minor q^2
  det J != 0 there (implicit function theorem, the referee's argument). That M81's arc is one of the two: numerical.
  Free coordinates of s = 0: On s = 0 the free set of M56's Q-model is {e7_0, e8_0, e8_2, e8_5, e8_6} (M92) [00532e3d,
  open]. No second jet engine yet (JetSys; CORE10 and M70's cores are invalid at s = 0). Tools: M40's engine [open].
- Notes: Answers the open part of Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R)) x {0}) [4fdfb117,
  proved]: Theorem 1 needs the (AX)(ii-a) first target [f55883cb, open] at real points that exist. E_A is not small
  (heuristic, K88). Stage 10 has not been tested at this jet (M63's five functionals at s = 0, f306189d).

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
  - The exact condition behind Lemma N (X50 REVIEW verdicts 1-7): a characteristic-0 point with theta != 0 cannot
    reach q exactly when u (p theta)^N lies in I with u(q) != 0 (pi for p in the arc form) (Valuative lift criterion:
    characteristic-0 centres above p are the points of V(I : (p theta)^oo) (X50) [029cccaf, proved]). Corollary T is
    one sufficient test of it. (T2) is not necessary: I = (p theta, theta^2) has theta^2 in I but p-torsion in every
    S/(I + theta^k), k >= 2. Under (T1), theta^k lies in I_q exactly when every p-torsion class of S/(I + theta^k)
    lifts to S/I. Exact consequences f with (p theta)^a f in I may be adjoined to I before (T2) is tested.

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
    REVIEW, Errors 1). Lemma R is generalised to thick special fibres by Lemma R with lengths: p-torsion is seen at
    the associated primes of the special fibre (M86) [0ccb5a02, proved]; at the corners of g0 = 6 it was replaced by
    Proposition K (Corner and thick units at one residue: Propositions K and V (M86) [0a191581, proved]).
  - Applied: (AX)(ii-a) first target on g0 = 6 [3bf648c8, open] (at 65521). Related: From a mod-p UNIT to
    characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5, proved] (the arc form); K84.
  - Shorter proof of Lemma E (X50 REVIEW verdict 11): select n rows with a unit Jacobian minor at q. Their quotient is
    standard etale over the regular A, so its local ring is a domain, and a prime over the generic point of A is 0.
    This replaces EGA IV 18.4.7 and the strict henselisation. Lemma E': the hypothesis that J Q(t)[x] is
    zero-dimensional is not needed for the closure implication, because Lemma G' holds at every prime of Lambda[x]
    over p (M85's `theorem.md` statement does not carry it). The exact condition that all these tests certify:
    Valuative lift criterion: characteristic-0 centres above p are the points of V(I : (p theta)^oo) (X50) [029cccaf,
    proved].

#### Lemma R with lengths: p-torsion is seen at the associated primes of the special fibre (M86) [0ccb5a02]: proved
M86's Lemma L (swarm/M86/theorem.md Sec. 1): Lemma R with lengths, in general form. Let R be a noetherian ring, pi in
R, M a finitely generated R-module, Gamma(M) its pi-power torsion and q a prime of R containing pi. (Lemma L1)
Gamma(M)/pi Gamma(M) is a submodule of M/pi M, and pi is a nonzerodivisor on M_q if and only if it is one on M_P for
every associated prime P of M/pi M contained in q. (Lemma L2) Let P be a minimal prime of M/pi M. The primes Q of
Supp(M) strictly contained in P are finitely many minimal primes of M, none of them contains pi, and l(M_P/pi M_P) =
e_P + l(M_P[pi]) with e_P the sum over these Q of l(M_Q) l(R_P/(Q + pi) R_P). (Theorem L) If M_q/pi M_q has no
embedded primes and at every minimal prime P of M/pi M contained in q the length l(M_P/pi M_P) is at most the sum over
these Q of l(M_Q) c_{P,Q} for some integers 0 <= c_{P,Q} <= l(R_P/(Q + pi) R_P), then pi is a nonzerodivisor on M_q;
conversely, if it is, these bounds hold with equality for c_{P,Q} = l(R_P/(Q + pi) R_P). (Corollary R) M85's Lemma R:
if M = R/J, M_q/pi M_q is reduced and each of its minimal primes contains a prime of Supp(M) not containing pi, then
pi is a nonzerodivisor on M_q. (Corollary T) If for every associated prime P of M/pi M contained in q there is a
finitely generated module M' with M_P isomorphic to M'_P and pi a nonzerodivisor on M'_P, then pi is a nonzerodivisor
on M_q.
- Lemma L1, Lemma L2, Theorem L, Corollaries R and T: ACCEPTED (proved); Corollary S: accepted in outline (M86 REVIEW,
  verdict 1). Commutative algebra, no computation. L1: Gamma ∩ pi M = pi Gamma, Nakayama on Gamma_q. L2: chi(Y) =
  l(Y/pi Y) - l(Y[pi]) is additive (snake lemma) and is evaluated on a prime filtration of M_P (associativity formula
  in dimension <= 1). Theorem L: L2 turns the length bound into M_P[pi] = 0 at each minimal prime, (L1) says these are
  all associated primes, then L1. The examples of theorem.md Sec. 1 Remarks 1-4 were checked ((L1) is sufficient, not
  necessary). Lemma L1 alone (Corollary T, the transfer form) is what closed the line's units at t = 3 mod v (M86
  REVIEW verdicts 3, 5); the length comparison of Theorem L was not needed there and was not tested on the line.
- Notes:
  - Generalises M85's Lemma R (Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85)
    [2e47fe33, proved]): the special fibre may be thick. The step that lifts a mod-p statement to p-torsion-freeness
    in (AX)(i)'s Route C (R11 IDEAS I67) is this lemma: check (L1) and the lengths modulo p and the multiplicities
    over Q (theorem.md Sec. 2), or transfer at each associated prime of the special fibre (Corollary T).
  - Applied on g0 = 6: Corner and thick units at one residue: Propositions K and V (M86) [0a191581, proved],
    (AX)(ii-a) first target on g0 = 6 [3bf648c8, open].

#### Corner and thick units at one residue: Propositions K and V (M86) [0a191581]: proved
M86's lemmas for the units of M83's cover at one residue t0 (swarm/M86/theorem.md Sec. 3-4), in the notation of M85's
family form: A = Z_(p)[t, 1/g], S = A[x], I the chart ideal, Ibar its image in Sbar = S/pS, J_k = I + theta^k, q a
maximal ideal of S containing p, O the local ring of Sbar at q. (Lemma B) In a corner chart with boundary variables T
and U and a corner point q, T lies in Ibar O if and only if q does not lie in V((Ibar + (T^2, T U)) : T). (Proposition
K) If at a corner point q (B1) (Ibar + (T^2, T U)) : T generates the maximal ideal of O, (B2) some prime of O
containing Ibar + (U) does not contain T, (K2) p is a nonzerodivisor on S_q/(I + T)_q and (K3) p is a nonzerodivisor
on S/(I + U) localised at the preimage in S of the prime (Ibar + (T U)) : T of O, then p is a nonzerodivisor on S_q/(I
+ T U)_q; if moreover (K1) T U lies in Ibar O, then T U lies in I_q. (Corollary M'') If (B1) and (B2) hold at every
point of a finite set Z = V(pZ) of corner points, then (K1) holds at all of them if and only if T U lies in Ibar +
(T^2) + T U pZ. (Proposition V) Let theta be the boundary variable of a chart with one boundary variable and pi0 the
minimal polynomial of t0 over F_p. If p is a nonzerodivisor on (S/J_k)_P at every prime P contained in q with P ∩ A =
pA, and every associated prime P of Sbar_q/(Ibar + theta^k)_q that contains pi0 has theta in Ibar Sbar_P and p a
nonzerodivisor on (S/(I + theta))_P, then p is a nonzerodivisor on (S/J_k)_q. (Lemma G_Lambda) The first condition
holds at every such P when a finite set G, monic for a monomial order with coefficients in the local ring of A at pA,
is a Groebner basis over Q(t), every generator of J_k reduces to 0 modulo G, and J_k F_p(t)[x] has the leading ideal
of G. (Corollary V0) The second condition is void when pi0 is a nonzerodivisor on Sbar/(Ibar + theta^k). (Lemma V2)
theta lies in Ibar Sbar_P for every associated prime P of Sbar/(Ibar + theta^k) that contains pi0 if and only if no
associated prime of the pi0-power torsion of Sbar/(Ibar + theta^k) contains ((Ibar + theta^2) : theta) + (pi0).
- Lemma B, Lemma D, Proposition K, Lemma M, Lemma M', Corollary M'': ACCEPTED (proved) (M86 REVIEW, verdict 3); Lemma
  G_Lambda, Proposition V, Corollary V0, Lemma V2, Lemma W: ACCEPTED (proved) (M86 REVIEW, verdict 5). Proposition K:
  with (B1), (Ibar + T U) : T = c + (T^n) for a prime c with O/c a DVR in T (Lemma D); (B2) is n = infinity, then Ibar
  + T U = (Ibar + T) ∩ c, and M83's Lemma N applied to (I + T)_q ∩ (the p-saturation of (I + U)_q) gives the claim; no
  reducedness and no knowledge of the embedded primes of Ibar + T is needed. Proposition V: Lemma L1 of Lemma R with
  lengths: p-torsion is seen at the associated primes of the special fibre (M86) [0ccb5a02, proved] sorts the
  associated primes of the special fibre into dominating ones (a statement over the DVR A_(p): bases over Q(t)) and
  vertical ones (Lemma N at P with k = 1). The chart-specific lemmas of the line g0 = 6 (Lemma S: (B2) from
  characteristic polynomials over F_p(t) on the boundary family of B_s; (K3) from B_s; Lemma W: (T2f) of nr3wt with k
  = 1 off y3 = 0 from a3vwt) are ACCEPTED in verdicts 4 and 5. Uses: Lemma R with lengths: p-torsion is seen at the
  associated primes of the special fibre (M86) [0ccb5a02]; Family form of the thick-boundary Nakayama step; etale and
  reduced-fibre criteria (M85) [2e47fe33]; From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)
  [cec55bc5].
- Notes:
  - Applied: (AX)(ii-a) first target on g0 = 6 [3bf648c8, open] (the class t = 3 mod v at 65521: cut, cvt by
    Proposition K with theta = T U at the 4 + 8 bad corner points; nr2wt by Corollary V0; nr3wt by Proposition V).
  - What they replace: a certificate for theta = T U (M85/CERTP: out of memory at 128-380 GB) by mod-p tests of a
    minute; Groebner bases over Q with t a variable for thick units (M85/FRECON nr2wt: Singular over Q unfinished in
    80000 s) by the bases over Q(t) plus one ideal quotient modulo p.
  - Sharpenings (X50 REVIEW verdicts 12-13). In Proposition K, (K3) may be replaced by the existence of one prime of I
    + (U), not containing p, inside the preimage of c; (K3) gives one. The proof is the gluing of p-torsion-free C_1 =
    I + T and C_2 = that prime along Ibar + TU = (Ibar + T) ∩ c. Proposition V transfers at a vertical prime from any
    order j <= k at which both tests hold.

#### Valuative lift criterion: characteristic-0 centres above p are the points of V(I : (p theta)^oo) (X50) [029cccaf]: proved
X50's valuative lift criterion (swarm/X50/principle.md Sec. 1-2). Let p be a prime, A = Z_(p), S a finitely generated
A-algebra, I an ideal of S, theta in S, L = I : (p theta)^infinity and q a prime of S containing p. (a) There are a
valuation ring O of characteristic 0 with p in its maximal ideal m_O and a ring map phi: S -> O with phi(I) = 0,
phi(theta) != 0 and phi^(-1)(m_O) = q if and only if L is contained in q. Equivalently, no such phi has centre q if
and only if u (p theta)^N lies in I for some N >= 0 and some u in S outside q. (b) If moreover S/q is a field and L is
contained in q, then O in (a) can be taken to be the local ring of the ring of integers of a number field at a prime
above p. (c) Let X be the affine scheme over Q of finitely many polynomials with coefficients in A (guards required
nonzero written as z g - 1 with z a coordinate); homogenise them in (X_0 : ... : X_n) and let S_i be the polynomial
ring over A in the X_j / X_i, with the dehomogenised equations I_i, theta_i = X_0 / X_i and L_i as above. Then X has
no point over Q-bar if and only if L_i + p S_i = S_i for every i. (d) Let k >= 1 with theta^k in I_q + p S_q (T1).
Then theta^k lies in I_q if and only if every p-torsion element of S_q / (I + theta^k S)_q is the image of a p-torsion
element of S_q / I_q. With I^h = I : p^infinity, some theta^k lies in I^h_q (equivalently: for some k, theta^k lies in
I^h_q + p S_q and p is a nonzerodivisor on S_q / (I^h + theta^k S)_q) if and only if L is not contained in q. (e) For
S = A[theta], I = (p theta, theta^2) and q = (p, theta): theta^2 lies in I and L = S, while theta does not lie in I +
p S and p is a zero divisor on S / (I + theta^k S) for every k >= 2.
- Local criterion: ACCEPTED (proved) (X50 REVIEW, verdict 1); closed-point converse over a number field: ACCEPTED
  (proved) (verdict 2); finite projective cover and global equivalence: ACCEPTED (proved) (verdict 3); sharp
  thick-torsion test: ACCEPTED (proved) (verdict 6); counterexamples: ACCEPTED (verdict 7). Standard commutative
  algebra, read line by line and re-derived by the referee: V(L) is the closure of V(I) ∩ D(p theta); dominating
  valuation rings (Stacks 00IA); height theorem and dimension formula over the universally catenary Z_(p) (Stacks
  0BBZ, 02IJ) for (b); snake lemma and Nakayama for (d). Part (d) in the form stated here is the referee's (X50's l.
  66 adds an unneeded hypothesis, REVIEW Errors 5). (d) and (e) checked in Singular over Z: ten ideals (membership and
  the lifting test agree) and the example (e) at p = 65521.
- Notes:
  - What it says: the lifting lemmas certify one local condition. A characteristic-0 point with theta != 0 cannot
    reduce to the centre q exactly when u (p theta)^N lies in I with u(q) != 0. Lemma N and Corollary T (From a mod-p
    UNIT to characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5, proved]), the family form (Family form of
    the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85) [2e47fe33, proved]), the associated-prime
    tests (Lemma R with lengths: p-torsion is seen at the associated primes of the special fibre (M86) [0ccb5a02,
    proved], Corner and thick units at one residue: Propositions K and V (M86) [0a191581, proved]) and the pointwise
    valuation arguments of X45, X47 and X48 are sufficient tests of it.
  - In (d) a p-torsion element is one killed by p: the test is that M[p] -> (M/B)[p] is onto, M = S_q / I_q, B =
    theta^k M (snake lemma: its cokernel is B / pB since B lies in pM; Nakayama). Read as p-power torsion, (d) fails:
    S = A[theta], I = (p^2, theta - p), k = 1 give M = Z_(p) / p^2 and B = pM != 0, yet every p-power torsion class of
    M / B lifts (`swarm/X54/REVIEW.md` verdict 5).
  - (T2) is not necessary ((e)). Exact consequences f with (p theta)^a f in I may be adjoined to I before (T2) is
    tested (X50 REVIEW verdict 6).
  - (b) and (c): on a chart with exact equations, a closed point of V(L mod p) is the reduction of a number-field
    point of the guarded system, that is, a counterexample. Passing all chart tests of a projective cover at p is
    equivalent to emptiness over Q, at every prime. So the global test is the problem over Q itself, and the gain is
    local. Charts with only necessary rows (adapted charts) keep the exclusion direction only.
  - Known results, not new mathematics; new to the graph as the necessary-and-sufficient form. K84.

#### Zero torsion on the wt-boundary of (ii-a)'s chart N: a 2 x 2 determinant 8 h0 tau (M98) [71ee0c04]: proved
(AX)(ii-a)'s chart N at stages 9 and 10: the rows of M52's split core with s1v -> nr2 s1v, nr3 -> nr2 nr3, a4v (and at
stage 10 a5v) eliminated with unit pivots and the row of a5v (stage 9) or a6v (stage 10) dropped, (h0, g0) symbolic,
tau = g0/2 - h0. The top form of a row is its part of maximal weight for wt = (2, 4, 1, 1, 2) on (a2v, a3v, s1v, nr2,
nr3); Z is the common zero set of the top forms in P(2, 4, 1, 1, 2). Off h0 g0 (8h0 + g0) = 0: (a) on nr2 = 0 the top
forms of the two rows of lowest weight, c4 and c0, are unit multiples of s1v (3 h0 a3v + 2 a2v^2) and of s1v ((4h0 -
5g0) h0 a3v - 2 g0 a2v^2), whose determinant in the basis (s1v a3v, s1v a2v^2) is 8 h0 tau; (b) every top form
vanishes on Gamma = {nr2 = s1v = 0, 3 h0 a3v + 2 a2v^2 = 0}; (c) on S = {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0} every top
form is tau s1v times a polynomial over Q(h0); (d) a surface {nr2 = 0, a3v = c a2v^2} lies in Z iff g0 = 2h0 and c =
-4/(3 g0); (e) the top forms are jointly quasi-homogeneous with h0 and g0 of weight 1, so the dimension of Z is
constant on the lines through the origin of the (h0, g0)-plane.
- The 2 x 2 mechanism ... ACCEPTED (exact over Q; two pipelines) (verdict 1); Gamma ... ACCEPTED (exact; two
  pipelines) (verdict 2); S ... ACCEPTED (exact; two pipelines) (verdict 3); the surface ansatz ... ACCEPTED (exact
  over Q; two pipelines) (verdict 4); New, exact: the top forms are jointly quasi-homogeneous with h0 and g0 of weight
  1 (verdict 5) (M98 REVIEW). Stage 9, 10. Engines: M98: M83's generator chart72Q.py (flint, Taylor substitution) and
  flint/Singular analysis; the referee: own reading of M52's core JSON, elimination by flint resultants, analysis in
  Singular over Q(h0) (h0 a parameter), minAssGTZ over Q. Z is the zero set of the generators' top forms (what M83's
  wt-charts see as systems); it contains the boundary of the closure of the solution set and may be larger. (a)-(d)
  say: g0 does not enter the relation 3 h0 a3v + 2 a2v^2 = 0 (c4's top form), and enters only through tau in c0 + g0
  c4 = -4 h0 tau s1v a3v (unit factors dropped). At (3, 6), (5, 10), (-1, -2) the only top-dimensional component of Z
  is S (projective dimension 2); at (3, 7), (1, -3), (6, 6) Z has projective dimension 1 (exact at these points).
  Tools: M52's split core.
- Notes:
  - Census (CLAIM, `swarm/M98/REVIEW.md` verdict 5): off the guards g0 = 2h0 is the only dimension jump of Z
    (projective dimension 1; 2 on g0 = 2h0; 3 on 8h0 + g0 = 0), at every slope g0/h0 in F_101, F_103 (stages 9, 10)
    and F_1009 (M98), by (e) from one line per prime. The exact plane runs did not finish (M98
    `prior/top_plane_9.txt`, `prior/top_slice_9_s1.txt`).
  - U34 (`rounds/R11/IDEAS.md`): the locus a3v = -(2/9) a2v^2 at t = h0 = 3 on g0 = 6 is S; Z2's triple corner
    (a3v/a2v^2 = -2/(3t) for every t, M83) lies on Gamma. That M86's fibre components at t = 3 are pieces of S chart
    by chart, and that the 6 sheets escaping on g0 = 2h0 (M61's referee) go to S, is read, not checked (verdict 6).
  - (i)'s side: M46's boundary point C4 depends on (h0, g0) only through q = g0 - 2h0 = 2 tau and tends at q -> 0 to
    [-64 s0 : 2048 s0 : 0 : 0 : 64 s0], a point of C1 (exact, verdict 7); not shown to be the same event.
  - No decision rests on it: g0 = 2h0 lies outside D_ell for (ii) (g (g - 4h) = -4 h^2 there).

#### Joint homogeneity of the wt-top forms on (ii-a)'s exact plane rows (M83 referee) [0a6200d7]: proved
On the exact plane rows of (AX)(ii-a)'s chart N, the top pieces (K = 1) for the weight wt = (2, 4, 1, 1, 2) are
homogeneous for (h0, g0, a2v, a3v, s1v, nr2, nr3) of degrees (1, 1, 1, 1, 0, 1, 0), so (h0, g0) scale together; the
top pieces for e = (0, 0, 1, -1, 1) and e'' = (0, 0, 1, -2, 2) are not, and no K = 2 truncation is. Hence for every
order-1 unit whose J_1 consists of wt-top forms, J_1 over a plane point with g0 a unit is the scaled image of J_1 over
(6 h0/g0, 6): (T2) on the plane follows from the line g0 = 6, while (T1) and the e-graded units Bs, Bn do not reduce
to the line.
- [no referee grade] Referee's observation: joint homogeneity of the wt-top forms on the exact plane rows
  (review/jgrade.py, logs/jgrade.txt). Exact. The top pieces (K = 1) for wt = (2, 4, 1, 1, 2) are homogeneous for (h0,
  g0, a2v, a3v, s1v, nr2, nr3) of degrees (1, 1, 1, 1, 0, 1, 0): (h0, g0) scale together. The top pieces for e = (0,
  0, 1, -1, 1) and e'' = (0, 0, 1, -2, 2) are not, and no K = 2 truncation is (M83 REVIEW, verdict 16). The referee's
  own finding (exact, by the referee's script), no graded verdict. Units it applies to: a3vwt, a2vwt at order 1, the
  corners cut, cvt, crt, Z2, the e''-charts X2, X3, XN, and nr2wt, nr3wt off Pb and the axis (same verdict). Related:
  M98 REVIEW verdict 5 (the top forms of the boundary of (ii-a)'s chart are jointly quasi-homogeneous with h0, g0 of
  weight 1, exact).
- Notes: Lift machinery: From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5, proved],
  Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85) [2e47fe33, proved]; zero
  torsion on the wt-boundary: Zero torsion on the wt-boundary of (ii-a)'s chart N: a 2 x 2 determinant 8 h0 tau (M98)
  [71ee0c04, proved].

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
- (i), (ii-a) on slices (150 / 79 points; stage-9 covers of degree 536 / 338, drops on four planes; [1] / linear ideal
  at stage 10; h0 = 0 decided at stage 9): CLAIM, reproduced at fresh points (referee_round3 M31). Covers: 150 random
  rational points (h0, g0, s0) (M31's "slices"), mod 65521 and msolve char 0. Engines: qexp, msolve. Referee reran
  (5/3, -7/2, 2/5), (-3/4, 9, -5/3): stage 10 [1] mod 65521 and msolve char 0. Homotopy continuation found 396 of the
  535 stage-9 points of a slice; weighted forms degenerate, mixed volume 628 > 536: reported, not rerun. "h0 = 0
  decided at stage 9" holds at the sampled points only: (AX)(i) on h0 = 0 fails at stage 9 on a curve (M41 census, M64
  count) [cd4226b7, open]. Tools: qexp; M25's line system: the part Theorem 1 uses (M71).
- Missing: (i) on D_ell = {g0 s0 != 0, g0 (g0 - 4h0 + 4s0) > 0}, which Theorem 1 needs (Scope of (AX) in Theorem 1:
  the elliptic region D_ell (M65) [6394de0d, proved]), and there only over pi(E_T(R)) (Theorem 1, container form:
  (AX)(i) replaced by pi(E_T(R)) [30948700, proved]); all real parameters for Theorem A; the real points of Z (Z lies
  in an explicit hypersurface of degree <= 39,259, M119; (AX)(i) generic validity [fc3ae9bc, proved]); over Q.
- Notes:
  - Planes at stage 10: ten are decided mod p (nine at two primes, h0 = 1 at one), none exactly ((AX)(i) on the planes
    h0 = s0 and h0 = 1 (M123) [ee476e90, open], (AX)(i) at stage 10 on nine planes through the origin, mod two primes
    (M123) [997e8979, open]); direct F4 in CORE10's form decides none in 3 GB (charts, rescaling, weighted, stages
    11-12; M51 v3, v8; M60 v4, v7); M25/AX, M27/AXP1: no answer in 24 h. At stage 11 the whole domain g0 s0 != 0 is
    decided mod 65521 and 65519 (one weighted-F4 run per prime on h0 != 0, K63; the guard plane h0 = 0 by its own
    core): the parts of (AX)(i) at finite stages [f785685f, partial], through which such results count for Theorem 1.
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
- Generic theorem (AX_GENERIC_DUALS.md). Statement: there is a nonzero P in Z[h, g, s], P(1,1,1) != 0, such that P(h,
  g, s) != 0 implies J_10(h, g, s) = {}, for complex jets too. P = h g s Delta can be taken ... ACCEPTED (exact,
  computer-assisted) (M119 REVIEW, verdict 4). Engines: M119's harmonic-Cauchy generator (not qexp or CORE10);
  Singular over Q(h0, g0, s0); FLINT. An independent derivation (the user's astra-ultra-AX experiment): (i) at stage
  10 for all complex (h0, g0, s0) with h0 g0 s0 Delta != 0, Delta a 1402-minor, nonzero at (1, 1, 1), of M119's
  weighted degree-18 Macaulay matrix (1560 x 1461) of ten residuals in w = (a40, a41, a42, a30, a31); deg(h0 g0 s0
  Delta) <= 39,259. Upper bound on the rank by 59 functionals at infinity, lower bound at (1, 1, 1). The referee's
  direct engine agrees at four points (stage 9, equal residual spans) and at three (stage 10, exact). Tools: M119's
  stage-10 presentation (alg_jets.py; gen_full.py's numerators). Checked by: M119's referee's direct T/D engine
  (direct_engine.py) [5ce237b1, open].
- Notes: Z lies in the explicit hypersurface {h0 g0 s0 Delta = 0} of degree <= 39,259 (M119 REVIEW verdict 4): whether
  a rational point with h0 g0 s0 != 0 lies off it is decided by one rank mod p of M119's matrix (rank 1402 certifies
  (i) there); the real points of Z are not decided.

##### (AX)(i) on the line (1, -2, t) [0ffe66e9]: proved
(AX)(i) at stage 10 on the line (h0, g0, s0) = (1, -2, t): no jet at any point with h0 g0 s0 != 0.
- CLAIM (M51 v1). Primes: 65521, 65519. Engines: CORE10, M50's core. `[1]`; controls. Tools: CORE10. Checked by: e50
  [4031ca90, partial].
- Lines: J_10(3, 6, s0) = J_10(3, -12, s0) = J_10(3, -7, s0) = J_10(1, -2, s0) = {} for every complex s0 != 0, complex
  jets included ... ACCEPTED (exact, computer-assisted), relative to M119's presentation (M123 REVIEW, verdict 2).
  Identity DEN * t^5 = sum NUM m F_j over Z (F_j M119's numerators on the line, the factor t divided out where it
  divides), joint degree 46 in weights (8, 6, 4, 4, 2 | t 1). Certificates on the cluster (not in git), checked by the
  lane's two programs in the jobs and by the referee's refcheck.py in REFCHK (job 31074269). 29990 rows, DEN 202 kbit;
  sha256 d50c7dcd.. (1m2s), job 31054942 (one restart). Tools: M119's stage-10 presentation (alg_jets.py;
  gen_full.py's numerators); M123's family certificate tools (affcert.py, dixon_wide.c; refcheck.py). Checked by:
  M119's referee's direct T/D engine (direct_engine.py) [5ce237b1, open]. Requests: M123/LINES, M123/REFCHK.
- Notes: The referee's direct engine certifies (1, -2, 1) exactly (M123 REVIEW verdict 2).

##### (AX)(i) on four lines (M60) [1de2d8ff]: partial
(AX)(i) at stage 10 on the lines (t, -7, 2), (3, t, 2), (3, -7, t) and (3 + 5t, -7 + 2t, 2 + 11t): no jet at any point
with h0 g0 s0 != 0.
- CLAIM (M60 v1-3, v5). Stage 10 (also stage 11). Engines: weighted F4; CORE10. Weighted; CORE10 at both primes; stage
  11. Second cores: M60's and M50's on (t,-7,2) (both primes); on the generic line M60's (both) and M50's (65519). No
  K64 control at the decided weights (out of reach) (M60 v2, v5). Tools: CORE10; M60's weighted F4. Checked by: e50
  [4031ca90, partial].
- Lines: J_10(3, 6, s0) = J_10(3, -12, s0) = J_10(3, -7, s0) = J_10(1, -2, s0) = {} for every complex s0 != 0, complex
  jets included ... ACCEPTED (exact, computer-assisted), relative to M119's presentation (M123 REVIEW, verdict 2).
  Covers: the line (3, -7, t). Identity DEN * t^5 = sum NUM m F_j over Z (F_j M119's numerators on the line, the
  factor t divided out where it divides), joint degree 46 in weights (8, 6, 4, 4, 2 | t 1). Certificates on the
  cluster (not in git), checked by the lane's two programs in the jobs and by the referee's refcheck.py in REFCHK (job
  31074269). 29964 rows, DEN 307 kbit; sha256 c5ba1950.. (3m7s). Tools: M119's stage-10 presentation (alg_jets.py;
  gen_full.py's numerators); M123's family certificate tools (affcert.py, dixon_wide.c; refcheck.py). Checked by:
  M119's referee's direct T/D engine (direct_engine.py) [5ce237b1, open]. Requests: M123/LINES, M123/REFCHK.
- The six coordinate lines are [1] mod 65521 and 65519 (msolve, guard t; lane/evidence/msolve_lines.txt). CLAIM (two
  primes) (M123 REVIEW, verdict 7). Covers: the line (3, t, 2). Primes: 65521, 65519. Engines: msolve on M119's
  presentation (lane and referee). Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators).
- Three of M60's four lines [1de2d8ff] now lie in planes decided at two primes. (3, -7, s0) was already exact. ...
  [1de2d8ff]: add an evidence line: "(3, g0, 2) lies in the plane 2h0 = 3s0, and (h0, -7, 2) in 2g0 = -7s0. Both
  planes are decided at stage 10 mod 65519 and 65521 (M123 CONES), [CLAIM | two primes]." (M123 REVIEW, Addendum
  2026-12-01: CONES, Short answer, Section 3). Covers: the lines (3, t, 2) (in the plane 2h0 = 3s0) and (t, -7, 2) (in
  the plane 2g0 = -7s0). Primes: 65519, 65521. Engines: msolve master -g 1 -l 44 on M119's presentation (cone
  families). Uses: (AX)(i) at stage 10 on nine planes through the origin, mod two primes (M123) [997e8979]. Requests:
  M123/CONES.
- Notes: The meeting point (3, -7, 2) is exact (M123 REVIEW verdict 3; on a ray of (AX)(i) at stage 10 on eight lines
  through the origin (M123) [5be0037f, proved]). No exact run finished on (t, -7, 2), (3, t, 2) or the general line
  (M123's LINES hm72, 3g2, M60gen; `rounds/R13/JOBS.md`). The general line is the only one of the four not in a plane
  decided mod p: its plane 41 s0 = 81 h0 + 23 g0 ran out of memory at both primes (M123 REVIEW, Addendum, Section 4).

##### (AX)(i) on the lines (3, 6, t), (3, -12, t) (X38) [7773d0ac]: proved
(AX)(i) at stage 10 on the lines (h0, g0, s0) = (3, 6, t) and (3, -12, t): no jet at any point with h0 g0 s0 != 0.
- CLAIM (two primes, two writers, two exporters) (X38 REVIEW, verdict 8). Primes: 2147483647, 2147483629. Engines:
  CORE10 and M50's e50 core; weighted F4 (Kummer weights 2,4,1,3,2 / 2,5,1,3,2). Lane: the brief writer's
  prior/wline10.py (qslib, -l 44), 5-6 s. Referee: own writer, msolve -l 2, both cores, both primes, 11-17 s; writer
  control vdim 536 for the stage-9 rows at a point. Tools: CORE10; M60's weighted F4. Checked by: e50 [4031ca90,
  partial].
- Lines: J_10(3, 6, s0) = J_10(3, -12, s0) = J_10(3, -7, s0) = J_10(1, -2, s0) = {} for every complex s0 != 0, complex
  jets included ... ACCEPTED (exact, computer-assisted), relative to M119's presentation (M123 REVIEW, verdict 2).
  Identity DEN * t^5 = sum NUM m F_j over Z (F_j M119's numerators on the line, the factor t divided out where it
  divides), joint degree 46 in weights (8, 6, 4, 4, 2 | t 1). Certificates on the cluster (not in git), checked by the
  lane's two programs in the jobs and by the referee's refcheck.py in REFCHK (job 31074269). 29926 and 29888 rows, DEN
  230 and 269 kbit; sha256 0ec2a7a2.. (36s), 6f0b4c50.. (3m12s). Tools: M119's stage-10 presentation (alg_jets.py;
  gen_full.py's numerators); M123's family certificate tools (affcert.py, dixon_wide.c; refcheck.py). Checked by:
  M119's referee's direct T/D engine (direct_engine.py) [5ce237b1, open]. Requests: M123/LINES, M123/REFCHK.
- Notes: The lines g0 = 2h0 and g0 = -4h0 of the plane h0 = 3, where every X38 certificate vanishes identically; they
  close the plane of (AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1, open]. The referee's direct engine
  certifies (3, 6, 1), (3, 6, 2), (3, -12, 1) exactly (M123 REVIEW verdict 2): each line rests on at least three
  derivations of the equations.

##### (AX)(i) at stage 10 on eight lines through the origin (M123) [5be0037f]: proved
For Q = (-1, 2, -1/2), (3, -7, 2), (1, 1, 1), (1, 3, 2), (-2, 5, 1) (in D_ell), (1, -2, 3/2), (1, 1, 3/4) (on v = 0)
and (1, 1, -2) (on s0 = -2h0, outside D_ell): no invariant stage-10 jet at (h0, g0, s0) = t Q for any t != 0, complex
jets included.
- Rays: J_10(t Q) = {} for every complex t != 0, complex jets included ... ACCEPTED (exact, computer-assisted),
  relative to M119's presentation (M123 REVIEW, verdict 1). M119's numerators are quasi-homogeneous with eps of weight
  2, so a line through the origin is the eps-line of its direction; per direction one identity DEN = sum NUM m P^_j(w;
  Q, eps) over Z at joint degree 22 (14960-14963 rows, DEN 109-169 kbit). Checked by the lane's two programs and the
  referee's refcheck.py; one ray regenerated bit for bit. Certificates not in git (410-632 MB each; commands and
  sha256 in `swarm/M123/result.md` 1b, 20-60 min each). Uses: M119's stage-10 numerators are quasi-homogeneous (M123)
  [dde531f1]. Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators); M123's family certificate
  tools (affcert.py, dixon_wide.c; refcheck.py). Checked by: M119's referee's direct T/D engine (direct_engine.py)
  [5ce237b1, open]; (AX)(i) at stage 17 on three lines (M120) [84837dc3, proved]; (AX)(i) at stage 10 at three points
  and on dense open subsets of two planes and a line (M119) [f8db61a8, proved].
- Notes: Cross-checks: on the first line M120's stage-17 result (AX)(i) at stage 17 on three lines (M120) [84837dc3,
  proved] (M112's presentation); the referee's direct engine has exact stage-10 certificates at points of every line;
  (1, -2, 3/2) is X29's exact point. A ray costs joint degree 22, a coordinate line 46-48, M60's general line 55
  (M123, mod p, these weights; CLAIM). 100 of 100 random directions (1, a, b) give `[1]` on their eps-lines mod 65521
  (M123 REVIEW verdict 8, CLAIM). Whole cones of directions: Degree-22 ray matrices of (AX)(i): generic rank with e_0
  (M123) [3ab90b20, open].

##### (AX)(i) at stage 10 at three points and on dense open subsets of two planes and a line (M119) [f8db61a8]: proved
No invariant stage-10 jet, complex jets included, at (h0, g0, s0) = (1, 1, 1), (1, 1, -2) and (1, 1, 3/4); hence none
on a dense Zariski-open subset (not explicit) of the plane s0 = -2 h0, of the plane g0 - 4h0 + 4s0 = 0 (v = 0) and of
the line (1, g0, 1) (off finitely many g0).
- J_9(1,1,1) has a real point; J_10(1,1,1) = {} (complex jets too) ... ACCEPTED (exact, computer-assisted, two
  engines). ... J_10(1,1,-2) = J_10(1,1,3/4) = {}, so stage 10 holds on a dense Zariski-open subset of the plane s =
  -2h and of the plane s = h - g/4. ACCEPTED (exact). ... J_10(1, g, 1) = {} for all but finitely many g. ACCEPTED
  (exact) (M119 REVIEW, verdicts 3, 5). M119: exact integer row-span certificates (rank 1402 of the generic 1560 x
  1461 matrix mod 32003, then an integer combination equal to (d, 0, .., 0)); the line by 59 kernel vectors over Q(g).
  The referee's direct engine: its own exact certificates at the three points. The plane statements use M119's generic
  rank identity (verdict 4, the M119 entry of fc3ae9bc): rank 1402 at a point of the plane makes a 1402-minor nonzero
  on a dense open subset of it. Uses: (AX)(i) generic validity [fc3ae9bc]. Tools: M119's stage-10 presentation
  (alg_jets.py; gen_full.py's numerators). Checked by: M119's referee's direct T/D engine (direct_engine.py)
  [5ce237b1, open].
- Notes: The three points lie on (AX)(i) at stage 10 on eight lines through the origin (M123) [5be0037f, proved]'s
  rays. The line (1, g0, 1) is `[1]` mod 65521 and 65519 on the whole line (M123 REVIEW verdict 7, CLAIM). v = 0 is
  outside D_ell, but a strict-extremum variant of Theorem 1 needs it (Scope of (AX) in Theorem 1: the elliptic region
  D_ell (M65) [6394de0d, proved]). Stage 9 does not suffice near (1, 1, 1): the certified real stage-9 root continues
  on a Euclidean neighbourhood (M119 verdict 7, accepted in outline). Mod 65519 and 65521, the planes s0 = -2h0 and v
  = 0 have no exceptional point off h0 g0 s0 = 0, and the line (1, g0, 1) has none off g0 = 0, since it lies in the
  plane h0 = s0 ((AX)(i) at stage 10 on nine planes through the origin, mod two primes (M123) [997e8979, open], with
  FAMILIES). Mod p, the dense open subsets are the whole sets. CLAIM.

##### (AX)(i) on the planes h0 = s0 and h0 = 1 (M123) [ee476e90]: open
(AX)(i) at stage 10 on the planes h0 = s0 and h0 = 1: no invariant stage-10 jet at any point with h0 g0 s0 != 0.
- Planes mod p: the plane h0 = s0 (cone (1, a, 1, eps), guards a, eps) and the plane h0 = 1 ((1, a, b, 1), guards a,
  b) have no stage-10 jet with the guards non-zero, mod 65521. CLAIM (one prime each) (M123 REVIEW, verdict 6).
  Engines: msolve -l 44, mode g1, guard weight 4, on M119's presentation. Cone h0 = s0: 226 s, 32 GB; plane h0 = 1: 3
  h 07, 386 GB. Input hashes reproduced by the referee's exporter. The cone (1, a, 1, c) at c = 1/h0^2 is the chart
  point (h0, g0, h0). Uses: M119's stage-10 numerators are quasi-homogeneous (M123) [dde531f1]. Tools: M119's stage-10
  presentation (alg_jets.py; gen_full.py's numerators); M60's weighted F4. Requests: M123/FAMILIES.
- Verdict 6 now reads: the plane h0 = s0: CLAIM (two primes). 65521 comes from FAMILIES 31049916, repeated on the same
  input and build type in CONES 31055221; 65519 comes from CONES 31055222; the plane h0 = 1: CLAIM (one prime),
  unchanged (M123 REVIEW, Addendum 2026-12-01: CONES, Section 3). Covers: the plane h0 = s0, second prime 65519.
  Engines: msolve master -g 1 -l 44 on M119's presentation (cone_hs: 270 s, 32.2 GB). Uses: M119's stage-10 numerators
  are quasi-homogeneous (M123) [dde531f1]. Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's
  numerators). Requests: M123/CONES.
- Notes: The first planes decided at stage 10 (mod p); direct F4 in CORE10's form decides none in 3 GB (M51, M60). The
  plane h0 = s0 is at two primes (65519: M123 CONES, job 31055222) and is one of the planes of (AX)(i) at stage 10 on
  nine planes through the origin, mod two primes (M123) [997e8979, open]. The plane h0 = 1 is at 65521 only (PLANE2
  did not run). Exact planes are out of reach in M123's form (about 200k x 200k Macaulay matrices; M123 REVIEW, open
  question 4).

##### (AX)(i) at stage 10 on nine planes through the origin, mod two primes (M123) [997e8979]: open
(AX)(i) at stage 10 on the planes h0 = s0, g0 = -2h0, g0 = 2h0, g0 = -4h0, 3g0 = -7h0, 2h0 = 3s0, 2g0 = -7s0, s0 =
-2h0 and g0 - 4h0 + 4s0 = 0: no invariant stage-10 jet at any point with h0 g0 s0 != 0. On the first eight planes this
covers all of D_ell cap Pi; the last plane is the boundary v = 0 of D_ell.
- For p = 65519 and for p = 65521, and for each of the nine UNIT planes Pi: the ideal mod p of the ten numerators on
  the family, with the Rabinowitsch rows of its guards, is the unit ideal. So the N_i have no common zero over the
  algebraic closure of F_p at any (w; h0, g0, s0) with (h0, g0, s0) in Pi and h0 g0 s0 != 0. ... Grade: CLAIM (two
  primes) (M123 REVIEW, Addendum 2026-12-01: CONES, Section 2; new verdict 6b). Primes: 65519, 65521. Engines: msolve
  master -g 1 -l 44, on M119's presentation; two-parameter cone families, guards at weight 4. Each family (h, g, s,
  eps) = (linear forms in a, c) covers its plane through the quasi-homogeneity of M119's numerators (eps of weight 2);
  no square root is needed, so jets over the algebraic closure of F_p are included. Cost per plane: 3-10 min and 19-32
  GB, except 2g0 = -7s0 (2-5 h, 206 GB) and v = 0 (3-6 h, 188 GB). The lane's generator and the referee's own exporter
  each reproduce all 20 inputs byte for byte; pinned checkout, admitted builds. On 2g0 = -7s0 the family misses the
  line h0 = 0, outside D_ell; on v = 0 it misses (0, -4u, u), in the guard locus h0 = 0 ((AX)(i) on the guard locus h0
  = 0 [344bb284, partial]). The second prime is the same solver on the same presentation, so the grade stays CLAIM.
  Planes are measure zero in D_ell: Theorem 1's status does not change. Uses: M119's stage-10 numerators are
  quasi-homogeneous (M123) [dde531f1]. Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators).
  Requests: M123/CONES.
- Notes:
  - Open in this family: the plane 41 s0 = 81 h0 + 23 g0 through M60's general line, spanned by (3, -7, 2) and (5, 2,
    11) (out of memory at 380 GiB, F4 degree 22, at both primes; a memory failure only, no sign of an exceptional
    point). A rerun in the chart (41, 41a, 81 + 23a, c), where h is constant, would cost about cone_v0's 188 GB; not
    recommended while the project is off the jet route (M123 REVIEW, Addendum, Sections 4, 5).
  - The decisive mod-p run on all of h0 g0 s0 != 0 at stage 10 (FAMILIES chart_h1) has no answer; at stage 11 the
    whole domain is decided mod two primes ((AX)(i) at finite stages [f785685f, partial]).
  - Planes in the graph: h0 = s0 and h0 = 1 ((AX)(i) on the planes h0 = s0 and h0 = 1 (M123) [ee476e90, open]); the
    lines of (AX)(i) on four lines (M60) [1de2d8ff, partial] (3, t, 2) and (t, -7, 2) lie in 2h0 = 3s0 and 2g0 = -7s0.

##### (AX)(i) on the guard locus h0 = 0 [344bb284]: partial
(AX)(i) at stage 10 on the guard locus h0 = 0 of CORE10: no jet with s0 != 0.
- ET0's charts e3_3 = 1/24 and 1/32 are [1] on the whole plane h0 = 0, g s != 0, mod 65521 and 65519. CLAIM (two
  primes; one writer, one engine), cluster-result checked (M88 REVIEW, verdict 7); ET0's chart main2B is [1] mod
  65521. CLAIM (one prime), cluster-result checked (verdict 8); the split ACCEPTED (exact, by construction; code read
  line by line) (verdict 6). Covers: the parts e3_3 = 1/24, e3_3 = 1/32 (two primes) and P0 = 0 (main2B, 65521) of ET0
  under M88's split. Primes: 65521, 65519. Engines: M70's h = 0 chart of M40's model (et0.py); weighted F4; msolve
  master. Weighted (gate_inputs.sh WE, W2B). Positive controls with -l 2: the even core with e3_3 fixed is non-unit
  (1859, 2004 elements), so these charts are not empty by accident. Uses: Support of (AX)(i) at stage 10 is E_T (M40
  Theorem 2) [dd5bb762]; M40's model on the guard plane h = 0 (M70) [841e645a]. Tools: M40's engine [open]; M60's
  weighted F4. Requests: M88/ET0GEN, M88/ET0P2, M88/ET0L.
- J_10(0,1,1) = {} (ZERO_H_SAMPLE.md). ACCEPTED (exact, computer-assisted; second engine mod two primes) (M119 REVIEW,
  verdict 6). Covers: one point, (h0, g0, s0) = (0, 1, 1), over Q (complex jets included). q = a31 kept as a
  coefficient; rank 59 over Q(q); two 113-minors with gcd (2q-3)^2 (8q+1)^2 (24q+1)^59 (28q-5)^105 (32q+1)^275; the
  five exceptional q decided separately (unit ideals). The referee's direct engine: unit mod 32003 and 65521 (Singular
  std over Q unfinished). The stage equations are those of M119's generator `alg_jets.py` (verdict 1), eliminated at
  h0 = 0 by ZERO_H_SAMPLE's own pivots, not gen_full's numerators (which divide by h). Tools: M119's stage-10
  presentation (alg_jets.py; gen_full.py's numerators). Checked by: M119's referee's direct T/D engine
  (direct_engine.py) [5ce237b1, open].
- Missing: The plane off (0, 1, 1). Route (M70): by M40 Theorem 2 it follows from the inconsistency of ET0, E_T on h =
  0 in M70's exact h = 0 chart (24 equations in 23 unknowns), mod two primes and a second engine. M88 split ET0
  exactly into four charts (e24, e32, main2A, main2B; `swarm/M88/REVIEW.md` verdict 6): main2A at 65521, main2A and
  main2B at 65519, or the full ET0 at a prime (requests M88/ET0P, ET0P2) are missing, then a second engine. DRL F4 on
  ET0 gave no answer (M70/ET_H0; `knowledge/attempts.md`, guard locus h0 = 0), nor did AXh0 and M51's h0 = 0 core.
- Notes:
  - Not needed for Theorem 1's (i) mod p: Theorem 1 needs (i) at some finite stage ((AX)(i) at finite stages
    [f785685f, partial]), and on this plane stage 11 is (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee,
    confirmed) [d8c90967, open] (CLAIM, two primes; I95). ET0 decides the stronger stage-10 statement here; over Q
    neither is done.
  - The route: Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762, proved] and M40's model on the guard
    plane h = 0 (M70) [841e645a, proved]. Control for ET0's answer: the h = 0 even core is consistent (26 F_31-points
    carry a jet, all transversally rigid; CLAIM, M70 REVIEW verdict 5).
  - At stage 17: the lines (0, 2s, s) and (0, 2s, -s/2) of this plane ((AX)(i) at stage 17 on three lines (M120)
    [84837dc3, proved]). A generic stage-10 result here needs a presentation that does not divide by h (M119's ZERO_H
    template; M123 REVIEW, Next steps 5).
  - Stage 9 is not enough on this plane: (AX)(i) on h0 = 0 fails at stage 9 on a curve (M41 census, M64 count)
    [cd4226b7, open].

#### (AX)(i) at finite stages [f785685f]: partial
(AX)(i) at finite stages: for every real (h0, g0, s0) with g0 s0 != 0 there is a finite nominal stage L, which may
depend on the point, with no real invariant stage-L jet (in the sense of (AX) at finite stages [71997388, partial]).
(AX)(i) [73f54d5f, partial] implies it (L = 10).
- Part of: (AX) at finite stages [71997388, partial]
- [exact] Stage-L statements imply the finite-stage statement (truncation of stage-L' jets, L' >= L): ACCEPTED (X40
  REVIEW, verdict 13). Covers: off the proper closed set Z of the generic validity (stage 10). Uses: (AX)(i) generic
  validity [fc3ae9bc].
- Verdict 6, (i) at stage 15, generic: ACCEPTED, exact, computer-assisted, on one engine ... Not new: [fc3ae9bc] is
  stronger. Verdict 7, (i) at (-1, 2, -1/2) and (1, -2, 1/2): ACCEPTED, exact (M112 REVIEW, Addendum 2026-11-28).
  Covers: off a proper closed set of (h0, g0, s0) given by a rank condition (stage 15), and at (-1, 2, -1/2), (1, -2,
  1/2). The astra-AX experiment's engine shares nothing with qexp or CORE10: an independent corroboration of the
  generic part (M112 verdict 6); 14 polynomials in i2, t2,1, r2, r3, i3, rank bound 478 by fraction-free elimination.
  Tools: astra-AX's selected stage-15/17 equations (M112; second exporter M120). Requests: M112/AXREPRO.
- Missing: The closed set Z of the generic validity over Q (73f54d5f's parts count there at stage 10; results at other
  stages are parts here). Mod p all of g0 s0 != 0 is covered at stage 11 (CLAIM; the parts in the body).
- Notes: Parts at stage 11: (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open], with the plane h0 = 3 under
  it, and (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967, open]: together all of g0 s0 !=
  0 mod 65521 and 65519 at the single stage 11 (I95, `swarm/M88/review/I95_CHECK.md`). Stage-10 regions (lines,
  census, slices) stay in (AX)(i) [73f54d5f, partial] and its parts; they imply this statement there. Near the
  symmetric family (stage 11, no part of this statement: they decide no point of D_ell): Normalized Gamma11 is finite
  (X41) [a43ac028, proved] and Local rigidity at the constructed Gamma11 backgrounds (X41) [812095de, proved] restrict
  where stage-11 failures can reach s0 = 0 through finite symmetric jets (`swarm/X41/REVIEW.md` verdict 1). Exact at
  stage 17 on three lines (two in h0 = 0): (AX)(i) at stage 17 on three lines (M120) [84837dc3, proved].

##### (AX)(i) at stage 17 on three lines (M120) [84837dc3]: proved
For every real s != 0 there is no invariant stage-17 jet over (h0, g0, s0) = (0, 2s, s), (0, 2s, -s/2) or (-s, 2s,
-s/2).
- E7, Theorem I ... ACCEPTED (exact, relative to M112's equations with a = -2 s0 kept, cutoff 7; the system by two
  exporters). ... E8, Theorem I' ... ACCEPTED (exact, same footing as E7). ... ILINE7 ... ACCEPTED (exact, same
  footing as E7) (M120 REVIEW, verdicts 7-9). (0, 2s, s): kappa^4 s^14 at degree 18 (sha256 16a2326c..); (0, 2s,
  -s/2): kappa^8 s^10 at degree 18 (9bde771b..); both rebuilt by the referee at another prime, bit-identical to the
  cluster's. (-s, 2s, -s/2): kappa s^18 at degree 19 (9e6054b8..), checked by the referee's checker on the cluster
  (REFCHK1). Certificates not in git. Tools: astra-AX's selected stage-15/17 equations (M112; second exporter M120);
  M120's certificate pipeline and checkers (maccert.py, dixon_abcd.c; certcheck.py, refcheck.py). Requests:
  M120/ILINE7, M120/ILINE7B, M120/ILINE7C, M120/REFCHK1.
- ILINE6: ACCEPTED (exact). For every real s != 0, J_15(-s, 2s, -s/2) is empty. At kappa = 1, s^20 lies in the ideal
  of the 29 selected stage-15 equations with a kept, on (a, b, g) = s (1, 1, 1). It implies ILINE7 (verdict 9; stage
  17 on the same line), because a stage-17 jet truncates to a stage-15 jet (M120 REVIEW, Addendum 2026-12-03, grade
  2). Covers: the third line (-s, 2s, -s/2), also at stage 15. s^20 at degree 20 on `swarm/M120/lane/raw_i_m6.json`
  (sha256 ce2507bf..), 117078-bit DEN, 72916 terms, 27 of 29 generators used; certificate on the cluster
  (`../out/M120/ILINE6/D20/cert_D20_s_20.cert`, sha256 6050e62f..), both checkers (REFCHK2). The input was anchored by
  restriction: on a = b = g, a = g, a = -2g and a = 0 its polynomials equal those of the regenerated M = 7 line files,
  29 of 29 each, with controls 0 of 29. Weaker than (AX)(i) at stage 10 on eight lines through the origin (M123)
  [5be0037f, proved] on this ray (stage 10, another engine): a third presentation that agrees. Tools: astra-AX's
  selected stage-15/17 equations (M112; second exporter M120); M120's certificate pipeline and checkers (maccert.py,
  dixon_abcd.c; certcheck.py, refcheck.py). Requests: M120/ILINE6, M120/REFCHK2.
- Notes: The first and third lines lie in D_ell, the second on v = 0 outside it (M120 REVIEW, Errors 4). The third is
  the ray of (-1, 2, -1/2), where (AX)(i) at stage 10 on eight lines through the origin (M123) [5be0037f, proved] has
  stage 10 in M119's presentation (stronger, another engine). The first two lie in the plane h0 = 0: consistent with
  (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967, open]; one identity phi(kappa, a, g) on
  b = 0 would give the whole plane at stage 17 (M120 REVIEW, open question 3).

##### (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf]: open
(AX)(i) at nominal stage 11 on h0 g0 s0 != 0: for all complex (h0, g0, s0) with h0 g0 s0 != 0 there is no invariant
stage-11 jet (the conditions of qexp's L = 11 export, M60).
- T3: (AX)(i) at nominal stage 11 on all (h0, g0, s0) with h0 g0 s0 != 0, mod 65521 and mod 65519. CLAIM (two primes),
  cluster-result checked (M88 REVIEW, verdict 1); the region and the derivation over Z_(p): ACCEPTED (exact, code read
  and pivots printed at both primes) (verdict 2). Primes: 65521, 65519. Engines: M60's three-parameter core (qexp +
  core60, 22 monomial pivots); weighted F4 (3,2,4,3,5); msolve master. One run per prime (W11ALL): -g 2 -l 44 -m 300,
  32 threads, DMTCP, 14 h 08 (znver4) and 27 h 33 (spr), msolve peak 161 GiB; inputs 2e0d72b8, 99d7d4b0 regenerated by
  the referee byte for byte. Samples: at five random points the raw conditions (no elimination) are [1] by msolve and
  Singular; stage-9 control vdim 536 (13abce5a's degree). Tools: qexp; M60's weighted F4. Checked by: Singular
  [8940ea6a, open]. Requests: M88/W11GEN3, M88/W11ALL.
- Missing: over Q (R11 I67, I108). M93's lift at 65521 lacks, in X51's labels: core poles at the g0-edge with
  x-infinity (B); at the h-corner the rank-13 locus e3_0 = e3_2 = e3_3 = 0 (C1; its other exceptional loci closed,
  CLAIM, X51 `corner.md`), low poles (C2a) and core poles (C2b); raw-coordinate poles on the h0-edge; s0 in m, the
  s0-edge (D); parameter infinity (E) (`swarm/X51/REVIEW.md` verdicts 7-8, Open ends); jet infinity over the parameter
  torus (M93's five charts of P(1; 2,1,3,2,2): (T1f) with D = 1 mod p only for nr3 (order 1) and nr2 (order 3, gate
  job log); the ni3 vertex's order-8 unit out of memory at 380 G; no (T2f); `swarm/M93/REVIEW.md` verdicts 3, 5, 6). A
  second exporter (K57).
- Notes:
  - Contains (AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1, open] and the plane s0 = 2 (M88/W11S2, [1] at
    both primes, `swarm/M88/REVIEW.md` verdict 4). With (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee,
    confirmed) [d8c90967, open] it covers (AX)(i) at stage 11 mod p on all of g0 s0 != 0 (g0 = 0 and s0 = 0 lie
    outside (i): `swarm/M88/REVIEW.md` Errors 1); the stage-10 statement on h0 = 0 is (AX)(i) on the guard locus h0 =
    0 [344bb284, partial]. Price: line -> plane 60-90x, plane -> volume 400-1000x (node-dependent), Slurm peak 380 GiB
    under DMTCP (K63, K82).
  - Lift to characteristic 0 at 65521 (M93's route, K84, K93). Closed at one place above 65521, given Z_0 and the
    residue tests X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary
    h-corner) [1adf35ab, open], X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma)
    [d5eeb896, open], X51's pole-chart tests at the g0-edge have no point mod 65521 (stratum A) [c4cdbab1, open]
    (CLAIM at 65521): the finite g0-edge (h0, s0 units, M60 core integral; I100's unit not needed) by Valuation lemma
    at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved], The strata I105 and I104 of
    W11ALL's g0-edge above 65521 are empty (X48) [00f9e6e1, proved] and The stratum A and M93's finite g0-edge of
    W11ALL above 65521 are empty (X51) [420abca6, proved], through Triangular dictionary between M60's core and M40's
    EC9 core (X51) [734d261f, proved]; the h0-edge with integral raw coordinates and g0 s0 units by The integral part
    of W11ALL's h0-edge above 65521 reduces to the plane h0 = 0 (X45) [20033f92, proved] (given d8c90967). What is
    open: `missing`. Boundary measurements at 65521: Boundary of W11ALL's lift at 65521: charts and edge orders (M93)
    [5adf6cb4, open].
  - Exact universal certificate (X69 first test, refereed; `swarm/X69/REVIEW.md` verdicts 2-8): in M60's stage-11 core
    (Kummer weights (3, 2, 4, 3, 5), kappa-homogenised), the line degree is 36 on the lines (3, 5, 7) and (2, 7, 3)
    (pure forms x^(36-2j) kappa^(2j), j <= 9), so the universal pure degree is at least 36 (exact mod 65521; verdicts
    2, 3, ACCEPTED). Macaulay sizes at D = 36: 1.40 M columns, 0.98 M rows (verdict 5, exact counts); M120's dense
    block per parity at 32 bits is at most 1.37 TB at D = 36, 2.15 TB at 37, 5.05 TB at 39 (verdict 6, corrected).
    M120's dense probe and Dixon certificate fit a 1.5 TB node only if the universal degree is 36; M120's
    line-to-universal gap of 3 would give 39 (heuristic, verdict 7). The plane h0 = 0 is the worst core for this probe
    (verdict 4, CLAIM). The generic-plane probe at D = 36-37 (50-80 GB, one cluster job) would decide the go/no-go
    (X69 REVIEW, Alternative route). Files: `swarm/X69/brief/`, `swarm/X69/review/`.

###### (AX)(i) at stage 11 on the plane h0 = 3 (X38) [97c10cc1]: open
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
- T1: the plane h0 = 3 at stage 11, g0 s0 != 0, [1] mod 65521 and 65519; a second solver for 97c10cc1. CLAIM (two
  primes), cluster-result checked (M88 REVIEW, verdict 3). Primes: 65521, 65519. Engines: M60's stage-11 plane core
  (qexp + core60); weighted F4 (2,1,3,2,5); msolve master. A second solver (F4 against the certificates and the
  residual closure), not a second exporter. W11H3: 334 s / 4.8 GB (spr) and 190 s / 4.9 GB (v3, admitted); the referee
  reran 65519 on the workstation build: [1], identical F4 counts. Also implied by (AX)(i) at stage 11 on h0 g0 s0 != 0
  (M88) [0ff527cf, open]. Tools: qexp; M60's weighted F4. Requests: M88/W11H3L, M88/W11H3.
- Missing: a second exporter (qexp and core60 under both solvers, K57); over Q; stage 10 on this plane
- Notes: Cross-checks (X38 REVIEW verdicts 5, 7, 9, 12): the six curves agree with line certificates on four lines;
  the residual re-derived by independent code; the conic input regenerated and rebuilt independently, its run
  reproduced at 2147483647; e50 and CORE10 give `[1]` at stage 10 at eight conic points (own writer). A stage-11
  statement, so not a part of the stage-10 (AX)(i) [73f54d5f, partial]; it serves Theorem 1 through (AX)(i) at finite
  stages [f785685f, partial] and Theorem 1 [c288533e, proved] (X40 REVIEW verdict 13), as a part of (AX)(i) at stage
  11 on h0 g0 s0 != 0 (M88) [0ff527cf, open]. The residual conic is the plane section of the quadric cone 48 g s = (g
  - 8h)(g + 14h), which the orders degasc and degasc_r7 share on every plane and line tested (one syzygy of the
  support avoids the columns both leave out; an artefact of the orders, not of (i)): the residual of a further plane
  is predictable (M69, CLAIM mod p; `swarm/M69/REVIEW.md` verdicts 1-2, 6).

##### (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967]: open
(AX)(i) at nominal stage 11 on the plane h0 = 0: for h0 = 0 and all complex (g0, s0) with g0 s0 != 0 there is no
invariant stage-11 jet (the conditions of qexp's L = 11 export, M60).
- (AX)(i) at nominal stage 11 on the plane h0 = 0, g0 s0 != 0, mod 65521 and mod 65519: CLAIM (two primes), confirmed:
  regenerated and rerun independently (I95 checker) (I95_CHECK, verdict 1); the region and the derivation over Z_(p):
  ACCEPTED (exact, code read, pivots printed at both primes) (verdict 2). Primes: 65521, 65519. Engines: M60's plane
  core on (0, g0, s0) (qexp + core60, 12 monomial pivots, guards g0 s0; 70 rows in 14 unknowns); weighted F4 (level
  weights s1v 3, s2v 5, nr_k 2k - 2, ni_k 2k - 1); msolve master. Found by M88's referee (local runs, 149 s / 170 s,
  1.8 GB); regenerated by a fresh checker with its own scripts from the raw export on: raw f33e0798, inputs f508553a
  (65521) and 03f24313 (65519) byte for byte, `[1]` at both primes with the same F4 counts (38714 pairs), 220.7 s and
  1.78 GB each on the workstation. Exact export = mod-p exporter at both primes. Controls: the stage <= 8 core
  non-unit (dimension 4) at three random points of h0 = 0 (msolve, Singular), the stage <= 9 and stage-11 cores unit
  at random points (msolve, Singular); locally unfinished: the stage-9 control on a line (6 GB cap) and Singular on
  lines (four formulations, 25-58 min each; msolve takes 2.4-6 s there). Tools: qexp; M60's weighted F4. Checked by:
  Singular [8940ea6a, open]. Requests: M88/I95CTL, M88/I95SING.
- Missing: the positive control at stage 9 on a line of h0 = 0 and Singular on a line (cluster requests M88/I95CTL,
  M88/I95SING, `swarm/M88/review/i95_requests.md`); over Q (R11 I67); a second exporter (K57)
- Notes:
  - With (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open] it gives (AX)(i) at the single stage 11 mod p on
    all of its domain g0 s0 != 0 (g0 = 0 and s0 = 0 lie outside (i): `swarm/M88/REVIEW.md` Errors 1). The stage-10
    statement on this plane, (AX)(i) on the guard locus h0 = 0 [344bb284, partial] (ET0), is stronger and not needed
    for (AX)(i) at finite stages [f785685f, partial]. M88's three-parameter core cannot reach h0 = 0 (its pivots carry
    h0); on the plane the nr/ni chain has no pivot and nr8, ni8 leave the core free. Stage <= 10 alone on this plane
    gave no answer in 900 s / 3.5 GB (the referee): the stage-11 rows make the plane cheap.
  - Used at 65521 by The integral part of W11ALL's h0-edge above 65521 reduces to the plane h0 = 0 (X45) [20033f92,
    proved]: the h0-edge of M93's lift keeps only raw-coordinate poles (and g0 in m).

#### X38's stage-11 certificate denominators share only linear forms, no factor of pi(H) (M102) [c471f228]: open
On M69's lines the denominators (degree 1583-1643) of X38's three stage-11 sections of (AX)(i) pairwise share only
powers of h, s, g, g - 2h, g + 4h (plus one order artefact Fq) (12-26 of about 1600 degrees; triple gcd s^9 g^5 (g -
2h)^2 (g + 4h), times h^9 where h moves); the rest of each denominator is the section's own minor. The norm N_H of det
S (whose zero set is pi(H)) divides at most one of them, and fresh sections of the same pipeline are regular at H
points.
- The gcd data ...: on M69's lines the three sections' denominators (degree 1583-1643) pairwise share only powers of
  h, s, g, g - 2h, g + 4h, plus Fq ...; the triple gcd is s^9 g^5 (g - 2h)^2 (g + 4h) (degree 17) on the lines with h
  fixed, times h^9 on the lines where h moves (26) ... CLAIM (mod p, two primes, sample lines) ... The step to "N_H
  divides at most one of the three": accepted in outline (M102 REVIEW, verdict 1). Covers: M69's six lines (8 (line,
  prime) pairs) at 2^31 - 1 and 2^31 - 19. Primes: 2^31 - 1, 2^31 - 19. Tools: X38's plane-certificate pipeline.
- The direct test ...: fresh sections of the X38 pipeline at p = 11, 13, 43, 53 are regular at 20 of 60 (section, H
  point) pairs, at 9 of 20 H points, at the rate of the controls. CLAIM (M102 REVIEW, verdict 2). Covers: fresh
  sections at p = 11, 13, 43, 53, not X38's own sections (they lack its g + 4h factor; M102 Errors 2): regular at 20
  of 60 (section, H point) pairs, at 9 of 20 H points. Tools: X38's plane-certificate pipeline.
- Notes: Reading (M102 REVIEW, verdict 3, accepted in outline): a fixed-support denominator is forced only at the
  eliminant or at V(J_S); H points off E_T carry no stage-10 solution (Support of (AX)(i) at stage 10 is E_T (M40
  Theorem 2) [dd5bb762, proved]), so nothing structural is left to strip, and off pi(E_T) the certificates re-prove
  Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2) [dd5bb762, proved] and Common zeros of F1..F4 on the stage-9
  cover lie in E_T (M96) [2755f7f2, proved]. Certificate tool: Guarded diagonal rescaling keeps fixed-support
  certificate denominators (X38 Lemma 3) [5805cc5f, proved].

#### Boundary of W11ALL's lift at 65521: charts and edge orders (M93) [5adf6cb4]: open
For W11ALL ((AX)(i) at stage 11 with h0, g0, s0 symbolic, M60's core) at 65521: the fibre boundary at jet infinity is
never empty (57781 weightings at a point of the calibration line, 7501 at a three-parameter point; best P(1;
2,1,3,2,2)); on the calibration line its charts nr3, s1v, nr2, ni2, ni3 have orders 1, 3, 3, 3, 8 with D = 1; the
parameter edges s0, h0, g0 -> 0 at finite core coordinates have orders 8, 4, 3, and single parameters at infinity are
empty; the order-1 chart nr3 has D = 1 on the whole torus.
- The boundary at jet infinity is never empty (57781 weightings at a point of the calibration line, 7501 at a
  three-parameter point; best P(1; 2,1,3,2,2)). CLAIM (mod 65521, one engine pair, sample points). ... (T1f) orders on
  the calibration line, family form: charts nr3, s1v, nr2, ni2, ni3 of orders 1, 3, 3, 3, 8 with D = 1. CLAIM (mod
  65521). ... Parameter edges at finite core coordinates: s0, h0, g0 -> 0 of orders 8, 4, 3; single parameters at
  infinity empty. CLAIM (one random line per edge). ... the order-1 chart nr3 has a 24-element basis and tau in Jbar +
  tau^2 (D = 1 on the whole torus ...). CLAIM for the first (M93 REVIEW, verdicts 2-5). Tools: qexp; M60's weighted
  F4.
- Notes: Measurements of the lift problem, one prime; nothing closed. Every order >= 3 unit with three parameters was
  walled by memory (M93 REVIEW, verdicts 5-6; the s0-edge's plain 380 G rerun too, a job log: `rounds/R12/JOBS.md`
  11-27 22:23); the g0-edge was then taken pointwise (Valuation lemma at the g0-edge of W11ALL above 65521: bounded
  low jet (X45) [00066630, proved], The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)
  [00f9e6e1, proved], The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51) [420abca6,
  proved]). Open strata: (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open].

#### Generator-level exclusions of escape directions at the plane h0 = 3, stage 11 (M87) [10050c5f]: open
For the family of (AX)(i) at stage 11 over the place h0 = 3 (route C), whose row supports at h0 = 3 and h0 = 5 agree
up to 11 of 435081 monomials mod 65521, the generator-level initial systems exclude failing branches in the torus in
these directions: g0 -> 0 on 111 of 120 sampled rays, jet escape on 117 of 120, and with bounded core unknowns g0 ->
infinity alone and s0 -> infinity alone.
- The first test. The computation is reproduced (CLAIM mod 65521, one prime). Its reading is rejected: the torus zeros
  do not measure the edges. ... So the scan's exclusions are genuine generator-level exclusions of failing branches in
  those directions. They hold for sampled rays, branches in the torus (a core unknown that vanishes identically is not
  covered), and except where one of the 11 monomials is w-minimal. ... New: with bounded core unknowns, g0 -> infinity
  alone and s0 -> infinity alone are excluded at generator level (M87 REVIEW, verdict 3). Covers: sampled rays (120
  per region), mod 65521. Scope (same verdict): sampled rays, branches in the torus (a core unknown that vanishes
  identically is not covered), and not where one of the 11 differing monomials is w-minimal. The lane's limits
  (PRIOR_ART, scan): the grid samples rays, not the fan; an exclusion holds only on rays where val(h0 - 3) is large.
- Notes: Non-exclusions are uninformative (old K78, K86): the plane's ideal is the unit ideal in the torus ((AX)(i) at
  stage 11 on the plane h0 = 3 (X38) [97c10cc1, open]), so every torus zero of a plane initial system is an artefact;
  the edges need ideal-level (T2) with h0 - 3 kept as a variable (M87 REVIEW, verdicts 1, 3, 4: route C walled at the
  edges, heuristic).

#### (AX)(i) on h0 = 0 fails at stage 9 on a curve (M41 census, M64 count) [cd4226b7]: open
On the guard plane h0 = 0, (AX)(i) at stage 9 fails over a curve of the (g0, s0)-plane (g0 s0 != 0): no stage-9 jet
with s0 != 0 over a generic point of the plane, and such jets over the points of a curve; stage 10 holds there.
- [CLAIM] Side finding, not in result.md: stage 9 of (i) is NOT unit everywhere on h0 = 0 ... The stage-9 samples of
  CEN1, CEN5 and the local F_31^3 run show vdim-1 points on h0 = 0 at 7 of 11 primes: 10 of about 660 sampled h0 = 0
  points, about 1/p. That is the rate of one curve defined over Q in the (g0, s0)-plane, not of a finite set ... Every
  F_p-point is unit at stage 10 (census). So K7 again, with a curve (M41 REVIEW, Open ends). Covers: census at the
  primes 31-73 (stage 9: sampled points). Stage 9 (failure), 10 (holds at every F_p-point). The referee's own finding
  (no graded verdict). Example (0, 21, 1) mod 31 (NOT, vdim 1, sub0 and raw routes); not the line g0 = 21 s0. It
  corrects M31's "h0 = 0 decided at stage 9" (slices). Stage 10 on the census: M41 v4, CLAIM ((AX)(i) [73f54d5f,
  partial]). Tools: M41's census engines [partial]; qexp.
- Krull dimensions: CLAIM, now at two points and two primes for s0 = 0, h0 = 0 and the (ii-b) line ...; the h0 = 0 run
  shows emptiness over a generic point of the (g0, s0)-plane, consistent with K7's "apparently a curve", not a
  measurement of the curve (M64 REVIEW, verdict 11). Covers: emptiness over a generic point of the plane (two points,
  two primes). M64's count on h0 = 0: the first functions appear at stage 7 (pivot counts exact); the count model as a
  whole is heuristic (same verdict).
- Missing: the curve itself (a stage-9 census of (i) on h0 = 0 at one prime near 50 would fit it; M41 REVIEW, Open
  ends).
- Notes: A "stage 9 is not enough" statement (old K7): plan the guard plane at stage 10 or 11 ((AX)(i) on the guard
  locus h0 = 0 [344bb284, partial], (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967,
  open]).

#### The integral part of W11ALL's h0-edge above 65521 reduces to the plane h0 = 0 (X45) [20033f92]: proved as an implication from (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed)
Let v be a place above p = 65521 of a number field, O its valuation ring, m its maximal ideal, and x a point over that
field of the raw conditions of qexp's L = 11 export (M60) with h0 g0 s0 != 0, h0 in m, g0 and s0 units and all 28 raw
coordinates (a2v..a8v, s1v..s7v, nr2..nr8, ni2..ni8) in O. Then the residue of x satisfies the raw conditions of the
export on the plane h0 = 0 (M60's `exp60.py 11 0 sym sym`) with g0 s0 != 0 over the algebraic closure of F_65521. So
if (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967, open] holds modulo 65521, there is no
such x.
- Assumes: (AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967, open].
- ACCEPTED (exact transfer, proved argument) as an implication from d8c90967 at 65521; the exclusion itself is CLAIM
  (X45 REVIEW, verdict 12). Stage nominal 11. transfer.py: the raw W11ALL export (5ea8f2d2) with every h0-monomial
  dropped, reduced mod 65521, matches all 85 rows of the native plane export (f33e0798, d8c90967's raw) up to units of
  F_65521[g0, 1/g0], plus one duplicate row; its coefficients are integral at 65521 and carry no h0 in a denominator
  (qexp's pivots are rational x g0, Fact E). d8c90967's core then uses monomial pivots in g0, s0 only. Rerun by the
  referee after regenerating the plane export. Tools: qexp.
- Notes: R11 I99's first half: the h0-edge of M93's lift at 65521 keeps only points with a raw-coordinate pole (or g0
  in m, Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved] (d)).

#### Triangular dictionary between M60's core and M40's EC9 core (X51) [734d261f]: proved
Let x be a point over a field of characteristic 0 of the raw conditions of qexp's L = 11 export (M60) with h0 g0 s0 !=
0, y its M40 stage-9 representative as in Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45)
[00066630, proved] (on which M40's stage-5 rows vanish), (h, g, s) = (h0, g0, s0) and (b, c, d, e42, e44) = (e3_1,
e3_2, e3_3, e4_2, e4_4) the EC9 core of y. Then the five variables of M60's stage-11 core at x (qexp's raw
coordinates) are s1v = s + b - c, nr2 = -d - 2 h s, ni2 = -b, ni3 = -e42 and nr3 = -e44/3 + 16 d^2/3 + (16 h^2 + 8 s^2
+ 4 g s + 8 h s - 8 h g - 2) d/3 + (4 s/3 + g/6 + 3 h) c + (g/6 - h) b + g s/6 - 4 h g s^2/3 - 2 h g^2 s/3 + 4 h^2
s^2/3 + 4 h^3 s/3. The map (b, c, d, e42, e44) -> (ni2, s1v, nr2, ni3, nr3) is triangular with diagonal (-1, -1, -1,
-1, -1/3); it and its inverse are polynomial over Z[1/6][h, g, s]. So at a place above a prime p > 3 with h, g, s
integral, M60's core is integral exactly when the EC9 core of y is.
- D0 (a), the map: ACCEPTED (exact; re-derived by the referee from qexp's chi and slaved field) (X51 REVIEW, verdict
  1). Stage levels 3-4 of the jet (chi to degree 4, the witness to degree 3 on the line); M40's stage-5 row for nr3.
  Primes: over Q, h, g, s symbolic. Engines: X45's rows_q (M40's symbol solves); qexp's chi and u* = N/W (the
  referee). Lane: `dictionary.py` reads [x^n] u_z, -[x^n] u_y and [xy] u_x of the M40 witness (rows_q) and uses M64's
  line dictionary; the raw cubic is 4 s e3_0 - h b + h c/3 - e44/3 + g s/3, and nr3 = raw + E_(5,(0,0,1))/12. Referee:
  qexp's chi to degree 4 (raw coordinates) equals M40's chi (e3_*, e4_*) after M31's (x, y, z) = M40's (x, z, -y)
  exactly when s1v, nr2, nr3 are the stated functions of (e, ni2) (10 coefficient equations over Q); qexp's u* = N/W
  has [x^2] u_y = -ni2, [x^3] u_y = -ni3, [x^2] u_z = nr2, [x^3] u_z = nr3 identically (stages 5-7 solved, h0, g0, s0
  symbolic; extends e78f3c05 to the 3-jet), and X45's witness equals u* below degree 9, so ni2 = -e3_1, ni3 = -e4_2;
  nr3(raw) - nr3(map) = -E_(5,(0,0,1))/12 over Q. The prior-art check's fit on the stage-9 fibres of M88's core mod
  65521 and 65519 (536 points per fibre) agrees. Uses: Valuation lemma at the g0-edge of W11ALL above 65521: bounded
  low jet (X45) [00066630]; Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05].
  Tools: qexp.
- Notes: Use: through it, M93's finite g0-edge (h0, s0 units, g0 in m, M60's core integral) is M40's stratum "h, s
  units, EC9 core integral" (The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51) [420abca6,
  proved]); core poles correspond to core poles (M93's corner of the g0-edge with x-infinity). It identifies the five
  core coordinates at each point, not the integral model schemes (the other coordinates come from pivots with h, g, s
  denominators).

#### Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630]: proved as an implication from Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97), X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner)
Let v be a place above p = 65521 of a number field, O its valuation ring, m its maximal ideal, and x a point over that
field of the raw conditions of qexp's L = 11 export (M60) with h0 g0 s0 != 0 and g0 in m. Let y be the M40 stage-9
representative of x with e7_4 = e8_0 = e8_2 = e8_5 = e8_6 = 0, on which F1 = ... = F5 = 0 (X45 `theorem.md`), with its
14 coordinates of levels 3-5 in O and s a unit. (a) If h is a unit, then b, V = 30 g e7_1 + kappa_6 e6_2 and U = g
e6_2 lie in O, their residues solve the residue system of X45's residue systems at the g0-edge have no point mod 65521
(R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab, open], and res(U) res(P5) = 0. (b) If h and kappa_6 are units, a
unit P5 with v(g e7_1) < 0 is impossible; if moreover Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s
kappa_6 != 0 (M97) [98b7cf3a, open] holds over the algebraic closure of F_65521, then v(g^2 e7_1) = 0 and v(P5) >=
v(g). (c) If h is a unit and both Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97)
[98b7cf3a, open] (over the algebraic closure of F_65521) and X45's residue systems at the g0-edge have no point mod
65521 (R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab, open] hold, then kappa_6 and W2 lie in m. (d) If h is in m
and s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1)(4 e3_3 s - 3 e3_0) is a unit, then b, g^2 (e7_1 - 12 s e7_5) / kappa_6 and
e7_5 / s lie in O, and if X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary
h-corner) [1adf35ab, open] holds there is no such x.
- Assumes: Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a, open]; X45's
  residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab, open].
- The finite-order passage: ACCEPTED (proved) (X45 REVIEW, verdict 1); the exact inputs: ACCEPTED (exact,
  computer-assisted; relative to the lane's rational rows, which equal M56's Q-model at stages 5-9 and M40's engine at
  stage 10 modulo five primes) (verdict 2); the valuation theorem: ACCEPTED (proved) as an implication from Z_0 over
  the algebraic closure of F_65521 (98b7cf3a, CLAIM, used at 65521) (verdict 3); the two-link coordinates: ACCEPTED
  (proved) (verdict 4); the corollary: argument ACCEPTED (verdict 7); the h-corner: Argument ACCEPTED (verdict 10).
  Stage nominal 11 -> stage-10 witness; stage 9 and F1..F5. Primes: 65521 (the place); the identities over Q.
  Pointwise, no Groebner basis over Q and no (N): the divided 14-row minor 1696708289769976627200000 h^3 s^3 (2^49 3^9
  5^5 7^2) makes b, V, U integral for every kappa_6; the 13-minor is kappa_6 times the 12-minor
  28278471496166277120000 h^3 s^3; the rows are jointly affine in levels 6-9 with denominators 960 / 5760 (Omega
  integral, F1..F5 1920); delta_i = kappa_6 dF_i.k0' - 30 g dF_i.k1 has g^0 term 0 and g^1 term (0, 0, 1200 P3, -4800
  (h + 2s) P3, 2240.3600 h s P5 - 400 Omega_0 P3) over Q, with P3 = g X on stage 5. The h-corner (d) uses the
  direction q (e7_5 = s; A q in h O^28) and the F4 slope 7680 s (4 e3_3 s - 3 e3_0). The referee re-derived the bridge
  (nominal 11 -> witness), checked the descent to the section at sample points (`review/ref_descent.txt`), U35 row by
  row over Q (`review/ref_u35_rows.txt`) and the rows at four more primes (`review/ref_compare10_primes.txt`). Uses: T
  and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71]; Stage-10 obstruction at invariant
  crossing jets: five functionals (M63) [f306189d]; Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]; The
  shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34]; Dictionary
  between M31's line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711]; Even core EC9 and K45 for Pi
  (M70) [176699ef]. Tools: qexp. Checked by: M40's engine [388e24d8, open].
- Missing: Tool facts for the rows: the exact inputs are relative to X45's rational rows (`swarm/X45/rows_q.py`, M40's
  invariant conditions assembled over Q; stages 5-9 equal to M56's Q-model coefficientwise, stage 10 equal to M40's
  engine modulo five primes; X45 REVIEW verdict 2). Neither Q-model is a tool fact, so `revoke` cannot see them.
- Notes:
  - The p-adic counterpart of Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0, without (N)
    (M94, M97) [bb37a100, proved] at one place above the lift's prime, for every escape rate.
  - With The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48) [00f9e6e1, proved] and The stratum A
    and M93's finite g0-edge of W11ALL above 65521 are empty (X51) [420abca6, proved], no point of {v(g0) > 0} with h,
    s units and an integral EC9 core is left (one place above 65521; given Z_0 and the residue tests 1adf35ab,
    d5eeb896, c4cdbab1). Of (d)'s exceptional loci only the rank-13 locus e3_0 = e3_2 = e3_3 = 0 is open (the rest
    closed at 65521, CLAIM, X51 `corner.md`). What is left of M93's lift: the `missing` of (AX)(i) at stage 11 on h0
    g0 s0 != 0 (M88) [0ff527cf, open].
  - The strata are in M40's coordinates; through Triangular dictionary between M60's core and M40's EC9 core (X51)
    [734d261f, proved] they are M93's strata: the integral EC9 core is the integral M60 core.

#### X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab]: open
Over the algebraic closure of F_65521, in M40's model at g = 0 with h s != 0 and the coordinates of X45 `theorem.md`
(b on the 12 short columns, V = 30 g e7_1 + kappa_6 e6_2, U = g e6_2 of the free-zero section; the residue system is
the 28 stage-5..9 rows in (b, V, U) and F1..F4 with their V and U terms): (R2) the residue system has no point with
kappa_6 != 0 and P5 = 0; (R1) it has no point with kappa_6 = 0, W2 != 0 and U = 0, nor with kappa_6 = 0, W2 != 0 and
P5 = 0, where W2 is the coefficient of x^2 of W on the symmetry line at g = 0 (X45 `wzero.py`); (R4) at h = g = 0 with
s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1) != 0 the 28 rows f0 + A b - 30 D tau and the rows F_i(b) + J_i tau (i = 1, 2, 3)
have no common zero (X45 `corner_wall.py`, `hsmall.py`).
- R2: CLAIM (one prime, the lift's prime; cluster-result checked) (X45 REVIEW, verdict 5); R1: Argument ACCEPTED; the
  units are CLAIM (one prime; exact F4 for KP, `-l 44` and `-l 2` for KU) (verdict 6); R4: Argument ACCEPTED; the unit
  CLAIM at 65521 (verdict 10); cluster-result check: Grade: CLAIM at 65521 (one prime), checked (Addendum A). Stage 9
  and 10 (functionals), residues at g = 0. Engines: residue systems from the lane's rational rows (rows_q.py; = M56's
  Q-model at stages 5-9, = M40's engine at stage 10 mod five primes) by wall.py, double.py, corner_wall.py; constant
  and h, s monomial pivots only (R4: also 24d - 1, 32d - 1, d, 8d - 1); msolve master. R2: WALLPK, PK2g16 (sha256
  9c1d5fda; jets squared, guards h s and kappa_6 at exponent 16), job 30668865, master-spr, -g 1 -l 44, [1] in 53 s /
  4.2 GB; referee rerun [1] (master-ws, 100 s, 3.95 GB). R1, U = 0: KU2ndW2g16 (247de1fd; guards h s and W2), job
  30669864, master-v3, [1] in 4.7 s / 0.27 GB; referee reruns [1] with -l 44 and exact -l 2. R1, P5 = 0: affine 2x2
  minors in e3_1 and resultants in e4_4 project to a finite ideal (156a4944, length 138) on L4 = 3h^2 + 3hs + 2 e3_3
  != 0; its basis with the 11 equations [1] (7b14634c); L4 = 0 [1] (96e70ee8); exact -g 2 -l 2. R4: hsmall (411c96f0)
  [1], exact -l 2, 11.5 s / 0.9 GB. Setup jobs 30668798, 30669861 regenerated the cluster inputs from the generators
  (hashes as in the lane's lists); the referee regenerated them from the checkout, identical. Singular slices (3, 7),
  (11, -5): PK1, KU2ndW1, KP2ndW1 [1]; controls without the kappa_6 or W2 guard positive-dimensional. Weighted inputs:
  a [1] is the input's (7ec0b7a5). Tools: M60's weighted F4. Checked by: Singular [8940ea6a, open]; M40's engine
  [388e24d8, open]. Requests: X45/WALLPK, X45/DOUBLE.
- Missing: a second prime is not needed for the lift at 65521; a second solver beyond Singular slices; over Q
- Notes:
  - Used by Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved] (c), (d).
  - Not covered (and not closable by a residue unit): kappa_6 = W2 = 0, where both projected systems vanish
    identically on e3_3 = 0, e4_4 = h^3 s (X45 `r1_affine.txt`); R4's exceptional loci; poles of the low jet. X48
    closed kappa_6 = W2 = 0 and the single e5_1 pole at the next order: The strata I105 and I104 of W11ALL's g0-edge
    above 65521 are empty (X48) [00f9e6e1, proved] (CLAIM through X48's residue tests at the g0-edge have no point mod
    65521 (I105 strata, I104's Sigma) [d5eeb896, open]). Its I104 test covers the zero amplitude too, so the single
    pole does not need R2 (`swarm/X48/REVIEW.md` Errors 1).

#### The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48) [00f9e6e1]: proved as an implication from X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma)
Let v be a place above p = 65521 of a number field, O its valuation ring, m its maximal ideal, and x, y as in
Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved] (a point x of the raw
conditions of qexp's L = 11 export with h0 g0 s0 != 0 and g0 in m, y its M40 stage-9 representative, s a unit), and
assume X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma) [d5eeb896, open]. (a) If
h is a unit, the 14 coordinates of levels 3-5 of y lie in O and kappa_6 and W2 lie in m, there is no such x. (b) If h
and kappa_6 are units, the five EC9 core coordinates e3_1, e3_2, e3_3, e4_2, e4_4 of y lie in O and e5_1 does not,
there is no such x.
- Assumes: X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma) [d5eeb896, open].
- The exact graphs: ACCEPTED (exact, computer-assisted) (X48 REVIEW, verdict 1); the exact first-order lift: ACCEPTED
  (exact, computer-assisted) (verdict 2); the order-two valuation argument: ACCEPTED (proved) (verdict 3); K0, the
  common linear row and the binary pencil: ACCEPTED (proved); K1's chart ACCEPTED (exact) (verdict 8); the 16
  directions: Arguments ACCEPTED (proved); the boundary section ACCEPTED (exact) (verdict 9); the vertical graphs:
  Arguments ACCEPTED (verdict 10); I105: Proved as an implication (verdict 11); I104: ACCEPTED (proved, from 1adf35ab)
  for zero amplitude, ACCEPTED (proved, with exact identities) for Sigma (verdicts 12, 13). Stage nominal 11 ->
  stage-10 witness (X45); stage 9 and F1..F5 to order 3 in g. Primes: 65521 (the place); the identities over Q. I104
  needs no 1adf35ab: the Sigma unit excludes both amplitudes, WALLPK only gives a second exclusion of zero amplitude
  (X48 REVIEW, Errors 1), so `assumes` lists d5eeb896 alone. Pointwise Hensel arguments, no Groebner basis over Q. (a)
  The residue lies on the exact graph F over Z_(p)[h^+-1, s^+-1, e3_1, e5_1, e6_4] or on two exact graphs over 4h^2 +
  1 = 0; J n* + R S1 = 0 exactly on F (A1, A2 cancel), and R divides every maximal minor of J'. Where [J | S1] has
  rank 26 a remaining row is tau^2 times a unit (g or a unit tangent component as parameter); on K0 an exact common
  linear row lambda_i (R z - n*_ell g) is removed before taking valuations and a binary quadratic pencil remains; at
  its 16 zeros (h^2 = -1) an exact boundary point with g = 0 (P(S) = Q(S, t) = 0 over Q) and a unit Jacobian of the
  twice-normalized chart force g = 0; the vertical graphs by transverse tests of orders one and two. (b) U/z ->
  -kappa_6/30, P5/g integral, c1(0) = u P5(0) over Q; the residue equations are (Sigma); this completes X45's R3 (X45
  REVIEW verdict 9, in outline there). Uses part (a) of 00066630 and its two-link coordinates, not its hypotheses. (a)
  with 00066630 (c): no point with h, s units and integral M40 low jet, given Z_0 and the units of 1adf35ab and
  d5eeb896. The referee reran every exact check (identical) and checked the 16 directions with an independent Newton
  chart. Uses: Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630]; Even core EC9
  and K45 for Pi (M70) [176699ef].
- Notes:
  - Closes R11 I105 and I104 at one place above 65521 (CLAIM through d5eeb896). The same graph tests in a pole chart
    close kappa_6 in m with an e5_1 pole (The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51)
    [420abca6, proved], whose A2 case uses d5eeb896 (C)). What is left of M93's lift: the `missing` of (AX)(i) at
    stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open].
  - (b) does not need X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary
    h-corner) [1adf35ab, open]: (Sigma)'s unit covers the zero amplitude too.

#### X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma) [d5eeb896]: open
Over the algebraic closure of F_65521, let S = S0 + g S1 + O(g^2) be the system of X45's two-link coordinates in X48
`theorem.md` (the 28 stage-9 rows, F_i(b) + V B_i - U J_i / 30 for i = 1..4, H(b) + V B5 - U J5 / 30 - beta T / 30 and
g T - U P5), with h s != 0. (C) The points of S0 = 0 with kappa_6 = W2 = 0 lie on the graph F (e3_3 = 0, e4_4 = h^3 s,
U = V = T = P5 = 0; free e3_1, e5_1, e6_4) or on the two graphs over 4 h^2 + 1 = 0 with e3_3 = 1/8 or 3/8. (Q) At
every point of F where [J | S1] has rank 26 (J the Jacobian of S0 in the other 26 coordinates), the order-two
coefficient of S along the exact tangent (n*, R) of X48 `theorem.md` is not in the image of [J | S1]. (K) On K0 (R = 0
and the three active entries of n* zero) at relative rank 25, the binary quadratic pencil of X48 `k0.md` (modulo the
image and the common linear row) has no projective zero except at 16 points with h^2 = -1, at each of which the
twice-normalized Jacobian of X48 `rank.md` has rank 6; at relative rank 24 or less the pencil of the augmented pivot
has no projective zero. (V) On the graph with e3_3 = 1/8, [J | S1] with h as a normal column has rank 28; on the graph
with e3_3 = 3/8, with theta = h - H as parameter and g a normal coordinate, the normal rank is 27 and the order-two
augmented rank is 28. (Sigma) On X45's EC9 chart with h s kappa_6 != 0, the five EC9 core rows, P5 = 0 and the residue
forms c0 + Z (c11 - u p1 + u Pi) of F1..F4 of X48 `theorem.md` (I104), with Z = res(N) / (-768 h^2 s^2) and Pi = -900
H_{1,0} / (beta kappa_6), have no common zero.
- The cover (h, s symbolic, mod 65521): CLAIM at 65521, argument ACCEPTED (X48 REVIEW, verdict 1); the divided minors
  generate the unit ideal: CLAIM (verdict 2); Z2PLANE: CLAIM at 65521 (one prime), argument ACCEPTED (verdict 4); the
  walls A2 = 0 and A1 = 0: CLAIM at 65521 (verdicts 5, 6); the regular rank divisor: the tests CLAIM at 65521 (verdict
  7); K1, K0Q0 and the exceptional lines: CLAIM at 65521 (verdict 8); the K0QF finite algebra and the rank-6
  evaluations CLAIM at 65521 (verdict 9); the vertical rank tests CLAIM at 65521 (verdict 10); Sigma's plane test:
  CLAIM at 65521 (verdict 13); cluster-result check: CLAIM at 65521 (one prime, the lift's prime), checked (Addendum
  A). Stage stage 9 and F1..F5 in X45's two-link coordinates, orders 0-3 in g at the residue. Engines: X45's rational
  rows (rows_q.py) and X48's exact Laurent eliminations (python-flint); msolve master (local, cluster spr/v3/znver4);
  Singular. (C): i105_cover.py, exact -g 2 -l 2 bases and a unit; (Q): Z2PLANE (job 30709669, input 3375bbcf, jets
  squared, guards h s, A1, R and A2's two factors at zg^16, -l 44, UNIT in 4316 s / 51 GB), the walls A2 (e419fa7b)
  and A1 (Z2A1SQ 30713663 and Z2A1ALG 30718146, exact, length 317 after contraction, with 13 alternate minors length
  0), R2D (b6a83b5c), R2D0 (60edc752; branch 1 nilpotent tangent); (K): infinity unit (8d302ed9), K0QF (30723016,
  30723402; length 98 -> 196 with h -> 16 compatible points), the twice-normalized Jacobian rank 6 at the four orbits
  (lane and referee's independent Newton chart), K0Q0 (1979aa99, 24a7c578), eight exceptional lines, K1 pencil; (V):
  252, 210 and 252 minors, units at both roots, Singular at s = 7; (Sigma): 94606785, UNIT in 18 s, Singular on a
  line. Every input regenerated by the referee and identical; every non-unit read from an exact run; the referee's
  order-two slice confirms the Z2PLANE polynomials (`swarm/X48/review/ref_slice_order2.txt`). Weighted inputs: a [1]
  is the input's (7ec0b7a5). Tools: M60's weighted F4. Requests: X48/Z2LINE, X48/Z2PLANE, X48/Z2A1SQ, X48/Z2A1ALG,
  X48/K0QF.
- Missing: a second prime is not needed for the lift at 65521; over Q; a second Groebner engine for the finite
  algebras of length 98 (K0QF) and 317 (Z2A1SQ), which rest on msolve's exact runs (Singular checked their
  contractions as standard bases containing the source rows: source in candidate; the inclusion that lists every
  source point, candidate in source, rests on msolve and the contraction argument; `swarm/X54/REVIEW.md` verdict 9)
- Notes:
  - Used by The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48) [00f9e6e1, proved].
  - (Sigma) covers the zero amplitude res(g e5_1) = 0 as well; X45's residue systems at the g0-edge have no point mod
    65521 (R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab, open] (R2) excludes that case independently
    (`swarm/X48/REVIEW.md` Errors 1).

#### The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51) [420abca6]: proved as an implication from X51's pole-chart tests at the g0-edge have no point mod 65521 (stratum A), X48's residue tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma), Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97), X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner)
Let v be a place above p = 65521 of a number field, O its valuation ring, m its maximal ideal, and x, y as in
Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved] (a point x of the raw
conditions of qexp's L = 11 export with h0 g0 s0 != 0 and g0 in m, y its M40 stage-9 representative). (a) If h and s
are units, the five EC9 core coordinates e3_1, e3_2, e3_3, e4_2, e4_4 of y lie in O, e5_1 does not, and kappa_6 lies
in m, and X51's pole-chart tests at the g0-edge have no point mod 65521 (stratum A) [c4cdbab1, open] and X48's residue
tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma) [d5eeb896, open] hold, there is no such x.
(b) If h0 and s0 are units and the five coordinates s1v, nr2, nr3, ni2, ni3 of M60's core at x lie in O (M93's finite
g0-edge), and moreover the hypotheses of (a), Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6
!= 0 (M97) [98b7cf3a, open] over the algebraic closure of F_65521 and X45's residue systems at the g0-edge have no
point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab, open] hold, there is no such x.
- Assumes: X51's pole-chart tests at the g0-edge have no point mod 65521 (stratum A) [c4cdbab1, open]; X48's residue
  tests at the g0-edge have no point mod 65521 (I105 strata, I104's Sigma) [d5eeb896, open]; Z_0: F1..F4 have no
  common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a, open]; X45's residue systems at the
  g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner) [1adf35ab, open].
- D0 (b), the partition: ACCEPTED (proved) (verdict 2); the integral pole chart and the residue systems A1, A2:
  ACCEPTED (proved) (verdict 3); the transverse tests on F and the vertical graphs: arguments ACCEPTED (proved),
  identities ACCEPTED (exact) (verdict 5); K_inf: identities ACCEPTED (exact), the common linear row and the binary
  pencil ACCEPTED (proved) (verdict 6); the finite g0-edge: ACCEPTED (proved) as an implication (verdict 7) (X51
  REVIEW). Stage nominal 11 -> stage-10 witness (X45); stage 9 and F1..F5, the pole chart t = 1/e5_1. Primes: 65521
  (the place); the identities over Q. Pointwise, no Groebner basis over Q. (a) Z = g e5_1 is the amplitude of the
  level-5 row (integral), t = 1/e5_1 in m, P = e5_1 P5 integral from the row (9,041) (pivot -12) since c1 - u P5 is
  divisible by g; K = t T integral from the fifth row. Residues: P5 = 0; Z != 0 (A1) forces C_H^(1) = 0 because U's
  slope is -kappa_6/30 in m; Z = 0 (A2) gives the bounded system with the two u-rows combined. A1 and A2 off W2 P = 0
  are units; at P = W2 = 0 the residue is a point of d5eeb896 (C) at e5_1 = 0, so on F or on the vertical graphs. F x
  {Z = 0} is an exact solution family for every t; the tangent (t n*, R) is integral (n* of degree <= 1 in e5_1); the
  order-two comparison at fixed horizontal (e3_1, e4_2, h, s, t) holds for every v(g)/v(p). F splits into R != 0, R =
  0 with n_j != 0 (150-point algebras, every point listed: length = number of verified points) and K_inf = {A_1 = D =
  0} (exact: n_d = 3 h^4 A_1, n_c = -3 h^3 s D / 4 on A_1 = 0, D divides n_r and R there), closed by X48's
  common-linear-row method with exact quotients L_i over Q. Vertical graphs: h is the Hensel root of 4h^2 + 1 in the
  completion (Stacks 04GM, 04GF). (b) Through the dictionary 734d261f the M60 core is integral iff the EC9 core is;
  with h, s units the triangular chart bounds every low coordinate but e5_1; the cases are 00066630 (c) (kappa_6 a
  unit, or W2 a unit), 00f9e6e1 (a), (b) and (a) here. Uses: Triangular dictionary between M60's core and M40's EC9
  core (X51) [734d261f]; Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630]; The
  strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48) [00f9e6e1]; Even core EC9 and K45 for Pi (M70)
  [176699ef].
- Notes:
  - In (b), "the hypotheses of (a)" are its two named tests, c4cdbab1 and d5eeb896 (as `assumes`, X51 REVIEW verdict
    7), not the stratum conditions of (a).
  - Closes R11 I108's stratum A at one place above 65521 and, with it, the interior of M93's finite g0-edge (I100's
    380 GB unit is not needed for it). CLAIM at 65521 through its four hypotheses (one prime, the lift's prime).
  - What is left of {v(g0) > 0} (X51's strata B, C1, C2a, C2b, D, E; `swarm/X51/REVIEW.md` verdicts 2, 8, Open ends):
    the `missing` of (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open].

#### X51's pole-chart tests at the g0-edge have no point mod 65521 (stratum A) [c4cdbab1]: open
Over the algebraic closure of F_65521, with X48's footprints of the EC9 chart at g = 0 (`swarm/X48/i104_sigma.py`) in
the notation of X51 `pole.md` (t = 1/e5_1, Z = g e5_1, P = e5_1 P5; the rows c0 + Z (c11 - u p1) + u P, P eliminated
by the row (9,041)), with h s != 0 and kappa_6 = P5 = 0: (A1) the EC9 rows, these rows and the fifth row's z-slope
C_H^(1) have no common zero with Z != 0; (A2) at Z = 0 they have none with W2 != 0, nor with P != 0; (F) on X48's
graph F at t = Z = 0, with normals (e3_2, e3_3, e4_4, Z) and the pole-chart tangent v = (n_c, n_d, n_r, R): where R !=
0 some 4-minor of the three low normal columns and the order-two column along v is non-zero; where R = 0 and n_j != 0
(j = c, d, r) the 366-minor projection of `pole.md` has 150 points, at each of which the normal columns other than j
have rank 3 and rank 4 with the order-two column; on K_inf = {A_1 = D = 0} the three pivots of `pole.md` have no
common zero, and on each pivot chart some quotient L_i is non-zero and the binary quadratic pencil has no projective
zero; (V) on the graphs 4 h^2 + 1 = 0 with e3_3 = 1/8 the five normal columns (h included) have rank 5, and with e3_3
= 3/8 the normal rank is 4 and the order-two augmented rank is 5.
- A1 and A2 units: CLAIM at 65521 (one prime, two engines) (verdict 4); F, the vertical graphs and the rank divisor:
  the units and finite algebras CLAIM at 65521 (verdict 5); K_inf: cover, quotient columns and projections CLAIM at
  65521 (verdict 6) (X51 REVIEW). Stage stage 9 and F1..F5 in X45's two-link coordinates, pole chart at t = 0
  (residue). Engines: X48's exact footprints (python-flint); msolve master (exact -g 2 -l 2); Singular 4.4.1. (h, s)
  symbolic throughout (the plane), guards by Rabinowitsch rows of weight 1; 24 decisive inputs lint clean. A1: 15
  rows, UNIT (9fcbad7d); A2: basis of 69 (8588f417), UNIT with W2 (61eac00e) and with P (098c82e8). F, R != 0: 821
  4-minors, UNIT (464afbaa). Rank divisor: 366 minors and R, guard h s, exact basis of dimension 2 (80e836b0); with
  n_j inverted length 150 (a91ff586, f4dfeff8, ac4f5459), msolve parametrization of degree 150, every Galois orbit
  verified against the generators (degrees 2, 6, 6, 10, 63, 63), ranks (3, 4) at all 150 points. K_inf (h, e4_2):
  pivot cover UNIT (18675b14); per chart quotient column UNIT (e69ba6bc, 74da12da, fabc7d2a) and resultant/3-minor
  projection UNIT (1312b71c, cb8941c7, fcd977d5). Verticals: 94 and 226 minors, UNIT at both roots of 4h^2 + 1
  (81a58661, 9b0454af, edd8ae60, d60687d6). The referee reran every input (identical hashes) and recomputed with
  Singular on the whole plane: A1, A2 with W2, A2 with P, F with R != 0 (UNIT), the K_inf cover, quotient columns and
  projections (UNIT), and the three rank-divisor algebras from the 366 minors themselves (vdim 150 each). Uses: Even
  core EC9 and K45 for Pi (M70) [176699ef]. Checked by: Singular [8940ea6a, open].
- Missing: a second prime is not needed for the lift at 65521; over Q
- Notes: Assumed by The stratum A and M93's finite g0-edge of W11ALL above 65521 are empty (X51) [420abca6, proved].
  Built on X48's footprints (the evidence of The strata I105 and I104 of W11ALL's g0-edge above 65521 are empty (X48)
  [00f9e6e1, proved]).

### (AX0) (the finite input of Theorem A0)

#### (AX0) [67940337]: partial
(AX0) at stage 10 (M34 `theorem.md` Sec. 3, stated there at stage 9; vacuum, stellarator-symmetric): every real
invariant jet in normal form with second jet (0, h, 1, h, 2s - h) and g_1 = [x^1] gamma != 0 (W restricted to the
symmetry line has a simple zero at the crossing with the axis) has (i) s = 0, and (ii) alpha_y = alpha_z = 0, [x^1]
varsigma = 0 and d_x^3 u_y(0) = d_x^3 u_z(0) = 0 (the five targets).
- Parts: (AX0)(i) [ea4faafd]: partial; (AX0)(ii) [ec5ecdc5]: proved
- Notes: (i) is decided mod 65521 and 65519 on its whole domain s g_1 != 0, in model J, A0's own model (M106, (AX0)(i)
  [ea4faafd, partial]), and independently in M40's model through Z_0 (M97); (ii) is exact over Q ((AX0)(ii) [ec5ecdc5,
  proved]). So Theorem A0 [881d8f5d, proved] waits only on (i) over Q (R11 I101). In M40's normal form g_1 is read
  exactly: kappa_6 = 15 d_x W(0) at g = 0 (Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39, proved],
  `swarm/M106/REVIEW.md` verdict 10).

#### (AX0) at stage 9 holds generically (astra-AX0, M115) [71150cf1]: proved
(AX0) at stage 9 off proper algebraic subsets: (i) holds for (h, s, g_1) off a proper algebraic subset E_I (which
contains h s g_1 = 0), and (ii) for (h, g_1) off a proper algebraic subset E_II; neither subset is explicit.
- (i) at stage 9 for (h, s, g) off a proper algebraic subset (Sec. 3, case I). ACCEPTED (exact, computer-assisted).
  ... (ii) at stage 9 for (h, g) off a proper algebraic subset (Sec. 3, case II, with verdicts 4-5). ACCEPTED (exact,
  computer-assisted) (M115 REVIEW, verdicts 6-7). Iterated Sylvester resultants, one sample mod 32003, lifting over
  Z_(32003). The modular step redone with python-flint (check D); model J at (2, 1, 3) unit mod 65521 and 32003 (check
  C). Missing for case II: a positive control at a genuine jet with s = 0, d2 != 0 (M115 Open ends). Uses: (AX0)(ii)
  at stage 9: s = d2 = 0 forces the five targets (astra-AX0, M115) [bbc9d5c5]. Tools: astra-AX0's jet system
  (jet_equations.py; M115). Checked by: python-flint [e6534b44, open]; M48's core [57feea1d, proved].
- Notes: Stage 9 cannot be uniform: M94's certified real failure jet satisfies all five case-I polynomials, so it lies
  in E_I ((AX0)(i) fails at stage 9 (exceptional curve) [6aa2ca0d, partial]); every failure point of (AX0)(ii) fails
  at stage 9 (1554 exceptional h) [c0355e38, open] in characteristic 0 lies in E_II (its 1554 points are mod 32003;
  whether any is real is unknown: M115 REVIEW, "Relation to the graph's stage-9 failures"). Weaker than the stage-10
  results ((AX0)(ii) [ec5ecdc5, proved], (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c, proved]).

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
- Notes: Every failure point has d2 != 0 ((AX0)(ii) at stage 9: s = d2 = 0 forces the five targets (astra-AX0, M115)
  [bbc9d5c5, proved]) and lies in the exceptional set E_II of (AX0) at stage 9 holds generically (astra-AX0, M115)
  [71150cf1, proved].

#### (AX0)(ii) at stage 9: s = d2 = 0 forces the five targets (astra-AX0, M115) [bbc9d5c5]: proved
For all complex h != 0 and g_1 != 0, every (AX0) stage-9 jet with s = 0 and d2 = [x^2] u_z = 0 satisfies the five
targets of (AX0)(ii); hence every stage-9 failure of (ii) ((AX0)(ii) fails at stage 9 (1554 exceptional h) [c0355e38,
open]) has d2 != 0.
- (ii), the branch d2 = 0 with h != 0 (rows 4-5): for all complex h, g != 0, a stage-9 jet with s = d2 = 0 has c2 = v2
  = d3 = v3 = 0. ACCEPTED (exact, one engine: Singular over Q with h, g as units; the equations are validated by
  verdicts 1-2) (M115 REVIEW, verdict 5). Tools: astra-AX0's jet system (jet_equations.py; M115).
- Notes: On h = 0 the same holds for all complex g_1 at stage 9 (M55 Part B, in (AX0)(ii) [ec5ecdc5, proved]'s
  evidence). M55's links 2-4 are the analogue at stage 10.

### (AX0)(i) (simple zero; stage 10; (h, s, g_1))

#### (AX0)(i) [ea4faafd]: partial
(AX0)(i) at stage 10 (simple zero; parameters (h, s, g_1)): no jet with s != 0.
- Part of: (AX0) [67940337, partial]
- [exact] ACCEPTED, relative to X29's exporter; referee_round3 M34. Covers: the slice (1, 1, 3) at stage 9, exact over
  Q. Tools: X29's exporter with M34's driver [open].
- CLAIM (M48 v8). Covers: census p = 101-113 (27,924 points): no (h, s) in (F_p^*)^2 with a stage-10 jet. Tools: M48's
  core.
- (AX0)(i) at stage 10 in M40's model, mod 65521 and 65519, on s kappa_6 != 0: the implication ACCEPTED; the statement
  CLAIM (M97 REVIEW, verdict 2). Covers: all (h, s) with s != 0 in M40's model at g = 0 with g_1 != 0 read as kappa_6
  != 0 (68342c39; kappa_6 = 15 d_x W(0) exactly over Q, swarm/M106/REVIEW.md verdict 10), mod 65521 and 65519. Primes:
  65521, 65519. F_i = l_i(rows) vanish at every stage-10 jet, and at g = 0 they involve no free and no level-9
  coordinate (exact mod p; the referee at 65497), so the stage-9 truncation of an (AX0) stage-10 jet lies in Z_0; h =
  0 has no stage-9 jet. The two models agree on the stage-9 curve on two h-lines mod 65521 and at 14 points mod 101.
  Uses: Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a]; No (AX0)
  stage-9 jet on h = 0 with s kappa_6 != 0 (M40's model) (M97) [c4630cbc]; Stage-10 obstruction at invariant crossing
  jets: five functionals (M63) [f306189d]. Tools: M40's engine [open]. Checked by: M48's core [57feea1d, proved].
- For p in {65521, 65519}, model J's stage-10 (AX0) system has no zero over the closure of F_p with s g1 != 0, for all
  (h, s, g1). CLAIM, two primes. The cover argument is ACCEPTED (M106 REVIEW, verdict 7; charts: verdicts 3-4).
  Engines: M48's core (model J, A0's own model), msolve master. The strata: h s g_1 != 0 with Q != 0 (chart AN,
  weighted, M106) or Q = 0 (chart B, C10SYM; again weighted in 13 s); h = 0 with s g_1 != 0 (M48's native h = 0 core,
  guard s g_1; rerun at 65519 by the referee of M106, [1] in 26 s); g_1 = 0 is outside (AX0) (a double zero,
  946b76e8); s = 0 is the conclusion. On h s g_1 != 0 the core is equivalent to the raw system (monomial pivots; M48
  REVIEW verdict 1). The whole statement mod p is a few minutes per prime on the workstation. Cross-check: M40's model
  on the same domain (the entry above, through Z_0), which agrees with model J on slices only. Tools: M48's core;
  M60's weighted F4. Checked by: M40's engine [388e24d8, open].
- Missing: Over Q only over the curve D(h, s) = 0 of piece A (h s g_1 != 0): h = 0 and D(h, s) != 0 are proved over Q
  in model J (X47, parts below). The one-prime lift at 65521 (K84, K93) has closed the torus, s-edge, h-edge and
  rank-two g_1-edge strata (d4dedf66) and, at the (h, s) corner, raw levels 3-6 integral, a single k4v0 pole and two
  single-direction pole strata (0e37d935, 3618a90b). Open for the lift: at the (h, s) corner several unbounded raw
  directions and 40 finite centres with an s-tangent (0e37d935; the lift stopped there, X49 REVIEW_2, R11 I107); the
  g_1-edge at rank drop and with k3v3 a unit (reduced, X49); the corners (h, g_1), (s, g_1), (h, s, g_1) with bounded
  jets; parameter poles; jet infinity with a nonunit parameter. Cramer circuits over Q[h, s] are walled at the same
  corner (M108, I106): s divides every circuit determinant (c1729b41, R11 I112). Also open: a dictionary of the two
  models beyond slices.
- Notes: C10SYM chart AN at 65521 gave no answer in DRL (M48 REVIEW, Addendum 2026-11-20, A1); in a weighted order it
  is (AX0)(i), chart Q != 0, all (h, s, g_1) [ec049f39, open] (M106). With (AX0)(ii) exact, Theorem A0 waits only on
  this statement over Q. Attempts: `knowledge/attempts.md`, (AX0)(i). Parts proved over Q (X47): (AX0)(i) on h = 0
  over Q (X47) [23824c47, proved] and (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c, proved]; the
  one-prime lift of piece A at 65521: Strata of the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66, proved].
  Located, not closed, on the g_1-edge: Gamma_V on the g_1-edge of (AX0)(i)'s lift at 65521 lies over at most 60
  residue h-values (X49) [25cad6c0, proved], The eight multiplier centres of the g_1-edge of (AX0)(i)'s lift at 65521
  (X49) [688366ae, proved].

##### (AX0)(i) on the lines s = 1, s = 2, h = 1 and on h = 0 [d5c9a75c]: partial
(AX0)(i) at stage 10 on the lines s = 1, s = 2 and h = 1 and on the guard locus h = 0 (the other parameters symbolic):
no jet with s != 0.
- CLAIM (M48 v4-6). Primes: 65521, 65519. Tools: M48's core.
- h = 0 ... CLAIM mod 65521 and 65519, after a gap the lane missed, which I closed (M97 REVIEW, verdict 4). Covers:
  the guard locus h = 0, in M40's model (with g_1 != 0 read as kappa_6 != 0): no jet with s != 0, already at stage 9.
  Primes: 65521, 65519. Exact -l 2; the referee closed the guard locus s^2 = -1/24 of the chart e3_3 = 1/24 (the gap
  of the quote). Uses: No (AX0) stage-9 jet on h = 0 with s kappa_6 != 0 (M40's model) (M97) [c4630cbc]. Tools: M40's
  engine [open].
- Notes: The guard locus h = 0 is proved over Q in model J: (AX0)(i) on h = 0 over Q (X47) [23824c47, proved] (X47
  REVIEW, verdict 1). The three lines remain mod p only; over Q they are covered off the curve D(h, s) = 0 by (AX0)(i)
  off the curve D(h, s) = 0 over Q (X47) [6957894c, proved].

###### (AX0)(i) on h = 0 over Q (X47) [23824c47]: proved
(AX0)(i) at stage 10 on the guard locus h = 0, over Q: there is no (AX0) stage-10 jet over the algebraic closure of Q
with h = 0 and s g_1 != 0, in model J (X29's exporter driven as in M48, at h = 0: M48's native h = 0 rows).
- Piece B over Q: ACCEPTED (exact, relative to model J, i.e. X29's exporter driven as in M48) (X47 REVIEW, verdict 1);
  cluster-result check of BPLANE: ACCEPTED (X47 REVIEW, Addendum A). Engines: X47's native.py (j48 build_raw at h = 0
  over Q, nine monomial pivots in s, s g_1), plane.py, scaled.py; M55's cert_line.py (flint) and verify2_sing.py
  (Singular); Singular std over Q. The guard equation s g_1 = 2 z (1 - 8 z) and pivots in s and z (factors z, 8z - 1,
  24z - 1, 32z - 1) eliminate g_1 and eight unknowns; with t = s^2, u = s k3v0, v = s k3v1 twelve F_i in Q[z, t, u, v]
  remain. BPLANE 30677661: two K65 identities D_j(z) t = sum C_ij F_i (192 primes, deg D 460 and 473), verified
  exactly; gcd z^11 (8z-1)^9 (24z-1)^4 (32z-1)^8 (312z+1)(3z-5). z = 0, 1/8: the guard equation; z = 1/24, 1/32:
  stage-9 [1] over Q with s inverted; z = -1/312, 5/3: t^2, t in the specialised ideal over Q. Referee: generator and
  certificates reproduced byte-identical locally (system c3f5e5da; files b9bb1939, 12ba9092), second engine (Singular)
  with fault controls, gcd re-derived without flint, the four fibres rerun. Tools: X29's exporter with M34's driver
  [open]; M53's certificate tools. Requests: X47/BPLANE.
- Notes: Piece B of (AX0)(i) [ea4faafd, partial] (R11 I101). Mod p: M48's native h = 0 core ((AX0)(i) on the lines s =
  1, s = 2, h = 1 and on h = 0 [d5c9a75c, partial]).

##### (AX0)(i), chart Q = 0, all (h, s, g_1) [43c16443]: open
(AX0)(i) at stage 10 in the chart Q = 0, for all (h, s, g_1): no jet with s != 0.
- CLAIM (M48 v9). Primes: 65521. Tools: M48's core.
- CLAIM (M48 REVIEW, Addendum 2026-11-20, A2). [1] in 2720 s, 14.9 GB; input sha256 5250f2ec regenerated
  byte-identical; -l 44 at 65519 > 2^15. Tools: M48's core. Requests: M48/C10SYM.
- Missing: Over Q on the curve D(h, s) = 0 (off it, over Q: 6957894c).
- Notes: Over Q off the curve D(h, s) = 0: (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c, proved] (both
  charts at once). Its UNIT at 65521 closes the integral torus stratum of the lift (Lemma U with Lemma S; Strata of
  the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66, proved], X47 REVIEW verdict 3).

##### (AX0)(i), chart Q != 0, all (h, s, g_1) [ec049f39]: open
(AX0)(i) at stage 10 in the chart Q != 0, for all (h, s, g_1): no jet with s != 0.
- Chart AN [1] at 65521 and 65519 ... CLAIM, two primes; reproduced twice per prime (M106 REVIEW, verdict 3); the
  weighting ACCEPTED (exact algebra, re-derived; verdict 2). Primes: 65521, 65519. Engines: M48's core (model J),
  msolve master. M48's chart AN (the 17-equation core + zg0 h s g1 Q - 1; C10SYM's inputs 14e4d06d / 00e04aa1,
  regenerated byte-identical from the committed tree) under the Kummer substitution (k3v1, k3v3, k4v4) -> powers (3,
  2, 4), zg0 -> zg0^16, parameters weight 1: msolve master -g 2 -l 44 -m 300, 4 threads, [1] in 205-213 s at 4.07 GB
  per prime (F4 degree 34), by M106's prior-art check and again by its referee on the committed qslib (weighted sha256
  937967b9 / 74aa4a84) and with the referee's own Kummer writer and msolve run directly. The DRL form gave no answer
  at 84000 s on 32 threads, 46 GB (C10SYM, 65521). Controls mod 101 at M48's census hits: stage 9 vdim 1 plain, 384 =
  3 x 2 x 4 x 16 weighted; stage 10 [1] in both forms. Tools: M48's core; M60's weighted F4.
- Missing: Over Q on the curve D(h, s) = 0 (off it, over Q: 6957894c). The mod-p entry holds on h s g_1 != 0 (chart
  AN's guard h s g1 Q, model J; M106 REVIEW verdicts 3, 7); the plane h = 0 is 23824c47 (over Q).
- Notes: The chart Q = 0 is (AX0)(i), chart Q = 0, all (h, s, g_1) [43c16443, open]; the two charts split on the same
  E0 and the same Q, so they cover h s g_1 != 0 (`swarm/M48/REVIEW.md` verdict 2, `swarm/M106/REVIEW.md` verdict 7).
  Over Q off the curve D(h, s) = 0: (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c, proved] (both charts at
  once). Its UNIT at 65521 closes the integral torus stratum of the lift (Lemma U with Lemma S; Strata of the
  one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66, proved], X47 REVIEW verdict 3).

##### (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c]: proved
(AX0)(i) at stage 10 on h s g_1 != 0 off a curve, over Q: there is a nonzero polynomial D(h, s) in Q[h, s] (the
determinant of a 1769-square minor of the polynomial multiplication matrix of M48's 17-row core for the target g_1^2,
X47) with D(h, s) g_1^2 in the ideal of the core over Q[h, s]; hence every (AX0) stage-10 jet over the algebraic
closure of Q with h s g_1 != 0 has D(h, s) = 0 (model J).
- Piece A over Q off a curve: ACCEPTED (exact, relative to model J) (X47 REVIEW, verdict 2). Engines: X47's supp.py,
  aline.py, aleft.py, aleftq.py, aplane.py (python-flint, over Q[s] and Q[h, s]). Cofactor support from one point lift
  (2336 monomials; matrix 1846 x 2336 over Q[h, s]); a 1769-square minor M = A[R, C]; the 77 rows outside R carry
  verified sparse left relations d_r A[r, C] = sum b_ri A[i, C], d_r e[r] = sum b_ri e[i] in Q[h, s] (every pivot
  column checked); the cofactors adj(M) e[R] then solve every row with right side D e. D(3, s) != 0: det A(3, s0)[R,
  C] = 1676251574 mod 2^31 - 1 at s0 = 1710794921. aplane 71 s. Referee: code read, all steps rerun (identical),
  modular controls at 65521 and 65519. One checker: the 77 relations are verified only by the lane's aleftq.verify /
  aplane.py (the referee re-derived the adjugate argument); no second, independently written checker as for piece B
  (rules/COMMON.md, msolve: two independent checkers). Tools: M48's core; M53's certificate tools.
- Missing: The curve D(h, s) = 0: D is a determinant circuit, not expanded; its zero set is known on two lines mod
  65521 only (M108, note). A second, independently written checker of the 77 left relations over Q[h, s] (as Singular
  was for piece B).
- Notes: With (AX0)(i) on h = 0 over Q (X47) [23824c47, proved], (AX0)(i) over Q is open only over D(h, s) = 0 of
  piece A. The one-prime lift that would close piece A at once: Strata of the one-prime lift of (AX0)(i) at 65521
  (X47) [d4dedf66, proved]. What is known about D (M108's check, `swarm/M108/REVIEW.md` verdicts 1, 4, 5; CLAIM mod
  65521, one engine each): on h = 3 every certificate E(s) g_1^2 in the line ideal has E divisible by s^6 (s + 576/29)
  f_13 (f_13 irreducible of degree 13; s + 576/29 is the curve C_V: 32 h^5 + 32 h^3 + 48 h^2 s + 3 s = 0, the
  projection of X47's g_1-edge rank drop), so D(3, s) vanishes there; on h = 5 the same holds for s^6 (s +
  104000/1203) l_1 l_2 f_11 (C_V, two linear factors and a degree-11 factor). deg D(3, s) >= 2600; D(3, -3) = 0.
  Whether these are curves of the plane is heuristic (two lines).

#### (AX0)(i) fails at stage 9 (exceptional curve) [6aa2ca0d]: partial
(AX0)(i) at stage 9 is NOT enough: it fails on an exceptional curve in (h, s).
- A certified real (AX0) stage-9 jet ... ACCEPTED (exact, computer-assisted, relative to M56's Q-model) (M94 REVIEW,
  verdict 9). Covers: stage 9 is not enough over R: a real invariant stage-9 jet at g = 0 with s != 0 and a simple
  zero of g on the symmetry line (g'(x0) enclosed) exists over (h, s) = (0.5268061470913551, -0.11303949126817954...),
  the end of the E_T(R) half-arc 52560-; a second certified jet over (1.2451754969696474, -0.74810640162962126...)
  (50437+) has its simple zero numerically (g'(x0) = 0.978); not the curve. Engines: M56's Q-model of M40's model
  (Krawczyk in arb, 600 bits); JetSys(9) at the midpoint (numerical). Krawczyk on the 28 even conditions at g = 0,
  e7_1 = 0 (a kernel direction there), unknowns the 27 other non-free coordinates and s, h a dyadic rational: PASS
  (margins 3e-38, 1.6e-37; at 200 bits too). On the first box g'(x0) in [0.20732346058400465 +/- 3e-26] (interval
  arithmetic through M40's jet map X0), so g_1 != 0 there; at the second g'(x0) = 0.978 (numerical). All 765 equations
  of qslib's JetSys(9) vanish to 1e-167..1e-173 at the midpoints (numerical, a second engine). That the exceptional
  set is a curve rests on the census alone. Tools: M40's engine [open].
- CLAIM, M48 v8 and Errors 2. Engines: census. Tools: M48's core.
- 13 more certified real (AX0) stage-9 jets: ACCEPTED (exact, relative to M56's Q-model) (M97 REVIEW, verdict 3).
  Covers: real (AX0) stage-9 jets with s != 0 at the g -> 0 ends of 13 more class-1 half-arcs (29225+, 32123+, 36520+,
  40863-, 44529+, 47507-, 50437-, 53478+, 60562-, 61748+, 73837-, 82903-, 85958-), h from 0.19 to 1.42, s from -0.75
  to 0.46; kappa_6 = 30 g'(x0) != 0 at each (numerical, 10 digits); not the curve. Engines: M94's ax0cert.py (Krawczyk
  on M56's Q-model, 600 bits). PASS at 14 of 18 class-1 ends tried (50437+ already certified); the referee's rerun of
  40863- is identical. Tools: M40's engine [open].
- The (AX0) stage-9 jets with h s kappa_6 != 0 form a curve mod p: CLAIM (M97 REVIEW, verdict 3). Covers: the curve
  mod 65521 in M40's model on h s kappa_6 != 0: 3605 points on a random line a h + b s = c (exact -l 2, vdim), 2311
  points on each of the h-lines h = 3 (also mod 65519) and h = 7, the same eliminant in s as M48's model J on h = 3,
  7; no jet on h = 0 with s kappa_6 != 0. Primes: 65521 (65519 on h = 3). Engines: M40's engine, prior/z0lib.py's
  core; M48's model J on two h-lines. Tools: M40's engine [open]. Checked by: M48's core [57feea1d, proved]. Requests:
  M97/Z0C.
- Notes: Real points: the ends of class-1 half-arcs of E_T(R) at the wall g = 0 (E_T(R) at the wall g = 0: two kinds
  of ends (M94) [b5b9aa4b, open]); 21 such half-arcs, so more real points are a minute's certification each.

#### Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a]: open
In M40's stage-9 model at g = 0 (M34's (AX0) normal form), M63's stage-10 functionals F1, ..., F4 (Stage-10
obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]), which at g = 0 involve no free and
no level-9 coordinate, have no common zero over C on the (AX0) stage-9 jets over (h, s) with h s kappa_6 != 0, kappa_6
= -120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) (Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39,
proved]); already F1 = F2 = 0 has none there.
- Z_0 mod 65521 and 65519 ... CLAIM (two primes; cluster-result checked) (M97 REVIEW, verdict 1). Stage 10
  (functionals) on stage-9 jets. Primes: 65521, 65519. Engines: M40's engine; prior/z0lib.py's 6-equation core in
  e3_1, e3_2, e3_3, e4_2, e4_4, h, s (guards h s, kappa_6). The cluster-result check: hashes, regenerated inputs,
  Kummer pullback, flags, builds, reading (verdict 1). msolve master -g 1 -l 44 -m 2000, 32 threads, inputs with the
  five unknowns squared (Kummer x2, K70; a zero pulls back over the closure, guards included): F1F2_w2 [1] at 65521
  (6881 s) and 65519 (7548 s), Z0_w2 [1] at 65521 (6932 s), about 125 GiB each; the plain DRL forms died at 128 GB in
  degree 18. Slice checks: h = 3 at both primes (2311 points, solve mode + gcd), h = 7 at 65521; the referee's h = 5
  mod 65519 in the 8-equation form without the kappa_6 pivots: [1]. Positive controls: the curve on a random line,
  vdim 3605 (exact); F3's zero on h = 11 mod 101. Uses: Stage-10 obstruction at invariant crossing jets: five
  functionals (M63) [f306189d]; Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]. Tools: M40's engine
  [open]. Checked by: M48's core [57feea1d, proved]. Requests: M97/Z0GEN, M97/Z0W, M97/Z0C.
- Missing: Over Q (two primes only; a certificate for a two-parameter plane is beyond K67). A second route (M97/Z0C,
  F1 alone) is unfinished (memory).
- Notes:
  - Z_0 is F1..F4 have no common zero on the stage-9 cover (M67) [09dced9c, open] carried to the wall g = 0 (R11 I82).
  - Second engines on slices: M48's model J has the same curve as M40's model on h = 3, 7 mod 65521 (equal eliminants
    in s, 2311 points each) and at M48's 14 census points mod 101; F1..F4 equal M94's definition-based jetF to 3.7e-9
    at 15 certified real (AX0) jets (`swarm/M97/runs/modelJ_lines.txt`, `ax0_qcheck.txt`).
  - Uses: the wall g -> 0 of (AX)(i), Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0,
    without (N) (M94, M97) [bb37a100, proved] and R11 I92; the finite g0-edge of M93's lift at 65521 (the lift's
    prime), Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved] (b), (c)
    (the residue of a point with v(g^2 e7_1) > 0 is a native g = 0 jet that Z_0's core covers; pivots read: constants,
    h s monomials, (monomial) x kappa_6; `swarm/X45/REVIEW.md` verdict 3) and The stratum A and M93's finite g0-edge
    of W11ALL above 65521 are empty (X51) [420abca6, proved]; (AX0)(i) in M40's model ((AX0)(i) [ea4faafd, partial],
    M97 REVIEW verdict 2), a cross-check in a second model, since model J decides (AX0)(i) mod p directly on s g_1 !=
    0 (M106).
  - The guard loci: s = 0 is outside; h = 0 has no jet (No (AX0) stage-9 jet on h = 0 with s kappa_6 != 0 (M40's
    model) (M97) [c4630cbc, open]); kappa_6 = 15 d_x W(0) at g = 0 exactly over Q (`swarm/M106/REVIEW.md` verdict 10),
    so kappa_6 = 0 is the double zero (AX0_2), outside (AX0)(i), and stays open for the wall g -> 0 of (AX)(i)
    (positive-dimensional fibres at g = 0).
  - Localisation (proved): Z_0 lies in V cup P, V = {e3_3 = 0}, P = {(1, -1) in Pi} (Cramer rule on the wall g = 0;
    Z_0 lies in V cup P (M103) [53994033, proved]). V's F_p-points (h in F_p) appear only mod 103 and 109 among p =
    101..131, with F1..F4 != 0 at all six (CLAIM, census); so the `[1]` is two conditions on a finite set (heuristic).
    Route over Q through V and P: R11 I92.
  - Calibration, mod 65521 (the same engine, so no second check): Z0_w2 with the guards zg0, zg1 squared too (x2 g2,
    sha256 366b7bb9, the substitution checked by the referee's parser) gave `[1]` in 2198 s / 47 GiB against Z0_w2's
    6932 s / 122.5 GiB (M104/P2; `swarm/M104/REVIEW.md` verdict 2; K70).

#### No (AX0) stage-9 jet on h = 0 with s kappa_6 != 0 (M40's model) (M97) [c4630cbc]: open
In M40's stage-9 model at g = 0 there is no (AX0) stage-9 jet over C with h = 0, s != 0 and kappa_6 != 0.
- h = 0 ... CLAIM mod 65521 and 65519, after a gap the lane missed, which I closed (M97 REVIEW, verdict 4). Stage 9.
  Primes: 65521, 65519. Engines: M40's engine (19 constant-pivot equations, h := 0, e3_3 promoted: pivots s^k x
  polynomials in e3_3). Exact -l 2; the gap: the guard locus s^2 = -1/24 of the chart e3_3 = 1/24, closed by the
  referee at both primes. Charts: e3_3 not in {0, 1/8, 1/24, 1/32} (guards s, kappa_6); e3_3 = 1/24 off s^2 = -1/24;
  e3_3 = 1/24 on s^2 = -1/24 (the referee, plain and reduced forms); e3_3 = 1/32; all [1]. On h = 0, s != 0 the lowest
  row gives kappa_6 = -60 e3_3 (8 e3_3 - 1) / s, so e3_3 = 0, 1/8 is kappa_6 = 0. Controls: without the guards s
  kappa_6 the main chart and e3_3 = 1/32 are positive-dimensional; all 100 fibres (0, s0) mod 101 empty (unpromoted
  form). Tools: M40's engine [open].
- Notes: So Z_0 and (AX0)(i) at stage 10 hold vacuously on h = 0 in M40's model (mod p), and an (AX0) limit at the
  wall with s* kappa_6* != 0 cannot have h* = 0. The core of Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets
  with h s kappa_6 != 0 (M97) [98b7cf3a, open] divides by h: its guard h s cannot be dropped (spurious components on h
  = 0, s = 0).

#### Strata of the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66]: proved
Strata of the one-prime lift of (AX0)(i) at 65521. Let K be a number field, v a place of K above 65521, and (h, s,
g_1, x, z, w) in K^6 with h s g_1 != 0 a zero of M48's 17-row core of model J at stage 10 (x = k3v1, z = k3v3, w =
k4v4). Then none of the following holds at v: (X) h, s, g_1 are units and one of x, z, w is not integral; (E_s) v(s) >
0, h and g_1 are units and x, z, w are integral; (E_h) v(h) > 0, s and g_1 are units and x, z, w are integral; (E_g)
v(g_1) > 0, h and s are units, x, z, w are integral, v(z) > 0, and the linear normal matrix of the sheet z = w - h^3 s
= g_1 = 0 has rank two at the residue point.
- Jet infinity over the torus, the bounded finite s-edge, the bounded finite h-edge and the rank-two sheet of the
  bounded finite g1-edge: each ACCEPTED (exact at 65521) (X47 REVIEW, verdicts 4-7). Engines: X47's chart scripts
  (python-flint over Q, Singular and msolve mod 65521, -l 2), M107's unit107/recon107/verify107; HWALL2 (cluster,
  msolve) for the wall z = 1/32. (X): weights (5, 1, 4); charts x, w UNIT mod p; chart z: tau^5 in Ibar + tau^6 and
  Lemma G'' for a 64-element basis. (E_s): Lemma G'' for the 62-element basis of I + s^5, which contains s^4. (E_h):
  v(b) > 0 for b = s g_1 + 16 z^2 - 2 z (residue UNIT); v(b) < v(h) excluded by a unit 2 x 2 normal matrix; on (24z -
  1)(32z - 1) a unit, T1 at order 4 and T2 from the graded pieces with a three-generator complete-intersection top
  piece (height 3 mod p, Koszul lifting); P/h integral at both walls (unit U_0 at 1/32; at 1/24 off the graph a =
  -1/(27 s), and over it by formal uniqueness); wall 1/32: HWALL2 relative T1 at order 2 and T2 from (P, c) and (P, c,
  B_0, B_12); wall 1/24 off the graph: row-6 r pivot, relative T1 at order 2, T2 from (E, B_0, B_11); the graph alpha
  = 0: formal h = 0 zero and a unit 3 x 3 (x, s, h) Jacobian. (E_g): z in m forces w - h^3 s in m (residue UNIT); at
  normal rank two n = tV + t^2 E and the 17 second-order affine equations are UNIT mod p in the charts V_g, V_z, V_w.
  All scripts rerun by the referee from a regenerated core (identical); Singular std from scratch confirms the T1 at
  the 1/24 wall. Not in the statement: the integral torus stratum, closed by the UNIT of model J at 65521 through
  M83's Lemmas U and S (a CLAIM-level input: ec049f39, 43c16443; X47 REVIEW verdict 3). Uses: From a mod-p UNIT to
  characteristic 0: thick-boundary Nakayama step (M83) [cec55bc5]; Family form of the thick-boundary Nakayama step;
  etale and reduced-fibre criteria (M85) [2e47fe33]. Tools: M48's core. Requests: X47/HWALL2.
- Notes: The lift of (AX0)(i) [ea4faafd, partial]'s piece A at one prime (K84, K93); what is still open for it is in
  the `missing` of (AX0)(i) [ea4faafd, partial] (X47 REVIEW verdicts 7-8, 10; X49). At the (h, s) corner: Raw (h, s)
  corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation) [0e37d935, proved] and Single-direction
  poles at the raw (h, s) corner by initial forms (X49) [3618a90b, proved]. X47's fan scripts reproduce byte for byte;
  their completeness stays CLAIM (`swarm/X49/REVIEW.md` verdicts 6-9). Over Q, piece A is already reduced to the curve
  of (AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c, proved].

#### Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation) [0e37d935]: proved
Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (continuation). Let K be a number field, v a place
of K above 65521, and (h, s, g_1, k) in K^25 with h s g_1 != 0 a zero of the 76 raw rows of model J at stage 10 (M48's
build_raw with h, s symbolic and g_1 a parameter; k = the 22 raw unknowns k3v0, ..., k8v6). Suppose v(h) > 0, v(s) > 0
and g_1 is a unit at v. Then neither of the following holds: (C1) every raw unknown of levels 3 to 6 is integral
(levels 7 and 8 unrestricted); (C2) k4v0 is not integral and every other raw unknown of levels 3 to 5 is integral
(levels 6 to 8 unrestricted; any pole order of k4v0, any ratio v(h)/v(s)).
- Supersedes: Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49) [1fe0eca7, superseded]
- (C1) by the guarded projection P_7: ACCEPTED (exact at 65521) (X49 REVIEW_2, verdict 2); (C2) by graph-comparison
  chains in two charts: ACCEPTED (exact at 65521) (X49 REVIEW_2, verdict 5); the projections: ACCEPTED (verdict 1);
  the level-8 quotient behind them: ACCEPTED (X49 REVIEW, verdicts 1-4). Engines: X49's
  partial49/projface49/projcontrol49/k4pole49 (python-flint over Q; Singular std and msolve -l 2 mod p); the referee's
  ref_c2.py and ref_c2b.py on an independent projection P7', P6' (own pivots; flint over Q, msolve -l 2 for every
  face, containment and kernel decision). P_L: the raw unknowns of levels >= L eliminated by affine pivots with
  coefficients constant x monomial in (h, s, g_1); every row vanishes at the lower coordinates of any raw zero on the
  torus and has p-integral coefficients. (C1): the s = 0 graph (s = 0, k3v0 = -g_1/12 - h^3/3, other lower normals 0,
  k4v0, k5v0, k6v0 free) annihilates P_7 over Q; the face at h = s = 0, g_1 != 0, is the linear sheet; the Jacobian in
  (s, 12 normals) has rank 13 there; comparison with the graph at the same horizontal coordinates forces s = 0. (C2):
  row 2 makes s k4v0 integral, row 8 excludes the residue k3v3 = 1/8, the level-3 rows put k3v3 in (h, s); chart A
  (v(h) >= v(t0), t0 = 1/k4v0) and chart B (v(h) < v(t0)) each end, after three or four divided comparisons, at an
  exact zero with all normals 0, so s = 0. All lane scripts rerun by the referee (identical). Tools: M48's core.
- Notes: Part of the one-prime lift of (AX0)(i) [ea4faafd, partial]'s piece A, next to Strata of the one-prime lift of
  (AX0)(i) at 65521 (X47) [d4dedf66, proved] and Single-direction poles at the raw (h, s) corner by initial forms
  (X49) [3618a90b, proved]. It restates and widens Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521
  (X49) [1fe0eca7, superseded] ((C1) there: levels 3-7; (C2) there: v(k4v0) = -v(s), v(h) >= v(s)). Open at this
  corner (X49 REVIEW_2): levels 3-5 integral with a level-6 pole (10 exact centres at k3v3 = 0 and 30 at k3v3 = 1/8,
  each of Jacobian rank 13 of 14 with an s-tangent; X49's claimed closure of the k3v3 = 0 branch is rejected, REVIEW_2
  verdict 3); first poles at levels 4-5 in the v0, v1, v2 unknowns and simultaneous poles; the k3v0 pole with bounded
  core; k3v1 or k4v4 unbounded and mixed core infinity. The lift stopped there (I107). `swarm/X49/REVIEW_2.md`.

#### Gamma_V on the g_1-edge of (AX0)(i)'s lift at 65521 lies over at most 60 residue h-values (X49) [25cad6c0]: proved
In X47's one-prime lift of (AX0)(i) at 65521 (M48's model J), on the g_1-edge at rank drop the curve Gamma_V = {A = D
= 0} (with h s inverted the rational curve s = -32h^3(h^2 + 1)/(3(16h^2 + 1))) carries residue points only over the
roots of E36 (degree 36), C4 = h^4 + 51286h^2 + 64156 and the row-7 pivot P20, with a degree-8 factor on the P20 wall:
at quadratic order Gamma_V is confined to at most 60 residue h-values.
- [exact] B1, Gamma_V. ... So the quadratic test confines Gamma_V to at most 60 residue h-values. accepted in outline
  (argument and generator code read, outputs reproduced; the generated equations were not re-derived by an independent
  engine; the two solvers ran on the same input). A reduction, not a closure (X49 REVIEW, verdict 6). Uses: Strata of
  the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66]. Tools: M48's core.
- Notes: Nothing closed there: the cubic test on the finite Gamma_V fibres is X49's next step. Multiplier centres: The
  eight multiplier centres of the g_1-edge of (AX0)(i)'s lift at 65521 (X49) [688366ae, proved]. Lift strata: Strata
  of the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66, proved], Raw (h, s) corner strata of the one-prime lift
  of (AX0)(i) at 65521 (X49, continuation) [0e37d935, proved]; open strata: `missing` of (AX0)(i) [ea4faafd, partial].

#### The eight multiplier centres of the g_1-edge of (AX0)(i)'s lift at 65521 (X49) [688366ae]: proved
On the g_1-edge of X47's one-prime lift of (AX0)(i) at 65521, the multiplier ideal with h s inverted is an exact
degree-8 Q-algebra; mod 65521 it has length 8 with squarefree H8, normal rank one at all eight points and row 0's
W-pivot a unit there; the quadratic test leaves dimension-1 direction schemes in each of the Z, W, G charts over all
eight h-values.
- B2, the common multiplier zeros. The multiplier ideal with h s inverted is an exact degree-8 Q-algebra (H8, s and x
  as given); mod p it has length 8, H8 is squarefree, normal rank is one at all eight points and row 0's W-pivot is a
  unit there; the quadratic test leaves dimension-1 schemes in each of the Z, W, G charts over all eight h-values.
  ACCEPTED as a measurement (exact over Q for the algebra, exact at 65521 for the tests); nothing is closed (X49
  REVIEW, verdict 7). Uses: Strata of the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66]. Tools: M48's core.
- Notes: Gamma_V: Gamma_V on the g_1-edge of (AX0)(i)'s lift at 65521 lies over at most 60 residue h-values (X49)
  [25cad6c0, proved]. The z-unit face (B3: a reduced residue algebra of length 1134 off Q, positive-dimensional on Q =
  0): accepted in outline as a localisation (X49 REVIEW, verdict 8).

#### Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49) [1fe0eca7]: superseded
Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521. Let K be a number field, v a place of K above
65521, and (h, s, g_1, k) in K^25 with h s g_1 != 0 a zero of the 76 raw rows of model J at stage 10 (M48's build_raw
with h, s symbolic and g_1 a parameter; k = the 22 raw unknowns k3v0, ..., k8v6). Then none of the following holds at
v: (C1) v(h) > 0, v(s) > 0, g_1 is a unit, and every raw unknown of levels 3 to 7 is integral (k8v0, k8v1, k8v6
unrestricted); (C2) v(h) >= v(s) > 0, g_1 is a unit, v(k4v0) = -v(s), and every other raw unknown of levels 3 to 5 is
integral (levels 6 to 8 unrestricted).
- Superseded by: Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation) [0e37d935,
  proved]
- The raw-integral (h, s) corner by the level-8 quotient and the first k4v0 pole chart: each ACCEPTED (exact at 65521)
  (X49 REVIEW, verdicts 2 and 4; the original s = 0 graph fails on k8v1 != 0, verdict 1). Engines: X49's
  high49/symbol49/corner49/lower49 (python-flint over Q, Singular std mod p, msolve -l 2 control); the referee's
  ref_a1.py (flint and Singular over Q for the identity, msolve -l 2 for face, kernel charts and the pole chart).
  (C1): k8v0, k8v1 enter only through U = s k8v0 - (2h + s) k8v1; with Y = U + beta k8v6, T = h k8v6, beta = (4h^2 +
  12hs - 8 k3v3)/7 + 1/14, every row is F_low + aY + dT exactly over Q; rows 56, 54 give Y, T integral; explicit zero
  s = 0, k3v0 = -g_1/12 - h^3/3, Y = T = 0; the quotient face at h = s = 0 is the linear sheet and the 76 x 18
  Jacobian in (s, 17 normals) has full rank on it (Singular minors; referee: 18 kernel charts [1] in msolve); a unit
  minor of the divided differences forces s = 0. (C2): s-initial forms with h = sH, k4v0 = u/s of the rows through
  level 5 generate [1] with g_1 u inverted (Singular; referee msolve on own initial forms). All lane scripts rerun by
  the referee (identical). Tools: M48's core.
- Notes: Superseded by Raw (h, s) corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation)
  [0e37d935, proved] (levels 3-6 integral in (C1); any k4v0 pole order and any ratio v(h)/v(s) in (C2);
  `swarm/X49/REVIEW_2.md`). It was part of the one-prime lift of (AX0)(i) [ea4faafd, partial]'s piece A, next to
  Strata of the one-prime lift of (AX0)(i) at 65521 (X47) [d4dedf66, proved]. A zero of M48's 17-row core with h s g_1
  != 0 gives a raw zero (the other raw unknowns by the monomial pivots; level 8 up to the free direction (2h + s, s,
  0) of (k8v0, k8v1, k8v6)). `swarm/X49/REVIEW.md`.

#### Single-direction poles at the raw (h, s) corner by initial forms (X49) [3618a90b]: proved
Single-direction poles at the raw (h, s) corner of the one-prime lift of (AX0)(i) at 65521. Let K be a number field, v
a place of K above 65521, and (h, s, g_1, k) in K^25 with h s g_1 != 0 a zero of the 76 raw rows of model J at stage
10 (M48's build_raw; k = the 22 raw unknowns k3v0, ..., k8v6), with v(h) > 0, v(s) > 0 and g_1 a unit at v. Then
neither of the following holds: (C3) k3v1 and k4v4 are integral and k3v3 is not; (C4) for l = 4 or l = 5, every raw
unknown of levels 3 to l - 1 is integral, some raw unknown of level l is not, and k_l v4 has a pole of maximal order
among the raw unknowns of level l (ties allowed; levels above l unrestricted).
- (C3): accepted in outline (exact) (X49 REVIEW_2, verdict 6); (C4): accepted in outline (exact at 65521) (X49
  REVIEW_2, verdict 7); missing for ACCEPTED: a proof that X47's fan lists every cone. Stage 10. Engines: X49's
  corepole49 and rawtop49 on X47's fan (triple.fan; Singular std mod p); the referee's ref_c2c.py without fan code
  (sampled weights; msolve -l 2 on the referee's own projections P5', P6'). (C3) in M48's 17-row core (x = k3v1, z =
  k3v3, w = k4v4; a raw zero on the torus gives a core zero): on all 37 cones of the fan in (v(h), v(s), -v(z)) some
  row's initial form is one monomial in h, s, z, g_1, so the argument is characteristic-free and needs no solver;
  referee: 8096 sampled weights, each with such a row. (C4): t = 1/k_l v4, the other level-l unknowns divided by k_l
  v4, P_(l+1) (levels > l eliminated); the 35 (l = 4) and 21 (l = 5) initial systems are [1] with t s g_1 guarded and
  h set to 1 by weighted homogeneity; referee: 643 sampled weights per level, every initial system UNIT on the
  independent projection. Tools: M48's core.
- Notes: Part of the one-prime lift of (AX0)(i) [ea4faafd, partial]'s piece A at the (h, s) corner, next to Raw (h, s)
  corner strata of the one-prime lift of (AX0)(i) at 65521 (X49, continuation) [0e37d935, proved]. The same fans leave
  k3v1 alone (43 of 97 cones occupied), k4v4 alone (17 of 31) and mixed core infinity (156 of 231 cones in the (5, 1,
  4) charts) open as necessary systems (X49 REVIEW_2 verdict 8). `swarm/X49/REVIEW_2.md`.

#### The s = 0 graph forces s into every (AX0)(i) Cramer determinant (X56) [c1729b41]: proved
Model J at stage 10: M48's 76 raw rows over Q[h, s] with g_1 a variable (j48's build_raw), or the 74 rows left by
X49's level-8 quotient (Y = s k8v0 - (2h + s) k8v1 + beta k8v6, T = h k8v6) after its two constant pivots; I their
ideal. (a) s = 0, k3v0 = -g_1/12 - h^3/3, k8v0 free and every other raw unknown 0 is a zero of the 76 raw rows for all
h, g_1, k4v0, ..., k8v0 (in the quotient: Y = T = 0, a zero of the 74 rows). (b) At h = s = 0 the Jacobian of the 74
rows in s and the 15 lower normals has rank 16 at every point of this zero with g_1 != 0, over every field of
characteristic 0, 65521 or 65519. (c) Hence s divides every d in Q[h, s] with d g_1^k in I for some k; in particular s
divides det M for every Cramer circuit over Q[h, s] (any support, any square minor M, the adjugate identity holding on
every row) for a target s^m g_1^k with m, k >= 0, since Cramer's rule cancels s^m.
- (a): ACCEPTED (exact over Q, relative to model J) (X56 REVIEW, verdict 2); (b): ACCEPTED (exact over Q, and at
  65521, 65519) (X56 REVIEW, verdict 4); (c): ACCEPTED (proved; relative to model J through verdict 2) (X56 REVIEW,
  verdict 3). Primes: Q; 65521, 65519 for (b). Engines: X56's corner_probe.py (python-flint over Q; Singular: the
  2-minors after 14 unit pivots, unit with g_1 inverted); the referee's ref_x56.py (own term filter and sympy on the
  raw rows; own quotient; 16 kernel charts in msolve char 0, 65521, 65519 and Singular std over Q). (c): the target's
  coefficient vector is s^m e, so A_C adj(M) s^m e_R = d s^m e gives A_C adj(M) e_R = d e (free Q[h, s]-module), i.e.
  d g_1^k in I; the graph substitution kills I and leaves d(h, 0) g_1^k = 0. Equivalently (I : g_1^oo) ∩ Q[h, s] lies
  in (s). Fault injections on (a): k8v1 = 1, a shifted k3v0, s = t are all caught. (b) with (a): near every corner
  point of the graph with g_1 != 0 the zero set is the graph (dimension 6 = 22 - 16), so s = 0 there; X49 had (b) at
  65521 in 24 quotient coordinates. Tools: X29's exporter with M34's driver [open]; M48's core. Checked by: sympy
  [da8923c5, open]; msolve [cf2727dc, open].
- Notes: Why R11 I112 fails as posed: a Cramer circuit for (AX0)(i) [ea4faafd, partial]'s piece A can never have a
  determinant that is a unit at the corner h = s = 0, whatever its support or target power; the s = 0 graph puts s
  into it. Not excluded: det = h^a s^b u with u(0, 0) != 0 (u then lies in (I : (h s g_1)^oo) ∩ Q[h, s] and clears the
  corner), nor columns modified by guard divisions on the torus (`swarm/X56/MISSION.md`, held). X47's circuit
  ((AX0)(i) off the curve D(h, s) = 0 over Q (X47) [6957894c, proved]) is on the guard-divided core, which (c) does
  not cover directly. The same graph drives the lift's corner stratum (C1) in Raw (h, s) corner strata of the
  one-prime lift of (AX0)(i) at 65521 (X49, continuation) [0e37d935, proved]. `swarm/X56/REVIEW.md`.

#### (AX0) on h = 0: real stage-5 jets have s g_1 <= 1/16 (astra-AX0, M115) [074c2da5]: proved
On h = 0 every real (AX0) stage-5 jet has s g_1 <= 1/16 (the relation s g_1 = 2z(1 - 8z), z = -d2, has no real z when
s g_1 > 1/16), and there is no (AX0) stage-9 jet with s g_1 = 1/16.
- [exact] (i) on h = 0: J_5 is empty if s g1 > 1/16, and J_9 is empty if s g1 = 1/16. ACCEPTED (M115 REVIEW, verdict
  3). Stage 5, 9. The equality case is unit over Q in the experiment's run; second engine: model J's native h = 0 rows
  at stage 9 (X47's native.py, plane.py) with z = 1/16, Singular std over Q with s inverted gives 1. Tools:
  astra-AX0's jet system (jet_equations.py; M115). Checked by: M48's core [57feea1d, proved].
- Notes: Not new as a conclusion on h = 0 ((AX0)(i) on h = 0 over Q (X47) [23824c47, proved], stage 10 for all complex
  (s, g_1)); new are the real stage-5 bound and the exact stage-9 fibre s g_1 = 1/16 (X47's special fibres were z =
  1/24, 1/32).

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
  - Expected dimensions by part (heuristic): (AX_p) expected-dimension count, even sector (M100) [028c727c, open]. A
    five-parameter campaign targets stage 11 for (i) and the (ii-a) first target (whose stage-10 hypersurface is
    untested: R11 I89). The count is pessimistic for chart B at stage 10: the parts (AX_p) stage 10 on six (c0,
    p0)-planes at g0 = 6 [ca6d14b1, open], (AX_p) stage 10 on the (c0, p0)-plane at (h^, g0) = (13/12, 6) [f0926ccd,
    open] and (AX_p) stage 10 on h^ = 0 and on 32 h^ + g0 = 0 (G4G) [f5c137b1, open] hold where it predicts finitely
    many failures.
  - No re-centring container (R11 I102; heuristic; `swarm/X46/REVIEW.md` verdicts 1-5): the odd sector has vacuum's
    shape and its stage-10 cokernel exceeds the five parameters (Odd sector of the pressure jet system at the crossing
    has vacuum's shape (X46 check) [67e22ac9, proved], with the open condition there), and the re-centring velocity
    vanishes nowhere on (i)'s scope (Velocity of the odd second jet with pressure: M40's Lemma 1 in vacuum form (X46
    referee) [6770bf8b, proved]). No parameter reduction for a campaign (K10).
  - Alternative target, not a part: the area condition The area condition with pressure: does flatness force K(|K|^2)
    = 0? (X77) [5c4e1065, open].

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
  - The three guards of chart nr3 on 32 h^ + g0 = 0, rational candidates (CRT of the two primes and rational
    reconstruction, consistent at both; no height bound or exact derivation; M47 REVIEW Addendum 2026-11-21, G3;
    `swarm/X54/REVIEW.md` verdict 8): 58 h^2 - 4 h^ c0 + 3, 8760 h^2 + 84 h^ c0 - 7, 19670 h^2 - 33 h^ c0 + 9. On the
    p0-line through one point of each (h^ = 1) all three (ii-b) pieces are `[1]` at 65521 and 32009 (direct
    generation, no guard).
  - On 16 h^ + g0 = 0 G4G decided chart nr3 (three guards) and chart ni3, not s1 (no answer, 3000 s).

#### (AX_p) fails at stage 9 [6ba22aae]: open
(AX_p) at stage 9 is not enough: (ii-b) fails at 16 isolated p0 on M35's p0-line through (1, 6, 1/2, -1/3), and chart
B of (ii-a) fails at almost every point of the h^-line (g0, c0, p0) = (6, 1/6, 1/2).
- [CLAIM] Stage 9 is not enough: (ii-b) mod 65521 (M35 v7); chart B at 100 of 101 F_q-points, census (M47 v7). Tools:
  pcross.
- Notes: Both cases are what the expected-dimension count predicts ((AX_p) expected-dimension count, even sector
  (M100) [028c727c, open]; heuristic): chart B at stage 9 has failures over every parameter point, and (ii-b) at stage
  9, once the stage-5 row -(16 h^ + g0) s1/8 forces s1 = 0, fails on a hypersurface, which a line meets in finitely
  many points.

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

#### (S) [d2a3a49c]: partial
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
- New evidence for (S0) at stage 9: exact over Q on 20 rational slices; ...: CLAIM (referee_round3 M26). Covers: 20
  rational slices. Slices: CLAIM by the referee's grade (a slice never makes a statement more than CLAIM).
- New evidence for (S0) at stage 9: ... mod p with (h, r) free at 17 values of a, only complex exceptional points (r^2
  + 1/4 = 0 resp. times ((r - a/2)^2 + 1/4)^2): CLAIM (referee_round3 M26). Covers: (h, r) free at 17 values of a, mod
  p (the exceptional points are complex). Complex exceptional points are no real counterexample (Exceptional loci
  without real points: M18, M22, M24, X23, M26 (rounds 3-5) [c3b390af, partial]). The guide's evidence table
  (reports/guide.tex, tab:evidence) records the same two results. The three-parameter runs of M26's ASK ended without
  an answer (out of memory, timeout; rounds/R8/JOBS.md, 11-19). M117 item A11.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

#### (R*) [c648f532]: partial
(R*) at stage 9 (real invariant jets in normal form at a point of the symmetry line): every jet with a k s != 0 and W
= 0 along the line has chi_xxz = 2(h^2 + k^2) and k chi_xxy = 2h(h^2 + k^2).
- Exact over Q: 40 second jets. Covers: 40 second jets.
- [CLAIM] mod p: slices (guide Table 5; no verdict on the table). Covers: slices.
- Missing: free parameters.
- Notes: Engines not recorded (slices of the M25/M26 engines, guide Table 5); revoke does not reach this fact.

#### Exceptional loci without real points: M18, M22, M24, X23, M26 (rounds 3-5) [c3b390af]: partial
Several finite statements of rounds 3-5 fail over C only on loci without real points: M18's transfer rank (a complex
quadric exception), M22's R(9) on the plane a = k = t = 1 (exceptional second jets only on 4h^2 + 1 = 0), M24's (B) on
the axis plane (h = +-ik/2, r = h), X23's separable axisymmetric vacuum profiles (gcd (d^2 + 1)^2) and M26's (S0) with
(h, r) free (r^2 + 1/4 = 0 and similar). A non-unit ideal over Q or F_p is then no counterexample: the real step
(eliminate to the parameters and show the eliminant has no real zero, or guard the positive form) has to be planned.
- [exact | accepted in outline] Every separable axisymmetric vacuum profile chi = C phi + a(z^2 - R^2/2) + b z + d log
  R (aC != 0) is non-exceptional on U: ACCEPTED (gcd over Q = (d^2+1)^2, no real zeros; degree-preservation argument
  in outline) (referee_round3 X23). Covers: X23's separable profiles. Grade in outline: the gcd (d^2 + 1)^2 was
  computed mod 40009; that it is the gcd over Q rests on the degree-preservation argument, read in outline in the same
  verdict (as in e58c2c58, which quotes it too).
- [proved] Lemma 2 (transfer rank L - 1 iff S_u(0) != 0, L - 3 at zero strain; complex quadric exception): ACCEPTED in
  outline (exact symbolic checks n = 5..8 read, not redone) (referee_round3 M18). Covers: M18's transfer rank.
- CLAIMs (exact mod p): ... complex-only exceptional locus 4h^2 + k^2 = 0. Cluster (orchestrator, job 29262218 +
  elimination 29263378): R(9) with (h, r) free at a = k = t = 1, p = 32003, ...: NOT unit; the elimination ideal in
  (h, r) contains (h^2 + 1/4)^2, i.e. every exceptional second jet on that plane has 4h^2 + 1 = 0: none is real
  (referee_round3 M22). Covers: M22's R(9) on the plane a = k = t = 1.
- CLAIMs (exact mod p): ... (B) on the axis plane: exceptional points h = +-ik/2, r = h only (complex), both primes
  (referee_round3 M24). Covers: M24's (B) on the axis plane.
- New evidence for (S0) at stage 9: ... mod p with (h, r) free at 17 values of a, only complex exceptional points (r^2
  + 1/4 = 0 resp. times ((r - a/2)^2 + 1/4)^2): CLAIM (referee_round3 M26). Covers: M26's (S0), (h, r) free at 17
  values of a.
- Notes: Where reality is used, a purely complex-algebraic proof cannot exist. Not seen for (AX)(i): its degeneracy
  loci are real planes or real subsets of the cover (Isotropy audit of (AX)(i): no exception on the only definite
  locus h = +-i/2 (M65) [db5a2bda, open]). (S0) itself: (S0) [0028700e, open].

### (AXG'_9) and (AXG'_L) (finite input of Theorem G)

#### (AXG'_9) [57782af9]: refuted
(AXG'_9) (M32): every real stage-9 jet (chi, u) with u(0) x B(0) = 0 and W(0) != 0 has S_u(0) = 0, or P = 0 and u11 =
0 (second jet of stellarator-symmetric type).
- FALSE: real stage-9 axis-type jets with strain, W != 0, also with elliptic second jet (exact: arb certificate;
  ACCEPTED, referee_round3 M36).

#### (AXG'_L) [1da07e86]: open
(AXG'_L) for some L (M32 `theorem.md` Sec. 3): every real stage-L jet (chi, u) with u(0) x B(0) = 0 and W(0) != 0 has
S_u(0) = 0, or P = 0 and u11 = 0.
- [numerical] C1-C8 (Y' a real 3-fold, image V' 3-dimensional of degree > 5, many sheets, 186 points not extending to
  stage 10, stage-10 search empty, Y' meets {P = u11 = 0} in a curve, complex points, M37's slice): CLAIM (float64; C4
  reproduced on 9 points) (referee_round3 M36). Covers: 186 sampled real points of M36's Y' (none extends to stage
  10). rho is exact linear algebra evaluated by float lstsq with rcond 1e-11: a gap of 8 orders to the stage-9 value,
  not a certificate (same verdict). M117 item A25.
- Graded obstruction at 43 real jets; signs (result.md Sec. 4.1; c1_graded.py): CLAIM (numerical; float64 data read as
  exact rationals, exact projections, float residuals; values 1e-8 and larger against a floor 1e-13 at the jets with S
  = 0 that extend) (M66 REVIEW, verdict 7). Covers: 21 real jets of M36's Y' ((P, u11) != 0): every graded piece of
  the stage-10 obstruction is non-zero, so no 6-jet extends; also at 4 non-invariant jets over symmetric-type 2-jets
  (P = u11 = 0), which the statement allows. Stage 10. No sign: five of the six constant functionals change sign under
  a symmetry of the real stage-9 set, and [x z^5] takes both signs (8 of 21 positive) (same verdict). M117 item B20.
- [numerical] Numerics (Prop. T at 44 jets, orthogonality at invariant jets, Prop. F rank 3, curve C, M23's Q2,
  elliptic samples, sign of A): CLAIM, reproduced where rerun (referee_round3 M37). Covers: 44 real jets of M36's Y'
  (17 elliptic): each fails Prop. T, so none extends to stage 10 (float). M37 Prop. T (ACCEPTED, same verdict): if y
  in N_L truncates a jet in N_(L+1), then v(y) lies in pi_2(T_y N_L), T_y N_L the Zariski tangent space; a pointwise
  test from stage-9 data, used at smooth points (nullity 26). The velocity misses pi_2(ker J) by 6 % to 98 % of its
  length (noise 1e-8; M37 `result.md`); agrees with M36's rho_10. M117 item A25.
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
  14 functionals (M66) [eed8cb38, proved]. Real non-invariant branches through real points of H and M36 samples
  reaching H (float): Real non-invariant stage-9 branches through real points of H; M36 samples reach H (M66)
  [d37f3319, open].

#### (AXG'_L) for curves (M66 Prop. Z) [af717400]: open
For some L, the set E_L of real stage-L jets (chi, u) at axis-type points (u(0) x B(0) = 0) with W(0) != 0, S_u(0) !=
0 and (P, u11) != (0, 0) contains no real-analytic curve along which the second jet moves (the hypothesis of M66's
Proposition Z, `swarm/M66/result.md` Sec. 6.4). Implied by (AXG'_L) [1da07e86, open] (E_L empty).
- Missing: open for every L >= 10. False for 3 <= L <= 9: (AXG'_9) for curves [395fa4f1, refuted] (exact: the
  second-jet projection of the stage-9 set has rank 3 at M36's two certified jets, the elliptic one included; by
  truncation for L < 9).
- Notes: The finite input of Theorem G for curves of jets (M66 Prop. Z) [313adedb, proved]. Weaker than (AXG'_L): an
  isolated real stage-L jet with strain (for example a certified point) does not contradict it (M37 T.2; M66 REVIEW
  verdict 13). By M66's Corollary R1 (pointwise) the curve of jets of an actual axis is tangent to the re-centring
  vector xi modulo the fibre, so its points lie in the projection of E_(L+1): the curves to exclude are those tangent
  to xi. That "no such curve in E_L" is the statement that E_(L+1) has none (M66 `result.md` Sec. 6.4) is not proved:
  an arbitrary curve in E_(L+1) need not be tangent to xi, and a curve tangent to xi need not lift analytically (X53
  REVIEW, verdict 12 (c)). The statement is equivalent to: the second-jet image of E_L is finite (Nash cells; X55
  REVIEW, verdict 2).

#### (AXG'_9) for curves [395fa4f1]: refuted
(AXG'_9) for curves: the set E_9 of real stage-9 jets (chi, u) at axis-type points in normal form (u(0) x B(0) = 0)
with W(0) != 0, S_u(0) != 0 and (P, u11) != (0, 0) contains no real-analytic curve along which the second jet moves
(the case L = 9 of (AXG'_L) for curves (M66 Prop. Z) [af717400, open]).
- Moving second jets at stage 9 ... ACCEPTED (exact, computer-assisted), relative to M36 Theorems 4, 4'
  (referee_round3 M36, ACCEPTED ...) and python-flint's arb (X55 REVIEW, verdict 1). Engines: M36's cert9 (X55's
  projected_rank.py); the referee's own engine ref_rank.py. FALSE. At M36's two certified jets A (hyperbolic) and E
  (elliptic, det Q > 0) the stage-9 set in normal form is a 26-dimensional analytic manifold (M36 Prop. 3 and the
  Krawczyk certificate, the evidence of (AXG'_9) [57782af9, refuted]); by the IFT on the certified Jacobian block,
  interval enclosures of its tangent and 3 x 3 minors, the second jet (P, T, u11, u12, u21) and (c, x~, y~) (c =
  d^3/W^2) have rank 3 there. So E_9 contains analytic arcs with moving second jet, also inside a fibre c = const and
  with det Q > 0; by truncation the same for 3 <= L <= 9. Rank exactly 3 nearby (the image is locally a 3-manifold
  with coordinates (c, x~, y~)) uses also the 23-dimensional fibre of Stage-10 obstruction at general axis-type jets:
  nine directions, complex pivots, 14 functionals (M66) [eed8cb38, proved]. Cross-checked by the referee's independent
  engine (all 765 equations from the guide's Definition 4.1, own rows, W and d from their definitions): the same
  minors to all printed digits in cert9's chart, rank 3 again in its own chart.
- Notes: Prop. Z (Theorem G for curves of jets (M66 Prop. Z) [313adedb, proved]) therefore needs L >= 10. The
  pointwise statement at stage 9 is (AXG'_9) [57782af9, refuted] (refuted by the same jets). M37's first-integral
  criterion (Prop. F, Corollary F', four integrals) is not refuted by this: M37 measured rank 3 of the integrals on
  the tangent at 16 jets (float).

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

#### Real non-invariant stage-9 branches through real points of H; M36 samples reach H (M66) [d37f3319]: open
At three real invariant stage-9 jets with strain (two hyperbolic, one elliptic) on H the 12th odd singular value of
the linearisation drops to zero and real non-invariant stage-9 jets with odd part proportional to t, nullity 26 and
parameter rank 3 branch off (a pitchfork); and 2 of 21 real jets of M36's Y' (one elliptic, on the sheet of the
certified elliptic jet) are carried by continuation to invariant jets on H with odd part proportional to s.
- The pitchfork at real points of H ...: at three real invariant stage-9 jets with strain (two hyperbolic, one
  elliptic) the 12th odd singular value drops to 3e-15 against 4e-8 .. 1e-6 for the 13th, and real non-invariant
  stage-9 jets with odd part proportional to t, nullity 26 and parameter rank 3 branch off. CLAIM (numerical, float64;
  not certified, K46) (M66 REVIEW, verdict 9). Covers: three real jets on H (float64).
- M36's samples and H ...: 2 of 21 real jets of Y' (one elliptic, on the same real sheet as the certified elliptic
  jet) are carried to invariant jets on H with odd part proportional to s; 15 stop at turning points. CLAIM
  (numerical) (M66 REVIEW, verdict 10). Covers: 21 real jets of Y' (float64).
- Notes: New: M40's predicted pitchfork, never checked before (M66 v9). Overstatement noted by the referee: of the "4
  that land on M36's curve C6", one ends at W0 = 0 (M66 Errors 3). Relevance: (AXG'_L) near the invariant family
  (Stage-10 extension is relatively closed near the invariant family (M66) [1be56361, proved], (AXG'_L) [1da07e86,
  open]).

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
  set concerned is {A_a = 0} in M36's Y', expected to be a 2-fold for each a (M66 `result.md` Sec. 6.3); not checked:
  A_a is affine in a level-3 coordinate in the jet space, but on the stage-L set it can vanish on a component, as A
  does on the invariant locus (X55 REVIEW, verdict 8). The 44 sampled values of a* show neither that every a != 0
  fails at stage 9 nor any stage-10 dimension.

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

#### |B| is constant along a regular axis with C != 0, so the (W) closed-line branch is not Boozer (L4) [7a162f01]: proved
If u is C^2 up to a regular closed axis, normalised by B x u = grad psi with a label psi whose transverse Hessian on
the axis is non-degenerate, and C = u.B != 0, then |B| is constant along the axis (L4 Lemma 2). Hence a branch of
closed toroidal field lines around a regular axis with |B| varying on the axis (L2's branch) is not Boozer
quasisymmetric; it can only be weakly quasisymmetric (W).
- [proved] lemma2_class_a_axis.md: ACCEPTED, with one hypothesis made explicit ... Hypothesis to state: u is C^2 up to
  and including the axis, with the normalisation B x u = grad psi for a label psi whose transverse Hessian on the axis
  is non-degenerate. The remark "C != 0 implies |B| constant along a regular axis" follows from (i) and is correct
  (referee_round2 L4). "C != 0" is u.B != 0 on the axis (Fact (i): u0 = (C/|B|) e_par). For the Boozer conclusion with
  C = c(psi) and c(0) = 0 on the axis, L4's lemma gives only C not identically 0; X10 Theorem 3 (ACCEPTED,
  referee_round3 X10) covers that case for equilibria with p = P(psi) and c C^1 up to the axis: h != 0 and F constant
  on the axis.
- Notes: L2's closed-line form of MHS + (W) (Section 1): ACCEPTED, and its B0-varying branch has no symmetric member
  (referee_round2 L2; `swarm/L2/closed_line_near_axis.md`). On closed-line surfaces the definitions split: (W) triple
  product < (B) Boozer < (S) one-system (C1 `NOTES.md` R2, R8; round 1, no referee grade). Validated finite zeros of
  the (W) branch: Validated finite zeros of the closed-line (W) jet system, no periodic axis (X1, X14) [60a25b24,
  partial]; its symmetric corner: (W) closed-line corner (M44) [90e8ff87, proved]. The user (18 Nov): a (W)-only
  example is interesting but not an answer; nonexistence is wanted for (B) (`PROBLEM_STATEMENT.md`). Strengthened (any
  function C on the punctured tube, no regularity of u up to the axis): |B| is constant along a regular axis under the
  finite two-term condition with any C(s) (X72 Section 8) [950a3d5f, proved]. Without the two-term condition, at a
  nondegenerate elliptic axis: Axis dichotomy for a smooth (W) generator at a nondegenerate elliptic axis (X76 Section
  2) [d062b43e, proved].

#### |B| is constant along a regular axis under the finite two-term condition with any C(s) (X72 Section 8) [950a3d5f]: proved
Let a smooth label s have nested compact regular tori collapsing to a closed curve Gamma with B != 0 on Gamma; vacuum,
or MHS with p constant on the leaves; and let the finite two-term condition (B x grad s).grad H = C(s) LH hold on the
punctured tube with any function C (H = |B|^2, L = B.grad). Then H is constant along Gamma. Moreover C cannot vanish
on a sequence of leaves shrinking to Gamma.
- [proved] Section 8, axis theorem. A smooth label s with nested compact regular tori collapsing to a closed curve
  Gamma with B != 0 on Gamma; vacuum, or MHS with p constant on the leaves; the finite two-term condition (B x grad
  s).grad H = C(s) LH on the punctured tube with any function C. Then H is constant along Gamma. Moreover C cannot
  vanish on a sequence of leaves shrinking to Gamma. ACCEPTED (proof read line by line) (X72 REVIEW, verdict 5).
  Identity (14) is coarea plus the divergence theorem; |C(s)| V'(s) <= 2 K V(s)/eta; then Z = grad H x B leaves Gamma
  invariant, so Z = 0 on Gamma. The finiteness of int ds/|C(s)| for C of fixed sign: CLAIM (verdict 7). Inequality
  (1), sqrt(lambda_K(S)) <= ||grad_S log|grad s|||_inf on every regular leaf under the finite two-term condition:
  ACCEPTED (verdict 10); its distance-tube consequences in outline.
- Notes: Strengthens |B| is constant along a regular axis with C != 0, so the (W) closed-line branch is not Boozer
  (L4) [7a162f01, proved], which needs u in C^2 up to the axis and C != 0 there (X10 Theorem 3 covers c(0) = 0 with c
  in C^1 up to the axis); X72 needs only a function C on the punctured tube. Applied to the published families: No
  tested exact non-symmetric equilibrium is QS [796115d9, partial].

#### Axis dichotomy for a smooth (W) generator at a nondegenerate elliptic axis (X76 Section 2) [d062b43e]: proved
Let B, p be C^infinity with (curl B) x B = grad p near a closed curve A on which B != 0, grad p = 0 and the normal
Hessian of p is definite, and let u be a C^1 field with B x u = grad p, div u = 0, u.grad|B| = 0. Then u = cB on A
with c constant, and either (i) c != 0: |B| is constant on A and the curvature of A vanishes nowhere; if moreover u is
C^infinity and |B| is nonconstant on a dense set of the tori near A, then K = tau(p) u extends to a free smooth circle
action on a tube about A, |M| = 1 (no exceptional fibre), and the quotient of the tube is a disk; or (ii) c = 0: |B|
is nonconstant on A and the curvature of A vanishes at every critical point of |B| on A. Under the two-term condition
B.u = C(p), (ii) is excluded.
- [proved] Extension to the axis (Section 2) ... ACCEPTED. I checked BDM Theorem 2.2 ... Force balance at the axis:
  |M| = 1 and nowhere-zero curvature ... ACCEPTED (each step re-derived ...). Scope remark: part (i), the exclusion of
  cone points and kappa != 0, does not use the two-term condition; it holds for (W) ... Weak axis filter ... ACCEPTED
  ... Corollary (referee): ... the (W) axis dichotomy is: u != 0 on A (then H constant on A, kappa > 0 everywhere) or
  u = 0 on A (then H|A nonconstant and kappa = 0 at all its critical points) (X76 REVIEW, verdicts 2-4). X76
  lane/result.md l. 38-58 with Burby, Duignan, Meiss, arXiv:2103.02888, Theorem 2.2 (near-axis Hamada coordinates, u =
  f(s)(n E + m d_phi), f(0) != 0). Steps: grad_perp |B| = |B| kappa on A from grad_B B = grad(p + |B|^2/2); a
  stabilizer Z_q, q > 1, would kill d|B| on A; at a fixed axis with B.u = C(p), F = B.K vanishes on A, K preserves
  B^flat there and kappa = 0 on all of A. The (W) scope of (i) and the circle-free proof of kappa != 0 are the
  referee's: the flow of u preserves |B| and moves any axis point to any other, so the zero set of d|B| on A is empty
  or all of A.
- Notes:
  - The curvature statement in (i) needs only u != 0 tangent on A and u(|B|) = 0, so it holds for every (N)-pair of
    (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] (vacuum, u.B = 1): the hypothesis
    kappa > 0 of the near-axis hierarchies (Near-axis hierarchy about closed axes; vacuum third order a 7-number flow
    (X28, M23) [5b666e97, proved] and others) is automatic for actual QS fields with a closed elliptic axis. It is the
    exact form of the near-axis statements "QS needs kappa != 0" and "only M = 1 near the axis" (Garren-Boozer;
    Near-axis reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2 (S1, M32) [5cedd853, proved] derives M = 1
    from kappa(x0) != 0 at a crossing).
  - With the two-term condition, (ii) is also excluded by X10 Theorem 3 and |B| is constant along a regular axis with
    C != 0, so the (W) closed-line branch is not Boozer (L4) [7a162f01, proved]; (ii) is the screen used for published
    families in No tested published exact non-symmetric equilibrium is even weakly QS (W) [2e5d241d, partial] (X76
    gives it without L4's C = 0 near the axis).
  - Open (X76 REVIEW, open questions 2, 3): does |M| = 1 in (i) hold without |B| nonconstant on dense tori, or at a
    degenerate pressure axis (Q9. Cases outside every theorem [06d4c149, open])? Is (ii) realized by an exact (W)
    field on a solid torus? That is the regular-axis (W) branch of Validated finite zeros of the closed-line (W) jet
    system, no periodic axis (X1, X14) [60a25b24, partial] and (W) closed-line corner (M44) [90e8ff87, proved]; X76
    adds only the curvature condition.

#### Validated finite zeros of the closed-line (W) jet system, no periodic axis (X1, X14) [60a25b24]: partial
The closed-line (W) jet system around a regular axis with B0 varying (L2's branch) has real zeros at finite Taylor
degree: the S4 system at K = 75 (generic axis point and a simple curvature zero, reflection-planar stratum) and planar
S5 at K = 15, 16, 17. Every K26 zero of planar S5 lies over the singular K25 locus; no infinite series, periodic axis
or torus is known.
- Validated finite zeros: ACCEPTED as computer-assisted proofs (CLAIM level by the protocol). The S4 system (orders <=
  4 plus Phi5) has real zeros at Taylor degree K = 75 ... The S5 system has a validated planar zero at K = 15
  (referee_round3 X1). Covers: S4 at K = 75, planar S5 at K = 15. Arb contraction certificates (radius 1e-150 /
  1e-120) and independent general-equation checks. Under rules/COMMON.md an interval certificate read by a referee
  would be exact; the verdict states the protocol of its time, kept here. All zeros are certified on the
  reflection-planar equations; that they solve the general equations rests on X1's planar embedding
  (`planar_embedding.md`), "read in outline" in the same verdict. This refutes M7's count, which expected S4 to become
  inconsistent near degree 63.
- Validated planar S5 zeros at K = 16 and 17: ACCEPTED as computer-assisted (CLAIM level), rank-two on the boxes,
  units bounded away from zero, embedded in the general equations by X1's reflection lemma (referee_round3 X14).
  Covers: planar S5 at K = 16, 17.
- [proved] Lemma (prolongation singularity): ACCEPTED in outline. A K+1 zero projects to a K zero with rank DF_K <= 4K
  - 7, because the normalised axis shift gives a seventh kernel direction that changes j1 while the six earlier
  symmetry directions fix it (exact coefficient identity reproduced). At K25 the rank is <= 93 < 94 rows: every K26
  (hence K30) zero lies over the SINGULAR K25 locus; regular K25 zeros do not extend (referee_round3 X14). Covers:
  every K26 zero of planar S5 lies over the singular K25 locus. The referee reran `check_axis_shift.py` (exact, primes
  65537 and 786433, K = 14, 16, 25, 30: PASS).
- Missing: Planar S5 near K = 30 undecided (the singular K25 locus; an exact reduced chart at K30 written, not
  solved); non-planar strata untested; no periodic axis.
- Notes: Also ACCEPTED as computer-assisted (CLAIM level): X1's validated local exclusion in planar generic S5 at K14
  near the S4 K75 centre's projection (referee_round3 X1). M7's planar S4 "floor" did not converge (old K24).

#### On a closed-line surface every line has the same |B| profile; Bmax - Bmin is a flux function [91e264cc]: proved
Under local weak quasisymmetry (W), when all lines of a flux surface are closed, every line of the surface carries the
same |B| profile in field-line time (up to a shift); in particular every line has the same maximum and minimum of |B|,
and Bmax - Bmin is a flux function.
- [proved | no referee grade] The period lam(rho) common to all lines of a surface follows from L1's lemma (same |B|
  profile in field-line time) (referee_round2 L2); L1, local_weak_qs.md: ACCEPTED (local statement) (referee_round2
  L1). The profile statement is the referee's reading of L1's lemma (ACCEPTED), not a graded verdict of its own; the
  max / min corollary is immediate (old K13's screen). Used as a necessary (W) test on published families (No tested
  published exact non-symmetric equilibrium is even weakly QS (W) [2e5d241d, partial]).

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

#### No tested published exact non-symmetric equilibrium is even weakly QS (W) [2e5d241d]: partial
None of the published exact non-symmetric equilibria tested is weakly quasisymmetric (W), hence none is QS: López's
vacuum field (for any choice of surfaces), Landreman's iota = 2 family and family 1 of Issan et al. ((W) forces
axisymmetry on their oscillator orbits), the N-period families of Issan et al. (Bmax - Bmin is not a flux function),
and GLT's class (a non-degenerate zero-field axis). Sengupta's family is not QS.
- [proved] R32. Referee: C7 harmonic_morphism_class.md: ACCEPTED (formulas for E, kappa, A_n taken from C7's checks)
  ... Not re-derived: E = g' - 2 conj(zeta) g/(1+|zeta|^2), d kappa, and the closed form of A_n (C7: mpmath 1e-40 and
  sympy) (swarm/P1/NOTES.md, R32). Covers: López's field (C7 Lemma 3). P1, the round-1 referee lane (its referee log).
  The class: B = grad Im F(zeta), N(zeta).x = g(zeta), containing López's field; compact tori with even the weakest QS
  and any choice of surfaces force B = c grad phi (reports/quasisymmetry.tex, 'Three vacuum classes', (iii)).
- Landreman's iota = 2 family and the asymmetric extension of Issan et al. ...: ACCEPTED (exact). ... So neither is
  (W) on any open pressure shell when eps != 0. The three arbitrary-field-period families of Issan et al. ...:
  ACCEPTED (exact), all N, all three families, both branches (X72 REVIEW, verdict 15). Covers: Landreman iota = 2,
  Issan et al. family 1 (vertically asymmetric), Issan et al. N-period families (all N). X72 Section 6 (Fourier
  powers): principle (11) (ACCEPTED: on a closed-line surface the angle is magnetic time up to a per-line affine
  change, and D|hat H_j|^2 = 0); for the families, exact sympy (`review/sec6/`, five scripts rerun by the referee).
  Replaces two unrefereed CLAIM entries: the round-1 hand argument for Landreman iota = 2 and family 1, and the Bmax -
  Bmin volume obstruction for the N-period families (M44 PRIOR_ART; reports/quasisymmetric_search.tex).
- Sengupta et al. ...: on the axis |B|^2 = A^2/D; A is elliptic in zeta ...; paraboloidal D is a nonconstant entire
  function, so A^2 = cD would be entire and elliptic, hence constant; ellipsoidal D ... has a simple complex zero,
  impossible for a meromorphic square ... ACCEPTED (exact), with the scope note below (X72 REVIEW, verdict 16).
  Covers: Sengupta's family is not QS (displayed foliations). |B| nonconstant along the regular axis excludes the
  finite two-term condition on the nested tori around it. Some paraboloidal members have constant rational iota; there
  the exclusion holds for the displayed foliation only. Uses: |B| is constant along a regular axis under the finite
  two-term condition with any C(s) (X72 Section 8) [950a3d5f].
- Landreman's families fail the weak filter (l. 60-63). ACCEPTED, scope: no (W) generator that is C^1 up to the axis.
  ... Sheared family: the axis data are exactly those of review/landreman_axis_x72.log (ellipse, B tangent and
  nonzero, |B|^2(0) = 1/(4b^2) != 1/(4a^2) = |B|^2(pi/2), definite transverse Hessian ...); an ellipse has kappa > 0.
  ... The same script covers the complex-phase family of Issan et al. (tau1 != 0) ... so it fails the filter too
  (referee's addition, exact) (X76 REVIEW, verdict 5). Covers: Landreman's sheared family and the complex-phase family
  of Issan et al. (tau1 != 0), near the magnetic axis only: no (W) generator C^1 up to the axis. The axis is an
  ellipse (kappa > 0), B != 0 on it, the pressure axis is elliptic, and |B| is nonconstant along it for eps > 0, so
  the axis dichotomy forces kappa = 0 somewhere. (W) on shells away from the axis is not excluded for these two
  families. Uses: Axis dichotomy for a smooth (W) generator at a nondegenerate elliptic axis (X76 Section 2)
  [d062b43e].
- [CLAIM] GLT: ... Its class (a non-degenerate zero-field axis with closed poloidal lines) is exactly C1 R4
  (swarm/C1/zero_axis_rigidity.md, weakest form (W), logic accepted by P1) ... so GLT is not (W) (M44 PRIOR_ART).
  Covers: GLT's class. The reading for GLT is the prior-art check's, not refereed; C1 R4's logic was accepted by P1
  (reports/quasisymmetry.tex). Uses: A non-degenerate elliptic zero-field axis forces axisymmetry (C2, C1) [fc1ac294].
- rounds 1-3 (`reports/quasisymmetry.tex`; knowledge K13: numerical + proved by hand). Covers: Sengupta's family (not
  QS); the Boozer form (B) of the other families. Round-1 tests, no referee: two-term residuals and axis-strength
  arguments; for Sengupta's fields the normalised triple product is 0.17-0.48 on the reference members and at least
  0.10 over 2400 members (C7; reports/quasisymmetry.tex, 'Classes excluded numerically').
- Notes:
  - Not a restatement of No tested exact non-symmetric equilibrium is QS [796115d9, partial]: that fact holds the
    Boozer form for all tested families, including Landreman's sheared family and the second family of Issan et al.
    without stellarator symmetry, which were not tested in (W) on shells (M44 PRIOR_ART lists the (W) tests); near the
    axis Landreman's sheared family and the complex-phase family of Issan et al. have no (W) generator C^1 up to the
    axis (X76 REVIEW, verdict 5). Do not rescan these families in either form; screen a new family first with
    `qslib.acceptance`, reading `triple` for (W) (old K13). (W) screens: On a closed-line surface every line has the
    same |B| profile; Bmax - Bmin is a flux function [91e264cc, proved], B0 constant on a regular axis or curvature 0
    at the extrema of B0 (|B| is constant along a regular axis with C != 0, so the (W) closed-line branch is not
    Boozer (L4) [7a162f01, proved]).
  - GLT (X72 REVIEW, verdict 15): the straight seed is (W) with a non-Killing generator (exact, ACCEPTED), not
    two-term unless alpha' is constant; the bent branch fails the two-term form for large N (accepted in outline). So
    a (W) exclusion of GLT must use the toroidal bending, as the zero-field-axis argument above does; whether the bent
    branch stays weakly QS is open (X72 REVIEW, open question 5).
  - X72 Sections 3 and 7 re-derive C7's Weierstrass class (CLAIM, X72 REVIEW verdict 14): no new evidence.

#### Exact QS fields that are not answers [fd225ecb]: proved
Exact QS, not answers: a helical (symmetric) equilibrium, a sheared theta-pinch (isodynamic, open lines).
- [exact | no referee grade] rounds 1-3 (`reports/quasisymmetry.tex`). Constructions of rounds 1-3 (the helical
  equilibrium is classical); no referee grade.
- Notes: In the wrong signature (R^{2,1}, or complex-valued on a Euclidean tube) a Killing pair with an elliptic
  closed axis exists: Signature: a Killing pair with an elliptic closed axis in R^{2,1} (M126 Theorem 2) [1120cdc4,
  proved].

#### No tested exact non-symmetric equilibrium is QS [796115d9]: partial
None of the exact non-symmetric toroidal equilibria tested (Landreman; Issan et al.; López vacuum field) is QS.
- rounds 1-3 (`reports/quasisymmetry.tex`; knowledge K13: numerical + proved by hand). Pre-swarm and round-1 tests, no
  referee: two-term residuals (C5) and exact axis-strength arguments (reports/quasisymmetric_search.tex, 'Exact
  results for the supplied families').
- Section 8, published families ... ACCEPTED (exact), with the scope note below. Landreman sheared family and Issan et
  al.'s complex-phase family ...: the axis is the ellipse psi = 0, regular (|B| > 0), with positive-definite
  transverse Hessian of psi; along it |B|^2 ... nonconstant for every member with eps > 0. ... Sengupta et al. ...: on
  the axis |B|^2 = A^2/D ... (X72 REVIEW, verdict 16). Covers: Landreman's sheared family; the complex-phase family of
  Issan et al.; Sengupta's fields (displayed tori). |B| is nonconstant along a regular axis, so the finite two-term
  condition fails on the nested tori around it, hence QS fails (the axis theorem). Exact sympy, then mpmath at 30-40
  digits; cross-checked against the raw Cartesian formulas. Scope: some paraboloidal Sengupta members have constant
  rational iota (every line closed); there the exclusion holds for the displayed foliation only. Upgrades the
  numerical evidence of rounds 1-3 for these families. Uses: |B| is constant along a regular axis under the finite
  two-term condition with any C(s) (X72 Section 8) [950a3d5f].
- Notes: The weak form (W) for López's field, Landreman's iota = 2 family, family 1 and the N-period families of Issan
  et al., and GLT's class: No tested published exact non-symmetric equilibrium is even weakly QS (W) [2e5d241d,
  partial] (M117 item A19). That fact does not restate this one: Landreman's sheared family and the second family of
  Issan et al. without stellarator symmetry were tested in the Boozer form only (reports/quasisymmetry.tex, 'What did
  not work', 'Classes excluded numerically'; reports/quasisymmetric_search.tex); in (W) they are excluded only near
  the axis (no (W) generator C^1 up to the axis; X76 REVIEW, verdict 5). With X72 every family named in the statement
  has an exact exclusion: López (C7 Lemma 3), Landreman's iota = 2 family, family 1 and the N-period families of Issan
  et al. in (W) (the (W) fact linked above, X72 Section 6), Landreman's sheared family and the complex-phase family of
  Issan et al. here (X72 Section 8). The status stays partial until the list of tested families
  (reports/quasisymmetry.tex) is checked against these.

#### Local weak QS on the rank-two stratum is the scalar equation T = 0 (L4 Lemma 1) [5423d701]: superseded
For a divergence-free field B with F = |B|^2, G = B.grad F, H = B.grad G and T = det(grad F, grad G, grad H): on the
stratum dF ^ dG != 0, G != 0, local weak quasisymmetry is the single scalar equation T = 0; the higher determinants
are B-derivatives of T. T vanishes for fields with a flux label and scales like B^9.
- Superseded by: Weak QS forces T = 0; on the rank-two stratum it is the scalar equation T = 0 (L4 Lemma 1) [3d5d4760,
  proved]
- [proved] lemma1_test_structure.md: ACCEPTED ... Consequence: on the stratum dF^dG != 0, G != 0, local weak
  quasisymmetry of a divergence-free field is the single scalar equation T = 0; the higher determinants are
  B-derivatives of T (referee_round2 L4).
- Notes: Superseded by Weak QS forces T = 0; on the rank-two stratum it is the scalar equation T = 0 (L4 Lemma 1)
  [3d5d4760, proved]: the last sentence of this statement is wrong. T is not zero for every field with a flux label;
  it vanishes wherever a weak quasisymmetry u != 0 exists (L4 Lemma 1 (b), "if"; old K30). A cheap necessary test (the
  round-1 screen), a filter, not an objective: normalise point by point (T scales like B^9), check on independent
  points, do not minimise it (lowering it raised the Boozer breaking eightfold; L1 `NOTES.md`, old K30).

#### Weak QS forces T = 0; on the rank-two stratum it is the scalar equation T = 0 (L4 Lemma 1) [3d5d4760]: proved
For a divergence-free field B with F = |B|^2, G = B.grad F, H = B.grad G and T = det(grad F, grad G, grad H): T = 0
wherever a local weak quasisymmetry u != 0 exists (no flux label is needed, so T = 0 is a necessary test); on the
stratum dF ^ dG != 0, G != 0, local weak quasisymmetry is the single scalar equation T = 0; the higher determinants
are B-derivatives of T. Under B -> cB, T scales like c^9.
- Supersedes: Local weak QS on the rank-two stratum is the scalar equation T = 0 (L4 Lemma 1) [5423d701, superseded]
- [proved] lemma1_test_structure.md: ACCEPTED ... Consequence: on the stratum dF^dG != 0, G != 0, local weak
  quasisymmetry of a divergence-free field is the single scalar equation T = 0; the higher determinants are
  B-derivatives of T (referee_round2 L4). "T = 0 wherever a weak quasisymmetry exists" is Lemma 1 (b), "if" (u(F) =
  u(G) = u(H) = 0 with u != 0); the c^9 scaling is the degrees of F, G, H in B (2, 3, 4).
- Notes: Restates 5423d701, whose last sentence said that T vanishes for every field with a flux label (a garbled form
  of old K30's "a necessary test for fields without a flux label"; M117 item A22). A cheap necessary test (the round-1
  screen), a filter, not an objective: normalise point by point, check on independent points, do not minimise it
  (lowering it raised the Boozer breaking eightfold; L1 `NOTES.md`, old K30).

#### Simple geometric ansätze reduce to symmetry (round 1) [009e3da4]: open
Each of these ansätze for a QS equilibrium gives only symmetric (or trivial) solutions: an affine symmetry generator u
= M x (a uniform field unless u is Killing); planar field lines in the normal planes of a space curve (circle or
straight line); gluing pieces with different symmetry axes (only a uniform field across a straight-circular junction);
field lines that are central-force orbits (rotation about a fixed axis, barring an accidental relation; Kepler: no
pressure gradient); the straight closed-line equilibria of Salat and Kaiser (helical symmetry).
- [CLAIM] Round-1 short exact arguments and checks (`reports/quasisymmetry.tex`, the list of classes before 'Formal
  rigidity'; salat_kaiser_check.py, central_force_check.py). Hand arguments of round 1 with exact checks; the report
  names no referee for these items, so the level is CLAIM (rules/COMMON.md). Gluing with a junction lemma (C8) was
  accepted by P1: Gluing: shells with different symmetries are separated by B = 0 (C8) [88a3983a, proved].

#### Brute-force finite ansätze (LM + deflation) returned only symmetric or isodynamic solutions [73b13114]: open
Enumerating finite ansätze for an exact non-symmetric QS equilibrium with Levenberg-Marquardt and deflation (C3-C5,
round 1) returned only symmetric or isodynamic solutions.
- None of the following is a proof; failure of a least-squares solver to converge is weak evidence. ... of 799 mode
  subsets, 264 have quasisymmetric equilibria, all Killing-symmetric ... Polynomial Cartesian fields (C5): B of degree
  at most 4 with grad p != 0: all converged solutions have a Killing field; with symmetric and isodynamic solutions
  deflated, 0/150, 0/150, 0/60 for degrees 2, 3, 4 (reports/quasisymmetry.tex, 'Classes excluded numerically').
  Float64 searches, no referee. A new ansatz must exclude symmetric solutions by construction and be calibrated (old
  K13, K24).

### Degenerate branches closed by proof (rounds 1-3; their gaps: Q9)

#### Resonant quasisymmetry with grad p != 0 is isodynamic (C1, C3) [bde114cd]: proved
A QS equilibrium whose field strength is constant along closed field lines, with grad p != 0, is isodynamic: B = B(P),
P = p + B^2/2 (equivalently B^2 = I(psi)/T(psi)); none exists around a regular axis.
- [no referee grade] With grad p != 0 it is isodynamic ... None exists around a regular axis. (Proved independently by
  C3 and C1; refereed by P1 and P2.) (reports/quasisymmetry.tex, 'Branches closed by proof'). Refereed by P1 and P2,
  the round-1 referee lanes, without a grade of the four: P1's log says "C3 resonant lemma, C1 I/T lemma ...: correct"
  (swarm/P1/NOTES.md, R14, "REFEREE done"); P2 lists "referee work done for C3, C1" (swarm/P2/NOTES.md, l. 4).

#### B.grad|B| = 0 with closed curved lines forces Euclidean symmetry (C3 Theorem B) [c8f41894]: proved
An analytic equilibrium with B.grad B = 0 and closed curved field lines (grad p = 0 allowed) is Euclidean-symmetric:
each surface of constant P = p + B^2/2 is a travelling wave of the vortex-filament equation.
- [proved] R17. Referee: C3 Theorem B (theorem_closed_line_symmetric.md): ACCEPTED (analytic case). Read line by line.
  ... Independent sympy (ref_theoremB.py, not using C3's pickle) ... Remaining gaps (smooth non-analytic only, partly
  flagged by C3): lines with y = tau - Omega/2 == 0 or kappa_s == 0 on a sub-interval only; accumulating interfaces
  between leaf types A/B (swarm/P1/NOTES.md, R17). P1 refereed round 1 (its referee log, R17-R32 of its NOTES);
  reports/quasisymmetry.tex ('Branches closed by proof') records the same. The statement is the analytic case.
- Notes: "B" in the statement is the field strength |B| (the report's notation; C3's hypothesis (H1) is B.grad|B| =
  0).

#### Vacuum fields with B.grad|B| = 0 are symmetric (C7) [edee85c6]: proved
A harmonic chi with grad chi . grad |grad chi|^2 = 0 on a connected open set is a x_3 + b or a(phi + lambda x_3) + b;
so a vacuum field with B.grad|B| = 0 is symmetric, with no closed-line or compactness hypothesis.
- [proved] R31. Referee: C7 resonant_vacuum_lemma.md: ACCEPTED at the level "hand parts + logic verified, certificate
  rerun" ... Reran ph_proof.py: 26 PASS lines, nothing else. Not audited: that each PASS line of ph_proof.py encodes
  the stated identity (script not read). Independent support: C3 proves the same statement by a different route (leaf
  constraint + stacking) (swarm/P1/NOTES.md, R31). P1, the round-1 referee lane (its referee log);
  reports/quasisymmetry.tex ('Three vacuum classes', (i)) records the same. The certificate's encoding was not
  audited: ACCEPTED at that level only.
- Notes: C7 (ii) (formal vacuum families on a solid torus with triple-product QS are rigid motions to all orders) and
  (iii) (the Weierstrass class, No tested published exact non-symmetric equilibrium is even weakly QS (W) [2e5d241d,
  partial]) are in the same report item.

#### A non-degenerate elliptic zero-field axis forces axisymmetry (C2, C1) [fc1ac294]: proved
A QS equilibrium (any C, D) with a non-degenerate elliptic zero-field axis and |B| not constant on the surfaces has a
round circular axis, and the normalised symmetry field differs from the rotation field by a field flat on the axis; if
analytic, the equilibrium is axisymmetric.
- [proved] R26. Referee: C2 proof_axis_rigidity.md Step 6 (induction to all orders): ACCEPTED. With Steps 1-5
  (accepted by the first instance) this completes the referee of C2's axis-rigidity lemma: one-system QS +
  nondegenerate zero-field axis => round circular axis, u~ - d/dphi flat on it, axisymmetric if analytic. ... No gap
  found (swarm/P1/NOTES.md, R26). P1, the round-1 referee lane (its referee log; Steps 1-5 "correct" in R14);
  reports/quasisymmetry.tex ('Zero-field axis') records it as "proved and fully refereed by P1".
- [proved] R28. Referee: C1 zero_axis_rigidity.md (weakest QS, zero-field axis, closed poloidal lines): ACCEPTED at
  the level "logic and hand parts verified, CAS output not rerun" ... Not verified: nae.py itself (order-2 and order-4
  solvability conditions; the order-4 run takes 34 min) beyond C1's own check_series.py (swarm/P1/NOTES.md, R28).
  Covers: C1's setting: closed poloidal lines (under the weakest form of QS). C1 under the weakest form (W), for every
  eccentricity, with closed poloidal lines; ACCEPTED only at the level stated (the computer-algebra derivation not
  rerun).
- Notes: Open: a smooth non-analytic axis; a degenerate axis B = O(r^m), m >= 2 (claim only: round circle)
  (reports/quasisymmetry.tex).

#### Gluing: shells with different symmetries are separated by B = 0 (C8) [88a3983a]: proved
In a C^1 equilibrium with nested tori made of shells that are Killing-symmetric, Beltrami / vacuum or field-free, two
shells with different symmetries are separated by an open set with B = 0. A nonexistence theorem therefore needs the
hypothesis "B != 0 on a dense set".
- [proved] R30. Referee: C8 LEMMA_junction.md: ACCEPTED (statement with finitely many shells of pure type, B of class
  C^1) Steps 0-4 checked line by line ... No gap found. The remarks (continuous piecewise C^1, weak solutions,
  transversal junctions) are sketches and were not checked (swarm/P1/NOTES.md, R30). P1, the round-1 referee lane (its
  referee log). Scope: finitely many shells of pure type. C8's propagation lemma (one global symmetry for smooth
  fields except across flat-zero regions) is not refereed (reports/quasisymmetry.tex, 'Gluing').

#### J.B = 0 excludes nested pressure tori around a regular closed axis (X72 Section 8) [de2cb6c8]: proved
There is no MHS equilibrium with J.B = 0 identically and nested regular pressure tori collapsing to a closed curve
with B != 0. No QS hypothesis.
- [proved] Section 8, J.B = 0. An MHS equilibrium with J.B = 0 identically, nested regular pressure tori collapsing to
  a closed curve with B != 0: impossible. ACCEPTED. J = (B x grad p)/H, div J = 0 and J.grad p = 0 give Z.grad p = 0,
  and the same flow argument applies. No QS hypothesis (X72 REVIEW, verdict 6). C2 (proof_axis_rigidity.md, Appendix)
  claimed the QS version, unrefereed; X72's argument is different and stronger.
- Notes: Closes the regular-axis case of "zero parallel current" in Q9. Cases outside every theorem [06d4c149, open];
  open: a null axis (B = 0 on the axis) and constant p.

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

#### M23's first-order involution is not a symmetry of the stage-9 escape locus D (S1) [c1cb1dc8]: open
The involution iota_1: (h, g, s) -> (1/A)(-h, v, -s) of M23's first-order near-axis system (v = g - 4h + 4s) is not a
symmetry of the stage-9 escape locus D of (AX)(i): the images of D's planes involving g carry the generic stage-9
degree 536, not the drop of D.
- The first-order involution iota_1 and the escape locus D. iota_1: (h, g, s) -> (1/A)(-h, v, -s) from M23 Lemma 1
  (iii) ...: ACCEPTED (algebra). It is a symmetry of the first-order system only. "iota_1 is not a symmetry of D": the
  four images of D's planes involving g have stage-9 vdim 536 at 6/6 random points mod 65521, the invariant control h
  = s 535 (M68's tool and protocol), reproduced identically: CLAIM (one prime, 6 points per plane) (S1 REVIEW, verdict
  13). Covers: 6 random points per image plane, mod 65521. Stage 9. S1's referee asked for no fact: "Enough for its
  purpose (it removes the U10 lead through iota_1); no graph fact" (same verdict). Entered against that by the user's
  decision to merge M117's list (item B19; `rounds/R13/LANES.md`, Open items carried over: "the user agreed (28 Nov)";
  `swarm/ORCH/WORKING_MEM.md`, For R13's close). The decision covers the list as a whole; no record names S1. M23
  Lemma 1 (iii) (iota_1 a symmetry of the first-order system): ACCEPTED (algebra), same verdict.
- Notes: Dictionary to the near-axis data: Jet dictionary at an axis-type crossing: torsion, Frenet shear, flux
  Hessian, sigma' (S1, M32) [2126543d, proved], Near-axis reading of D_ell: g0 v0 = 4 (2 pi (iota - N/M)/(kappa L))^2
  (S1, M32) [5cedd853, proved].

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

#### No stage-10 row or constant combination has a sign on the real stage-9 fibre at 12 points (M65) [05ba5bdd]: open
At each of 12 rational parameter points (h, g, s) (7 elliptic, 4 hyperbolic, 1 parabolic), each informative stage-10
row of CORE10 (core[5], [6], [8], [9], [17]) takes both signs on the real points of the stage-9 fibre, and no constant
linear combination of any subset of them is positive at all real points of the fibre.
- Prior-art first test (PRIOR_ART.md, prior/): real counts and the LP: CLAIM (msolve's real boxes, one engine; signs
  exact given the boxes; counts at (1, 6, 1) and (1, 6, 3/5) agree with M32, M40) (M65 REVIEW, verdict 10). Covers: 12
  rational parameter points. Stage 10. 55 to 106 real points of 536 per fibre. F1, F2 are constant multiples of
  core[8], core[5] and F3, F4 lie in the constant span of core[5], [6], [8], [9] at a fixed point, so no combination
  of F1..F4 with parameter-only coefficients has a sign there; M63's own F5 is not covered. Tools: CORE10.
- Notes: Certified real common zeros of row triples in D_ell: Real common zeros of three stage-10 rows in D_ell (M65)
  [d3459ac5, proved]. So no sign, rigidity or (R_A) statement gives (i) over R where Theorem 1 needs it (M65 REVIEW,
  verdict 11, heuristic as a general statement). Isotropy audit: Isotropy audit of (AX)(i): no exception on the only
  definite locus h = +-i/2 (M65) [db5a2bda, open].

#### Isotropy audit of (AX)(i): no exception on the only definite locus h = +-i/2 (M65) [db5a2bda]: open
Among the mechanisms and degeneracy loci of (AX)(i) on record, the only zero set of a positive definite form is
kappa^2 + 4h^2 = 0 (the planes h = +-i/2), and (i) shows no exception there; every other locus is a real plane or a
real subset of the stage-9 cover with real points in D_ell. At a half-turn-invariant jet every weight-2 quantity of
the normal plane has a single real component, so the norm forms that carry the project's complex-only exceptions
restrict to squares of real linear forms.
- Isotropy audit, half-turn argument, ellipticity (result.md Sec. 2.1-2.2): heuristic; correct as such. The table
  matches the record. ... that this is why (i) has no K8-type exception is a plausible explanation, not shown (M65
  REVIEW, verdict 8). The list is the record's; its completeness is not proved. M41's census covers h = +-i/2 at the
  five census primes = 1 mod 4 (37, 41, 53, 61, 73), CLAIM.
- Notes: Contrast: the complex-only exceptional loci of rounds 3-5 (Exceptional loci without real points: M18, M22,
  M24, X23, M26 (rounds 3-5) [c3b390af, partial]).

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
  - Off E_T this is a theorem for F1..F4: a common zero of F1..F4 with h g s != 0 lies in E_T (Common zeros of F1..F4
    on the stage-9 cover lie in E_T (M96) [2755f7f2, proved]). For CORE10's four rows it rests on the span
    identification above, CLAIM at three slices (its exact entry is M52's N17, another assertion;
    `swarm/X54/REVIEW.md` verdict 7). With it the statement is equivalent to "F1..F4 have no common zero on E_T";
    there it is two conditions on a curve (count, heuristic; `swarm/M96/REVIEW.md` verdict 5). The Singular leg ran at
    the triple hits only.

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

#### Degree-22 ray matrices of (AX)(i): generic rank with e_0 (M123) [3ab90b20]: open
Over Q(a, b), the degree-22 joint Macaulay matrix M(Q) of M119's stage-10 numerators on the eps-line of the direction
Q = (1, a, b) (`swarm/M123/lane/RAYS.md`) and the matrix [M(Q); e_0] have the same rank, 15311.
- Notes: With rank M(Q) >= 15311 at every direction of a compact set K (verified floating point on a 15311-minor, or
  exact at points) it gives (i) at stage 10 exactly on the cone over K: K may be any compact set of directions in
  D_ell away from g s = 0, v = 0 and h = 0 (M123 REVIEW, open questions 2-3 and Next steps 3, the referee's proposal
  B; a precedent for such an identity: M119's 59 functionals at infinity, (AX)(i) generic validity [fc3ae9bc,
  proved]). Rays done: (AX)(i) at stage 10 on eight lines through the origin (M123) [5be0037f, proved].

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
- Notes:
  - Not conversely: every E_T jet tested so far is excluded by stage 10 (Stage 10 excludes the real E_T jet (M65)
    [13aaadad, proved]; Stage 10 excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved]; (R)
    fails at exceptional parameters [c9108d5f, open]). E_T's structure: Odd core N of M40's model (M70) [e5f61417,
    proved], Even core EC9 and K45 for Pi (M70) [176699ef, proved]; its size: E_T mod 43, 53: smooth points on
    components of degree >= 126 (M70) [29d8475f, proved], E_T has more than 10^4 points over h = 1 (M79) [902f1626,
    proved], E_T's component through M65's jet meets h = 1 in >= 183889 points (M79) [edc3b52d, open]; at h = 0: M40's
    model on the guard plane h = 0 (M70) [841e645a, proved].
  - On h g s != 0 four of the five stage-10 functions already force the container: Common zeros of F1..F4 on the
    stage-9 cover lie in E_T (M96) [2755f7f2, proved].

#### Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96) [2755f7f2]: proved
Let (h, g, s) have h g s != 0. Every invariant stage-9 jet y at the crossing over (h, g, s) at which M63's four
constant-coefficient stage-10 functions F1, F2, F3, F4 vanish (Stage-10 obstruction at invariant crossing jets: five
functionals (M63) [f306189d, proved]) has v(y) in Pi(y), that is, lies in E_T.
- Corollary 3: ACCEPTED (proved, level exact as for Theorem 1), no rank assumption (M96 REVIEW, verdict 5). Stage 10.
  F = 0 gives (kappa.c_P) v_P + (kappa.c_u) v_u = 0 for every kappa in the left kernel of C, i.e. v_P c_P + v_u c_u
  lies in the column space of C: v in Pi. Strengthens M40 Theorem 2 at h g s != 0 (four of the five functions force v
  in Pi). Uses: Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab].
- Notes:
  - Corollary 4 (M96 REVIEW verdict 6, ACCEPTED as an equivalence): where rank L = 2 at the jets of E_T over (h, g, s)
    (L of Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab, proved]; observed at the three exact E_T
    jets), (AX)(i) at stage 10 over (h, g, s) holds iff at no jet of E_T the two coordinates of (F1..F4) in the plane
    ker L(y) and F5 vanish together: three functions on the curve E_T. Whether these have a common zero is (i) itself,
    open. Where rank C = 26 the hypothesis rank L = 2 is equivalent to C_8 onto (C on the 19 rows of stages 4-8): rank
    L = dim coker C - dim coker C_8 (Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image ker(Q_9 ->
    coker C_8) (X52) [684e7444, proved]; M96 Corollary 4's first sentence; `swarm/X52/REVIEW.md` verdict 1).
  - Reading for F1..F4 have no common zero on the stage-9 cover (M67) [09dced9c, open] (CORE10's rows, span equal to
    F1..F4's by CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial], CLAIM): off E_T the
    census's emptiness is this lemma; on E_T it is two conditions on a curve (count, heuristic).
  - Consequence (Nullstellensatz; `swarm/X42/REVIEW.md` verdict 4, ACCEPTED): over Q, every polynomial in the
    coordinates of M40's model and (h, g, s) that vanishes on E_T (e.g. the 27-minors of [C | v_P c_P + v_u c_u]) lies
    in the radical of (invariant stage-9 conditions, F1..F4) localised at h g s, hence of (i)'s ideal at stages 10 and
    11. So adding E_T's conditions to a unit computation of (i) changes its answer nowhere (only its cost; a thick
    ideal I + theta^k does change), and no (i) computation needs E_T as input. In M60's coordinates they exist only
    through the dictionary of Even core EC9 and K45 for Pi (M70) [176699ef, proved] (CLAIM).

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
  361 digits at this jet). The dictionary is Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line
  coordinates) [e78f3c05, proved], ACCEPTED (exact) for all s0 (M89 REVIEW verdict 1; this jet has s != 0); the
  match's uniqueness is this entry's own. Uses: Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line
  coordinates) [e78f3c05]. Tools: CORE10; M40's engine [open].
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
  Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05, proved], ACCEPTED (exact) for
  all s0 (M89 REVIEW verdict 1; E_T jets have s != 0). Ten further real E_T jets, at the smallest minima of N on the
  cluster arcs (dyadic h*), are excluded the same way, with certified N = 1e-12.4 .. 1e-15.0, at the nine minima equal
  to the float64 arc values within 0.06 decades (`swarm/M81/review/ref81_newpts_cl.txt`); 23 arc points in all with
  verdict 5's thirteen. Uses: E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81) [9afce359];
  Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05]. Tools: CORE10; M40's engine
  [open]. Requests: M81/ARCS.
- Stage 10 excludes all 1237 certified real points of E_T over h = 1 ... ACCEPTED (exact, computer-assisted), relative
  to M40's engine through M56's Q-model, CORE10 and the identification of the CORE10 point by (nr2, ni2) = (q/2,
  -r/2): the standard of 13aaadad, now at 1237 points (M81 REVIEW, verdict 1). Covers: the 1237 points of 141d5b89
  (9ce2c912). Engines: CORE10 (lane: c10.py, arb; referee: M65's FastPoly with the referee's Krawczyk, all 1127 +
  110). Uses: E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81) [9afce359]; Identification nr2 =
  q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05]. Tools: CORE10; M40's engine [open].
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
  dictionary Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05, proved] like
  13aaadad. Thirteen further real E_T jets on arcs (dyadic h*) are excluded the same way (verdict 5;
  `swarm/M81/refine.txt`). Uses: E_T(R) meets h = 1 in at least 1464 points, 572 in D_ell (M79, M81) [9afce359];
  Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05]. Tools: CORE10; M40's engine
  [open].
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

#### E_T(R) at the wall g = 0: two kinds of ends (M94) [b5b9aa4b]: open
Of the 70 half-arcs of M81/ARCS whose kernel-form point stays bounded as g -> 0 (M94's prior-art check), re-tracked to
the wall g = 0: on 21 (19 distinct ends) the low jet (levels 3-5 of M40's model) converges to the low part of a real
(AX0) stage-9 jet with s != 0, and the stage-9 jet escapes along k0 at order 1/g (class 1); on 28 (26 distinct ends)
the low jet converges to a point that is not such a low part, and the jet escapes at order 1/g^2 along k0 and 1/g
along k1 (class 2); on one the order is 3 (e5_1 escapes too); 20 are unresolved (k0, k1: Shear chain of M40's stage-9
model at g = 0 (M94) [68342c39, proved]). In the jet normalisation, F1..F4 (M63) tend to finite non-zero limits on
both classes, and F5 has a simple pole on classes 2 and 3 and a finite limit on class 1.
- What escapes ... ACCEPTED as numerical (float64), and now explained quantitatively (verdict 7); The classification
  of the 70 half-arcs ... CLAIM (numerical); the counts need correcting (verdict 8); "In the jet model F1..F4 stay
  finite and non-zero; F5 has a simple pole on classes 2, 3": numerical (arb midpoints, 300 bits) (verdict 10) (M94
  REVIEW). Engines: M81's tracker (float64) and M79's lift Model56; the (AX0) defect delta (classify2.py); jetF.py
  (arb midpoints, 300 bits); the prior-art check's escape exponents and core[17] slopes (an independent observable,
  same tracker). Classes by the defect delta of the (AX0) stage-9 system at the arc point's low jet (slope 1 in |g|:
  class 1; slope 0: class 2) over 2e-6 < |g| < 2e-3; the prior check's escape exponent of |y| (1.51-2.63 on all 28
  class 2) and core[17]'s slope (about 0 on class 2, about 1 on class 1) agree on every resolved half-arc. Counts
  corrected by the referee: 45067- and 42487- stop at |g| = 1.8e-3 (tracker stepfail) and are unresolved; 60558- is
  class 2. F_i: five arcs (two class 2, two class 1, one class 3) at |g| = 1e-2..1e-5, and 17 class-1 half-arcs (16
  ends) at |g| ~ 1e-4; at 50437+ F4 does converge: 1.383 on the arc extrapolated to g = 0, 1.385 at the (AX0) jet of
  the end (M94's referee's 1.617 was the (AX0) jet over the last point's h; M99 REVIEW, Errors 2; 53478+ not rerun).
  The escape vectors are those of Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94,
  X52) [ec538089, proved] to 3-4 digits on four class-2 arcs. Scope: half-arcs of M81/ARCS through the certified
  points over h = 1, not E_T(R) as a whole. Tools: M40's engine [open]. Checked by: CORE10 [73a41666, proved].
- [CLAIM] The first-order footprint of the chain is one read row ... Numerical, ACCEPTED as numerical (verdict 2); the
  residue formula, class 2 ... numerical as a measurement (verdict 3); class 1 ... Numerical, ACCEPTED as numerical
  (verdict 4) (M99 REVIEW). Covers: F5's simple pole at two class-2 ends (75293-, 24712+) and the limits F_i ->
  F_i(y0) (i <= 5, F5 with its c' term) at two class-1 ends (52560-, 50437+), extrapolated to g = 0, with the (AX0)
  jet y0 followed to the end. Stage 10 (functionals) on stage-9 jets. Engines: M94's tracker, lift and jetF.Jet9 (arb
  midpoints, 300 bits); the exact chain vector k(g) of 68342c39. The residue and the class-1 limit as formulas: F5 at
  the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c' on class 1 (M99) [d6cc5cff,
  open]. Tools: M40's engine [open].
- Notes:
  - Reading (heuristic): the ends are the boundary pieces D1 = {(AX0) stage-9 jet} x {c' = lim g e7_1} and D2 = the
    14-of-15 points (`swarm/M94/result.md` Sec. 1.5); small rows near g = 0 are CORE10's factor (CORE10's rows carry
    the factor g h^a s^b (M94) [9c93afb9, open]), not near-failures.
  - Class-1 ends are real (AX0) stage-9 jets: (AX0)(i) fails at stage 9 (exceptional curve) [6aa2ca0d, partial].
  - Near-failures of (i) at this wall reduce to Z_0 (a common zero of F1..F4 on (AX0)'s stage-9 jets) where h s
    kappa_6 P5 != 0: Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0, without (N) (M94,
    M97) [bb37a100, proved].
  - Class-1 ends, odd sector (R11 U37; numerical, M103 REVIEW verdict 8): M96's S along the arc tends to S(y0 + t k1),
    t = -30 c'/kappa_6, not to S(y0) (k0 moves M on row 500 only, k1 off Z). Two kinds: (1, -1) in Pi of that limit
    with q + 4hs != 0 at y0 (52560-, 29225+), or y0 in V = {q + 4hs = 0} with v -> 0 like g (50437-, 73837-: M97's q +
    4hs ~ 1e-5 there). Pi along the arc and Pi of the limit agree to 0.005 degrees at |g| ~ 1e-4 (73837-).

#### Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52) [ec538089]: proved
Notation of Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39, proved]. Let (y(t), h(t), g(t), s(t)), 0 < t
<= t0, be continuous real zeros of the reduced model with g(t) != 0, g(t) -> 0, (h, s) -> (h*, s*), y_lo(t) -> y_lo*;
put A_0 = A(y_lo*; h*, 0, s*). (a) If rank A = 14 along the curve, then along a subsequence the left kernels of A(t)
converge to a 14-dimensional space L* inside the left kernel of A_0, and l . F_0(y_lo*; h*, 0, s*) = 0 for every l in
L*. Where rank A_0 = 13 the left kernel of A_0 has dimension 15, and its 15 conditions together say that y_lo* is the
low part of an (AX0) stage-9 jet over (h*, s*) (a real zero of F at g = 0). (b) Suppose kappa_6(y_lo*) != 0 and h* s*
!= 0 (or, where h* s* = 0, rank A_0 = 13, rank A = 14 and sigma >= c g^2 with c > 0 along the curve, sigma the
smallest singular value of A). Then rank A_0 = 13, rank A = 14 near the end of the curve, sigma is of exact order g^2
and y_hi = -(delta / sigma) v + O(1), where delta is the left singular vector of sigma applied to F_0, and v = k0 -
(30 g / kappa_6) k1 + 3 h g e8_3 + O(g^2) is its right singular vector up to normalisation. If delta stays away from
0, y_hi has exact order g^-2 along k0 and e6_2 exact order g^-1; if delta = O(g), y_hi = O(g^-1) along k0, e6_2 stays
bounded, and y_lo* is the low part of an (AX0) stage-9 jet.
- Supersedes: Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P) [0d44ccda, superseded]
- The restatement of 0d44ccda (b) and 319e2825 ... 0d44ccda restated: ACCEPTED (proved; exact through X45's residual)
  (X51 REVIEW, verdict 10). Stage 9. (a) is M94's Lemma L (entry below). (b): A k0' = 30 g E and A k1 = kappa_6 E + g
  D give A k(g) = -30 g^2 D / kappa_6; X45's exact Bareiss run has the 13-minor of [A_s | E] (E the unit vector of row
  (9,(4,0,1))) 28278471496166277120000 h^3 s^3 and the 14-minor with D on row (8,(1,2,1)) exactly 60 times it, so D's
  Schur residual is the constant 60 for every low jet; with kappa_6 != 0, A_0 J spans [A_s | E], so rank A_0 = 13 and
  r(0) = -1800 / kappa_6 != 0, and X52's Schur chart (entry below) gives sigma ~ g^2 |rbar| and rank A = 14 near the
  end. Found by X52's referee (its verdict 4, with M56's Q-model at 12 rational points:
  `swarm/X52/review/ref_N_automatic.txt`), checked by X51's referee. Uses: Shear chain of M40's stage-9 model at g = 0
  (M94) [68342c39]; Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630].
- [exact] Lemma L and its Corollary ... ACCEPTED (proved) (verdict 5); Proposition P ... Accepted in outline (proved
  under its hypotheses (N), rank A_0 = 13 and kappa_6 != 0) (verdict 6) (M94 REVIEW). Covers: (a); (b) under (N) and
  rank A_0 = 13 (the statement of 0d44ccda). Stage 9. Level exact: a proof (Lemma L elementary; Proposition P a
  singular-value argument) on the exact identities of the shear-chain fact. (a) is M94's Lemma L (limits of left
  kernels of a constant-rank family) and its Corollary. (b) is Proposition P with the referee's precisions: orders are
  two-sided bounds (sigma ~ g^2 from (N) and kappa_6 A(g) k(g) = O(g^2), exact in Shear chain of M40's stage-9 model
  at g = 0 (M94) [68342c39, proved]); the right singular vector is k(g)/|k(g)| + O(g^2) because sigma_13 stays bounded
  below. Not proved: limits of g^2 e7_1, g e7_1 (the leading constants), and the converse "an (AX0) limit forces order
  <= 1" (delta may tend to 0 more slowly than g). (N) is an assumption; on every resolved arc sigma_13/sigma_1 is
  2e-5..2e-2 and the predicted ratios g e6_2/(g^2 e7_1) -> -30/kappa_6, e7_2/e6_2, e8_4/e6_2, e8_3/e7_1 hold to 3-4
  digits on four class-2 arcs (numerical, verdict 7). kappa_6 = 30 g'(x0) (CLAIM), so the hypothesis kappa_6 != 0 is
  M34's simple zero g_1 != 0. An (AX0) stage-9 jet here is a real zero of the model at g = 0 (M34: (AX0)'s normal form
  is (AX)'s at g = 0). Uses: Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39].
- [exact] The shear wall: a 13-column Schur chart ... ACCEPTED (proved; elementary), given 68342c39 (X52 REVIEW,
  verdict 4). Covers: (b), by a second proof that also gives the limit of g^2 e7_1. Stage 9. X52 `mechanism.md` Sec.
  4: with kappa_6 a unit and rank A_0 = 13, write y_hi = J x + t k(g) (J the 13 coordinate columns other than e7_1, t
  = e7_1) and eliminate x on a non-zero 13-minor: g^2 t r(g) = -bbar(g) with r regular, and A [J | k(g)] is equivalent
  to diag(B, g^2 rbar) under bounded invertible factors. So (N) is equivalent to r(0) != 0 along a convergent arc, g^2
  e7_1 -> -bbar_i(0)/r_i(0) (any i with r_i(0) != 0), bbar(0) = 0 iff y_lo* is the low part of an (AX0) stage-9 jet,
  and Lemma L's limit is the annihilator of the 13 wall columns and r(0). The real version of X45's two-link chart
  (`swarm/X45/theorem.md`). The limit of g e7_1 on class 1 still needs a first-order limit of bbar(g)/g. Uses: Shear
  chain of M40's stage-9 model at g = 0 (M94) [68342c39].
- Notes:
  - Restates Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P) [0d44ccda, superseded] with h*
    s* kappa_6* != 0 in place of (N) and rank A_0 = 13 (`swarm/X52/REVIEW.md` verdict 4); the old hypotheses are kept
    as the alternative where h* s* = 0, so nothing of 0d44ccda is lost. On h* s* kappa_6* != 0, (a)'s hypothesis rank
    A = 14 also holds near the end of the curve.
  - X52's Schur chart also gives lim g^2 e7_1 = -bbar_i(0)/r_i(0); the limit of g e7_1 on class 1 is not proved.
  - Observed on E_T(R): E_T(R) at the wall g = 0: two kinds of ends (M94) [b5b9aa4b, open]. Class 1 (delta = O(g))
    ends at real (AX0) stage-9 jets: (AX0)(i) fails at stage 9 (exceptional curve) [6aa2ca0d, partial].

#### Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P) [0d44ccda]: superseded
Notation of Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39, proved]. Let (y(t), h(t), g(t), s(t)), 0 < t
<= t0, be continuous real zeros of the reduced model with g(t) != 0, g(t) -> 0, (h, s) -> (h*, s*), y_lo(t) -> y_lo*,
and rank A = 14 along the curve; put A_0 = A(y_lo*; h*, 0, s*). (a) Along a subsequence the left kernels of A(t)
converge to a 14-dimensional space L* inside the left kernel of A_0, and l . F_0(y_lo*; h*, 0, s*) = 0 for every l in
L*. Where rank A_0 = 13 the left kernel of A_0 has dimension 15, and its 15 conditions together say that y_lo* is the
low part of an (AX0) stage-9 jet over (h*, s*) (a real zero of F at g = 0). (b) If moreover kappa_6(y_lo*) != 0, rank
A_0 = 13 and the smallest singular value sigma of A satisfies sigma >= c g^2 (c > 0) along the curve, then sigma is of
exact order g^2 and y_hi = -(delta / sigma) v + O(1), where delta is the left singular vector of sigma applied to F_0,
and v = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 + O(g^2) is its right singular vector up to normalisation. If delta
stays away from 0, y_hi has exact order g^-2 along k0 and e6_2 exact order g^-1; if delta = O(g), y_hi = O(g^-1) along
k0, e6_2 stays bounded, and y_lo* is the low part of an (AX0) stage-9 jet.
- Superseded by: Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52) [ec538089,
  proved]
- [exact] Lemma L and its Corollary ... ACCEPTED (proved) (verdict 5); Proposition P ... Accepted in outline (proved
  under its hypotheses (N), rank A_0 = 13 and kappa_6 != 0) (verdict 6) (M94 REVIEW). Stage 9. Level exact: a proof
  (Lemma L elementary; Proposition P a singular-value argument) on the exact identities of the shear-chain fact. (a)
  is M94's Lemma L (limits of left kernels of a constant-rank family) and its Corollary. (b) is Proposition P with the
  referee's precisions: orders are two-sided bounds (sigma ~ g^2 from (N) and kappa_6 A(g) k(g) = O(g^2), exact in
  Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39, proved]); the right singular vector is k(g)/|k(g)| +
  O(g^2) because sigma_13 stays bounded below. Not proved: limits of g^2 e7_1, g e7_1 (the leading constants), and the
  converse "an (AX0) limit forces order <= 1" (delta may tend to 0 more slowly than g). (N) is an assumption; on every
  resolved arc sigma_13/sigma_1 is 2e-5..2e-2 and the predicted ratios g e6_2/(g^2 e7_1) -> -30/kappa_6, e7_2/e6_2,
  e8_4/e6_2, e8_3/e7_1 hold to 3-4 digits on four class-2 arcs (numerical, verdict 7). kappa_6 = 30 g'(x0) (CLAIM), so
  the hypothesis kappa_6 != 0 is M34's simple zero g_1 != 0. An (AX0) stage-9 jet here is a real zero of the model at
  g = 0 (M34: (AX0)'s normal form is (AX)'s at g = 0). Uses: Shear chain of M40's stage-9 model at g = 0 (M94)
  [68342c39].
- Notes: Superseded by Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)
  [ec538089, proved]: restated with h* s* kappa_6* != 0 in place of (N) and rank A_0 = 13, which hold automatically
  there (`swarm/X52/REVIEW.md` verdict 4, `swarm/X51/REVIEW.md` verdict 10). Its evidence, X52's Schur chart included,
  is carried there.

#### F5 at the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c' on class 1 (M99) [d6cc5cff]: open
Along the half-arcs of E_T(R) into the wall g = 0 (E_T(R) at the wall g = 0: two kinds of ends (M94) [b5b9aa4b,
open]), in M40's stage-9 model, with M63's F5 = 2240 h s l5o - Omega [x^3 z^3] = F5_0(y_lo; g) + L5(y_lo; g) . y_hi
and the chain vector k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 (Shear chain of M40's stage-9 model at g = 0 (M94)
[68342c39, proved]): (a) L5(y_lo; 0) . k0 = 0; (b) as g -> 0, (1/g) d_k(g) [row] of Phi_6 tends to 0 on every z-type
row except x^5 z (which no l_i reads) and x^3 y^2 z, where it tends to rho; so (1/g) L_i . k(g) -> 0 for i <= 4 and
(1/g) L5 . k(g) -> 2240 h s rho; (c) on the ends where the jet's pole has order 2 (class 2), lim g F5 = 2240 h s rho C
with C = lim g^2 e7_1; (d) on the ends at real (AX0) stage-9 jets y0 (class 1), F5 -> F5(y0) + 2240 h s rho c' with c'
= lim g e7_1, and F_i -> F_i(y0) for i <= 4.
- k0 is invisible to F5 at g = 0 ... Numerical (to about 1e-70), ACCEPTED as numerical; as an identity in (y_lo; h, s)
  it is CLAIM (verdict 1); the first-order footprint of the chain is one read row ... Numerical, ACCEPTED as numerical
  (verdict 2); the residue formula, class 2 ... Accepted in outline as a derivation ...; numerical as a measurement
  (verdict 3); class 1 ... Numerical, ACCEPTED as numerical (verdict 4) (M99 REVIEW). Covers: (a), (b) at every point
  of eight half-arcs (M99: 75293-, 63876-, 24712+, 38791+, 52560-, 50437+, 29225+; 36387- for (a)) and at random low
  jets; (c) at four class-2 ends (M99) and, extrapolated to g = 0, at 75293- and 24712+ (the referee); (d) at 52560-
  and 50437+ with the (AX0) jet followed to the end (the referee). Stage 10 (functionals) on stage-9 jets. Engines:
  M94's tracker, lift and jetF.Jet9 (arb midpoints, 300 bits) for both routes; M99: least-squares kernel vector and
  the 15th condition delta; the referee: the exact k(g) of M94's ref_kg.py, C read off the arc, extrapolation to g =
  0. Agreement: (c) 3e-11 and 4e-7 after extrapolation (5e-5..3e-3 at the smallest |g|, M99); (d) 1.8e-5 and 3.8e-6.
  In M99's normalisation of the 15th (AX0) condition (lambda15 . w2 = 1) C = -delta, so Res F5 = -2240 h s rho delta.
  rho != 0 at all ends measured; closed form rho = 3600 P5 / kappa_6 (M97, the next entry). Class 3 (36387-, pole 3)
  is not covered: the low jet diverges there. (c) follows from (a) and Proposition P once C exists (verdict 3,
  accepted in outline as a derivation). Uses: Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]; Escape of
  the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52) [ec538089]; Stage-10 obstruction at
  invariant crossing jets: five functionals (M63) [f306189d]. Tools: M40's engine [open].
- U35 as an identity: CLAIM (exact mod 65521 and 65519 with the same small integer coefficients; ... re-derived at
  65497 ...) (M97 REVIEW, verdict 5). Covers: (a) and (b) on the stage-9 variety for every bounded low jet with
  kappa_6 != 0, as identities mod p, with rho = 3600 P5 / kappa_6 at g = 0; with Proposition P they give (c) and (d)
  as formulas (C, c' not shown to exist). Stage 10 rows on the stage-9 cover. Primes: 65521, 65519; 65497 at five
  random points. Engines: M40's engine (M97's u35.py, u35b.py; the referee's ref_u35.py). rho = 15.039 at the
  certified (AX0) jet of 52560- against M99's 15.019 at the arc's last point (K91's h-drift). Uses: The shear chain on
  the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34]; Escape of the stage-9 jet
  at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52) [ec538089].
- Notes:
  - Reading: the pole of F5 is simple because k0 is invisible to all five l_i at g = 0 (it moves only SB's row x^5 z);
    only F5 sees the wall at leading order, through the one row x^3 y^2 z. So F5 measures the escape speed g e7_1, and
    near a class-1 end F5 = 0 fixes c' = -F5(y0)/(2240 h s rho): stage 10 at the wall is Z_0 (F1..F4 on (AX0)'s
    stage-9 jets, `rounds/R11/IDEAS.md` I82) where rho != 0: Z_0 excludes near-failures of (i) at the wall g = 0 on h
    s kappa_6 P5 != 0, without (N) (M94, M97) [bb37a100, proved] (Proposition P's hypotheses hold where h s kappa_6 !=
    0). {rho = 0} and class 3 are the exceptional sets of that reduction.
  - Why the first-order footprint is one row: The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600
    g P5 on x^3 y^2 z (M97) [13108f34, proved] (exact mod p). Pitfall met here: compare an arc's limit with the (AX0)
    jet at the end, not at the last point's h (K91; `swarm/M99/REVIEW.md` Errors 1-2).

#### The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34]: proved
In M40's stage-10 model with (h, g, s) symbolic the 12 invariant stage-10 rows are affine in the coordinates of levels
6-8, and the nine rows containing z involve no level-9 coordinate. With the chain vector k(g) of Shear chain of M40's
stage-9 model at g = 0 (M94) [68342c39, proved] (kappa_6 k(g) = kappa_6 k0 - 30 g k1 + 3 h g kappa_6 e8_3), as
polynomial identities in all coordinates and (h, g, s): kappa_6 d_k(g) R = O(g^2) for R = [x z^5], [x y z^4], [x y^2
z^3], [x^3 y z^2], [x y^3 z^2], [x y^4 z]; kappa_6 d_k(g) [x^3 z^3] = 400 g P3 + O(g^2) with P3 = -E_5(0,1,0)/4 at g =
0 (E_5(0,1,0) a stage-5 row, so P3 = O(g) on the stage-9 variety); kappa_6 d_k(g) [x^3 y^2 z] = 3600 g P5 + O(g^2)
with P5 = (h - s) L^2 + 2 (3 e3_0 - e3_2) L - h L - e4_0 + e4_1, L = 2 e3_3 + h^2. Hence kappa_6 dF_i . k(g) = O(g^2)
on the stage-9 variety for i = 1, ..., 4, and kappa_6 dF5 . k(g) = 2240 h s 3600 g P5 + O(g^2) there.
- ACCEPTED (exact, relative to the rational rows of verdict 2) (X45 REVIEW, verdict 13); the rows: ACCEPTED (exact,
  computer-assisted; relative to the lane's rational rows, which equal M56's Q-model at stages 5-9 and M40's engine at
  stage 10 modulo five primes) (verdict 2). Stage 10 rows, (h, g, s) symbolic. Primes: identities over Q; rows tied to
  M40's engine at 65521, 65519, 65497, 67108859, 67108837. Engines: X45's rows_q.py (the Cartesian conditions over Q
  in a harmonic basis); X45's audit.py (F1..F5) and the referee's ref_u35_rows.py (row by row, its own k1 from row
  (9,(4,1,0))). All 40 rows jointly affine in levels 6-9; the nine z-rows free of level 9; A k0' = 30 g e_401 and
  [g^0] A k1 = kappa_6 e_401; for the six rows listed the g^0 and g^1 terms vanish, [x^3 z^3] gives 400 P3 and [x^3
  y^2 z] 3600 P5 at order g^1; E_5(0,1,0) + 4 P3 = 4 g (e3_1 h + 5 e3_2 h - 18 e3_0 s - e3_3 - g s); for H = 2240 h s
  l5o - Omega [x^3 z^3] the g^1 term is 2240.3600 h s P5 - 400 Omega_0 P3. Denominators 5760 (rows), 1920 (F1..F5):
  integral at every prime > 5. Uses: Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]; Stage-10
  obstruction at invariant crossing jets: five functionals (M63) [f306189d]. Checked by: M40's engine [388e24d8,
  open].
- U35 as an identity: CLAIM (exact mod 65521 and 65519 with the same small integer coefficients; the referee's rerun
  at 65519 identical; re-derived at 65497 by independent linear algebra at five random points) (M97 REVIEW, verdict
  5). Stage 10 rows on the stage-9 cover, g symbolic. Primes: 65521, 65519 (identities); 65497 (five random points).
  Engines: M40's engine: u35.py, u35b.py (derivative along M94's closed-form k(g)); the referee's ref_u35.py (the
  O(g^2) kernel vector of A(g) found by linear algebra on the 14 non-free coordinates, equal to k(g); the values
  predicted by the identities at each point). F1, F2: O(g^2) identically; F3 = 1200 g P3 + O(g^2), F4 = -4800 (h + 2s)
  g P3 + O(g^2); x^5 z (SB's row, read by no l_i): (7/5) kappa_6^2 + O(g). E_5(0,1,0) = -4 P3 + 4 g (e3_1 h + 5 e3_2 h
  - 18 e3_0 s - e3_3 - g s), exact mod p. The chain covers the escape along k(g) in the slice where the free
  coordinates e7_4, e8_0, e8_2, e8_5, e8_6 are 0 (their raw columns are not zero). Uses: Shear chain of M40's stage-9
  model at g = 0 (M94) [68342c39]; Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d].
  Tools: M40's engine [open].
- Missing: M40's stage-10 rows over Q themselves: the exact entry is relative to X45's rational rows, tied to M40's
  engine modulo five primes.
- Notes:
  - Answers R11 U35 (why F1..F4 do not see the chain) and the "why one row" of U36: of the rows the l_i read, only x^3
    y^2 z carries a first-order footprint off the variety's stage-5 condition, so rho = 3600 P5 / kappa_6 at g = 0 (F5
    at the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c' on class 1 (M99)
    [d6cc5cff, open]). rho = 15.039 at the certified jet of 52560- against M99's 15.019 at the arc's last point (K91's
    h-drift).
  - P5 != 0 at the 2311 points of the (AX0) curve over h = 3 mod 65521 and at 15 certified real (AX0) jets; the
    class-2 limit set S0 is a surface and P5 on it is not computed.
  - The order-g^0 part for F1..F5 holds over Q: at g = 0, l1..l5 kill every direction of the free family, k0 included
    (an engine from the definitions; M103 REVIEW verdict 2). The O(g) terms hold over Q as well (X45 REVIEW verdict
    13); Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved] uses them at a
    place above 65521.

#### Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0, without (N) (M94, M97) [bb37a100]: proved as an implication from Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97), The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97)
Let (y(t), h(t), g(t), s(t)) be a continuous curve of real invariant stage-9 jets of M40's model with g(t) != 0, g(t)
-> 0, (h, s) -> (h*, s*), h* s* != 0, levels 3-5 converging to y_lo* with kappa_6(y_lo*) != 0 and P5(y_lo*) != 0 (rho
= 3600 P5 / kappa_6), in the slice where the free coordinates are 0. If Z_0: F1..F4 have no common zero on (AX0)'s
stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a, open] and The shear chain on the stage-10 rows: O(g^2) on the rows
of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34, proved] hold, then M63's F1, ..., F5 do not all tend to 0 along the
curve: if g e7_1 is unbounded, F5 is unbounded; otherwise the jet has a limit point y0, an (AX0) stage-9 jet over (h*,
s*), with F_i -> F_i(y0) for i <= 4, and Z_0 excludes F1(y0) = ... = F4(y0) = 0.
- Assumes: Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a, open]; The
  shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34, proved].
- Supersedes: Z_0 excludes near-failures of (i) at the wall g = 0 with bounded low jet and h s kappa_6 P5 != 0 (M94,
  M97) [319e2825, superseded]
- [exact] The restatement of 0d44ccda (b) and 319e2825 ... 319e2825 restated: ACCEPTED (proved) as an implication (M97
  verdict 8's argument with the Schur chart in place of Proposition P) (X51 REVIEW, verdict 10). Stage 10
  (functionals) on stage-9 jets. On h* s* kappa_6* != 0, Escape of the stage-9 jet at the wall g = 0, (N) automatic on
  h s kappa_6 != 0 (M94, X52) [ec538089, proved] (b) applies with no further hypothesis: y_hi = J x + t k(g) with x
  bounded and g^2 t r(g) = -bbar(g), r(0) != 0. Then M97's argument (entry below): t dF_i . k(g) = O(t g^2) for i <=
  4, F5 gains 2240 h s rho (t g); t g unbounded makes F5 unbounded, t g bounded gives an (AX0) limit y0 with F_i ->
  F_i(y0) (i <= 4), excluded by Z_0. Not covered: kappa_6* = 0, P5* = 0 with t g unbounded, unbounded levels 3-5, h*
  s* = 0. Uses: Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52) [ec538089];
  Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]; Stage-10 obstruction at invariant crossing jets: five
  functionals (M63) [f306189d].
- [exact] The reduction of I82 on the stratum bounded levels 3-5, h* s* kappa_6* P5* != 0, (N): accepted in outline as
  an implication (the lane's Sec. 5, completed by the referee for every escape order) (M97 REVIEW, verdict 8). Covers:
  the statement under (N), rank A_0 = 13 and rank A = 14 along the curve (the statement of 319e2825). Stage 10
  (functionals) on stage-9 jets. Accepted in outline because Proposition P is (0d44ccda). Argument: y_hi = t v + b
  with b bounded, t ~ delta / g^2, v = k(g) + O(g^2); F_i is affine in y_hi, so F_i(y) = F_i(y_lo, b) + t dF_i . v. By
  the chain identities t dF_i . v = O(t g^2) = O(delta) for i <= 4, and F5 gains 2240 h s rho (t g) + O(delta). If t g
  is unbounded F5 is unbounded (rho* != 0). If t g is bounded, delta -> 0, t A(g) v -> 0, so (y_lo*, lim b) solves the
  model at g = 0 and F_i(y) -> F_i(y0) for i <= 4. Uses: Escape of the stage-9 jet at the wall g = 0, (N) automatic on
  h s kappa_6 != 0 (M94, X52) [ec538089]; Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]; Stage-10
  obstruction at invariant crossing jets: five functionals (M63) [f306189d].
- Notes:
  - Restates Z_0 excludes near-failures of (i) at the wall g = 0 with bounded low jet and h s kappa_6 P5 != 0 (M94,
    M97) [319e2825, superseded] without rank A_0 = 13 and the hypotheses (N), rank A = 14 of Proposition P, which hold
    automatically on h* s* kappa_6* != 0 (`swarm/X52/REVIEW.md` verdict 4, `swarm/X51/REVIEW.md` verdict 10).
  - The reduction R11 I82 asked for. Every escape order is covered, the intermediate ones of `swarm/M94/REVIEW.md`
    Errors 3 included: F5 is unbounded whenever g e7_1 is.
  - The open strata of the edge g -> 0 of (i): `swarm/M97/REVIEW.md` verdict 8 and R11 IDEAS I82, less (N). It needs
    Z_0, not (AX0)(i), so the mod-p decision of (AX0)(i) in model J (M106) does not touch them. kappa_6 = 30 g'(x0) is
    exact (`swarm/M106/REVIEW.md` verdict 10), so kappa_6* != 0 is the simple-zero condition.
  - The p-adic counterpart at one place above 65521, without (N) and for every escape rate: Valuation lemma at the
    g0-edge of W11ALL above 65521: bounded low jet (X45) [00066630, proved]; with The strata I105 and I104 of W11ALL's
    g0-edge above 65521 are empty (X48) [00f9e6e1, proved] and The stratum A and M93's finite g0-edge of W11ALL above
    65521 are empty (X51) [420abca6, proved] the finite g0-edge (h, s units, core integral) is empty there, given Z_0
    and the residue tests 1adf35ab, d5eeb896, c4cdbab1 (CLAIM at 65521).

#### Z_0 excludes near-failures of (i) at the wall g = 0 with bounded low jet and h s kappa_6 P5 != 0 (M94, M97) [319e2825]: superseded
Let (y(t), h(t), g(t), s(t)) be a continuous curve of real invariant stage-9 jets of M40's model with g(t) != 0, g(t)
-> 0, (h, s) -> (h*, s*), h* s* != 0, levels 3-5 converging to y_lo* with kappa_6(y_lo*) != 0, rank A_0 = 13 and
P5(y_lo*) != 0 (rho = 3600 P5 / kappa_6), and with the hypotheses of Escape of the stage-9 jet at the wall g = 0 (M94
Lemma L, Proposition P) [0d44ccda, superseded] (b) (rank A = 14, sigma >= c g^2), in the slice where the free
coordinates are 0. If Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a,
open] and The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34,
proved] hold, then M63's F1, ..., F5 do not all tend to 0 along the curve: if g e7_1 is unbounded, F5 is unbounded;
otherwise the jet has a limit point y0, an (AX0) stage-9 jet over (h*, s*), with F_i -> F_i(y0) for i <= 4, and Z_0
excludes F1(y0) = ... = F4(y0) = 0.
- Assumes: Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a, open]; The
  shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97) [13108f34, proved].
- Superseded by: Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0, without (N) (M94, M97)
  [bb37a100, proved]
- [exact] The reduction of I82 on the stratum bounded levels 3-5, h* s* kappa_6* P5* != 0, (N): accepted in outline as
  an implication (the lane's Sec. 5, completed by the referee for every escape order) (M97 REVIEW, verdict 8). Stage
  10 (functionals) on stage-9 jets. Accepted in outline because Proposition P is (0d44ccda). Argument: y_hi = t v + b
  with b bounded, t ~ delta / g^2, v = k(g) + O(g^2); F_i is affine in y_hi, so F_i(y) = F_i(y_lo, b) + t dF_i . v. By
  the chain identities t dF_i . v = O(t g^2) = O(delta) for i <= 4, and F5 gains 2240 h s rho (t g) + O(delta). If t g
  is unbounded F5 is unbounded (rho* != 0). If t g is bounded, delta -> 0, t A(g) v -> 0, so (y_lo*, lim b) solves the
  model at g = 0 and F_i(y) -> F_i(y0) for i <= 4. Not covered: kappa_6* = 0, P5* = 0 with t g unbounded, unbounded
  levels 3-5 (class 3's e5_1 ~ 1/g among them), h* s* = 0, and (N). Uses: Escape of the stage-9 jet at the wall g = 0,
  (N) automatic on h s kappa_6 != 0 (M94, X52) [ec538089]; Shear chain of M40's stage-9 model at g = 0 (M94)
  [68342c39]; Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d].
- Notes: Superseded by Z_0 excludes near-failures of (i) at the wall g = 0 on h s kappa_6 P5 != 0, without (N) (M94,
  M97) [bb37a100, proved]: restated without rank A_0 = 13 and the hypotheses (N), rank A = 14 of Proposition P, which
  hold automatically on h* s* kappa_6* != 0 (`swarm/X52/REVIEW.md` verdict 4, `swarm/X51/REVIEW.md` verdict 10). Its
  evidence is carried there.

#### E_T arcs end regularly at E_A where q != 0: nothing escapes there (M101 reading of M92) [573bc8d2]: open
At the face s = 0, the ends of arcs of E_T at points of E_A with q != 0 are regular limits (no rank drop in the e7_0
chart, the even Jacobian in the s = 0 coordinates has rank 28), so nothing escapes at those E_A ends and there is no
analogue of the wall's Lemma L; only the Gamma ends (q -> 0, q/s bounded) are unexplained.
- [CLAIM] I84: the chain method at s -> 0 (item 4). Nothing escapes at E_A ends; there is no analogue of Lemma L. The
  ends with q != 0 are regular limits, and only the Gamma ends (q -> 0, q/s bounded) are unexplained. Accepted in
  outline as a reading of M92 REVIEW verdicts 1, 2, 4 and K45 (no new computation) (M101 REVIEW, verdict 10). M101
  grades the reading "accepted in outline"; level and grade CLAIM by the footing rule: the reading rests on the
  rank-28 count at s = 0 (On s = 0 the free set of M56's Q-model is {e7_0, e8_0, e8_2, e8_5, e8_6} (M92) [00532e3d,
  open], CLAIM). M92 verdict 2 (E_A is the s = 0 trace of E_T's closure where (H1)-(H3) and rank C = 26 hold):
  accepted in outline. "A near-failure of (i) can accumulate at an E_A end only if the limit fails the first target":
  heuristic (M101 v10). Uses: On s = 0 the free set of M56's Q-model is {e7_0, e8_0, e8_2, e8_5, e8_6} (M92)
  [00532e3d]; E_A(R) meets D_ell,0: a certified real E_A jet, end of a real arc of E_T(R) (M92) [5b284e96].
- Notes: The Gamma ends are the ledger line U39 (M101 REVIEW, Ideas). Restricted container form: Theorem 1, restricted
  container form: pi(E_T(R)) cup (pi(E_A(R)) x {0}) [4fdfb117, proved].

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
  syzygy) (X40 REVIEW, verdict 1). Stage 9. Footing (container theorem SR3): v1's proof uses from M25 Lemma 1 (E <=> T
  = D = 0 on W != 0, the stage-9 conditions as raw Taylor coefficients of T, D), Sec. 2.1-2.2 (the 43 coordinates) and
  (E0) for a1, all in M25's line system: the part Theorem 1 uses (M71) [0daabb1d, proved], and M64's syzygy
  (d3987f71), both ACCEPTED. M25 Prop. 2 (i) is "not even needed for the count" (v1; the lane's Sec. 2 uses it,
  ACCEPTED for all n by M71 v9); Prop. 2 (ii), the Count, Props. 4-5 and linesys.py, in outline in M25's line system:
  the rest [e3024e53, proved], are not used: the one D row per level comes from the syzygy. So the footing is
  ACCEPTED; e3024e53 (M25's engine: the 43 coordinates, rank 37 of the 56 raw rows at the rational sheet) is a
  cross-check. Uses: T and D as residuals of the slaved field u = N/W, and their syzygy (M64) [d3987f71]. Tools: M25's
  line system: the part Theorem 1 uses (M71). Checked by: M25's line system: the rest [e3024e53, proved].
- Notes:
  - The hypothesis holds at every sheet and top value of the fibres (3,5,7), (3,5,3), (4,3,-5), (3,-16,7), (3,5,-6)
    mod 65521 (536, 535, 536, 536, 534 reduced sheets; Singular and msolve; CLAIM, X40 REVIEW verdict 2). At s0 = 0,
    h0 = 0 and nonreduced fibres, and with the parameters moving: Stage-9 closure is automatic where the crossing
    locus has its expected dimension (M95 Lemma K) [36dd3176, proved].
  - The closure is that of pointwise jets with (h, g, s) frozen, not of re-centred solutions (which move h, g, s and
    obey the contact identities): it excludes no sheet, and stage 10 is again the five functions of Stage-10
    obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved] (K71, K72).

#### Bounded-input lemma and Smith criterion for degenerating jet families (X40) [56dc056e]: proved
For a family of linear systems over a discrete valuation ring O (uniformiser a, kernel lattice K_O), the image of the
bounded inputs I_bounded = P(0)(K_O / a K_O) is contained in the intersection of the crossing image I_cross and the
limit image I_limit; bounded solutions of B t + d = 0 exist iff (U d)_i is divisible by a^nu_i (Smith form); the model
B = (a, 0), P = diag(1, a) separates the three images. Comparing a crossing image with the output-saturated limit can
need unbounded inputs.
- Bounded-input lemma and Smith criterion (moving_analysis.md Sec. 1-2). I_bounded = P(0)(K_O / a K_O) is contained in
  I_cross intersected with I_limit (the kernel lattice is saturated); bounded solutions of B t + d = 0 are given by
  divisibility of (U d)_i by a^nu_i; the model B = (a, 0), P = diag(1, a) separates the three images. ACCEPTED
  (proved; elementary). New: X39's U11 compares the crossing image with the OUTPUT-saturated limit, which can need
  unbounded inputs (X40 REVIEW, verdict 4).
- Notes: Measured on X39's family and on an actual stage-9 arc: Bounded and saturated obstruction images differ along
  X39's family and a stage-9 arc (X40) [7c4c1119, open]. Method (old K72): bound the local generators, compare
  dimensions in the total family; bounded inputs, not saturated images.

#### Bounded and saturated obstruction images differ along X39's family and a stage-9 arc (X40) [7c4c1119]: open
Along X39's degenerating family the bounded image has rank 5, the crossing image 7, the saturated limit 7 and their
intersection 6 (Smith valuations 0,0,0,0,0,1,2); on the zero-top stage-9 arc through the rational sheet (levels 7-9)
the bounded image has rank 5, the crossing image 7, the saturated limit 7 (the zero-strain coordinate image although s
= 7), their union 8, with output Smith orders 1, 2. The image jump is not an artefact of arbitrary 4-jets.
- Bounded against saturated image on X39's family (bounded_image.py 2 3 5 10). Bounded image 5, crossing 7, saturated
  limit 7, intersection 6; Smith valuations of P on the kernel lattice 0,0,0,0,0,1,2 (cokernel O^5 + O/(a) + O/(a^2)).
  CLAIM (exact over Q(a), one family, X39's engine; reproduced, 105 s) (X40 REVIEW, verdict 5). Covers: X39's family
  (exact over Q(a)).
- U11 on an actual stage-9 arc ...: lower kernel 12 at a = 0, 10 generic ...; bounded image 5, crossing image 7,
  saturated limit 7, union 8; ... output Smith orders 1, 2. CLAIM (exact mod 65521, one sheet, one arc, X39's image
  engine; reproduced, 5 s). The precision argument ... is accepted in outline (X40 REVIEW, verdict 6). Covers: one arc
  of one sheet, mod 65521.
- Notes: Lemma behind the comparison: Bounded-input lemma and Smith criterion for degenerating jet families (X40)
  [56dc056e, proved]. The arc: X40 REVIEW verdict 3 (CLAIM, exact mod 65521); bounded continuation at smooth fibres:
  Bounded stage-9 continuation at smooth crossing fibres (X40) [e6dbe69f, proved].

#### Stage-9 closure is automatic where the crossing locus has its expected dimension (M95 Lemma K) [36dd3176]: proved
At an axis-type point of the symmetry line (vacuum, stellarator-symmetric; k0 = 1, g0 != 0) let q be an invariant
stage-9 crossing jet (a0 = 0) of M25's line system, Sigma the stage-9 family in its 47 coordinates (the 43 jet
coordinates, h0, g0, a0, a1: the parameters move) and C = Sigma cap {a0 = 0} the crossing locus. In the local ring at
q the ideal of Sigma is generated by 37 elements, the 28 T rows and the 9 D rows free of the B0-direction (T-D syzygy;
its coefficients are regular wherever W0 = 2 g0 != 0, for every a0), so every component of Sigma through q has
dimension >= 10 (Krull). Hence if C has local dimension <= 9 at q (for instance when q is isolated in its crossing
fibre over (h0, g0, s0) up to the six free top coordinates), q lies in the closure of the stage-9 jets with a0 != 0
(Zariski; over C also in the classical topology). In a slice with (h0, g0, s0) fixed the same holds when the crossing
fibre has local dimension <= 6 at q. If moreover q is real and the 56 raw rows have Jacobian rank 37 at q, Sigma is a
real-analytic 10-manifold near q on which a0 does not vanish identically, so q is a limit of real stage-9 jets with a0
!= 0.
- Lemma K: ACCEPTED (proved; relative to M25's line system and M64's syzygy) (M95 REVIEW, verdict 1). Stage 9. The
  referee re-derived the key step from the field identity of d3987f71 (valid for every harmonic chi, so at every line
  point): its degree-(N-1) part gives the B0-derivative of D_N in the ideal of T_(<=N), D_(<N) with coefficients
  polynomial in the 47 coordinates and 1/W0; in M25's engine B0 = grad Re w and W0 = 2 k0 g0 at every jet, so g0 != 0
  is the only unit needed. Checked on M25's series at six random jets with a0 != 0 (identity through degree 4, mod
  65521), and the regular fibre at (3, 5, 7), a0 = 11, 4321 has the Krull minimum dimension 6 with rank 37 (CLAIM).
  The real addendum needs the dimension hypothesis (REVIEW Errors 3); the statement has it. Footing as for Bounded
  stage-9 continuation at smooth crossing fibres (X40) [e6dbe69f, proved]: M25 Lemma 1, the 43 coordinates and (E0) in
  0daabb1d, and the syzygy, both ACCEPTED. Uses: T and D as residuals of the slaved field u = N/W, and their syzygy
  (M64) [d3987f71]. Tools: M25's line system: the part Theorem 1 uses (M71). Checked by: M25's line system: the rest
  [e3024e53, proved].
- Notes:
  - Companion of Bounded stage-9 continuation at smooth crossing fibres (X40) [e6dbe69f, proved]: that fact needs a
    smooth frozen fibre and gives a0-analytic frozen continuations; this one needs only the dimension, lets the
    parameters move, and gives closure.
  - The hypothesis, measured (CLAIM, exact mod p, M25's engine, Jacobians by two codes; M95 REVIEW verdicts 3-5):
    total rank 37 (r_par = r_tot = 37) at the double points of M68's branch locus B over (632, 45, 269) mod 1009 and
    (1, 12, 17) mod 53, at E_T's point (1, 3, 39) mod 53, at the (ii-a) jets on s0 = 0 (all 338 over (3, 5) mod 65521,
    by reducedness), and at three jets over M70's curve C0 on h0 = 0 (0, 46, 1), (0, 49, 1), (0, 25, 2) mod 53. So at
    stage 9 closure adds no condition at singular crossing fibres where tested. It fails on the symmetric excess
    family L on s0 = 0 (ranks 34; irrelevant to (AX)). At generic points of h0 = 0 there is no crossing jet at all.
  - Frozen against total (verdicts 4-5): at the C0 jets the frozen family lies in a0 = 0 (they are not limits of
    frozen regular jets) while the total family is smooth with a0 a submersion; at the folds of B both closures
    contain the jet, and only the total family is smooth over the a0-line (frozen continuations go in a0^(1/2)). Only
    the total closure bounds an analytic solution (X40 REVIEW verdict 11).
  - Silent at stage >= 10 (crossing locus of dimension >= 6, components >= 5): there closure can cut, but only matters
    at a non-symmetric jet that every computed stage admits (K72).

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
  - Explains D(1,1,0) and D(0,3,0) are multiples of D(0,0,1) (M62) [383be15b, proved] (`rounds/R9/IDEAS.md` U6). At
    stage 10 the relations give rank 14 - 9 = 5 modulo I_9 (M51's rank 5); which of CORE10's rows lie in I_9 is not
    derived from them (exact for core[13], [14], [18]: Exact identities among CORE10's stage-10 rows: row 14 = (2h0 -
    g0) times row 2 (M51) [fa116202, proved]).
  - Re-derived independently by M119 (`swarm/M119/lane/AX_COMPUTATION.md`; M119 REVIEW verdict 1). M119's closed-form
    helical vacuum field (screw axis, u = K Killing) realises the symmetric jets with s0 = 0 at every stage (M119
    REVIEW verdict 8, ACCEPTED (proved); the closed form may be new).

#### D(1,1,0) and D(0,3,0) are multiples of D(0,0,1) (M62) [383be15b]: proved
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

#### Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05]: proved
At an axis-type point of the symmetry line in normal form (k0 = 1, a0 = 0; complex (h0, g0, s0) with g0 != 0), on
every invariant stage-L jet with L >= 6: the line coordinates nr2, ni2 (the unknowns of qexp and CORE10: m(X) = 1 + p
X + (nr2 + i ni2) X^2 + ..., so U(x0) = 2 (nr2 + i ni2); M27 `theorem.md` Sec. 1, Sec. 3 Remark 3) and the second
derivatives q = d_x^2 u_z(0), r = d_x^2 u_y(0) of the witness along the symmetry line in M40's frame (M40 `theorem.md`
Sec. 0; M31's (x, y, z) is M40's (x, z, -y)) satisfy nr2 = q/2 and ni2 = -r/2.
- e78f3c05 at s0 != 0 ... ACCEPTED (exact, computer-assisted; an identity in qexp's coordinates with (h0, g0, s0) and
  every line unknown symbolic, only g0 inverted), relative to qexp's coordinates (M25's harmonic expansion and Lemma
  3, 0daabb1d) and the frame map (x, y, z)_40 = (x, -z, y)_31, whose orientation is now checked against M40's whole
  normal form. It holds for all s0, not only at s0 = 0 (M89 REVIEW, verdict 1). Stage 6 (qexp's fields fix the 2-jet
  of u). Engines: qexp and ref89 (sympy), (h0, g0, s0) symbolic; e50 at five rational points. The script is M64's
  referee's (`review/ref_u2jet_sym.py`: qexp's stage-6 fields, u = N/W to degree 2; M64 REVIEW, Independent work,
  Errors 6), read line by line and rerun with s0 = 0 and s0 symbolic (outputs identical): [x^2]u_z = nr2 and [x^2]u_y
  = -ni2 in M40's frame for all s0; the -2 s0 sits in [xy]u_x only. Independent engine (sympy, no shared code, a1 and
  p solved from the normal form): u_y + i u_z = m on l, M40's normal form entry by entry, q = 2 nr2, r = -2 ni2, all
  symbolic; two negative controls rejected (other orientation; sign in gamma_3); the full 2-jet of u equals qexp's.
  e50 exact at five rational points, four with s0 != 0. Hand derivation in the verdict. Uses: Dictionary between M31's
  line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711]. Tools: qexp; M25's line system: the part
  Theorem 1 uses (M71). Checked by: e50 [4031ca90, partial]; sympy [da8923c5, open]; M40's engine [388e24d8, open].
- At s0 = 0, with [x^2]u_y = -ni2, [xy]u_x = 2 s1 + 2 ni2, q = 2 nr2 (M40 frame): ... ACCEPTED (exact), relative to
  M63's Omega_0 formula (f306189d) and the frame map of verdict 2. ... The 2-jet dictionary: exact with h0, g0
  symbolic (`review/ref_u2jet_sym.py`, qexp's fields, u = N/W) and at rational points in e50 (`review/ref_u2jet.py`)
  (M64 REVIEW, verdict 8). Covers: s0 = 0, (h0, g0) symbolic (the input of M64 verdict 8). Stage 6 (qexp's fields).
  Engines: qexp, (h0, g0) symbolic; e50 at (3, 5, 0). Verdict 8 grades the N17 = Omega_0 identity at s0 = 0 with this
  dictionary as its input, checked by the referee in qexp and in e50; Omega_0's formula is not used by the dictionary.
  This is the case Remark C2 of the container theorem needs (container theorem, SR2). Uses: Dictionary between M31's
  line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711]. Tools: qexp. Checked by: e50 [4031ca90,
  partial].
- [CLAIM] Identifications: ACCEPTED as identifications: exact mod p on one slice in two engines, plus one slice over Q
  (M40 REVIEW, verdict 4). Covers: q = 2 nr2 on the slice (1, 6, 0) mod 32003 (M40's engine against M31's engine with
  Singular, squarefree parts of degree 338 equal, sign control fails) and r = -2 ni2 at the 55 real jets of (1, 6, 1)
  (against M32's list). Grade CLAIM: M40's referee wrote "ACCEPTED as identifications" on slice evidence (one slice
  mod p, one over Q); a slice result is CLAIM (rules/COMMON.md; `rounds/R11/RESULTS_REVIEW.md`). The whole statement
  rests on the first entry. Tools: M40's engine [open]. Checked by: qexp [8da8c3b8, proved].
- Missing: Level proved: the hand derivation in `swarm/M89/REVIEW.md` verdict 1 (M25 Lemma 3 (a)-(b) give u_c = m on l
  for every chi in qexp's coordinates; the rotation w_40 = i w_31; the witness equals N/W through degree L - 3) is the
  referee's own and ungraded; another referee's reading would give it. Nothing downstream needs it.
- Notes:
  - Scope: the two coordinates nr2, ni2 only. To identify a jet of M40's engine (q/2 = u2_200 = -e3_3 - 2hs and -r/2 =
    -e3_1 in M56's Q-model, M70 REVIEW verdict 3) with *the* CORE10 point of the same jet, its users also need that no
    other CORE10 stage-9 point over the same parameters has these (nr2, ni2): that uniqueness is their own, checked
    per point (M81 REVIEW verdicts 1-2), and that both engines describe the same jets is the tools' validity.
  - Engine comparisons through it, filed with M40's engine [388e24d8, open]: M63 v9 (536 jets at three primes), M70 v3
    (14 slices), M65 v4-5 (361 digits at y_T); M81's matches of at least 106 digits at the 1464 points of Stage 10
    excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved].
  - Exact evidence resting on it (all ACCEPTED): Stage 10 excludes the real E_T jet (M65) [13aaadad, proved], Stage 10
    excludes the 1464 certified real E_T jets over h = 1 (M81) [b439afee, proved], Stage 10 excludes the 1237
    certified real E_T jets over h = 1 (M81) [9ce2c912, superseded] (E_T jets have s != 0: the all-s0 entry), CORE10's
    and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial] (M64 v8, at s0 = 0); Remark C2 of the
    container theorem and Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R)) x {0}) [4fdfb117, proved]
    (s0 = 0 only). CLAIM entries that read M40's q, r as nr2, ni2: (AX)(ii-a) second target [dc3f3ff7, proved] (M40
    v6), (AX)(ii-a) second target fails at stage 9 (M40) [d5eeb6cf, open], (R) fails at exceptional parameters
    [c9108d5f, open] (M73).
  - The statement's "U(x0) = 2 (nr2 + i ni2)" is M27 (1.1) at a0 = 0, m(x0) = 1. Note the strain term in the third
    2-jet entry: [xy]u_x = 2 s1 + 2 ni2 - 2 s0 (M64 REVIEW, Errors 6).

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
  Engines: CORE10 (Singular normal forms) against M40's engine, through the minimal polynomial of nr2 + 7 ni2. Uses:
  Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05]. Tools: CORE10; M40's engine
  [open].
- M52 identification (Sec. 6, e10_m52_match.py). CLAIM (M63 REVIEW, verdict 10). Covers: the M52 part (nr2 N17 = const
  Omega), at (1, 6) mod 65521 and (1, 7) mod 65519, both on h0 = 1. Stage 10. Primes: 65521, 65519. Engines: M52's
  chart AN (Singular normal forms) against M40's engine at s = 0, through the minimal polynomial of nr2. Uses:
  Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05]. Tools: M52's split core;
  M40's engine [open].
- M52's N17 is M63's Omega_0: ACCEPTED (exact) (M64 REVIEW, verdict 8). Covers: the M52 part, as a polynomial
  identity: at s0 = 0, with Omega_0 written in M31's line coordinates, Omega_0 = 26880 h0 N17 / (8h0 + g0) modulo the
  stage-5 condition, for all (h0, g0) with 8h0 + g0 != 0 (N17 as in M52 REVIEW verdict 2; in chart AN's ratio form nr2
  N17 = -(8h0 + g0) Omega_0 / (26880 h0)). Stage 10. Inputs: Omega_0 = -6720 h (2 [x^2]u_y + 3 [xy]u_x - 20 h q) (M63,
  f306189d); the 2-jet dictionary at s0 = 0, [x^2]u_y = -ni2, [xy]u_x = 2 s1 + 2 ni2, q = 2 nr2 (M40 frame; the first
  and third are Identification nr2 = q/2, ni2 = -r/2 (M40's jets and the line coordinates) [e78f3c05, proved]), exact
  from qexp's fields with h0, g0 symbolic (ref_u2jet_sym.py) and checked in e50 at rational points (ref_u2jet.py);
  qexp's stage-5 condition; the algebra in sympy (ref_n17.py). Relative to the frame map M31 -> M40 of Dictionary
  between M31's line rows and the jet-side fibre columns, stages 5-11 (M64) [892a2711, proved]. Uses: Stage-10
  obstruction at invariant crossing jets: five functionals (M63) [f306189d]; Identification nr2 = q/2, ni2 = -r/2
  (M40's jets and the line coordinates) [e78f3c05]. Tools: M52's split core; qexp. Checked by: e50 [4031ca90,
  partial].
- Missing: the CORE10 part for all parameters: an exact identification of CORE10's stage-10 normal forms with M63's
  functionals under the stage-9 dictionary (three slices so far; `swarm/X54/REVIEW.md` verdict 7).
- Notes:
  - l_i, Omega: Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved]. The k-span
    of a row set depends on the generating set: CORE10 holds a fifth functional F5 + c Omega F3 other than F5, and the
    two spans together have dimension 6.
  - core[8] = c [x z^5] Phi_6 and core[5] = c [x y z^4] Phi_6 on V9; the constants as functions of the parameters, c =
    -30720 g h^4 s^3 and -24576 g h^5 s^4: CORE10's rows carry the factor g h^a s^b (M94) [9c93afb9, open]. M52's
    non-unit factor N17 (the a6v-coefficient of row c17) is Omega_0 times a factor in (h0, g0), modulo the stage-5
    condition, off 8h0 + g0 = 0 (in chart AN's rescaled form Omega_0 / nr2): the coefficient with which the level-7
    fibre direction enters the z^1 rows at s = 0 (`rounds/R9/IDEAS.md` U3; M64 REVIEW, verdict 8). M52's chart rows
    themselves are not constant combinations of the five functionals (its pivots depend on nr2, s1v).

#### CORE10's rows carry the factor g h^a s^b (M94) [9c93afb9]: open
On CORE10's stage-9 cover over (h0, g0, s0) with h0 g0 s0 != 0, with M63's functionals F_i = l_i(Phi_6) at the
identified invariant stage-9 jets (CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52, partial]) and
(h, g, s) = (h0, g0, s0): core[8] = -30720 g h^4 s^3 F1, core[5] = -24576 g h^5 s^4 F2, core[9] = -12288 g h^5 s^4 (F3
- 10 F1) and core[6] = -49152 g h^6 s^5 (F4 - 2 F2) + c(h, g, s) F3 for a function c of the parameters alone.
- CORE10's rows are g x monomial x jet functionals ... CLAIM (exact mod p at three parameter points, two engines) (M94
  REVIEW, verdict 10). Covers: the parameter points (3, 5, 7) mod 65521, (2, -3, 5) mod 65519, (61513, 34525, 11447)
  mod 65497. Stage 10. Primes: 65521, 65519, 65497. Engines: CORE10 (Singular normal forms) against M40's engine,
  through M63's identification on the whole fibre. M63's logs express F1..F4 in core[5, 6, 8, 9] on the 536-point
  fibre at each point; the referee inverted them and fitted, for every coefficient, one monomial g^c h^a s^b (c <= 2,
  a, b <= 12) with one rational constant common to the three points (CRT, rational reconstruction). core[6]'s
  coefficient of F3 is no single monomial. core[17] (F5 + const Omega F3) was not examined. Uses: CORE10's and M52's
  stage-10 rows as jet functionals (M63) [c6e4bc52]. Tools: CORE10; M40's engine [open].
- [CLAIM] CORE10's rows are g x monomial x jet functionals ... The lane has a numerical fit (M94 REVIEW, verdict 10).
  Covers: core[8], core[5] (|core/F| to 0.006 in log10) on 30 arb points of five E_T(R) half-arcs near g = 0. Stage
  10. Engines: M94's jetF.py (F_i from the Taylor jet in JetSys(9), arb midpoints) against M81's c10.py (CORE10's
  rows). Uses: CORE10's and M52's stage-10 rows as jet functionals (M63) [c6e4bc52]. Tools: CORE10.
- Notes: So M81's normalised rows N = |row| / f_abs are small near g, h, s = 0 by this factor (f_abs does not carry
  it); in the jet normalisation F1..F4 stay finite at the wall g = 0 (E_T(R) at the wall g = 0: two kinds of ends
  (M94) [b5b9aa4b, open]). Use F_j = row_j / (g h^a s^b) (or M63's F_i) for any bound or statistic (K91).

#### Exact identities among CORE10's stage-10 rows: row 14 = (2h0 - g0) times row 2 (M51) [fa116202]: proved
Among CORE10's polynomials over Z[h0, g0, s0], without localisation: core[14] = (2h0 - g0) core[2]; core[0] - core[13]
= -4 s0 (2 nr2 - h0^2 + h0 g0 + 4 h0 s0) core[2]; core[18] = core[4] + 16 h0^2 g0 s0 core[3]. So core[13], core[14]
and core[18] lie in the stage-9 ideal I_9 (stage10[0..4] = the stage-9 core), and "stage 9 + core[14]" is a curve, not
a finite control.
- Exact identities over Z. ACCEPTED (re-derived with my own loader and flint, in 3 s). core[14] = (2h0 - g0) core[2].
  core[0] - core[13] = -4 s0 (2 nr2 - h0^2 + h0 g0 + 4 h0 s0) core[2]. core[18] = core[4] + 16 h0^2 g0 s0 core[3]. ...
  So 13, 14 and 18 lie in I_9 over Z[h0, g0, s0] without localisation (M51 REVIEW, verdict 4). Tools: CORE10.
- Notes: Rank of the 14 stage-10 rows modulo I_9: 5 at random parameter points (CLAIM, M51 v5; with M64's syzygy, M64
  REVIEW verdict 5).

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
- Notes:
  - Closes the K45 quantifier gap of M40 REVIEW verdict 3 for Pi and (R_A) on h g s != 0 (not at h = 0: M40's model on
    the guard plane h = 0 (M70) [841e645a, proved]). The five free directions are M63's (Fibre directions are
    triangular in the z-exponent, stages 9-11 (M63) [584ee5f0, proved]).
  - The reason for the constancy (M96): a move in the free family changes every column of M by a vector of Z =
    span(e_500, e_320, e_140, e_311 - e_131), which C contains when s != 0 (Odd system at invariant stage-9 jets:
    level-8 block, free family through Z (M96) [75e0c575, proved]).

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
    in 23 unknowns): (AX)(i) on the guard locus h0 = 0 [344bb284, partial].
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

#### Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68) [13abce5a]: partial
The stage-9 cover of (AX)(i) (invariant stage-9 jets over (h0, g0, s0) with h0 g0 s0 != 0, given by CORE10's
core[0..4], generically finite of degree 536) has monodromy group S_536 over Q(h0, g0, s0), and its geometric
monodromy group is S_536 as well: the cover is geometrically irreducible and primitive, with no intermediate cover, no
rational sheet and no deck transformation.
- Monodromy of the stage-9 cover is S_536, arithmetic and geometric (T1). ... Accepted in outline (exact mod p, two
  engines at the deciding elements) (M68 REVIEW, verdict 1). Covers: the group given the degree: S_536, arithmetic and
  geometric, if the generic fibre has at most 536 points (the specialisation step presupposes it: X54 REVIEW verdict
  2). Primes: 65521, 65519, 32003 (referee), 1009, 47, 43; M40's model mod 53. Engines: CORE10 with msolve -P 1 (all
  points); Singular std + characteristic polynomial (deciding elements). Frobenius cycle types at about 200 F_p-points
  per prime (reduced fibres, squarefree eliminant of a fixed linear form): transitive by subset sums, a prime cycle in
  (268, 533] (Jordan), both signs at each prime (so the geometric group is not in A_536). The group mod p is a
  subgroup of the group over Q: the sound direction. Missing for ACCEPTED: the specialisation step written out with
  its hypotheses (verdict 1). Tools: CORE10. Checked by: Singular [8940ea6a, open]; M40's engine [388e24d8, open].
- [exact] The gap is real. ACCEPTED. The argument given the bound: ACCEPTED (proved) (X54 REVIEW, verdict 2). Covers:
  the generic degree is at least 536, and the conclusion holds if it is at most 536: Frobenius elements of M68's
  reduced fibres lie in the group over Q(h0, g0, s0) by Hensel lifting over the power series ring in three variables
  over the Witt vectors W (X54 gaps.md Sec. 1). Primes: 65521, 43 (deciding elements on two engines); 65519, 32003,
  1009, 47 (msolve). Engines: CORE10's integer rows; msolve -P 1; Singular std + characteristic polynomial at the
  deciding elements. Read line by line: an etale residue fibre (length 536, squarefree eliminant) has invertible
  square Jacobian; lifts exist (Stacks 0H74 with Stacks 0ALJ) and are unique; the coefficient Frobenius fixes Q(h0,
  g0, s0) and permutes the lifts as the residues. The geometric group: the constants of the power series fraction
  field are Frac(W), so a constant sign field gives one sign per prime, against both signs at each prime. Lower bound
  for any finite exact fibre: Stacks 00R4, Stacks 02LP. The degree 536 itself is CLAIM (slices mod p; generic degree
  535 over F_29(h0, g0, s0) and F_41(h0, g0, s0), M67). Tools: CORE10. Checked by: Singular [8940ea6a, open]; M40's
  engine [388e24d8, open].
- [CLAIM] The stage-9 point count is 536 at (2,5,3), (3,-7,5), (-2,3,7) mod 32003 and mod 65521, and over Q at
  (2,5,3), by two engines independent of CORE10 (M119 REVIEW, Relation to the graph). Covers: fibre counts at three
  parameter points (like every specialisation, a lower-bound type check of the degree 536, not the generic upper
  bound). Stage 9. Primes: 32003, 65521; Q at (2, 5, 3). Engines: M119's residuals; the M119 referee's direct T/D
  engine (equal stage-9 spans); Singular, wp(4,3,2,2,1). 535 at (1, 1, 1), on h0 = s0: consistent with the escape of a
  stage-9 branch there (M46 Prop. 5, 322e3b60). Also checks statements/AX.dictionary.md against CORE10 by counts.
  Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators). Checked by: M119's referee's direct T/D
  engine (direct_engine.py) [5ce237b1, open].
- Missing: the generic degree upper bound: at most 536 points of the generic fibre over the algebraic closure of Q(h0,
  g0, s0). M31's 142 slices (mod 65521), the fibres mod p and every other specialisation give only >= 536 (X54 REVIEW
  verdict 2; routes: R11 I114).
- Notes: Consequence for briefs, given the degree 536 (CLAIM; `missing`): (i) cannot be split by sheets, blocks or
  intermediate covers; any statement about "which sheets" is symmetric in all 536. By Chebotarev an F_p-point carries
  an F_p-rational stage-9 jet with probability about 1 - 1/e (K54). The cover's escape locus is a cone of degree about
  184 on a line plus a branch locus (CLAIM, census level; `swarm/M68/REVIEW.md` verdicts 2-5); the odd degeneracy H is
  not in its ramification locus (verdict 6). The degree premise: no slice, prime or line can give the upper bound;
  M43's (b9) at p0 with an exact count there, or a Groebner witness over Q(h0, g0, s0), can (R11 I114;
  `swarm/X54/REVIEW.md` verdict 2).

#### Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39]: proved
In M40's stage-9 model of invariant crossing jets over (h, g, s) (M56's Q-model, the free coordinates e7_4, e8_0,
e8_2, e8_5, e8_6 set to 0) every one of the 28 even conditions is affine in the 14 coordinates y_hi of levels 6-8: F =
F_0(y_lo; h, g, s) + A(y_lo; h, g, s) y_hi, with y_lo the 14 coordinates of levels 3-5. (a) For n = 4, 5, 6 the
coordinate E_n = e5_1, e6_2, e7_1 enters no condition of stage < n + 3, and of the conditions of stage n + 3 only the
rows x^(n-2) y and x^(n-2) z, linearly, with the coefficients n (n-1) (-4 e3_3 + 2 h g - 2 h^2) and n (n-1) g. (b) At
g = 0, for all (y_lo, h, s): A k0 = 0 with k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3, and A k1 = kappa_6 e_(9,(4,0,1)) with k1
= e6_2 - (5/2) (2 e3_3 + h^2) e7_2 + c e8_3 + (5/2) (2 e3_3 + h^2)^2 e8_4 (c a polynomial in y_lo, h, s) and kappa_6 =
-120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)). (c) rank A = 14 at a generic point with g != 0, and rank A = 13
at a generic point of g = 0.
- Fact 1 ... ACCEPTED (exact, relative to M56's Q-model) (verdict 1); Fact 2, the shear rows ... ACCEPTED (exact,
  relative to M56's Q-model) (verdict 2); Fact 3 ... Now ACCEPTED as an identity (exact, relative to M56's Q-model),
  in a sharper form (verdict 4) (M94 REVIEW). Stage 9. Engines: M56's Q-model read by M94's sbrows.py, sbchain.py and
  the referee's own reader (ref_sbchain.py); sympy over Q(y_lo, h, s) for k1, kappa_6 and kappa_6 A(g) k(g) = O(g^2)
  (ref_kappa6.py, ref_kg.py). (a) is read off the Q-model's rows (the coefficients are 12, 20, 30 times -4 e3_3 + 2hg
  - 2h^2 and g); e5_1, e6_2, e7_1 are also the only coordinates whose pivot in M70's back-substitution contains g (g,
  g^2, g^3). (b) is a polynomial identity: at g = 0 the e7_1 column is supported on row (9,(4,1,0)), the e8_3 column
  is the constant -20 on that row at every g; k1 is solved and checked over Q(y_lo, h, s). (c): rank at six random
  rational points (13 at g = 0, 14 at g != 0) with the identity of (b). Further identity: kappa_6 A(g) k(g) = O(g^2)
  for k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 (exact). Readings: -4 e3_3 + 2hg - 2h^2 = F_yy(0) = d_y^2 |B|^2(0)
  (twice M63's Lq) and g = d_y d_z |B|^2(0) + 2h, from the Taylor jet of M40's map X0 at random jets (numerical to
  1e-59; the hand derivation d(u.grad F) = x^n (F_yy(0) y + g z) for the shear x^n e_y with its compensation, accepted
  in outline, verdict 3). kappa_6 = 30 g'(x0) = 15 d_x W(0) at g = 0: numerical in verdict 4 (ratio 30 to 1e-33 at
  five random rational jets), exact over Q (X44's simple_zero.py and a second route by the referee of M106;
  swarm/M106/REVIEW.md verdict 10, see the body), so kappa_6 != 0 is exactly M34's simple-zero condition. Tools: M40's
  engine [open].
- Notes:
  - The g-edge of the stage-9 cover: Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0
    (M94, X52) [ec538089, proved]. M63's SB column one stage up (Fibre directions are triangular in the z-exponent,
    stages 9-11 (M63) [584ee5f0, proved], -336 g x^5 z for s(x^8)) is the same column. kappa_6 = 30 g'(x0) exactly
    over Q (ACCEPTED, `swarm/M106/REVIEW.md` verdict 10). Two routes give the same polynomial g'(x0) = d_x W(0)/2 = -4
    (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) at g = 0, all kernel coordinates free: X44's witness equations
    through level 4 solved over Q with JetSys, identified with M40's map at two primes
    (`rounds/R11/strategy/simple_zero.py`, `simple_zero.txt`); and M65's Q-lift of M40's map with W in full 3D
    arithmetic, which also gives W(0) = 2 g (`swarm/M106/review/ref_g1_x0q.py`, `ref_g1_x0q.txt`).
  - Test A in a second, coordinate-free engine (X45) (M103's definition engine: 12 unit pivots, residual 15 W_x times
    rank 1); the 12-minor 28278471496166277120000 h^3 s^3 and the divided 14-row minor (columns A_s, e_401, D = (A k1
    - kappa_6 e_401)/g) 1696708289769976627200000 h^3 s^3 at g = 0, both exact (Bareiss) with prime factors <= 7; k1's
    e8_3 entry over Q: 9h^4 + 24 e3_3 h^2 + 12 e3_3^2 + 36 e3_0 (h - s) + 6 e3_2 h - 5h^2/2 - 6 e4_4
    (`swarm/X45/rank.txt`, `rank_intrinsic.txt`, `review/ref_u35_rows.txt`; X45 REVIEW verdict 2).

#### Odd system at invariant stage-9 jets: level-8 block, free family through Z (M96) [75e0c575]: proved
In M40's model (M56's Q-model), let M = [C | c_P | c_u] be the linearised odd system at an invariant jet over (h, g,
s): the 28 odd conditions of stages 4-9 against the 30 odd kernel coordinates of levels 3-8, P and u11; the stage-9
rows are labelled abc by their monomial x^a y^b z^c. (T1) The six level-8 columns vanish outside the rows 500, 320,
140, are constant there and have rank 3 on them. (T2) The column o7_0 is 960 s (e_311 - e_131) plus entries on the
rows 500, 320, 140. (T3) M is affine in the 13 even coordinates of levels 7, 8, with derivatives free of jet
coordinates, and for h g s != 0 every column of M changes along the free family of invariant stage-9 jets with fixed
levels <= 6 by a vector of Z = span(e_500, e_320, e_140, e_311 - e_131). Hence for h g s != 0 the space Z lies in the
column space of C at every jet, and the column space of C, its left kernel K and kappa^T M for kappa in K are the same
at every point of a free family.
- Lemma 1 (T1)-(T3), (F): ACCEPTED (exact; two engines) (M96 REVIEW, verdict 1); Lemma 2: ACCEPTED (proved; it rests
  on Lemma 1's exact identities, so its level is exact) (verdict 2). Stage 9. Engines: M56's Q-model of M40's engine
  (q2_exact.py); the referee's engine from the definitions (python-flint). (T1)-(T3), (F) are polynomial identities in
  all 33 even kernel coordinates and h, g, s on the Q-model. The referee's engine (h, g, s and the 3-jet symbolic; a
  background with P, u11 and the odd level-3 kernel to first order) gives the coordinate-free content and M40's
  numbers after M40's column scalings: the odd level-8 kernel elements map onto x^5, x^3y^2, xy^4 (H1 at n = 8); g(Re
  zeta^7) -> -6720 s (x^3yz - xy^3z) = -7 x o7_0; along X7 = (2h+s) g(Im zeta^7) - s s(Re zeta^7) = -d7 the z-type
  rows change only in the columns P, u11 on rows 311 = -131 (13440 s, 13440 h); of the even level-8 directions only
  kk(Re zeta^7) (= e8_6) moves M, on z-free rows. Lemma 2 also uses the level-7 part of the free family being a
  multiple of d7 (176699ef). Uses: Even core EC9 and K45 for Pi (M70) [176699ef]; Fibre directions are triangular in
  the z-exponent, stages 9-11 (M63) [584ee5f0]. Tools: M40's engine [open]. Checked by: python-flint [e6534b44, open].
- Notes:
  - The odd analogue of Invariant stage 10 is the re-centring condition (M63) [d23b8cb5, proved] (a): the top odd
    level meets only the z-free rows of stage 9. It is why F5 never enters the re-centring identity (Stratified Cramer
    rule at invariant stage-9 jets (M96) [6cde18ab, proved]) and the reason for the constancy of Pi on the free family
    that Even core EC9 and K45 for Pi (M70) [176699ef, proved] proved by elimination (K45).
  - At s = 0 the 960 s of (T2) vanishes, but Z stays in col C where h != 0: o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 carries
    -1920 h (e_311 - e_131), and the family's level-7 part is e7_0, so Pi is constant on the s = 0 families where h g
    != 0 (Odd system and Cramer rule on the face s = 0 (M101) [634ee970, proved]; R11 I87's mechanism does not exist).
  - At g = 0 the family has six members: its level-7 parts are span(d7, e7_1) where h s != 0, and the extra direction
    k0 moves M only on row 500 (dM/de7_1, every g), so Lemma 2 holds where h s != 0 (two engines; M103 REVIEW verdict
    1; Cramer rule on the wall g = 0; Z_0 lies in V cup P (M103) [53994033, proved]).

#### Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab]: proved
Let y be an invariant stage-9 jet at the crossing over (h, g, s) with h g s != 0, M(y) = [C | c_P | c_u] M40's
linearised odd system, K(y) the left kernel of C(y), v(y) = (q + 4hs, -q + (g - 4h)s), and F_i = l_i(Phi_6), i = 1..4,
M63's constant-coefficient stage-10 functions (Stage-10 obstruction at invariant crossing jets: five functionals (M63)
[f306189d, proved]); stage-9 rows are labelled abc by their monomial x^a y^b z^c. Every kappa in K(y) has kappa_500 =
kappa_320 = kappa_140 = 0, kappa_311 = kappa_131, kappa_302 = 3 kappa_122 - 8 (h + 2s) kappa_311 and (kappa.c_P)(q +
4hs) + (kappa.c_u)(-q + (g - 4h)s) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4; F5 does not
occur. Where rank C(y) = 26 this is S v = L F, with S the 2 x 2 Schur complement of M on (P, u11) and L = (5
kappa_104, 4 kappa_113, 3 kappa_122, 2 kappa_311) over a basis of K(y): off H (rank S = 2) v = S^-1 L F; on H (rank S
= 1) one combination mu.F of F1..F4 vanishes and M40's (R_A) function is another one up to a non-zero factor; on E_T
(S v = 0) L F = 0.
- Theorem 1: ACCEPTED (proved; computer-assisted through Lemma 1, so exact as a level) (M96 REVIEW, verdict 3);
  Corollary 2: ACCEPTED (proved, level exact as for Theorem 1), given rank C = 26 (verdict 4). Stage 10. Proof
  (`swarm/M96/theorem.md` Sec. 3-4): apply kappa^T to the re-centring identity M(y~) xi(y~) = R Phi_6(y~) at every
  point y~ of the free family times the level-9 coordinates; kappa^T M is constant there (Lemma 2), so kappa^T R kills
  the stage-10 matrix A and lies in span(l1..l5); its [x^3y^2z] coefficient kappa_320 is 0, so l5 drops out. Needs no
  rank assumption and no inverse of M; the 2 x 2 form needs rank C = 26 (<= 26 proved, = 26 observed). (xi_P, xi_u11)
  = v(y) is M40 Lemma 1 (M40 REVIEW verdict 1, ACCEPTED). Over characteristic 0; the proof's own constants are units
  mod p >= 11 (the tests' primes). Uses: Odd system at invariant stage-9 jets: level-8 block, free family through Z
  (M96) [75e0c575]; Invariant stage 10 is the re-centring condition (M63) [d23b8cb5]; Stage-10 obstruction at
  invariant crossing jets: five functionals (M63) [f306189d]; Re-centring mechanism (M40 Theorem 2) [ae63ff29]; Even
  core EC9 and K45 for Pi (M70) [176699ef]; Fibre directions are triangular in the z-exponent, stages 9-11 (M63)
  [584ee5f0].
- Tests at points ... CLAIM (exact mod p, M40's engine), now consistent with the proof (M96 REVIEW, verdict 7).
  Covers: the identity, kappa on Z, kappa_302, and K, S, rank M at a random family point: at all 4288 jets of 8 slices
  (7 primes; the E_T slices (23, 26, 11) mod 43, (1, 3, 39) mod 53) and at the orbits of degree <= 2 of 190 line-scan
  slices mod 11, 13 (381 jets; 19 orbits on H, one in E_T: (6, 3, 1) mod 11); the referee's own code at 23 rational
  orbits of 14 slices (p = 11, 13, 17, 43, 53, 65519, 65521), with (RC) solved and three E_T and seven H jets. Stage
  10. Primes: 11, 13, 17, 43, 53, 32003, 65497, 65519, 65521, 1000003. Engines: M40's engine (m63lib.Slice). Tools:
  M40's engine [open].
- Notes:
  - The algebraic form of Re-centring mechanism (M40 Theorem 2) [ae63ff29, proved] at h g s != 0: the stage-10
    obstruction moved to the stage-9 rows is the velocity of (P, u11) modulo what the odd kernel coordinates absorb,
    and its class depends on F1..F4 only. Consequence: Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96)
    [2755f7f2, proved].
  - On s = 0 (h g != 0) the same identity holds with v = q (1, -1), and where Omega_0 != 0 with kappa_311 = 0 and
    kappa_302 = 3 kappa_122, so F4 and F5 drop out: q S (1, -1)^T = L' (F1, F2, F3)^T (Odd system and Cramer rule on
    the face s = 0 (M101) [634ee970, proved]).
  - On H off E_T: 17 rational points mod 11, 13 (mu.F = 0, sigma != 0), the first exact points of H off E_T; at the
    new E_T jet (6, 3, 1) mod 11 F4 = 0 (CLAIM; `swarm/M96/result.md` Sec. 2, 4).
  - On g = 0 (h s != 0) the same identity holds with v = w (1, -1), w = q + 4hs, by the same proof; F4 stays: Cramer
    rule on the wall g = 0; Z_0 lies in V cup P (M103) [53994033, proved].
  - Basis-free form on all three strata: Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image ker(Q_9
    -> coker C_8) (X52) [684e7444, proved]. The identity is lambda(o) = S v for the map lambda: coker A -> coker C
    induced by R; its linear algebra is standard (map induced on cokernels, snake lemma: Stacks 07JW), the jet
    identities are M96's. rank L = dim coker C - dim coker C_8, so where rank C = 26, rank L = 2 iff C_8 (the rows of
    stages 4-8) is onto (observed at 8 orbits, `swarm/X52/review/ref_transfer_rank.txt`; X52 REVIEW verdict 1).

#### Odd system and Cramer rule on the face s = 0 (M101) [634ee970]: proved
In M40's model (M56's Q-model), let y be an invariant stage-9 jet at the crossing over (h, g, 0) with h g != 0, and
let M = [C | c_P | c_u], its left kernel K(y) of C, Z, the stage-9 row labels abc, q = q(y) and F1..F4 be as in Odd
system at invariant stage-9 jets: level-8 block, free family through Z (M96) [75e0c575, proved] and Stratified Cramer
rule at invariant stage-9 jets (M96) [6cde18ab, proved] (at s = 0, v(y) = q (1, -1)); G := [x^3 z^3] (Phi_6) and G0 :=
e3_1 - 3 e3_2 + 20 h e3_3 = Omega_0 / (-13440 h) (Omega_0 as in Stage-10 obstruction at invariant crossing jets: five
functionals (M63) [f306189d, proved]). (a) The odd level-7 columns satisfy o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 = -1920 h
(e_311 - e_131) plus entries on the rows 500, 320, 140, and the level-7 part of every direction of the free family is
a multiple of e7_0; hence Z lies in the column space of C, and the column space of C, K(y), kappa^T M for kappa in
K(y) and Pi(y) are the same at every point of the free family. (b) Every kappa in K(y) has kappa_500 = kappa_320 =
kappa_140 = 0, kappa_311 = kappa_131 and q (kappa.c_P - kappa.c_u) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3
+ 2 kappa_311 F4 + 3 (kappa_302 - 3 kappa_122 + 8 h kappa_311) G. (c) If G0(y) != 0, moreover kappa_311 = kappa_131 =
0 and kappa_302 = 3 kappa_122 for every kappa in K(y), so q S (1, -1)^T = L' (F1, F2, F3)^T with S = [kappa.c_P,
kappa.c_u] and L' = [5 kappa_104, 4 kappa_113, 3 kappa_122] over a basis of K(y): F4 and F5 do not occur. If in
addition q(y) != 0 and F1 = F2 = F3 = 0 at y, then (1, -1) lies in Pi(y), i.e. y lies in E_A.
- column identity at s = 0: ACCEPTED (exact; two engines) (M101 REVIEW, verdict 1); Lemma 2 at s = 0, Pi constant on
  the free family: ACCEPTED (exact) (verdict 2); general s = 0 identity: ACCEPTED (proved; exact as a level) (verdict
  3); span facts: ACCEPTED (exact; two engines, the second at sample jets) (verdict 4); reduced Cramer rule and
  corollary: ACCEPTED (exact) (verdict 5); G0 = Omega_0 / (-13440 h): ACCEPTED (exact, by hand) (verdict 6). Stage 9
  (the identity: stage 10). Engines: M56's Q-model of M40's engine (sympy; python-flint Bareiss over Z[e3_*, e4_*, h,
  g]); the M96 referee's engine from the definitions (python-flint), at symbolic and at random rational jets. (a): the
  combination is, mod the z-free rows, -(1/7) s(Im zeta^7) (second engine: 6720 (2h + s) (x^3yz - xy^3z), zero stage-8
  column); the family's level-7 part is e7_0 by the stage-8 and stage-9 even rows (exact on the Q-model, pivots 30 g,
  2880 h; also M63 REVIEW verdict 6), and at s = 0 dM/de7_0 = D/(2h) lies in Z ((T3)). (b): kappa^T applied to (RC) at
  y itself; needs only (T1) and Z in col C (h != 0). (c): the span facts (e_311, e_131, e_302 - 3 e_122 in the span of
  the odd columns of levels 6-8) hold identically off h G0 = 0 (maximal minors c h^4 e3_3 G0, c h^5 G0); at s != 0
  e_311 and e_302 - 3 e_122 are not in it. G0 = Omega_0 / (-13440 h) from M63's Omega_0 formula and the Q-model's
  [x^2]u_y = e3_1, [xy]u_x = -2 e3_2, q = -2 e3_3 at s = 0. Uses: Odd system at invariant stage-9 jets: level-8 block,
  free family through Z (M96) [75e0c575]; Invariant stage 10 is the re-centring condition (M63) [d23b8cb5];
  Re-centring mechanism (M40 Theorem 2) [ae63ff29]; Stage-10 obstruction at invariant crossing jets: five functionals
  (M63) [f306189d]. Tools: M40's engine [open].
- Point tests ... CLAIM, consistent with verdicts 1-5 (M101 REVIEW, verdict 7). Covers: rank C = 26, dim K = 2 and
  rank L' = 2 (observed only), and the identities at points: 2703 jets of 8 slices (h, g, 0) mod 53, 65519, 65521 (the
  check, all Galois orbits; 3 jets on H, none in E_A); 11 rational orbits of 5 slices mod 53, 17, 65519 with the
  referee's own code (2 on H). Stage 10. Primes: 17, 53, 65519, 65521. Engines: M40's engine (m63lib.Slice, chart A).
  Tools: M40's engine [open].
- Notes:
  - Z stays in col C at s = 0 and the free level-7 coordinate is no unknown of the Cramer rule (R11 I87 expected
    both). It closes K45's open item at s = 0 for h g != 0 (h = 0: K45's sixth direction e7_5).
  - Use for the (ii-a) first target: F1 = F2 = F3 = 0 with q != 0 forces E_A, and where Omega_0 != 0 and rank L' = 2
    the first target over E_A is three functions (the coordinate of (F1, F2, F3) on ker L', F4, G; M101 REVIEW verdict
    9, outline). It lists no point of E_A (K88): see Theorem 1, restricted container form: pi(E_T(R)) cup (pi(E_A(R))
    x {0}) [4fdfb117, proved].
  - Not covered: G0 = 0 (rank C = 25 at random jets there, CLAIM, verdict 8), h = 0, g = 0; no test at an E_A jet.

#### On s = 0 the free set of M56's Q-model is {e7_0, e8_0, e8_2, e8_5, e8_6} (M92) [00532e3d]: open
On the face s = 0 of M40's stage-9 model (M56's lift to Q), the 28 x 28 even Jacobian in M56's non-free coordinates
has rank 27 (rank 28 off s = 0), while in the s = 0 coordinates it has rank 28 on and off s = 0: the free set at s = 0
is {e7_0, e8_0, e8_2, e8_5, e8_6}, not {e7_4, e8_0, e8_2, e8_5, e8_6}. Every model that holds e7_4 = 0 is singular on
s = 0 and ill-conditioned near it.
- The formulation trap at s = 0. CLAIM (exact mod p at random points, two engines) for the Jacobian; ... the 28 x 28
  even Jacobian in M56's non-free coordinates has rank 27 mod 2^31 - 1 at three random points of s = 0 and rank 28 off
  it; in the s = 0 coordinates rank 28 on both ... Consequence: any engine that holds e7_4 = 0 (M56's Q-model as M65's
  'ET', M79's evaluators and M56's tracker use it; M70's cores, already stated on h g s != 0 only) is singular on s =
  0 and ill-conditioned near it (M92 REVIEW, verdict 4). Covers: random points of s = 0, mod 2^31 - 1. Float SVD
  agrees (the check). The kernel form's condition grows like s^-4 where q != 0. It does not touch results at s != 0,
  nor M40's census at s = 0 (M40's engine reduces at s = 0 itself). Pi's independence of the free values at s = 0
  stays open (one prime, three F_53 jets; same verdict). Tools: M40's engine [open].
- Notes: Method for a new guard locus (old K45): re-check the free family, M's derivative along each new direction and
  the left kernel on the locus. At s = 0 Pi is constant on the free family where h g != 0 (Odd system and Cramer rule
  on the face s = 0 (M101) [634ee970, proved]); the certified real E_A jet uses the s = 0 free set (E_A(R) meets
  D_ell,0: a certified real E_A jet, end of a real arc of E_T(R) (M92) [5b284e96, proved]); ends of E_T(R) there: E_T
  arcs end regularly at E_A where q != 0: nothing escapes there (M101 reading of M92) [573bc8d2, open].

#### Cramer rule on the wall g = 0; Z_0 lies in V cup P (M103) [53994033]: proved
In M40's model (M56's Q-model), let y be an invariant stage-9 jet at the crossing over (h, 0, s) with h s != 0 (an
(AX0) stage-9 jet; no condition on kappa_6), and let M = [C | c_P | c_u], the left kernel K(y) of C, the stage-9 row
labels abc, Z, Pi(y), S, L and F1..F4 be as in Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab,
proved]; at g = 0, v(y) = w (1, -1) with w := q + 4hs = -2 e3_3. (a) The free family of invariant stage-9 jets with
the levels <= 6 of y has dimension 6: its level-7 parts are span(d7, e7_1), and the direction k0 = e7_1 - (6 e3_3 + 3
h^2) e8_3 of Shear chain of M40's stage-9 model at g = 0 (M94) [68342c39, proved] moves M only on the row 500; hence Z
lies in the column space of C, and K(y), kappa^T M for kappa in K(y) and Pi(y) are the same at every point of the
family. (b) The linear functionals on the six stage-10 rows with z-exponent >= 2 that vanish on the stage-10 matrix A
of Stage-10 obstruction at invariant crossing jets: five functionals (M63) [f306189d, proved] are exactly span(l1, l2,
l3, l4). (c) Every kappa in K(y) has kappa_500 = kappa_320 = kappa_140 = 0, kappa_311 = kappa_131, kappa_302 = 3
kappa_122 - 8 (h + 2s) kappa_311 and w (kappa.c_P - kappa.c_u) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2
kappa_311 F4; where rank C = 26 this is w S (1, -1)^T = L F. (d) Hence F1 = F2 = F3 = F4 = 0 at y forces w = 0 or (1,
-1) in Pi(y): the common zeros of F1..F4 on the (AX0) stage-9 jets (the set Z_0 that Z_0: F1..F4 have no common zero
on (AX0)'s stage-9 jets with h s kappa_6 != 0 (M97) [98b7cf3a, open] claims empty) lie in V cup P, V = {e3_3 = 0}, P =
{(1, -1) in Pi}.
- Lemma 2 at g = 0: ACCEPTED (exact; two engines) (M103 REVIEW, verdict 1); the z-exponent >= 2 step at g = 0:
  ACCEPTED (exact over Q; an engine independent of M40's) (verdict 2); Theorem 1 on the wall g = 0, and the
  localisation: ACCEPTED (proved; exact as a level, computer-assisted as M96's Theorem 1) (verdict 3). Stage 9 (the
  identity: stage 10). Engines: M56's Q-model of M40's engine (sympy); the M63 referee's and the M96 referee's engines
  from the definitions (python-flint), with the 2-jet put on g = 0 and the 3-jet, 4-jet symbolic. M96's proof of
  6cde18ab with three inputs re-checked at g = 0. (RC): d23b8cb5 (b) and M40 Lemma 1 have no hypothesis on g. (a) On
  the Q-model (prior/g0_columns.py): dM/de7_1 is supported on row 500 at every g, dM/de8_k = 0 for k != 6, and the
  level-7 parts are span(d7, e7_1) with maximal minors c h s. Coordinate-free (ref_g0_cge2.py (F7), (F8)): span(X7,
  s(x^7)), minors 256, 15, -4838400 h s. Second engine (ref_g0_dM.py): s(x^7) moves M on row 500 only, and -(1/7) of
  it is dM/de7_1. (b) ref_g0_cge2.py (A): l1..l4 kill the stage-10 columns of G, SH, SB, K, X0, K0 identically in (h,
  s, 3-jet, 4-jet); rank 2 on the six rows, minor 15052800 h^2 s. w = -2 e3_3 is 176699ef's q = -2 e3_3 - 4hs. Uses:
  Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab]; Odd system at invariant stage-9 jets: level-8
  block, free family through Z (M96) [75e0c575]; Invariant stage 10 is the re-centring condition (M63) [d23b8cb5];
  Re-centring mechanism (M40 Theorem 2) [ae63ff29]; Stage-10 obstruction at invariant crossing jets: five functionals
  (M63) [f306189d]; Fibre directions are triangular in the z-exponent, stages 9-11 (M63) [584ee5f0]; Shear chain of
  M40's stage-9 model at g = 0 (M94) [68342c39]; Even core EC9 and K45 for Pi (M70) [176699ef]. Tools: M40's engine
  [open].
- Point tests ... CLAIM (exact mod p, one jet engine), consistent with verdicts 1-3 (M103 REVIEW, verdict 4). Covers:
  rank C = 26, rank M = 28, rank S = rank L = 2 (observed only) and the identities at points: 25 rational orbits (the
  check; M48's census hits mod 101, 103, two jets mod 65521, six points of V mod 103, 109), 8 of them rerun with the
  referee's own code; at V's points L F = 0 with F1..F4 != 0; (1, -1) in Pi at none. Stage 10. Primes: 101, 103, 109,
  65521. Engines: M40's engine (m63lib, a kappa_6-guarded slice at (h, 0, s)). Tools: M40's engine [open].
- Notes:
  - Answers R11 I85: M96's identity holds on g = 0 with the same proof. F5 is absent; F4 stays (kappa_311 != 0 at
    every tested orbit). Unlike the face s = 0 (Odd system and Cramer rule on the face s = 0 (M101) [634ee970,
    proved]), nothing drops out.
  - The left kernel of A at g = 0 is span(l1..l5) where h s kappa_6 != 0. k0's column takes [x^5 z] with (7/5)
    kappa_6, so e_[x^5 z] joins the left kernel only at kappa_6 = 0 (M103 REVIEW verdict 5, exact).
  - V: points with h in F_p only mod 103 (28:76, 75:27) and 109 (8:30, 11:41, 98:68, 101:79) among p = 101..131, with
    F1..F4 != 0 at all six. V is finite: CLAIM (census). P: no tested orbit; expected empty (heuristic).
  - On V cup P, Z_0 is two conditions on a finite set: the reason the `[1]` was to be expected (heuristic, not a
    proof). The characteristic-0 route through V and P: `rounds/R11/IDEAS.md` I92.
  - It does not explain U37; the class-1 ends are read in E_T(R) at the wall g = 0: two kinds of ends (M94) [b5b9aa4b,
    open].

#### Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image ker(Q_9 -> coker C_8) (X52) [684e7444]: proved
Let y be an invariant stage-9 jet at the crossing over (h, g, s) with h g s != 0, or s = 0 and h g != 0, or g = 0 and
h s != 0. Let M(y) = [C | c_P | c_u] be M40's linearised odd system on the 28 odd rows of stages 4-9, Q(y) = coker
C(y), p the quotient map, S = p [c_P | c_u] and v(y) the velocity of (P, u11) (M40 Lemma 1); let A be the matrix of
the 12 even stage-10 rows on the free family of invariant stage-9 jets with the levels <= 6 of y times the level-9
coordinates, D = coker A and o = [Phi_6(y)] in D the stage-10 obstruction; and let R send the stage-10 row x^a y^b z^c
to c times the stage-9 row x^a y^b z^(c-1). Then p R A = 0, so p R induces a linear map lambda: D -> Q(y) with
lambda(o) = S v(y). It factors through the stage-10 rows with z-exponent >= 2 modulo the projection of the column
space of A, and its image is the kernel of the projection Q(y) -> coker C_8(y), where C_8 is C restricted to the 19
rows of stages 4-8 (on which the level-8 columns vanish). Hence rank lambda = dim Q(y) - dim coker C_8(y); off s = 0
this is the rank of the matrix L of Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab, proved].
- The transfer map: ACCEPTED (proved; exact as a level, from the exact inputs of M63, M96, M101, M103) (X52 REVIEW,
  verdict 1). Stage 10. X52 `mechanism.md` Sec. 1-2, read line by line and re-derived by the referee. p R (b + A a) =
  S v at every family point because S is constant on the family (Z in col C and the changes of M in Z: M96 Lemma 2 at
  h g s != 0, M101 (a) at s = 0, M103 (a) at g = 0) and v depends on the 3-jet; R maps the z^1 rows onto e_500, e_320,
  e_140 (in Z) and is onto the nine odd stage-9 monomials; the level-8 columns vanish on the earlier rows (T1).
  Basis-free form of M96 Theorem 1 and of the first sentence of M96 Corollary 4. Standard frame: lambda is the map
  induced on cokernels by the square R A = C T, and the image formula is the right end of the snake lemma (Stacks
  07JW; 010H), not a connecting map. Uses: Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab]; Odd
  system and Cramer rule on the face s = 0 (M101) [634ee970]; Cramer rule on the wall g = 0; Z_0 lies in V cup P
  (M103) [53994033]; Odd system at invariant stage-9 jets: level-8 block, free family through Z (M96) [75e0c575];
  Invariant stage 10 is the re-centring condition (M63) [d23b8cb5]; Stage-10 obstruction at invariant crossing jets:
  five functionals (M63) [f306189d]; Re-centring mechanism (M40 Theorem 2) [ae63ff29].
- CLAIM for "C_8 onto" beyond these points (X52 REVIEW, verdict 1). Covers: rank C_8 = 19 (C_8 onto), rank C = 26, and
  rank L = rank of K on the stage-9 rows = dim im p R = dim Q - dim coker C_8 = 2, with the level-8 columns zero on
  the earlier rows: at 8 rational orbits and one random family point of each, slices (3, 5, 7), (1, 6, 0) mod 65521
  and (2, 2, 3), (7, 10, 2) mod 11 (one orbit on H). Stage 9. Primes: 11, 65521. Engines: M40's engine (m63lib.Slice).
  Tools: M40's engine [open].
- Notes:
  - What it explains: the stratified Cramer rules (Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab,
    proved], Odd system and Cramer rule on the face s = 0 (M101) [634ee970, proved], Cramer rule on the wall g = 0;
    Z_0 lies in V cup P (M103) [53994033, proved]) are lambda(o) = S v in coordinates; F5 is absent because the z^1
    rows reach only the z-free stage-9 rows, which the odd level-8 block fills; and M96 Corollary 4's hypothesis rank
    L = 2 is "C_8 onto" wherever rank C = 26 (on the face off Omega_0 = 0 the same for L').
  - It decides nothing new: localization and the residual counts on E_T, E_A and Z_0 are as before
    (`swarm/X52/REVIEW.md` verdict 12).

#### Sector counts of M40's model and the excess cubics (M100 check, U38) [f04ab334]: open
In M40's model at an axis-type point over a symmetric-type second jet (h, g, s), level n >= 3 has floor(n/2) + 3 even
and floor((n+1)/2) + 2 odd kernel coordinates, stage L >= 4 adds k(k+1) even and m^2 odd conditions (k =
floor((L-3)/2), m = floor((L-2)/2)), and from stage 9 on the generic Jacobians leave 5 even and 4 odd free directions
(odd: the system M = [C | c_P | c_u]). So the excess of a sector at stage L (coordinates of levels <= L-1, plus P and
u11 in the odd sector, minus free directions, minus conditions) changes by 4 - k^2 (even) and 3 + m - m^2 (odd) per
stage: at L = 2j + 3 it is -(j-3)(2j^2+6j-5)/3 (even) and -(j-3)(2j^2+6j-2)/3 (odd), both zero at stage 9 and at no
other stage >= 7, and their difference is (L-9)/2 at odd L and L-6 at even L.
- Counts and ranks: CLAIM. The arithmetic from them: ACCEPTED (checked by hand) (M100 REVIEW, verdict 1); second
  engine for the even excess: CLAIM (two engines agree on the even excess) (M100 REVIEW, verdict 7). Covers: kernel
  and condition counts at levels 3-11, stages 4-12; ranks (5 + 4 free directions) at stages 9-12 on two generic slices
  and g = 0; the even excess also at stages 10-14 in pcross's vacuum line system. Stage 4-12 (M40's model); 10-14
  (line system, even excess). Primes: 65521, 32003, 65519. Engines: M40's engine (prior/counts.py); pcross over dual
  numbers (pcounts.py --vac). Ranks exact mod p at one random point per slice (one engine per measurement). The
  arithmetic (closed forms, the cumulative row equality at odd L from 1/(1-t^2)^2, the parity identity) is exact given
  the counts. The kernel total n + 5 is guide Prop. counts; the parity split is measured. Tools: M40's engine [open].
  Checked by: pcross [ac5295d1, proved].
- Heuristic (accepted as the explanation of U38) (M100 REVIEW, verdict 2). Covers: the stages not measured (the counts
  as a law in L), and the reading of U38. Reading: stage 9 is square in both sectors because both cubics vanish there
  (U38); M96's "one fact" is the identity eps_e - eps_o = (L-9)/2, generic at stage 9 only, and it comes apart on g =
  0 (even rank 27 of 28 at fixed (h, s), odd unchanged). No index, variational or syzygy mechanism beyond the count.
- Missing: A proof of the free-direction count (5 + 4) at every stage; measured at stages 9-12 (even: 10-14 in a
  second engine).
- Notes:
  - Explains U38 (`rounds/R11/IDEAS.md`).
  - The pressure analogue (even sector): (AX_p) expected-dimension count, even sector (M100) [028c727c, open].
  - The parity split of the kernel and the row counts follow from the symbol (harmonic f + z k of degrees n, n-1 and
    the planar stream monomials; rows: monomials of degree L-4 by the parity of b + c), as in the hand argument of Odd
    sector of the pressure jet system at the crossing has vacuum's shape (X46 check) [67e22ac9, proved] at P = l = 0;
    only the free-direction count 5 + 4 beyond stage 9 is measured (`swarm/X52/REVIEW.md` verdict 6).
  - The free directions at stage 9: rank C <= 26 at every jet (M70) [bcdabf6c, proved] (odd 3 + 1), Even core EC9 and
    K45 for Pi (M70) [176699ef, proved] (even 4 + 1).

#### Stage 8 imposes no condition on the parameters (M119) [f63b051a]: proved
For every real (h0, g0, s0) with g0 s0 != 0 there is an invariant stage-8 jet: the stage-7 and stage-8 conditions are
triangular in six Cauchy coordinates, with pivots (h0/g0)(192, 96, -48(2h0 + s0); 64, 320 s0/(2h0 + s0), 320(2h0 +
s0)) generically and explicit pivots on h0 = 0 and on s0 = -2h0.
- J_8(h, g, s) != {} for every real (h, g, s) with g s != 0 ... ACCEPTED (exact) (M119 REVIEW, verdict 2). Three
  cases: h(2h + s) != 0, h = 0 (a31 = tau off finitely many values), s = -2h. The referee's direct engine: stage 8
  triangular at nine points, (0, 1, 1) and (0, -2, 5) included. Tools: M119's stage-10 presentation (alg_jets.py;
  gen_full.py's numerators). Checked by: M119's referee's direct T/D engine (direct_engine.py) [5ce237b1, open].
- Notes: So stage 9 is the first possible obstruction of (i) everywhere, the guard planes included.

#### M119's stage-10 numerators are quasi-homogeneous (M123) [dde531f1]: proved
With weights (5, 4, 3, 3, 2) on w = (a40, a41, a42, a30, a31), 1 on h0, g0, s0 and 2 on a new variable eps, M119's
stage-10 numerators N_i are the slice eps = 1 of polynomials P^_i with P^_i(lam^nu w; lam h0, lam g0, lam s0, lam^2
eps) = lam^rho_i P^_i, rho = (14, 12, 20, 18, 22, 20, 18, 26, 24, 28). The defects are even, no other grading exists
(difference lattice of rank 8 of 9), and in weights (4, 3, 2, 2, 1 | eps 1) eps never raises M119's degrees.
Numerators 1, 2, 3, 6, 7, 8 are divisible exactly by g0 s0, h0 s0, h0 g0 s0, g0 s0, h0 s0, h0 g0 s0.
- The grading (result.md Section 5, NOTES items 1, 16). ACCEPTED (exact), from the residual file with the referee's
  parser. ... Monomial factors (NOTES item 7). ACCEPTED (exact) (M123 REVIEW, verdicts 4-5). The reading as the
  parabolic scaling (x, y, z) -> (mu^2 x, y, mu z) is consistent but not derived: CLAIM (heuristic), and nothing
  depends on it. Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators).
- Notes:
  - Consequences: J_10 at a chart point depends only on its class in P(1, 1, 1, 2); a line through the origin is the
    eps-line of its direction ((AX)(i) at stage 10 on eight lines through the origin (M123) [5be0037f, proved]).
  - M120's kappa homogenisation is a different grading. It is the Euclidean dilation, with kappa the axis curvature
    (reading, accepted in outline). On M119's coordinates its weights are (3, 3, 3, 2, 2 | 1, 1, 1 | kappa 1), against
    (5, 4, 3, 3, 2 | 1, 1, 1 | eps 2). Both give the same degrees rho. The term-difference lattice has full rank, so
    no change of weights reconciles them. With eps = kappa^2 they are related exactly by D^_i(w, p, kappa) =
    P^_i(kappa^2 a40, kappa a41, a42, kappa a30, a31, p, kappa^2), so a P-identity gives a D-identity of the same
    degree (exact, ACCEPTED; M127 `compare.py`, M127 REVIEW verdicts 1, 4).
  - The reading of eps as a coordinate scaling is not unique. Every (x, y, z) -> (mu^2 x, mu^beta y, mu^(beta+1) z),
    chi -> mu^(-3 beta) chi gives these weights on M119's five jets and on its normal form. The members differ on
    M112's unknowns (M127 REVIEW verdict 2). Which weighting of M112's system minimises the universal certificate is
    open (M127 REVIEW, open question 2).
  - Whether M119's presentation at stages 11-17 has the same grading is untested: there is no exporter (M123 REVIEW
    open question 5, first part; M127 REVIEW open question 4, not recommended now).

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
- Notes:
  - What it says about (AX)(i) (REVIEW verdict 1): at stage 11 (a stage Theorem 1 accepts, (AX)(i) at finite stages
    [f785685f, partial]) and with the v_s0 = 0 half of J11 injective, J11 is injective at every finite symmetric jet
    over (h0, g0) outside Gamma11 with h0 != 0, so no non-symmetric stage-11 jet lies near such a point
    (neighbourhoods not uniform in a). Stage-11 failures of (i) can then reach s0 = 0 through finite points of L only
    over Gamma11, and there not over its constructed part (Local rigidity at the constructed Gamma11 backgrounds (X41)
    [812095de, proved]); on h0 = 0 all this is modulo the top tail (-8 e_s7 + e_ni8), an exact symmetry of the
    stage-11 conditions there (M64's identity). Nothing is said inside D_ell at s0 != 0, about jets escaping to
    infinity or converging to non-symmetric jets at s0 = 0, or at stage 10. Its constructed part: Constructed Gamma11:
    1612 pairs in one Galois orbit (X41) [3806c377, proved].
  - An axis-hierarchy analogue at sample jets and on open sets of them, which corroborates this and covers less:
    (N_sigma) near symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3) [fca6d7dc, proved]; its Lemma 7.2
    explains why the stage-11 injectivity must use near-axis levels beyond 4 (M126 REVIEW, Relation to the graph).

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
- Notes:
  - Answers I43 (a), (b) of `rounds/R10/IDEAS.md` for the constructed points, the 38 elliptic real ones included: the
    first-order resonance there is obstructed at second order, with (h0, g0) and a8 moving.
  - Axis-hierarchy analogue (local rigidity at symmetric helical Killing jets, symmetric class): (N_sigma) near
    symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3) [fca6d7dc, proved].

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

#### Escape along L: the lowest unbounded background translates away at stage n + 3 (M75) [cdcb867a]: proved
Near the symmetric jets L, let a family of non-symmetric stage-(n + 3) jets with s0 != 0, s0 -> 0 have a_n as its
lowest unbounded background. With M64's product coordinate the translation (s_(n-1), ni_n, a_n) -> (s_(n-1) + n s0
a_n/(2h0), ni_n - s0 a_n/(2h0), 0) preserves the conditions, and the translated jets are non-symmetric stage-(n + 3)
jets with bounded backgrounds converging to a finite point of L. Its limit is either a stage-(n + 3) normalized
resonance whose germ is not symmetric, or a point where the v_s0 = 0 half of J_(n+3) has a kernel.
- [exact] Route 2, reduction by M64's product coordinate (Sec. 2.5). Let n be the lowest index with a_n unbounded; at
  stage n + 3 the translation ... preserves the conditions (X41 REVIEW verdict 12, from M64's identity), the newest
  normals enter linearly with coefficients in (h0, g0, s0) (fact 892a2711) ..., so the translated jets are
  non-symmetric stage-(n+3) jets converging to a finite point of L. Accepted in outline (argument): the mechanism is
  right. The case conclusions for n = 7 and n = 6 are incomplete (Errors 2) (M75 REVIEW, verdict 11). The argument's
  setting (M75 `result.md` Sec. 2 item 5): stage-11 jets with s0 -> 0, normal coordinates -> 0 and (h0, g0) in a
  compact part of X41's chart, a2..a_(n-1) bounded, truncated to stage n + 3. An argument, graded in outline; level
  exact because its inputs (M64's identity through 812095de's verdict 12, the dictionary 892a2711) are exact. The case
  conclusions as corrected by the referee: n = 8: no escape where route 1 (The v_s0 = 0 half of J11 along the
  symmetric jets is injective [5dcb6653, proved]) holds; n = 7: the limit is I48 (a stage-10 normalized resonance with
  non-symmetric germ) or a kernel of the v_s0 = 0 half of J10 (The v_s0 = 0 half of J10 is injective on X41's chart
  (M75/LEAVES) [b1f6d4ba, partial]); n = 6: the same at stage 9, where that half fails on a curve (The v_s0 = 0 half
  fails at stage 9 (M75) [a2ecf21b, open]); n <= 5 open. Uses: Dictionary between M31's line rows and the jet-side
  fibre columns, stages 5-11 (M64) [892a2711]; Local rigidity at the constructed Gamma11 backgrounds (X41) [812095de].
- Notes:
  - Bounded backgrounds: near a finite point of L where the v_s0 = 0 half is injective, stage-11 solutions with s0 ->
    0 end over Gamma11 (M75 REVIEW, verdict 8, ACCEPTED (argument)); Normalized Gamma11 is finite (X41) [a43ac028,
    proved].
  - M75's scan of the first-order face systems' weight-cone leading systems (961 rays, 202 classes, one prime): CLAIM,
    read in outline, no conclusion (M75 REVIEW, verdict 10): the classes with solutions over every (h0, g0) (12 of
    202) are generator artefacts. Its 156 `[1]` classes become exclusions only once domination is checked for X41's
    reduced rows (Exact-background domination along L at stage 11 (M78 Lemma D) [edcba67e, proved];
    rounds/R10/CHECKS_REVIEW.md verdict 9; old K78).

#### Q3. Crossing with W = 0 [1c24dc9b]: open
Q3 (guide Sec. 7): the crossing of the axis with the symmetry line where W = 0.
- Missing: order >= 6, h(x0) = 0 with M >= 2, g == 0 on the line.
- Notes:
  - Done as Theorem A0 [881d8f5d, proved], Theorem A0^(2) [da8faea6, proved] and Theorem A0^(M), M = 3..5 [f24e9594,
    proved] for zeros of order <= 5 with h(x0) != 0 (in outline).
  - Open finite input: (AX0)(i) [ea4faafd, partial]; (AX0_M), M = 3..5 [17156c4e, open].

### Q4. Pressure

#### Q4. Pressure [4b61b244]: open
Q4 (guide Sec. 7): a stellarator-symmetric quasisymmetric equilibrium with pressure and an elliptic axis is
axisymmetric.
- Missing: Not covered: W = 0 crossings, C(p_axis) = 0.
- Notes: Reduced to (AX_p) [5120c321, open] by Theorem A_p [190c9e49, proved], ACCEPTED (M134 REVIEW, verdict 13).
  Crossings with Lap_perp p(x0) = 0 (W = 0) and C(p_axis) = 0 stay outside (M134 REVIEW, open question O3). Round 15:
  the bundle form (Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4)
  [bfb4fc4c, proved]) and the torus-area criterion (Torus-area criterion for the symmetry of a full-profile
  equilibrium (X77) [6628b8e7, proved]) reduce the Killing conclusion on regular Euclidean shells with F != 0 and |B|
  nonconstant on a dense set of tori to one scalar condition, open: The area condition with pressure: does flatness
  force K(|K|^2) = 0? (X77) [5c4e1065, open]; the other half of the strain: Off-diagonal strain criterion: does
  flatness with (L_K g)(K, grad Psi) = 0 force K Killing? (X77) [2f603818, open].

#### Period normalization: a free circle action and the profile identity D = (1/tau) d(tau C)/dp (X76) [cd3e43ce]: proved
Let B, p, u satisfy B x u = grad p, div B = div u = 0 and u.grad|B| = 0 on a shell of regular compact pressure tori on
which |B| is nonconstant on a dense set of tori. Then on each torus all u-orbits are closed with one least period
T(p), smooth in p, the u-direction is constant on the shell, and K = tau u with tau = T/(2 pi) generates a free circle
action with B x K = grad Psi, d Psi = tau dp; the quotient of the shell is an annulus. If moreover the one system
holds (curl B = -u - D(p) B with B.u = C(p)), then L_K B^flat = 0 (K is a strong quasisymmetry) and D = (1/tau) d(tau
C)/dp = C'(p) + C (log tau)'(p): where C != 0 the period is fixed by the profiles, (log T)' = (D - C')/C, and D =
C'(p) only if C T' = 0. With F = tau C and p = P(Psi), curl B = -P'(Psi) K - F'(Psi) B.
- [proved] Regular quotient (Section 1) ... if H|T_s is nonconstant, all u-lines on T_s are essential circles of one
  least period T(s); the u-direction is a smooth function of s, hence constant on the shell once nonconstant-H tori
  are dense, and T(s) is smooth; K = tau u (tau = T/2 pi) is a free circle action with B x K = grad Psi, d Psi = tau
  dp; the quotient is I x S^1 (an annulus) ... ACCEPTED (X76 REVIEW, verdict 1); Profile identity (5) ... L_K B^flat =
  0, and D = dF/dPsi with F = tau C, i.e. D = (1/tau) d(tau C)/dp = C'(p) + C (log tau)'(p); J = -P'(Psi) K - F'(Psi)
  B. ACCEPTED (re-derived ...; exact check on the c = 1 family, A9) (verdict 7). Proof read line by line: the period
  matrix L(s)(n, m)^t = (0, T(s))^t also covers isodynamic tori between dense nonconstant ones; L_K B^flat = -D d Psi
  + dF is basic and its integral over a period vanishes. Exact check on an explicit Grad-Shafranov family
  (`review/axisym_family.py`, A9; 30-digit quadrature, force residual 1e-26). Known in substance: the circle action of
  Burby, Kallinikos, MacKay, Section 8 (under L_u B^flat = 0, u.B != 0; X76 gets the common period for (W) by the
  rational-direction argument) and their current decomposition J = -p'(psi) u - C'(psi) B (`thm:qmBJ`).
- Notes:
  - In the (AX_p) normalization of `statements/AXp.md` (u.B = 1, curl B = -P(psi) u - l(psi) B) the same computation
    gives l = (log T)'(psi): the Killing candidate is exp(int l dpsi) u. For the one-system u_o = C u of Theorem A_p
    [190c9e49, proved] it predicts u_o = a(p) K with a(p) = C(p) exp(-int D/C dp) up to a constant factor, consistent
    with its conclusion (a cheap check for the next (AX_p) lane or referee; X76 REVIEW, Next steps).
  - The raw quotient by the flow of u can fail to be T1 (an isodynamic torus with irrational u-direction) and can be
    non-Hausdorff (a degenerate pressure axis, X76 Section 3 with c = 0). In every axisymmetric equilibrium with p''
    != 0 the one-system u = p'(psi) K is not Killing (X76 REVIEW, verdict 6, ACCEPTED, exact on an explicit family);
    the graph states the conclusions as "u = a(p) K, K Killing" (On the rank-two stratum a magnetic symmetry forces u
    Killing (X7 Lemma 2) [71397e8e, proved]).
  - The bundle form built on K: Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric
    (X76 Section 4) [bfb4fc4c, proved]. At a nondegenerate elliptic axis: Axis dichotomy for a smooth (W) generator at
    a nondegenerate elliptic axis (X76 Section 2) [d062b43e, proved].

#### Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4) [bfb4fc4c]: proved
In the setting of Period normalization: a free circle action and the profile identity D = (1/tau) d(tau C)/dp (X76)
[cd3e43ce, proved] with the one system, choose a section with fibre angle t of period 2 pi, so that K = d_t, the
volume form is mu = dt ^ omega, B = b + v d_t and B^flat = a + F dt with base data. Then on the quotient i_b omega =
-d Psi and da = -(P' + F' v) omega, and the Euclidean metric g satisfies vol_g = dt ^ omega and g(B, .) = a + F dt.
Conversely, base data with these two equations and P' != 0, together with any positive fibre-periodic metric g with
these two properties, give an exact solution of the one system for g. K is Killing iff g is t-independent; the strain
S = (1/2) L_K g has S(B, .) = 0 and tr S = 0, so only the conformal class of g on ker B^flat can depend on t, and the
fibre-averaged metric has volume >= mu with equality iff K is Killing.
- [proved] Reduction to the quotient ... (4): i_K mu = pi^* omega, i_b omega = -dPsi, volume = 2 pi x base area; the
  fibre return angle Delta; (6) da = -(P' + F' v) omega; (7) vol_g = dt ^ omega, g(B, .) = a + F dt; converse: base
  data with (6) and any positive metric with (7) give an exact solution of the one system for that metric. ACCEPTED
  (re-derived in forms ...) (X76 REVIEW, verdict 8); Strain and averaging ... ACCEPTED (read; S(B, .) = 0 is the
  graph's strong-QS condition S_u B = 0) (verdict 9). For the physical problem g must also be the pullback of the
  Euclidean metric by a single-valued embedding (flatness is the local necessary condition; monodromy and injectivity
  matter). The closed-line qualification ((8): without the profile D, the fibre average of B^flat satisfies the same
  base equations and the remainder is h d Psi with B(h) = 0 and mean zero) is accepted in outline (verdict 8). Uses:
  Period normalization: a free circle action and the profile identity D = (1/tau) d(tau C)/dp (X76) [cd3e43ce].
- Notes:
  - Everything beyond the quotient is that g be Euclidean (flat, embedded); the planar data are unconstrained. The
    pressure analogue of the Riemannian strong-QS model of Scalar Bochner is not enough: positive-definite curved QS
    tubes with h_F < 0 (X65) [3ce08a68, proved]. K Killing iff a Euclidean symmetry (X76 verdict 10, known in
    substance: On the rank-two stratum a magnetic symmetry forces u Killing (X7 Lemma 2) [71397e8e, proved], Frame
    symmetries of B/|B| on nested tori are multiples of u (M14 Lemma F) [46c1e2cb, proved]).
  - Which part of flatness forces the fibre loop (the t-dependence of the conformal class, a closed loop in the
    hyperbolic plane) constant (X76 REVIEW, open question 1)? X77's answer: with area preservation, the two
    flux-normal Codazzi equations do: Torus-area criterion for the symmetry of a full-profile equilibrium (X77)
    [6628b8e7, proved]; the flatness system reduces by Bianchi: Bianchi reductions of the flatness system in the
    bundle form (X77) [8c538d6a, proved].

#### Torus-area criterion for the symmetry of a full-profile equilibrium (X77) [6628b8e7]: proved
On a shell of regular compact flux tori of the full-profile bundle of Bundle form: a full-profile equilibrium is
planar data plus a fibre-periodic metric (X76 Section 4) [bfb4fc4c, proved] ([K, B] = 0, K preserves mu and B^flat, K
generates a free circle action of period 2 pi, B and K span the tori, F = g(B, K) is a flux function), with any metric
g, suppose K preserves the induced area of every torus, equivalently K(|K|^2) = 0, and Ric(nu, T) = 0 for the unit
normal nu of the tori and all tangent T (true for every flat metric). Then L_K g = 0 on every torus with F != 0 on
which |B| is nonconstant; for F = 0 the same holds if the sectional curvature of the torus tangent planes also
vanishes. Hence for a Euclidean full-profile equilibrium with F != 0 and |B| nonconstant on a dense set of tori: K is
Killing iff K(|K|^2) = 0 iff (where P' != 0) |J| is constant along every K-orbit, K(|J|^2) = P'^2 K(|K|^2), iff
K(|grad p|^2) = 0. Sharp: each of the two flux-normal components Ric(nu, K), Ric(nu, U) alone admits analytic rank-two
non-Killing area-preserving pressure shells (F = 1), and without the area hypothesis the pair admits a rank-one vacuum
shell.
- [proved] Shell theorem ... Conclusion: L_K g = 0 on every torus with F != 0 on which |B| is nonconstant; for F = 0
  the same if in addition the ambient sectional curvature of the torus tangent planes vanishes. ACCEPTED (X77 REVIEW,
  verdict 1); Euclidean corollary ... K Killing iff K preserves torus area iff K(|K|^2) = 0 iff (P' != 0) K(|J|^2) = 0
  iff K(|grad p|^2) = 0 ... ACCEPTED (verdict 2); Sharpness of each flux-normal equation on shells ... ACCEPTED
  (verdict 3); The mixed pair without the area hypothesis ... ACCEPTED (verdict 4). Every step re-derived by hand by
  the referee (area preservation <=> K(|K|^2) = 0 <=> L_K q = 0; K(N) = 0; L_K L = -N^-1 sym nabla W^flat with W = [K,
  A]; in dimension two Ric(nu, .)|_T = 0 is the full Codazzi equation; the Fourier mode equations and the periodicity
  argument), and the mode algebra confirmed from an independent formulation (`review/ref_fourier.py`, Christoffel
  symbols and the general Codazzi defect); the sharpness models' Ricci tensors recomputed in 60-digit arithmetic with
  arbitrary free functions (`review/ref_ricci3d.py`). Scope: smooth, any metric, per torus; no shear, axis or
  embedding hypothesis. It sharpens X76 Section 5 and Burby-Kallinikos-MacKay `thm:killingqs` (Killing iff L_u u^flat
  = 0, two scalar conditions): in flat space the (K, K) entry of the strain controls the (K, grad Psi) entry. Uses:
  Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4) [bfb4fc4c].
- Notes:
  - The first reformulation of the conclusion of Theorem A_p [190c9e49, proved] (u = a(p) K, K Killing) on regular
    shells of actual equilibria as one scalar condition. The condition itself is open: The area condition with
    pressure: does flatness force K(|K|^2) = 0? (X77) [5c4e1065, open]. It does not help (N) by itself: in vacuum a
    non-Killing (N)-germ has a strictly positive limiting area excess (X65), so the area route needs that excess to
    vanish, which is (N).
  - A non-Killing Euclidean counterexample on the full-profile branch must also have nonzero optical shear somewhere
    (zero optical shear and C = 0 force K Killing; X77 REVIEW, verdict 17, accepted in outline).
  - On an analytic filled tube one meridional equation suffices: One meridional Codazzi equation and area preservation
    force K Killing on an analytic filled tube (X77) [6bac4c5a, proved].

#### The area condition with pressure: does flatness force K(|K|^2) = 0? (X77) [5c4e1065]: open
(X77 REVIEW, open question 1.) On the full-profile branch with P' != 0, does flatness of the metric, with positivity,
closed fibres and a filled elliptic tube, force K(|K|^2) = 0, i.e. zero area excess A(I) on every torus? By Torus-area
criterion for the symmetry of a full-profile equilibrium (X77) [6628b8e7, proved] this is equivalent, on regular
shells with F != 0 and |B| nonconstant on a dense set of tori, to K Killing, the conclusion of Theorem A_p [190c9e49,
proved].
- Notes:
  - A proof must fail on the curved non-Killing models of X77 (which do not preserve area) and hold on tokamak seeds.
    A start: the flux-normal Gauss equation and the remaining Ricci components on the Fourier modes of K(|K|^2) (X77
    REVIEW, Next steps 1; one to two analyst-days).
  - Neighbours: Off-diagonal strain criterion: does flatness with (L_K g)(K, grad Psi) = 0 force K Killing? (X77)
    [2f603818, open]; Q4. Pressure [4b61b244, open].

#### Off-diagonal strain criterion: does flatness with (L_K g)(K, grad Psi) = 0 force K Killing? (X77) [2f603818]: open
(X77 REVIEW, open question 2.) On a full-profile shell as in Torus-area criterion for the symmetry of a full-profile
equilibrium (X77) [6628b8e7, proved] with a flat metric, does the vanishing of the off-diagonal strain entry (L_K
g)(K, grad Psi) = 0 force K Killing? In flat space the diagonal entry K(|K|^2) = 0 forces the off-diagonal one to
vanish; the converse is not known.
- Notes: Together with The area condition with pressure: does flatness force K(|K|^2) = 0? (X77) [5c4e1065, open] the
  two halves of Burby-Kallinikos-MacKay's criterion L_u u^flat = 0 (X77 REVIEW, Next steps 2).

#### One meridional Codazzi equation and area preservation force K Killing on an analytic filled tube (X77) [6bac4c5a]: proved
Let a real-analytic full-profile bundle as in Bundle form: a full-profile equilibrium is planar data plus a
fibre-periodic metric (X76 Section 4) [bfb4fc4c, proved] over a disk carry a free analytic circle action through a
nondegenerate elliptic core, with F != 0 on the core and the core not a geodesic (automatic for an embedded closed
Euclidean curve). If K preserves the area of every regular torus and the meridional component Ric(nu, U) = 0 on the
regular tori (nu the unit normal, U the unit meridian perpendicular to K), then K is Killing. Consequently an analytic
non-Killing Euclidean full-profile equilibrium with F != 0 on the core has area excess A(I) =
area_<g>(T_I)/area_g(T_I) - 1 > 0 on all small tori T_I (<g> the fibre-averaged metric).
- [proved] One meridional equation on an analytic filled tube ... Conclusion: K Killing. Accepted in outline. ...
  Missing for ACCEPTED: that bookkeeping written out (X77 REVIEW, verdict 5); Area excess on small tori ... ACCEPTED
  when |B| is nonconstant on a dense set of tori (A = 0 near the axis then gives Killing by verdict 2); otherwise it
  rests on verdict 5 (verdict 6). The 1/r phase at a curved core: the meridional equation forces an angular phase
  speed ~ 1/r for any nonzero mode, which analytic functions cannot sustain. Checked: formula (2), the limit (3),
  dl(0) != 0 iff the core has nonzero curvature, the factor-out argument; the one sketched point (r q(W, U) analytic
  on the polar cylinder) holds. A(I) >= 0 with equality iff |K| is constant on every K-orbit of T_I (Jensen). Uses:
  Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4) [bfb4fc4c];
  Torus-area criterion for the symmetry of a full-profile equilibrium (X77) [6628b8e7].
- Notes:
  - Sharp in both directions: the circle component Ric(nu, K) alone admits an analytic stellarator-symmetric
    area-preserving non-Killing pressure tube (P'(0) = 5/2, F(0) = 1) matched to a Euclidean unit circle on the core
    (accepted in outline, X77 REVIEW verdict 7); smoothness is not enough: a smooth matched pressure tube with Ric(nu,
    U) = 0 and strain flat to all orders on the axis, nonzero on every regular torus (ACCEPTED, verdict 8).
  - Open (X77 REVIEW, open question 3): does area preservation to all orders with the formal meridional equation force
    the formal strain to vanish? Then the area condition would be a jet statement at the axis, testable on (AX_p)'s
    stage-L solutions.

#### Bianchi reductions of the flatness system in the bundle form (X77) [8c538d6a]: proved
For a metric g on the full-profile bundle of Bundle form: a full-profile equilibrium is planar data plus a
fibre-periodic metric (X76 Section 4) [bfb4fc4c, proved] (vacuum or pressure), let n = B/|B|, alpha = B^flat, rho =
Ric(n, n), R the scalar curvature, and C, D the mixed block Ric(n, n^perp) and the traceless part of Ric on n^perp.
Then C = D = 0 iff Ric = lambda g + f alpha^2, and then d rho = f d(|B|^2 + 2p) + 2B(f) alpha; on a vacuum rank-two
chart Ric = c g + h dchi^2 with c, h constants. C = D = 0 together with one of rho = 0, R = 0, Ein(n, n) = 0 gives Ric
= 0 where F B(|B|^2) != 0 on a dense set; C = D = 0 with tr_(n^perp) Ric = 0 gives Ric = 0 where dp ^ d|B|^2 != 0. On
a filled regular elliptic tube, rho = R = 0, D = 0 and Ric(B, K) = 0 give Ric = 0 (vacuum or pressure); in vacuum
Ric(B, K) = 0 can be replaced by a nonconstant analytic rotation number.
- [proved] {C, D}: Bianchi reduction ... ACCEPTED (re-derived: div(f alpha^2) = B(f) alpha + f d(p + E/2); coordinates
  (s, E, G)) (X77 REVIEW, verdict 12); {C, D} plus one scalar ... ACCEPTED (re-derived; the periodicity of Kf = c f
  with K-invariant c is the closed-fibre input) (verdict 13); A = R = 0 and D = 0 ... ACCEPTED (re-derived ... the
  flux bound Phi <= sup|V| area(T_I) -> 0) (verdict 14). Implications between curvature equations only: they do not
  make the fibre loop constant. The Bianchi propagation with closed-fibre periodicity reduces the counting of
  curvature equations to five. Uses: Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic
  metric (X76 Section 4) [bfb4fc4c].
- Notes: The component map of X77 (curved non-Killing models for {Ric(B, B), R}, for D and for C; open subsystems) is
  in the notes of (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial].

#### Odd sector of the pressure jet system at the crossing has vacuum's shape (X46 check) [67e22ac9]: proved
In the pressure system with the quasisymmetry condition (M35 `theorem.md` Sec. 0: the system (S) with Q = u.grad F;
equivalently M19's one-system with C(p) != 0) at an axis-type point (B(0) = u(0) = e_z, grad psi(0) = 0), with sigma
the half-turn about e_x: for n >= 3 the level-n kernel of the jet system has, besides profile Taylor coefficients,
dimension n + 5, of which floor(n/2) + 3 directions are sigma-even and floor((n+1)/2) + 2 sigma-odd; stage L >= 4 adds
C(L-2, 2) genuine conditions, k(k+1) even and m^2 odd (k = floor((L-3)/2), m = floor((L-2)/2)); the second jet has two
odd coordinates (P and u11 = psi_xy - P in M40's normal form, now with curl B(0) = -c0 e_z); every profile Taylor
coefficient is sigma-even. So the odd block [C | c_P | c_u] of a pressure model in M40's form (kernel coordinates per
level, genuine conditions per stage) has vacuum's shape, 28 x 32 at stage 9 and 44 x 39 at stage 10, and the profiles
enter it only as values of even coordinates.
- Pressure adds only even unknowns; the odd block has vacuum's shape ... Grade: accepted in outline. It is proved by
  hand from M19's Lemma 1, which was graded ACCEPTED (X46 REVIEW, verdict 1). M19's Lemma 1 (b)-(c) (top symbol:
  kernel L + 7 with the two profile columns, cokernel (L-2)^2, C(L-2, 2) genuine; ACCEPTED in round 3,
  `swarm/ORCH/referee_round3.md`, M19) needs only B0, u0 != 0; at the axis u0 = c0 B0 / F0 != 0 by C != 0, and with
  grad p(0) = 0 both profile columns vanish from the top block for L >= 3. Parity split of the harmonic and stream
  directions, parity of Phi, and the second jet (grad u(0) from u = (B + grad psi x B)/F) by hand in the review. The
  stage-L system must contain Q (X46's derivation without it is one level short; REVIEW Errors 3). Generic odd ranks
  with pressure (rank C10^p, rank M10^p) are unmeasured: no pressure odd engine exists.
- Missing: A pressure model in M40's form and one count from it (odd kernel and row counts, rank C, rank M at a random
  point, the vacuum limit reproducing 26/28 and 33/35); the generic odd ranks with pressure are not part of this
  statement.
- Notes:
  - Vacuum counterpart (the same counts, measured in M40's model, and its 5 + 4 free directions): Sector counts of
    M40's model and the excess cubics (M100 check, U38) [f04ab334, open].
  - Use: the count behind R11 I102's wall (X46 REVIEW verdict 4): with pressure the profile tails are even, so the
    stage-9 re-centring container of Stratified Cramer rule at invariant stage-9 jets (M96) [6cde18ab, proved] is
    dominant over the five parameters, and at stage 10 the odd cokernel is at least 7 (44 rows, 37 columns): no
    container that lowers the parameter count of (AX_p) [5120c321, open] (heuristic; needs generic Pi10^p = 0, which
    follows if rank C10^p = 33).
  - Top block at the crossing (X52 `mechanism.md` Sec. 6; accepted in outline, `swarm/X52/REVIEW.md` verdict 8, a hand
    computation from M19's Ccal and Lemma 2 at grad p(0) = 0, no engine): the level-n harmonic and stream directions
    transfer into the z-free rows only and fill them, as in vacuum (75e0c575 (T1), d23b8cb5 (a)); the odd level-8 and
    level-9 images have ranks 3 and 4. Hence rank C9^p <= 27, rank C10^p <= 34, coker C10^p >= 10 (sharpening the 7
    above), and where rank C9^p >= 26 the new stage-10 conditions number k10^p - k9^p >= 8.

#### Velocity of the odd second jet with pressure: M40's Lemma 1 in vacuum form (X46 referee) [6770bf8b]: proved
At an axis-type point of the pressure system with the quasisymmetry condition (M35 `theorem.md` Sec. 0, with Q =
u.grad F), in the normal form B(0) = u(0) = e_z, grad B(0) = [[-P, -T + c0/2, 1], [-T - c0/2, P, 0], [1, 0, 0]] (c0 =
P(psi_c) + l(psi_c)), psi = psi_c + (a x^2 + 2b xy + c y^2)/2 + O(|x|^3), with second jet of symmetric type (P = b =
0): for every (B, psi) that satisfies the equations of level <= 3, the functions P(l) = -n.(sym grad B) n / |B| and
s1(l) = n.(sym grad u) n along the field line of B through 0 (arclength l, Frenet normal n) satisfy P'(0) = q_v + 4 h
s, s1'(0) = -q_v + (g0 - 4h) s, hence P'(0) + s1'(0) = g0 s, where h = -T, s = S_xy(0) for the strain S of u, g0 =
W(0)/2 with W = B.(grad F x grad G), G = B.grad F, F = |B|^2, and q_v = d_xx v_z(0) for the normalised witness v =
c(psi) u, c'/c = l, c(psi_c) = 1. For P = l = 0 this is M40's Lemma 1.
- [no referee grade] The pressure Lemma 1 (my computation; MISSION item 2) ... Exact (sympy), one engine, the
  referee's own; internally checked (X46 REVIEW, verdict 12). Engines: the referee's sympy script
  (review/lemma1p_check.py), written for (B, psi) after M40's x1_velocity_check.py. The referee's own computation, so
  no grade of the four. A general B of degree 2 and psi of degree 3; the 21 equations of level <= 3 (curl and div
  through degree 1, B.grad psi through degree 2, Q through degree 1) leave 8 free level-3 coordinates; T, a, c, P0, l0
  symbolic; P'(0), s1'(0) from the Frenet frame of the field line. Vacuum control (--vac): M40's Lemma 1 identically
  (P' = q + 4hs, s1' = -q + (g - 4h)s, W(0) = 2g). With pressure P' - (q + 4hs) = a l0 and W(0) - 2g = 2 c0 for M40's
  dictionary g = 2(h - u12); q_v and W absorb both. Reading in M35's line variables: g0 is M35's g at x0 (g := W/(2 k
  b^6), k = K = 1, b = 1), s is s0, h = -T = h_line + c0/2 = hh (M47). Consequences (X46 REVIEW verdicts 4, 6): v^p !=
  0 wherever g0 s0 != 0; on s0 = 0, v^p = q_v (1, -1).
- Missing: A second engine; in pcross's variables, a check that q_v = 2 nr2 and that W(0)/2 is the parameter g0 with
  the same sign (the zero sets do not depend on that sign). One check does both: (P'(0), s1'(0)) from pcross's own
  export at a few rational parameter points, against q_v + 4 h s and g0 s (`swarm/X54/REVIEW.md` verdict 11). Until
  then the status rests on one computation, the referee's own.
- Notes:
  - The pressure analogue of M40's Lemma 1 (used in Re-centring mechanism (M40 Theorem 2) [ae63ff29, proved]); with it
    the re-centring velocity of (AX_p) has vacuum's form with q -> q_v (the normalised witness) and h -> hh. A
    pressure Theorem 2 (stage L + 1 => v^p in Pi^p_L) would follow from it as in M40; a sketch for M35's Cartesian
    system with Q (translation by eps e_z keeps grad psi = 0 and F to first order; Frenet covariance) is X52
    `mechanism.md` Sec. 6, accepted in outline (`swarm/X52/REVIEW.md` verdict 7). The pcross dictionary (q_v = 2 nr2,
    the sign of g0) is open.
  - Odd sector's shape with pressure: Odd sector of the pressure jet system at the crossing has vacuum's shape (X46
    check) [67e22ac9, proved].

#### (AX_p) expected-dimension count, even sector (M100) [028c727c]: open
In pcross's line system at an axis-type point with pressure (parameters h0, g0, s0, p0, l0; hh = h0 + (p0 + l0)/2, c0
= p0 + l0), stage L adds k^2 conditions (k = floor((L-3)/2)), as in vacuum. At a generic point of the coordinate
space, the number R of conditions of stage L minus the rank r_c of their Jacobian in the unknowns is max(0, -(e(L) + L
- c)), with c = 5 for part (i), 6 for s0 = 0 ((ii-a)), 7 for s0 = nr2 = 0 (chart B), 8 for s0 = n2 = 0 ((ii-b)) and 10
for s0 = n2 = s1 = 0, where e(L) = -(j-3)(2j^2+6j-5)/3 at L = 2j + 3 and e(L) = e(L-1) + 4 - k^2 at even L (the even
excess of Sector counts of M40's model and the excess cubics (M100 check, U38) [f04ab334, open]); the d parameter
directions of the stratum raise the rank to min(R, r_c + d). On the strata 16 hh + g0 = 0, 32 hh + g0 = 0, 8 hh + g0 =
0, 16 hh + g0 + 8 s0 = 0, c0 = 0, p0 = 0, l0 = 0 R and r_c are the generic ones, except that the stage-5 row vanishes
identically on 16 hh + g0 = 0 when s0 = n2 = 0; on hh = 0 r_c drops by one from stage 10 on (stage 9 when s0 = n2 =
0).
- Generic ranks and the closed forms: CLAIM (mod p at random points; pcross) (M100 REVIEW, verdict 5); strata: CLAIM
  (M100 REVIEW, verdict 6); the dual-number method ACCEPTED as a tool (exact mod p) (M100 REVIEW, verdict 3); k^2
  conditions per stage ACCEPTED (M100 REVIEW, verdict 4). Covers: (i) and s0 = 0 at stages 4-14, chart B and (ii-b) at
  4-12 (generic: 65521, 32003, 65519); strata at stages 4-12, one prime (65521), hh = 0 and 16 hh + g0 = 0 also at
  65519. Stage 4-14. Engines: pcross over dual numbers (swarm/M100/pcounts.py), checked entry by entry against the
  polynomial pcross. Jacobian of the stage-L conditions at one random point of the coordinate space, value and
  gradient mod p (pcounts.py). Dual against polynomial engine: all five parameters symbolic at stages 7-8 (lane), h0
  and p0 symbolic at stage 9 and a numeric slice at stage 11 (referee); M100 REVIEW verdict 3. The k^2 count is M35
  Proposition 1(b). The closed form fits every logged stage; the vacuum line system's R - r_c (5, 17, 29, 50, 71 at
  stages 10-14) equals -e(L), out of sample for the prior-art cubic. Tools: pcross. Checked by: M40's engine
  [388e24d8, open].
- Expected dimensions and the stage to target: Heuristic; the recommendation is accepted as planning (M100 REVIEW,
  verdict 8); records (M100 REVIEW, verdict 10). Covers: the stages not measured (the closed form as a law in L), and
  the reading as expected dimensions. Read as expected dimensions (failure set of dimension d - (R - r_c); empty when
  R > r_c + d): (i) fails over every parameter point up to stage 10 and is expected empty from stage 11 (margin 6; 17
  at stage 12); the (ii-a) first target fails on a hypersurface at stage 10 and is expected empty from 11 (margin 8;
  chart B 9); (ii-b), after the forced s1 = 0 of the stage-5 row -(16 hh + g0) s1/8, from stage 10 (margin 1). No
  stratum tested lowers a stage-11 margin. The count cannot see forced zeros, zeros at infinity or rank-dropping
  components: it was pessimistic for (ii-b) at stage 9 (repaired by imposing s1 = 0) and for chart B at stage 10
  (clean on seven (c0, p0)-planes and on hh = 0, where it predicts finitely many failures; unexplained).
- Missing: A proof (generic ranks are measured, not bounded above); stages beyond 14 (12 for chart B and (ii-b)); the
  strata at a second prime except hh = 0 and 16 hh + g0 = 0.
- Notes:
  - Consequence for (AX_p) [5120c321, open]: a five-parameter campaign targets stage 11 for (i) and (ii-a) (K92).
  - Vacuum control and the cubic: Sector counts of M40's model and the excess cubics (M100 check, U38) [f04ab334,
    open].
  - Where the tails go ((i), CLAIM: exact mod p at random points, pcross over dual numbers, 65519, 32003, 65521;
    `swarm/X46/prior/lk10.py`, `swarm/X46/prior/lk10_65519.txt`, `swarm/X46/review/lk10_*.txt`; X46 REVIEW verdict 3):
    the stage-10 obstruction space at a point of the stage-9 fibre is 5 in vacuum, 4 with pressure and p1, l1, p2, l2
    fixed (p3, l3 add rank 1), 0 with them free; at stage 11 it is 12, 12 and 11. The stage-11 increment 11 (also for
    the (ii-a) first target) equals the vacuum odd cokernel at stage 10 (M74): R11 U44, unexplained.
  - Strata a_1 = g0/2 - 2 h^ + 2 s0 = 0 (part (i)), g0 = 4 h^ ((ii-a), chart B, (ii-b)) and 80 h^ + 3 g0 = 0 ((i),
    (ii-a)): R - r_c at stages 11 and 12 is the generic value or one more; no drop (CLAIM: mod p at a random point of
    the stratum, 65521 and for (i)/(ii-a) also 32003; M100's pcounts.py through `swarm/M133/brief/strata_extra.py`;
    refereed first test, `swarm/M133/REVIEW.md` verdict 4). On a_1 = 0 the profile tails enter one stage later than
    generically (CLAIM, two primes). Such counts sample the coordinate space, not the solution variety, so they cannot
    locate an exceptional set (verdict 5, ACCEPTED).

#### Pressure counterexamples: (B_p) below stage 9, vacuum-form (R*_p) at stage 14 (X36) [3095d46a]: proved
Stellarator-invariant MHS normal form at a symmetry-line point (X32, X36; v = u/a(p), P = p + |B|^2/2). (1) The
pressure base case cannot start below stage 9: at (1,0,1,0,0,0,0) a rational full invariant stage-8 jet has zero
normalised strain along the line through x^6 but v_y,xx = -120, v_z,xx = 6, W = 24, P_x = 2. (2) The pressure analogue
of (R*) in the vacuum form is false: at (1,2,1,1,2,1,3) a rational full stage-14 jet with t = 3 has dG = 0 along the
line through x^11, off the cylindrical cone; it is isodynamic to all checked orders (G = 0 through degree 12, F = f(p)
through 13).
- The pressure base case cannot start below stage 9: on (1,0,1,0,0,0,0) a rational full invariant stage-8 jet has zero
  normalised strain along the line through x^6 but v_y,xx = -120, v_z,xx = 6, W = 24, P_x = 2: ACCEPTED (exact Q,
  rerun). ... Pressure analogue of (R*) in the vacuum form is false: on (1,2,1,1,2,1,3) a rational full stage-14 jet
  with t = 3, dG = 0 along the line through x^11, off the cylindrical cone: ACCEPTED (exact Q, rerun) (referee_round3
  X36).
- Notes: With pressure the conclusion of the stellarator-symmetric route is axisymmetry, not nonexistence, and the
  right pressure target is "dG = 0 on the line => G = 0" (CLAIM: the cubic G-coefficient vanishes mod 32003 and 65521
  on that slice; referee_round3 X36). Before a campaign on a ported statement, search for exact low-stage
  counterexamples and add an isodynamic guard (old K10). Not needed for (AX_p): an isodynamic jet has F'(x0) = 0,
  which Theorem A_p's normalisation excludes (M100 REVIEW, verdict 11). Same-profile uniqueness and X36's conditional
  pressure theorem: accepted in outline (referee_round3 X36).

#### Two-generation finite type fails for MHS with free profiles (X24) [b43c8219]: proved
In the MHS one-system with free profiles C(p), D(p), a pressure-profile direction survives three generations for every
n >= 5, so the vacuum two-generation finite type (M21) does not carry over.
- [proved] A pressure-profile direction survives three generations for every n >= 5, so two-generation finite type
  (the vacuum pattern of M21) is FALSE for MHS with free profiles: ACCEPTED in outline (symbolic-n proof)
  (referee_round3 X24).
- Notes: Vacuum pattern: Finite type on U: vacuum germs off the umbilic locus are determined by their 5-jet (M21)
  [b3921fdc, proved]. Finite type on an explicit open patch still holds: MHS finite type on an explicit open patch
  (X24) [08c1c707, proved].

#### With pressure the profile tails absorb the stage-10 obstructions of the container (X46) [58720bc9]: open
At a random point of the coordinate space of the pressure system at the crossing, the stage-10 obstruction of the
re-centring container has dimension 5 in vacuum, 4 with the profile tails p1, l1, p2, l2 fixed and 0 with the tails
free; the stage-11 obstruction is 12 / 12 / 11; stage 9 has no obstruction in either setting.
- Measured counts ... CLAIM: exact mod p at random points of the coordinate space, one engine (pcross over dual
  numbers), now at three primes. ... Every number of the Sec. 3.2 table recurs: stage-10 obstruction 5 / 4 / 0 (vacuum
  / tails fixed / tails free), stage-11 obstruction 12 / 12 / 11, fibre 1 / 1 / 5 at stage 9 and 1 / 1 / 2 at stage
  10. Stage 9 has no obstruction in either setting (X46 REVIEW, verdict 3). Covers: one random point of the coordinate
  space at each prime (seeds 7, 3, 11). Stage 9-11. Primes: 65519, 32003, 65521. The readings (p3, l3 absorb one
  obstruction; M100's constant idle direction) are heuristic. Tools: pcross.
- Notes: Consequence (heuristic, X46 REVIEW verdicts 4-5; verdict 4's condition (a), generic Pi10^p = 0, open): the
  Cramer rule gives (AX_p) no container and no fewer parameters; for one fixed profile 2-jet stage 10 still fails on a
  curve. Shape of the odd sector: Odd sector of the pressure jet system at the crossing has vacuum's shape (X46 check)
  [67e22ac9, proved]; count with pressure: (AX_p) expected-dimension count, even sector (M100) [028c727c, open].

### Q5. General case far from symmetry

#### Generic vacuum domains are nowhere QS, in every knot type (X72 Section 5) [d67d502a]: proved
In C^m (m >= 8) or C^infinity, an open dense set of solid-torus embeddings, in every knot type, has a Neumann field
with T = det(grad F, grad G, grad H) != 0 somewhere (F = |B|^2, G = B.grad F, H = B.grad G), hence no local QS (weak
or Boozer) on any open set; the same holds open dense relative to a reflection-equivariant class in which every field
has nested tori and closed lines.
- [proved] Section 5. ... The generic-domain theorem (open dense set of C^m solid-torus domains, m >= 8, every knot
  type, whose Neumann field has (9) != 0 somewhere, so no QS on any open set): accepted in outline; the witness Phi =
  phi + eps R z cos(phi) re-derived from the full nonlinear field (review/sec5_sec10_orders.py). The
  reflection-equivariant integrable class and the period-function obstruction: accepted in outline (X72 REVIEW,
  verdict 13). The three-form (9) and its necessity are known: L4's T. The vacuum condition (10) W.grad(W.B) = 0 for
  the finite two-term form, the pressure local test and the eta-exactness reconstruction: accepted in outline (same
  verdict). The prescribed-geometry genericity of Section 4 (prescribed spacing q on a fixed embedded torus): accepted
  in outline (verdict 12). Uses: Weak QS forces T = 0; on the rank-two stratum it is the scalar equation T = 0 (L4
  Lemma 1) [3d5d4760].
- Notes: Genericity, not existence: it says nothing about the nongeneric domains where (N) or Theorem G live.

#### Q5. General case far from symmetry [b4e9106f]: open
Q5 (guide Sec. 7): is there a real stage-10 jet with strain at a point of U?
- Numerical only (referee_round3, cluster addendum to M38). M38 + MS10a (142k runs), MS10u (umbilic starts, 121k),
  MS10w (weaker walls, 110k): no zero; MS10a covers about 40 % of the basin mass; planted isolated zeros with small
  basins (5 of 20) were never hit, so isolated zeros are not excluded; MS10w's lowest values are unconverged near W0 =
  0.
- Notes: Exact at stage 10 so far: M36's two certified real stage-9 jets do not extend (The 6-jets of M36's certified
  real stage-9 jets do not extend to stage 10 (M66) [cdb49a21, proved]); the stage-10 conditions at general axis-type
  jets: Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66)
  [eed8cb38, proved]. The finite input of Theorem G is (AXG'_L) [1da07e86, open]. Class (b) on U, rounds 3-5 (group
  "Q5 class (b)"): magnetic symmetry and the rank strata (On the rank-two stratum a magnetic symmetry forces u Killing
  (X7 Lemma 2) [71397e8e, proved], Rank one is excluded on nested QS tori near a regular closed axis; U is open and
  dense (X10) [f362d280, proved], Magnetically symmetric QS germs with non-Killing u exist (X4, X5, X7) [93d5fe31,
  proved], Every non-symmetric QS solution lies in class (b) (M8) [7f2b7ccd, proved]), the stage-L conditions (Vacuum
  stage-L conditions are the Taylor coefficients of Delta(u.grad F) (M18 Lemma 1, X12) [be0975f8, proved],
  Delta(u.grad F) is linear in the strain and vanishes on V(B) (M21 Lemma A) [37032579, proved], MHS stage-L
  conditions are the Taylor coefficients of Phi (M19 Lemma 1) [0ef8be38, proved], MHS stage-L conditions in strain
  form (X24) [d3ebfed3, proved]), finite type and the core every route met (Finite type on U: vacuum germs off the
  umbilic locus are determined by their 5-jet (M21) [b3921fdc, proved]); MHS far from symmetry (MHS finite type on an
  explicit open patch (X24) [08c1c707, proved], Rank stratification of MHS stage 10 at X24's generic second jet (X33)
  [1251480f, proved], MHS stage 10 at X24's generic second jet (X33) [80b49b76, open]).

### Q5: class (b) on U, rounds 3-5 (magnetic symmetry, rank strata, stage-L conditions, finite type, MHS)

#### Every non-symmetric QS solution lies in class (b) (M8) [7f2b7ccd]: proved
In P1's rank route (kernel of M_6 = V(B) modulo Killing fields), u is Killing near every point where the 7-jet of the
direction field n = B/|B| lies outside the closure of Z_2 (the 7-jets for which A_8(n) has a kernel vector with
non-zero strain at 0). Hence every non-symmetric QS equilibrium has its direction-field 7-jets in Z_2 wherever its
strain is non-zero (u itself is the witness): class (b) is the whole non-symmetric problem away from generic symmetric
jets, and the rank route has no further hidden scalar condition (no det O_2 = 0). The converse fails.
- [proved] Section 4.0 (v = 0 wherever the 7-jet of n is outside Z_2; u Killing near any point outside closure(Z_2)):
  ACCEPTED; it follows from P1's identity v in ker M_6(J) and Section 1. Referee's reading, which the report must
  state: for any non-symmetric solution, u itself is a witness at every point where its strain is non-zero, so its
  direction-field jets lie in Z_2 there automatically. ... The rank route has no further hidden condition to offer in
  class (b) (referee_round3 M8). Footing: Section 1 (P1's kernel = V(B) modulo Killing fields, degree by degree)
  ACCEPTED (computational identification, two primes); Z_2 irreducible of codimension 9: ACCEPTED as a proof sketch
  (same verdict). The converse: "M8's statement stands (every non-symmetric solution lies in class (b)), but its
  converse fails" (referee_round3 X5; Magnetically symmetric QS germs with non-Killing u exist (X4, X5, X7) [93d5fe31,
  proved]).
- Notes: M9: M2's non-symmetric chart jets at X-degree 9 and 10 are in Z (class (b)); the chart at stage N enforces
  M_(N-3) v = 0 (CLAIM, float; referee_round3 M9). Attack class (b) through the original system with force balance,
  not through det O_2.

#### Magnetically symmetric QS germs with non-Killing u exist (X4, X5, X7) [93d5fe31]: proved
There are exact analytic quasisymmetric germs whose symmetry field u is not Killing while B has a Euclidean Killing
symmetry: an MHS family with strong QS, C = u.B = A^2 alpha k != 0 constant and B translation-invariant (X4 Lemma E;
an exact all-order zero of M2's chart equations, X5), and two translation-invariant vacuum families with non-Killing
witnesses, C = 1, G != 0 (X7 Lemma 3). All lie in the rank-one stratum dF ^ dG = 0 (F = |B|^2, G = B.grad F). So class
(b) (u not Killing) does not imply that B lacks Euclidean symmetry, and class-(b) jets do not end at any finite stage.
- [exact] Lemma E (the explicit analytic family, MHS + strong QS, C = A^2 alpha k != 0, u not Killing, B
  translation-invariant): ACCEPTED (referee_round3 X4). The identities rerun by the referee (check_explicit.py,
  check_chart.py) and checked independently with sympy (referee_round3 X5: div B = 0, J x B = grad p, [u, B] = 0,
  u.grad|B|^2 = 0, u not Killing, d_z B = 0); no compact pressure surfaces, multivalued around a full annulus: not a
  solution of the problem.
- Exact all-orders zero of the chart equations: ACCEPTED ... class (b) jets do not end at any finite stage: X4's
  family is an analytic class-(b) germ (referee_round3 X5).
- Lemma 3 (vacuum S_b is non-empty: two translation-invariant vacuum families with non-Killing witnesses, C = 1, G !=
  0, rank-one invariants; classified on the regular translation branch): ACCEPTED as exact examples (rerun); the
  classification proof checked in outline (referee_round3 X7).
- Notes: Why these germs are no loophole for tori: on the rank-two stratum a magnetic symmetry forces u Killing (On
  the rank-two stratum a magnetic symmetry forces u Killing (X7 Lemma 2) [71397e8e, proved]), near a regular closed
  axis rank one is excluded (Rank one is excluded on nested QS tori near a regular closed axis; U is open and dense
  (X10) [f362d280, proved]), and on nested tori the frame symmetries of B/|B| are multiples of u (Frame symmetries of
  B/|B| on nested tori are multiples of u (M14 Lemma F) [46c1e2cb, proved]). Deformations of X4's family: no
  magnetically non-symmetric formal deformation survives third order (CLAIM, exact mod p, two primes; referee_round3
  X4, X5). Searches must deflate the locus "B symmetric, u not Killing" as they deflate the symmetric locus
  (referee_round3 X5).

#### On the rank-two stratum a magnetic symmetry forces u Killing (X7 Lemma 2) [71397e8e]: proved
Let u be a strong quasisymmetry of B (u(F) = 0, [u, B] = 0, S_u B = 0; automatic for the vacuum witness system), F =
|B|^2, G = B.grad F, and K a Killing field preserving B. Where dF ^ dG != 0, u = f K with B(f) = 0 and f constant: u
is Killing. So the locus S_b = {B Euclidean-symmetric, u not Killing} lies in the rank-one stratum dF ^ dG = 0.
- [proved] Lemma 2 (S_b lies in the rank-one stratum): ACCEPTED, checked by hand. ... Consequence: on the rank-two
  stratum {dF ^ dG != 0}, where M16's vacuum count and X3's certificate live, a magnetic symmetry forces u Killing:
  S_b is no loophole there (referee_round3 X7). For weak QS in MHS the argument gives u = f(psi) K, symmetric in the
  problem's sense (same verdict). Second reading without error: M17 (referee_round3 M17, X7 Lemmas 1-2).

#### Rank one is excluded on nested QS tori near a regular closed axis; U is open and dense (X10) [f362d280]: proved
X10 Theorems 1, 3, 4 and Corollary 8, F = |B|^2, G = B.grad F. On a compact weak-QS torus fibration of rank one (dF ^
dG = 0) either every torus is isodynamic or all tori share the same minimum and maximum of F (smooth). Near a regular
closed axis, for an equilibrium with p = P(psi) (vacuum and force-free included) and C = u.B = c(psi) C^1 up to the
axis, or with dense-line tori accumulating at the axis, rank one is excluded unless the tori are isodynamic; on a
vacuum shell no axis is needed. Hence, in these settings and for analytic fields, U = {dF ^ dG != 0, G != 0} is open
and dense.
- Theorem 1 (rank one on a compact weak-QS torus fibration: either every torus is isodynamic, or all tori share the
  same min and max of F): ACCEPTED, checked line by line ... Corollary 2 and Theorem 3 (...): ACCEPTED, checked ...
  Theorem 4 (vacuum shell, no axis needed): ACCEPTED ... Corollary 8: ACCEPTED. In the proved settings, for analytic
  fields, U = {dF ^ dG != 0, G != 0} is open and dense (referee_round3 X10). Lemma 5, Theorem 6 (analytic, P' != 0, no
  flux-C hypothesis) and Corollary 7 (strong force-free): ACCEPTED in outline in the same verdict; they are not part
  of this statement. M17 re-derived Theorems 1, 3, 4, Lemma 5, Theorem 6, Corollaries 7-8 without error
  (referee_round3 M17). For Theorem B, M26 Lemma 21 replaces the use of X10 (referee_round3 M26).
- Notes: Corollary 8 assumes non-isodynamic tori (isodynamic tori have G = 0, so U is empty); the statement's last
  sentence is meant with that hypothesis. With On the rank-two stratum a magnetic symmetry forces u Killing (X7 Lemma
  2) [71397e8e, proved]: a toroidal analytic solution in these settings has rank-two jets on an open dense set, where
  a magnetic symmetry forces u Killing, so the rank-two stage counts (vacuum stage 10, MHS stage 11) are the relevant
  local questions (referee_round3 X10, "Consequence for the program"). Open (X10): weak force-free with u = 0 on the
  axis and C not a flux function with all nearby lines closed; MHS and force-free shells without an axis; non-analytic
  closed-line cases (Q9. Cases outside every theorem [06d4c149, open]).

#### Non-Killing strong quasisymmetries exist locally without force balance (C4, M14) [20072a76]: proved
Without force balance there are local non-Killing fields u with div u = 0, [u, B] = 0, S_u B = 0 and |B| varying on
the surfaces (C4's exact families), and C4's Conjecture T is false: M14's Riccati family of direction fields n with a
commuting non-Killing u (every member has the Killing symmetry d_z of n and graph-like flux surfaces, nothing
toroidal). A rigidity proof must use force balance.
- [proved] Conjecture T is false as stated: ACCEPTED. Checked the reduction in counterexample.md by hand ... Every
  member has the Killing symmetry d_z of n and its flux surfaces are graphs, so nothing toroidal; this kills the
  conjecture, not class (b) (referee_round3 M14).
- Non-Killing fields u with div u = 0, [u, B] = 0, S B = 0 do exist locally, with |B| varying on the surfaces and no
  Euclidean symmetry (exact symbolic, refereed by P1 ...); all have J.B = 0 and open lines, and force balance forces
  straight field lines (reports/quasisymmetry.tex, 'Symmetry field without force balance (C4)'). Covers: C4's
  families. Refereed by P1, the round-1 referee lane, without a grade of the four: "C4 non-Killing u example: correct"
  (swarm/P1/NOTES.md, R14); C4's lemmas L1, L2, L6, L7 ACCEPTED there (R29).
- Notes: On nested tori such frame symmetries are multiples of u: Frame symmetries of B/|B| on nested tori are
  multiples of u (M14 Lemma F) [46c1e2cb, proved]. M14's rank-2 deformations of the Riccati family (3 of 17 tangent
  directions break every symmetry of n except u; the second-order obstruction vanishes at M = 11, 12): CLAIM, exact
  mod p (referee_round3 M14).

#### Frame symmetries of B/|B| on nested tori are multiples of u (M14 Lemma F) [46c1e2cb]: proved
Let B be strong-QS (div B = 0, [u, B] = 0, S_u B = 0, u.grad|B| = 0, div u = 0) on a solid torus foliated by nested
flux tori around a closed axis, with irrational lines on a dense set of tori, n = B/|B|. If on every torus div n and c
= u.n are not identically zero, every frame symmetry of n (L_xi n = 0, L_xi n^flat = 0, L_xi vol = 0) is a constant
multiple of u. In particular n has no Killing symmetry unless u is Killing.
- [proved] Lemma F (lemma_tori.md): ACCEPTED. Steps 1-5 checked ... (i) by continuity in psi it is enough that div n
  and c are not identically zero on a dense set of tori; (ii) the analytic-continuation step (a local Killing symmetry
  of analytic n is global, so it is a frame symmetry) is right; (iii) local non-Killing second frame symmetries with
  monodromy are, as M14 says, not covered (referee_round3 M14). M17 re-derived M14 Lemma F without error
  (referee_round3 M17).
- Notes: Excludes globally, on nested tori, the magnetically symmetric germs of Magnetically symmetric QS germs with
  non-Killing u exist (X4, X5, X7) [93d5fe31, proved] (referee_round3 X5). The orbit space of u on regular shells
  (common period, free circle action, annulus quotient) and the bundle form: Period normalization: a free circle
  action and the profile identity D = (1/tau) d(tau C)/dp (X76) [cd3e43ce, proved], Bundle form: a full-profile
  equilibrium is planar data plus a fibre-periodic metric (X76 Section 4) [bfb4fc4c, proved].

#### A flux-torus integral identity for all deformations is pointwise modulo a divergence (M4) [63cf5cc4]: proved
An integral identity over a flux torus that holds for every deformation v is a pointwise identity modulo an (s,
t)-divergence: its density integrates to zero over every torus for every v, so its Euler operator vanishes (M4
`identity.md` Sec. 1). On the regular set R this is P1's pointwise left inverse again (Theorem A).
- [proved] Section 1 (a torus identity is a pointwise identity modulo a divergence): ACCEPTED. If the identity holds
  for all v, the density integrates to zero over every torus for every v, so its Euler operator vanishes and it is an
  (s,t)-divergence (referee_round3 M4).
- Notes: Consequence at symmetric seeds and the sign question: Torus identities and low-order identities in u give no
  sign (M4, P2, C6) [dbf359bd, open]. M4 also closes C6 Lemma 3b's sub-case n = 0 (field lines asymptotic) on a whole
  torus (ACCEPTED, same verdict).

#### Torus identities and low-order identities in u give no sign (M4, P2, C6) [dbf359bd]: open
At symmetric seeds with C != 0 a flux-torus identity adds nothing to local rigidity at the linear level, and no
identity of differential order <= 2 in u gives a sign or a vanishing (the obstruction sits at about the 8-jet). Only
geometric scalars are periodic on a torus: quantities built from x_psi (b_psi) are only quasi-periodic.
- Section 3, rigidity on one flux surface for C != 0 at symmetric seeds: exact computations at nine seeds plus a
  turning point (CLAIM, one run reproduced) ... The conclusion that at the linear level about symmetric seeds with C
  != 0 a torus identity can add nothing to local rigidity follows from Section 1 and these runs. ... Verdict on lead
  4: DEAD at the linear level (moot), as M4 says (referee_round3 M4). Covers: symmetric seeds with C != 0 (nine seeds
  and a turning point, exact mod p). Section 4 (same verdict): the retraction of "kappa cannot vanish on a torus" is
  correct: b_psi is only quasi-periodic, and kappa = 0 on a torus gives one scalar condition on the shear.
- [CLAIM] there is no sign or vanishing from first-order identities alone (P2 `identities.md`, I4). ... The
  obstruction is not visible in any identity of differential order <= 2 in u (I5, 'What does NOT follow at low order
  (failed attempts, for the record)'). Covers: identities of order <= 2 in u (P2, C6). P2's own record of failed
  attempts (P2 also refereed round 1), not a proof; no referee grade. The old knowledge base (K15) listed it as
  "proved + record of failures".
- Notes: Not shown: nonlinear identities on class-(b) backgrounds (referee_round3 M4: they would need O_2 or class-(b)
  jets). Reopen with an identity built for class-(b) jets or a multiplier search at order >= 8.

#### Solutions equivariant under a non-isometric similarity have no compact flux surface (X16) [a2f1e8ff]: proved
Vacuum class (b): a solution equivariant under a homothety or a spiral similarity, or under an isometry with non-zero
chi-scaling, has no compact regular flux surface (X16 Theorem 9). Such ansatz classes can only decide the local germ
question.
- [proved] Theorem 9 (no compact regular flux surface for solutions equivariant under a homothety / spiral similarity,
  or under an isometry with non-zero chi-scaling): ACCEPTED. ... Consequence: the ansatz classes of this lane could at
  best decide the LOCAL question; they cannot produce flux tori (referee_round3 X16). X21 re-derived X16 Theorems 5, 9
  without error (referee_round3 X21).
- Notes: Same lane, local: Theorem 5 (the similarity reduction chi = r^m e^(k phi) f(theta), k != 0, has no witness on
  any open patch) ACCEPTED; Theorems 6, 7, 10, Lemma 11 and Theorem 12 (regular translation germs <=> real zeros of a
  finite differential ideal, not computed) accepted in outline (referee_round3 X16). Open for the germ question (Q5):
  translation scaling with kappa != 0, non-polynomial rotation / screw profiles, homogeneity of degree m != 0, spiral
  similarity.

#### Vacuum stage-L conditions are the Taylor coefficients of Delta(u.grad F) (M18 Lemma 1, X12) [be0975f8]: proved
Vacuum witness system (B = grad chi curl-free, [u, B] = 0, u.B = 1, div u = 0), F = |B|^2. On Z_(L-1) the genuine
level-L conditions are the degree-(L-4) Taylor coefficients of Delta(u.grad F), C(L-2, 2) projector-free conditions
(vacuum stage 10: 28 cubic conditions [Delta(u.grad F)]_6 = 0 on Z_9), for every L >= 4.
- [proved] Lemmas (real symbol rank: kernel L + 5, cokernel (L - 2)^2; complete one-level compatibility at EVERY level
  L >= 4, i.e. M18's Lemma 1 without the finite rank check; ...): ACCEPTED in outline (referee_round3 X12).
- [proved] Lemma 1: ACCEPTED. The identity u(F) = B(u.B - 1) + B.[u, B] holds for curl-free B ... So on Z_{L-1} the
  degree-(L-4) Taylor coefficients of Delta(u.grad F) are necessary conditions, C(L-2, 2) in number ..., and the exact
  rank check (L <= 10) shows they span the genuine conditions (referee_round3 M18). Covers: L <= 10 (the spanning by
  an exact rank check). At the normal form B0 = u0 = e_z the M36 referee re-derived the cokernel and its
  identification with [Phi]_(n-4) for n = 3..9 over Q (referee_round3 M36, check (B)).
- Notes: Linear in the strain: Delta(u.grad F) is linear in the strain and vanishes on V(B) (M21 Lemma A) [37032579,
  proved]. With pressure: MHS stage-L conditions are the Taylor coefficients of Phi (M19 Lemma 1) [0ef8be38, proved].
  Build exports, objectives and searches on these functions instead of the full projected system (old K27).

#### Delta(u.grad F) is linear in the strain and vanishes on V(B) (M21 Lemma A) [37032579]: proved
Vacuum witness system: Delta(u.grad F) = 2 div(S grad F) + 4 Hess(chi) : grad_B S + terms in [u, B] and div u (S the
strain of u), a first-order operator linear in the strain; it equals minus the linearised Ricci(B, B) and vanishes on
all of V(B) (M21 Lemmas A, A').
- [proved] Lemma A / A' (the level-L conditions are the Taylor coefficients of a first-order operator LINEAR in the
  strain, Delta(u.grad F) = 2 div(S grad F) + 4 Hess(chi) : grad_B S + terms in [u,B], div u; it equals minus the
  linearised Ricci(B,B) and vanishes on all of V(B)): ACCEPTED (referee_round3 M21). Independently confirmed by X24's
  exact symbolic identity (`strain_check.py`, rerun by the referee: EXACT SYMBOLIC ZERO; referee_round3 X24). M20's
  first hidden condition is linear in the strain modulo Codazzi (exact; referee_round3 M20).

#### MHS stage-L conditions are the Taylor coefficients of Phi (M19 Lemma 1) [0ef8be38]: proved
In the Cartesian MHS one-system (unknowns B, p, profiles C(p), D(p), u = (C B + grad p x B)/|B|^2) a stage-(L-1) jet
extends to stage L iff [Phi]_(L-4) = 0, Phi = Delta(u.grad F) - 2 u.grad[(B.grad) div B - B.curl E1]: C(L-2, 2)
conditions, the structure of the vacuum lemma (MHS stage 11: 36 projector-free conditions [Phi]_7 = 0 on Z_10).
- [proved] Lemma 1: ACCEPTED (proof read; exact checks for L <= 7 reproduced). In the Cartesian one-system ..., a
  stage-(L-1) jet extends to stage L iff [Phi]_{L-4} = 0, ... C(L-2, 2) conditions, the same structure as M18's vacuum
  lemma. MHS stage 11 = 36 projector-free conditions [Phi]_7 = 0 on Z_10 (referee_round3 M19).
- Notes: Vacuum: Vacuum stage-L conditions are the Taylor coefficients of Delta(u.grad F) (M18 Lemma 1, X12)
  [be0975f8, proved]. Strain form: MHS stage-L conditions in strain form (X24) [d3ebfed3, proved]. M19's Lemma 2
  (pressure-stream directions transfer; accepted in outline) and its count (dim pi_6(Z_10) = 8, 19 new conditions at
  stage 11) are in referee_round3 M19.

#### MHS stage-L conditions in strain form (X24) [d3ebfed3]: proved
MHS one-system with C0 != 0, a'/a = (C' - D)/C, T = sym grad(u/a), A = DB, P = p + |B|^2/2: on Z_(L-1), [Phi]_(L-4) =
2[a(2 grad P . div T + 2 B . grad(T : sym A) + 2 T : A A^T)]_(L-4), linear in the strain T of u/a(p).
- [exact] MHS strain form (C0 != 0, a'/a = (C' - D)/C, T = sym grad(u/a), A = DB, P = p + |B|^2/2): [Phi]_{L-4} =
  2[a(2 grad P . div T + 2 B . grad(T : sym A) + 2 T : A A^T)]_{L-4} on Z_{L-1}: ACCEPTED (symbolic identity
  reproduced) (referee_round3 X24).
- Notes: The criterion: MHS stage-L conditions are the Taylor coefficients of Phi (M19 Lemma 1) [0ef8be38, proved];
  vacuum analogue: Delta(u.grad F) is linear in the strain and vanishes on V(B) (M21 Lemma A) [37032579, proved]. With
  pressure the right non-symmetry guard is the strain of u/a(p), not of u (referee_round3 X24).

#### Finite type on U: vacuum germs off the umbilic locus are determined by their 5-jet (M21) [b3921fdc]: proved
Vacuum class (b) on U with S_u(0) != 0 (M21 Corollaries D, E): for n >= 6 the level-n part of a solution jet is
determined at stage n + 2, so non-symmetric germs on U off the umbilic locus are determined by their 5-jet; stage 10
is an explicit 14-dimensional absorbed space plus 14 genuine conditions on the 3-jet. The second-generation transfer
is injective on the five junk directions iff a Q kappa W0 != 0 (Q the Hopf differential of the level surface;
Proposition C2).
- Corollary D (finite type: for n >= 6 the level-n part is determined at stage n+2; non-symmetric germs on U off the
  umbilic locus are determined by their 5-jet) and Corollary E (stage 10 = explicit 14-dim absorbed space + 14 genuine
  conditions on the 3-jet): ACCEPTED in outline ... Proposition C2 (second-generation transfer injective on the 5 junk
  directions iff a Q kappa W0 != 0, Q the Hopf differential of the level surface; now proved for symbolic n): ACCEPTED
  in outline (referee_round3 M21).
- Notes:
  - The remaining question is the nonlinear core at levels 3-5: the 14-dimensional family of 3-jets reaching stage 9
    has no known parametrisation (referee_round3 M21, Status). From level 6 on the conditions are linear with explicit
    pivots.
  - Every route of rounds 3-5 met this core (heuristic route assessments, not impossibility proofs): exact elimination
    (M18, X13), the structure of the stage-10 conditions (M21), frames and Cartan-Kahler (M20: rigidity on U <=>
    emptiness of the real non-symmetric part of M21's core, the referee's status reading; its step "fixed-F
    first-order deformations = V(B)" accepted in outline), near-symmetry (X15), non-isometric invariance (Solutions
    equivariant under a non-isometric similarity have no compact flux surface (X16) [a2f1e8ff, proved]), curves,
    exterior differential systems, special strata and torus identities (M28; `swarm/ORCH/vacuum_U_background.md`). A
    new lane on Q5 must say how it handles that core.
  - Exact samples: M18 Prop. 4 (a real stage-10 witness jet off U, G0 = 0; ACCEPTED as a computer-assisted proof),
    X12's two local non-extension certificates on U (ACCEPTED as computer-assisted, CLAIM level by the protocol),
    X13's restricted exclusion at one 3-jet (ACCEPTED, exact over Q) (referee_round3 M18, X12, X13).

#### MHS finite type on an explicit open patch (X24) [08c1c707]: proved
MHS class (b) on U: near an explicit rational point of Z_5 the level-6 part of a jet is determined by its level-5
part, and every smooth or formal solution germ whose jet lies in that patch is determined by its 5-jet and is
analytic.
- [exact | accepted in outline] Finite type on an explicit open patch (level 6 determined by level 5 near a rational
  Z_5 point; every smooth or formal germ there is determined by its 5-jet and is analytic): ACCEPTED (certificate
  reproduced; the 26-dim tail upper bound read in outline). Not shown that any solution enters the patch
  (referee_round3 X24). `finite_type_certificate.py`: 769-minors of the stage-10 high block non-zero at 32003 and
  32009. Grade in outline: the minors are exact rank certificates only combined with the 26-dimensional tail upper
  bound (X24 result.md item 4), which the same verdict read in outline (the referee's word ACCEPTED is for the
  certificate).
- Notes: Two-generation finite type (the vacuum pattern of Finite type on U: vacuum germs off the umbilic locus are
  determined by their 5-jet (M21) [b3921fdc, proved]) fails for MHS with free profiles: Two-generation finite type
  fails for MHS with free profiles (X24) [b43c8219, proved]. X24's reductions (a 29-parameter degree-2 chart of Z_5;
  stage 10 = 31 rational consistency conditions, stage 11 = 36 equations affine in 26 tails) are accepted as exact
  data, no decision (referee_round3 X24). Rank strata at X24's generic second jet: Rank stratification of MHS stage 10
  at X24's generic second jet (X33) [1251480f, proved]; stage 10 there: MHS stage 10 at X24's generic second jet (X33)
  [80b49b76, open].

#### Rank stratification of MHS stage 10 at X24's generic second jet (X33) [1251480f]: proved
At X24's fixed generic rational second jet (29-parameter Z_5 chart; a = k3_6, b = k3_7, L = a - 4b - 42), off L = 0
the MHS stage-10 core is 24 low coordinates with 26 rational compatibility conditions (high rank 769), on L = 0 23
coordinates with 27 polynomial conditions (rank 768); every 769-minor is divisible by L; the second-transfer rank is 6
off L and 5 on L at n = 6, 7, 8; and 4L = G0^2 - B0 . (grad(p + F/2)_0 x grad G0).
- Exact rank stratification over Q: off L the core is 24 low coordinates with 26 rational compatibility conditions
  (high rank 769); on L = 0, 23 coordinates with 27 polynomial conditions (rank 768); every 769-minor is divisible by
  L, ...; second-transfer rank 6 off L, 5 on L at n = 6, 7, 8; the identity 4L = G0^2 - B0 . (grad(p + F/2)_0 x grad
  G0): ACCEPTED in outline (referee_round3 X33). Written proofs with independent audits by the lane; controls rerun.
  Presentation counts, not dimensions.

#### MHS stage 10 at X24's generic second jet (X33) [80b49b76]: open
At X24's fixed generic rational second jet (C = 2 + p + ..., D = 3 + ...; 29-parameter Z_5 chart) no MHS stage-10 jet
exists.
- Two prescribed third jets ((a, b) = (0, 0) and (42, 0), other k3 zero): stage 10 unit at 32003 and 32009 (and in
  Singular): CLAIM (exact mod p, slices only; reproduced) (referee_round3 X33). Covers: two third jets: (a, b) = (0,
  0) and (42, 0), other k3 zero. Primes: 32003, 32009.
- Missing: Everything beyond two third jets. The full generic and L = 0 inputs exceed the local budget; the off-L
  stage-10 lift ran out of memory at 256 GB on the cluster at F4 degree 9, and the Q lifts of the slices timed out
  (old ledger, Q5).
- Notes: Structure at this jet: Rank stratification of MHS stage 10 at X24's generic second jet (X33) [1251480f,
  proved].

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
- Parts: Q6 for tokamaks: does a member of class T carry an actual analytic non-Killing V(B) germ? (X79) [cb872ec6]:
  open
- Notes:
  - Results (group "Q6 exceptional data"): Exceptional symmetric vacuum data on U exist (X17) [906451f7, proved];
    Rigidity at X17's inverse-Gaussian translation seed and its certified family (X17) [5d807133, proved];
    Axisymmetric vacuum exception k^2 = 1/11: complete nonlinear rigidity (X19) [4aa51ce0, proved]; Axisymmetric
    vacuum exception k^2 = 1 (chi = phi + arsinh(z/R)): rigidity except one direction [05e4f39e, partial]; Exceptional
    symmetric equilibria with pressure exist; the Gaussian pressure seed is rigid (X20, X22) [b5a948c8, proved];
    Separable and multipole axisymmetric vacuum profiles are non-exceptional on U (X23) [e58c2c58, proved].
  - Seeds with nested tori (group "Near-symmetry rigidity"): Near-symmetry rigidity: global corollary, Solov'ev c = 2
    (X25) [bc834f11, proved], Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem G) [95164b5b,
    proved]; the exceptional set lies inside E113 = 0: Near-symmetry rigidity: genericity of the seeds (X26)
    [26a5016c, proved], Near-symmetry rigidity: tokamak-like seeds (X26) [2abeef12, proved].
  - Open: equilibria with nested tori inside X26's exceptional set E113 = 0; isodynamic seeds; X20's hyperboloidal
    pressure seed at higher contact; the zero-base-strain direction at the vacuum seed k^2 = 1; non-separable
    axisymmetric profiles, general pressure data, helical and translation profiles (referee_round3 X23). For compact
    tori only axisymmetric equilibria with pressure or current matter: axisymmetric vacuum fields carry no nested flux
    tori (referee_round3 X23).
  - Tokamaks (class T, round 15): the item is now one exact question, Q6 for tokamaks: does a member of class T carry
    an actual analytic non-Killing V(B) germ? (X79) [cb872ec6, open], by Exceptional tokamaks: E_all = E_15, and
    exceptional iff an actual non-Killing V(B) germ (X79) [54ffed61, proved] (accepted in outline). Every positive
    Solov'ev tokamak is regular: All positive Solov'ev tokamaks have a regular centre next to the axis (X79)
    [b7775a90, proved].

#### Q7. Finite trigonometric degree >= 3 [7d3c277d]: open
Q7 (guide Sec. 7): finite trigonometric degree >= 3 (M28).

#### Q8. Near-axis closed non-planar curves at third order [4b1dee36]: partial
Q8 (guide Sec. 7): near-axis closed non-planar curves at third order (M23, X28, X30, X31).
- Parts: Circle isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e]: proved;
  Near-circle mode-2 variations obstructed at second order, all eta (X30, X35) [3e52eddd]: partial
- Missing: Vacuum: closed non-planar axes far from the circle (closed orbits of M23's 7-number flow); near the circle,
  axes without M126's frequency bound or with unbounded sextupole or octupole (M126 open question 3); a Q certificate
  for the generic all-eta mode-2 set (X35's toric form).
- Notes:
  - Guide Sec. 7: does a closed non-planar curve satisfy the third-order conditions of the Garren-Boozer expansion in
    vacuum? And an exact certificate for the generic part of the statement on nearly circular axes.
  - Round 3: the hierarchy and the 7-number flow Near-axis hierarchy about closed axes; vacuum third order a 7-number
    flow (X28, M23) [5b666e97, proved]; vacuum Helices are isolated third-order vacuum solutions (M23 Lemma 4)
    [b353ee87, proved], Zero-quadrupole vacuum axes fail third order unless helical (M23 Lemma 5, X31) [999338b7,
    proved]; with pressure third order does not obstruct closed axes, With pressure, closed non-planar axes pass third
    order (M23 Theorem 6, X31) [e9ddaa30, proved], and both explicit families die at fifth order, Both explicit
    families of third-order closed axes with pressure fail at fifth order (M23, X31) [1c5c866f, proved]; near the
    circle Nearly circular vacuum axes: nu = O(eps^2) with an indefinite coefficient (X28) [cfe5763e, proved];
    numerical floors Exact vacuum fields near precise QA stall at a near-axis floor (L1, M5, M13) [358b7994, open],
    Vacuum near-axis tower about a non-planar QA axis: third order not met (X8) [b328041e, open].
  - Vacuum near the circle (third order = M126's levels <= 4): answered by M126 (M126 REVIEW, Relation to the graph)
    for bounded frequency content and bounded sextupole and octupole, in outline (M126 REVIEW, verdict 21): Circle
    isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e, proved], with (N) near the
    circle in formal and finite-dimensional families (M126 Theorems 9-11) [58c23834, proved] and (N) near the circle
    for fields bounded on a fixed tube (M126 Theorem 13) [bebcf961, proved]; without these bounds open, (N) near the
    circle without a tube bound (thin tubes; M126 open question 3) [9ff16166, open]. Far from the circle open.
  - M126's local form of the vacuum question: (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361, refuted],
    refuted (P*, a helical non-closing axis); what is left: (R4^hel): non-Killing solutions of levels <= 4 other than
    the four helical points (M132) [85a384b9, partial], (R5): non-Killing solutions of levels <= 5 (X73, M132)
    [4033d044, partial]. X67 gives closed orbits of the 7-number flow off the hypersurface Xi-hat = const (Closed
    embedded elliptic axes carry the level-<=4 flow X without (III) (X67) [4f93b5f8, proved]); orbits in it stay open.
    The question for fields: (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial]; the W ->
    0 limit: Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial].

#### Q9. Cases outside every theorem [06d4c149]: open
Q9 (guide Sec. 7): cases outside every theorem (degenerate axis with u.B = 0, class (c) away from certified seeds,
non-analytic fields, shells without axis).
- Notes: Degenerate branches closed by proof in rounds 1-3 (group "Degenerate branches"): Resonant quasisymmetry with
  grad p != 0 is isodynamic (C1, C3) [bde114cd, proved], B.grad|B| = 0 with closed curved lines forces Euclidean
  symmetry (C3 Theorem B) [c8f41894, proved], Vacuum fields with B.grad|B| = 0 are symmetric (C7) [edee85c6, proved],
  A non-degenerate elliptic zero-field axis forces axisymmetry (C2, C1) [fc1ac294, proved], Gluing: shells with
  different symmetries are separated by B = 0 (C8) [88a3983a, proved]; the rank-one stratum: Rank one is excluded on
  nested QS tori near a regular closed axis; U is open and dense (X10) [f362d280, proved]. Their gaps: a degenerate
  axis B = O(r^m), smooth non-analytic fields, shells without axis, flat or rank-zero cores. Zero parallel current
  (J.B = 0) not pursued (the user, 13 Nov); its regular-axis case is closed without a QS hypothesis by J.B = 0
  excludes nested pressure tori around a regular closed axis (X72 Section 8) [de2cb6c8, proved]; open there: a null
  axis (B = 0 on the axis) and constant p.

#### Axis sheet: no jet at some finite stage for every (h0, g0) (M119) [e4630d41]: partial
The axis-sheet subfamily of (AX)'s invariant jets (H(x, 0, 0) = 0 along the symmetry line, i.e. u = B/F all along it,
which forces s0 = h0 - g0/4): for every real (h0, g0) with g0 != 0 some finite stage has no jet of the subfamily.
- Axis sheet ... Accepted in outline (exact, computer-assisted): stage 9 is empty on a nonempty Zariski-open subset of
  the (h, g)-plane ...; on the whole line g = h != 0 ...; for every g != 0 at h = 0 (M119 REVIEW, verdict 12). Covers:
  stage 9: a nonempty Zariski-open subset of the (h0, g0)-plane, the line g0 = h0 != 0, and h0 = 0. Rests on M119's
  generator with the extra row; the independent engine was not run with it. The "continuous similarity" criterion:
  CLAIM. Tools: M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators).
- Notes: A non-isolated set of axis-type points through the symmetry line: a degenerate case of Q9. Cases outside
  every theorem [06d4c149, open] (M119 REVIEW, open question 5).

### Q6: exceptional symmetric data (X17-X23) and exceptional tokamaks of class T (X79)

#### Exceptional symmetric vacuum data on U exist (X17) [906451f7]: proved
The exceptional set Exc of symmetric vacuum data on U (where X15's rank criterion (R_L) fails for every L) is
non-empty: the translation-symmetric field chi = z + Re w (u = e_z, w the inverse of zeta = int_(1+i)^w exp(-(t^2 -
(1+i)^2)/2) dt; G = 2, W = 4) carries a linearised non-symmetric deformation to all orders.
- [proved] Exc cap U is non-empty (Section 1): ACCEPTED, checked by hand. ... So a translation-symmetric vacuum field
  on U (G = 2, W = 4) carries a linearised non-symmetric deformation to ALL orders, and X15's rank criterion fails at
  every L there (referee_round3 X17).
- Notes: The specified mode is obstructed at second order, already at stage 9 (Theorem 2, ACCEPTED, exact ranks);
  nonlinear rigidity there: Rigidity at X17's inverse-Gaussian translation seed and its certified family (X17)
  [5d807133, proved].

#### Rigidity at X17's inverse-Gaussian translation seed and its certified family (X17) [5d807133]: proved
At X17's inverse-Gaussian translation seed Z_10 = N_10 near it (nearby germs are symmetric, branches of any contact
order), and the same rigidity holds at the 31 certified rational seeds of the 10-parameter translation family where
the ranks 735 / 750 hold.
- [accepted in outline] Theorem 3 (nonlinear rigidity at the inverse-Gaussian seed: Z_10 = N_10 near it, so nearby
  germs are symmetric): ACCEPTED, geometric ingredients in outline. ... Family theorem (the same rigidity on the
  10-parameter translation family where ranks 735 / 750 hold; 31 rational seeds certified): ACCEPTED as exact
  certificates at those seeds (referee_round3 X17). Graded in outline here because the geometric ingredients
  (existence and dimension of the 30-dim exceptional family D) were read in outline; X21 re-derived them without error
  (referee_round3 X21). Rigidity at the translation exceptions is near the certified points only (X21).

#### Axisymmetric vacuum exception k^2 = 1/11: complete nonlinear rigidity (X19) [4aa51ce0]: proved
chi = C(phi + k arsinh(z/R)) with k^2 = 1/11 is an axisymmetric exceptional family (one rotation-invariant extra
mode), and at its seed Z_11 = N_11 near it: nearby germs are Killing, for branches of any contact order.
- [exact] New axisymmetric exceptional family chi = C(phi + k arsinh(z/R)), k^2 = 1/11: ACCEPTED (mode verified) ...
  Complete nonlinear rigidity at the k^2 = 1/11 seed (Z_11 = N_11 near it; germs Killing, any contact order): ACCEPTED
  (X17's division argument, ranks reproduced) (referee_round3 X19).
- Notes: Within the angular family C k != 0, rotation-invariant extra modes occur exactly at k^2 = 1 (three) and 1/11
  (one): accepted in outline (referee_round3 X19). The k^2 = 1 seed: Axisymmetric vacuum exception k^2 = 1 (chi = phi
  + arsinh(z/R)): rigidity except one direction [05e4f39e, partial].

#### Axisymmetric vacuum exception k^2 = 1 (chi = phi + arsinh(z/R)): rigidity except one direction [05e4f39e]: partial
At the axisymmetric vacuum exception chi = phi + arsinh(z/R) (k^2 = 1; V(B) = 6 Killing + 3 non-Killing modes) no
branch of stage-11 jets with non-symmetric low part approaches the seed, in any direction and with any contact order.
- Rotational exceptional seed chi = phi + asinh(z/R) ...: V(B) = 6 Killing + 3 non-Killing modes; every nonzero
  transverse first variation is obstructed at second order (exact Q, stages 10 and 11): ACCEPTED. Higher-contact
  branches are NOT excluded there: open (referee_round3 X17). Covers: first-order (contact-one) branches.
- [exact | accepted in outline] Theorem 1 (vacuum k^2 = 1 seed chi = phi + arsinh(z/R): no stage-11 branch with
  non-symmetric low part approaches in the log or P2 directions, any contact order; ...): ACCEPTED (geometry read in
  outline; ranks reproduced). With X19 this leaves only the zero-base-strain direction for finite jets (referee_round3
  X22). Covers: the log and P2 directions. In outline here: the theorem's geometry (the persistent 27-dim rank-drop
  family of the second division, X22 `geometry.md`) was read in outline, as were the geometric ingredients of X17's
  Theorem 3 (graph README, Evidence: footing).
- [exact] At X17's original k^2 = 1 seed: higher-contact branches are excluded in every projective normal direction
  except three (log, P2, zero base strain), whose directional mixed ranks drop to 19, 19, 18: ACCEPTED in outline ...
  The zero-strain direction is also excluded for jointly analytic families (referee_round3 X19). Covers: every
  projective normal direction except log, P2 and zero base strain.
- Missing: The zero-base-strain direction for finite jets: Z_11 = N_11 in that direction is not shown (referee_round3
  X22).
- Notes: On the remaining direction: excluded for jointly analytic families (X19, in outline); every formal parameter
  family of solutions through the seed is symmetric, also with wholly formal spatial coefficients (X22 Corollary 2:
  accepted in outline; not a uniform finite-jet neighbourhood theorem) (referee_round3 X19, X22).

#### Exceptional symmetric equilibria with pressure exist; the Gaussian pressure seed is rigid (X20, X22) [b5a948c8]: proved
Exceptional symmetric MHS equilibria exist on U: the axisymmetric equilibrium t = sqrt(4z^2 - 2R^2), B = (2z/(Rt)) e_R
+ (1/R) e_phi + (1/t) e_z, p = 3/2 - 3/(2t^2) (hyperboloidal pressure surfaces, not tori) carries a non-Killing mode
in V(B). At it and at the translation seed continuing X17's Gaussian exception, every non-zero transverse first
variation is obstructed at second order; at X20's Gaussian translation pressure seed (mu = 1) Z_11 = N_11 near it, so
nearby germs are magnetically symmetric, for any contact order.
- Exceptional symmetric equilibria WITH PRESSURE exist on U: ACCEPTED (axisymmetric example verified; its pressure
  surfaces are hyperboloids, not tori; J.B != 0). ... At both seeds every non-zero transverse first variation is
  obstructed at second order (exact Q ranks 900 / 916 / 917): ACCEPTED (referee_round3 X20).
- [exact] Theorem 3 (X20's Gaussian translation pressure seed, mu = 1: Z_11 = N_11 near it; nearby germs magnetically
  symmetric, any contact order): ACCEPTED (two divisions; ranks reproduced) (referee_round3 X22).
- Notes: Open: higher-contact branches at the hyperboloidal axisymmetric pressure seed (two extra low directions at
  stage 14, exact mod p only: CLAIM, referee_round3 X22), and equilibria with nested tori inside X26's exceptional set
  E113 = 0 (Q6. Exceptional symmetric data [f67de93b, open]).

#### Separable and multipole axisymmetric vacuum profiles are non-exceptional on U (X23) [e58c2c58]: proved
Every separable axisymmetric vacuum profile chi = C phi + a(z^2 - R^2/2) + b z + d log R (a C != 0), and each of eight
homogeneous multipole classes, is non-exceptional on U (V(B) = Killing).
- [exact] Every separable axisymmetric vacuum profile chi = C phi + a(z^2 - R^2/2) + b z + d log R (aC != 0) is
  non-exceptional on U: ACCEPTED (gcd over Q = (d^2+1)^2, no real zeros; degree-preservation argument in outline).
  Eight homogeneous multipole classes non-exceptional: ACCEPTED (ranks reproduced); Spatial propagation lemma (a
  regular rank certificate at one centre gives V(B) = Killing for the whole local analytic or formal germ, via an
  analytic adjugate identity): ACCEPTED in outline (referee_round3 X23). The rank and gcd certificates are ACCEPTED.
  The entry is in outline by its footing: V(B) = Killing for local analytic or formal germs (in the statement) and the
  passage from certified centres to whole classes rest on X23's spatial propagation lemma, accepted in outline (X23
  `result.md`, "Why the finite certificates imply statements about fields"); the separable gcd's degree-preservation
  argument was read in outline too.
- Notes: With pressure, separated meridional modes: the only non-Killing case on U is X20's hyperboloidal family
  (accepted in outline). Axisymmetric vacuum fields carry no nested flux tori, so the vacuum exceptions bear only on
  the local germ question (referee_round3 X23, orchestrator's remark).

#### Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B) germ (X79) [54ffed61]: proved
Class T (X26): axisymmetric analytic Grad-Shafranov equilibria with a circular magnetic axis at (R, z) = (R0, 0), R0 >
0, from analytic Cauchy data f(r) = psi(R0 + r, 0), g(r) = psi_z(R0 + r, 0) and profiles P(psi), I(psi) with f(0) =
f'(0) = g(0) = P(0) = 0, I0 = I(0) != 0, P1 = P'(0) != 0 and definite axis Hessian (a = psi_RR > 0, ad - b^2 > 0, b =
psi_Rz, d = psi_zz = -a - I0 I'(0) - R0^2 P1); B = (psi_z e_R + I e_phi - psi_R e_z)/R, p = P(psi). A member is
regular if at some centre satisfying X18's guards (H) and some stage L the one-system Jacobian has nullity 5L + 13,
and exceptional (in E_all) otherwise; V(B) = {v : div v = 0, (sym Dv) B = 0}; an ordinary centre is one with
field-line curvature, trace-free transverse shear and Gamma of Finite type of V(B) at ordinary centres (X79)
[936d52e4, proved] nonzero. For every member of T: a regular centre exists at some stage iff a stage-15 regular centre
exists, and then regular centres are open and dense in every small neighbourhood of the axis; the member is
exceptional iff it carries an actual analytic non-Killing V(B) germ at an ordinary centre (then at every ordinary
centre). Ordinary centres are open and dense next to the axis of every member.
- [exact] E_all = E_15, and exceptional <=> actual non-Killing V(B) germ ... Grade: accepted in outline -- only
  because it rests on items 1 (in outline) and X25 Theorem P (accepted in outline, swarm/ORCH/referee_round3.md,
  spatial propagation lemma). The argument itself I read line by line and find complete (X79 REVIEW, verdict 4). The
  bound dim W_6 <= 3 + 5 + 4 + 2 = 14 (each term sharp at generic points; dim W_6 = 13 there), the plateau lemma (W
  invariant under a flat connection from n >= 7, parallel sections are holonomic 3-jets of actual solutions) and eight
  strict steps from 14 to 6. The constant-rank hypothesis is essential: at the axis of the (1, 2) design member a
  pointwise plateau dim W_8 = W_9 = 7, W_10 = 6 is not the germ space. The direction X25 Theorem P (one regular centre
  excludes non-Killing germs at every centre) was known; the converse is new. Missing for ACCEPTED: the strain form
  and Theorem P at full grade. Level exact: it rests on the exact elimination of the shear lemma (footing rule). Uses:
  X18's stage-L criterion in strain form: dim ker J_L = 4L - 1 + dim V_(L-1)(B) (X79) [96de3ac4]; Finite type of V(B)
  at ordinary centres (X79) [936d52e4]; At an elliptic axis the transverse shear does not vanish to order four (X79)
  [aa8cff2d]; Near-symmetry rigidity: X15, X18 Theorem 1 [795c032a].
- Notes:
  - The tokamak item of Q6 is now one question: Q6 for tokamaks: does a member of class T carry an actual analytic
    non-Killing V(B) germ? (X79) [cb872ec6, open]. Regular members have X25/X26's neighbourhood theorem (Near-symmetry
    rigidity: global corollary, Solov'ev c = 2 (X25) [bc834f11, proved], Near-symmetry rigidity: tokamak-like seeds
    (X26) [2abeef12, proved]); E_all lies inside X26's E113 = 0 (Near-symmetry rigidity: genericity of the seeds (X26)
    [26a5016c, proved]).
  - The stage-9 axis rank is not the right invariant (it drops off the round stratum at regular members): Off-round
    stage-9 axis rank drops in class T (X79) [deae1a77, proved]; the right one is the axis strain: Two-row axis test
    for class T (X79) [0f918f54, partial].
  - Equilibria outside T (I0 = 0, P'(0) = 0, degenerate or hyperbolic axes), smooth non-analytic ones and finite
    distance from tokamaks are untouched (X79 REVIEW, What it answers).

#### Q6 for tokamaks: does a member of class T carry an actual analytic non-Killing V(B) germ? (X79) [cb872ec6]: open
(X79 REVIEW, open question 1.) Does any member of class T carry an actual analytic non-Killing germ of V(B) = {v : div
v = 0, (sym Dv) B = 0} at an ordinary centre? By Exceptional tokamaks: E_all = E_15, and exceptional iff an actual
non-Killing V(B) germ (X79) [54ffed61, proved] this is equivalent to E_all meeting T, i.e. to the existence of an
exceptional tokamak. Since V(B) depends only on the direction field, it is a question about the normalized flux W and
the two normalized profiles U = I', V = P'/I only.
- Part of: Q6. Exceptional symmetric data [f67de93b, open]
- Notes:
  - What is excluded: every positive Solov'ev tokamak (All positive Solov'ev tokamaks have a regular centre next to
    the axis (X79) [b7775a90, proved]), generic seeds (outside E113 = 0, Near-symmetry rigidity: genericity of the
    seeds (X26) [26a5016c, proved]), and parts of the angular sectors (Angular sectors of a non-Killing axis germ in
    class T (X79) [6d396765, partial]: exact at generic Hessians and on slices, two-prime CLAIM for the full TSC, JTR,
    ROR sectors; the invariant-shear sector undecided); the data of a possible exception: Non-Killing strain germs at
    the axis of class T: angular spectrum, continuation, data (X79) [8e514852, proved]. Finite sampling cannot certify
    an exception (Finite sampling cannot certify exceptionality in class T (X79) [464b3852, proved]).
  - Route (X79 REVIEW, Next steps 1): exceptionality at an ordinary centre is a parallel subbundle of rank > 6 for an
    explicit connection on the <= 14-dimensional bundle W_6; write its curvature and invariance conditions for the
    direction field (W_y, 1, -W_x) as PDE in W, U, V and decide the coupled system with normalized Grad-Shafranov at
    an elliptic critical point (finite type, Cartan-Kaehler). Q6's other seeds (X20's hyperboloidal pressure seed at
    higher contact, isodynamic seeds, X26's polynomial families) can be screened with the strain-jet engine in
    seconds.

#### X18's stage-L criterion in strain form: dim ker J_L = 4L - 1 + dim V_(L-1)(B) (X79) [96de3ac4]: proved
At a symmetric analytic or formal background with F(0) C(0) != 0 and nonvanishing Killing generator K (no guard on dp,
G or dF ^ dG; valid at the magnetic axis), for X18's full stage L >= 3 with both free profiles, dim ker J_L = 4L - 1 +
dim V_(L-1)(B), where V_n(B) is the space of degree-n jets v with div v = 0 and (Dv + Dv^T) B = 0 through degree n -
1. The regular nullity 5L + 13 is dim V_(L-1) = L + 14. V(B) depends only on the direction of B.
- [proved] Strain-jet reduction ... Grade: accepted in outline. The proof is a sketch built on X20's lifting
  (X20/strain_reduction.md); I read it and it is consistent, but it is not written line by line ... Independent
  numerical evidence is strong: ... 63 of 63 agree ... Missing for ACCEPTED: a line-by-line written proof of the order
  bookkeeping (or a symbolic identity at general stage) (X79 REVIEW, verdict 1). Cross-check: the referee's
  independent Cartesian engine for V_n(B) (vjet.py) against X18's Jacobian at 9 centres (Solov'ev c = 2 and 4 on and
  off the axis, midplane G = 0 points, a generic and a round axis), L = 7, 9, 10, 11 at 40009 and L = 7, 10, 11 at
  40031: 63 of 63 agree, including non-regular centres (round axis nullity 60, 65, 70). The criterion needs a 480 x
  495 matrix at L = 9 instead of 673 x 731; stage 15 costs seconds. Uses: Near-symmetry rigidity: X15, X18 Theorem 1
  [795c032a].
- Notes: The MHS analogue of MHS stage-L conditions in strain form (X24) [d3ebfed3, proved] for X18's full one-system
  Jacobian.

#### Finite type of V(B) at ordinary centres (X79) [936d52e4]: proved
Let B be a nonvanishing analytic field and x a centre with field-line curvature k != 0, nonzero trace-free transverse
shear sigma = M11 - M22 + i (M12 + M21) != 0 and Gamma = e2 . (2c + (M + M^T) k) != 0 (M the transverse block of DB in
a frame (e1, e2, B/|B|), c as in X79 type/two_step.md). Then the degree-m symbol of V(B) = {div v = 0, (sym Dv) B = 0}
has dimension m + 4 (m >= 2), its once-prolongable part dimension 5, and no degree-m initial term with m >= 4 extends
two degrees. Hence dim V_n = n + 9 + dim W_n for n >= 6 (W_n the image in 3-jets), formal germs converge, the germ
space has dimension <= 14 and is determined by 3-jets, and at a guarded symmetric centre dim ker J_L = 5L + 13 + (d -
6) for large L (d the dimension of the germ space).
- [proved] Finite type of V(B) ... Grade: ACCEPTED (proof read; the second-prolongation coefficient formulas (7), (10)
  checked through exact ranks, not re-derived symbolically). I re-derived the symbol and the first prolongation by
  hand (X79 REVIEW, verdict 2). Covers: all but the last clause (dim ker J_L at a guarded symmetric centre), which
  applies the strain form. With the referee's engine: random fields and the non-round Solov'ev axis give symbol
  dimension m + 4, one-step dimension 5 and two-step dimensions 4, 2, 0, 0, 0, 0 for m = 2..7; on sparse special
  fields the controls behave as predicted (sigma = 0 leaves 2, Gamma = 0 leaves 1). Formula dim V_n - dim W_n = n + 9
  holds on random fields for n = 5..14. The linear analogue of Finite type on U: vacuum germs off the umbilic locus
  are determined by their 5-jet (M21) [b3921fdc, proved] (nonlinear vacuum).
- [proved] Finite type of V(B) ... Grade: ACCEPTED (proof read; the second-prolongation coefficient formulas (7), (10)
  checked through exact ranks, not re-derived symbolically) (X79 REVIEW, verdict 2); Strain-jet reduction ... Grade:
  accepted in outline (verdict 1). Footing: the clause dim ker J_L = 5L + 13 + (d - 6) combines dim V_n = n + 9 + dim
  W_n with X18's criterion in strain form (X18's stage-L criterion in strain form: dim ker J_L = 4L - 1 + dim
  V_(L-1)(B) (X79) [96de3ac4, proved], in outline). Uses: X18's stage-L criterion in strain form: dim ker J_L = 4L - 1
  + dim V_(L-1)(B) (X79) [96de3ac4].
- Notes: The same counting of two prolongations could give uniform stage bounds for the nonlinear finite-type results
  and other symmetry classes (helical, screw) (X79 REVIEW, Tools and techniques).

#### At an elliptic axis the transverse shear does not vanish to order four (X79) [aa8cff2d]: proved
Let psi be analytic with a critical point at (R0, 0), R0 > 0, psi_zz != 0, and B = (psi_z e_R + I(psi) e_phi - psi_R
e_z)/R with I(0) != 0. Then the trace-free transverse strain of B has a nonzero Taylor coefficient of degree <= 4 at
the critical point, also for complex data; its nonzero set is open and dense near the axis.
- [exact] Transverse shear does not vanish to order four at the axis ... Grade: ACCEPTED. Independent re-derivation
  (review/core/t6_shear.py, t6_shear.txt, 57 s): ... Degree 0 forces the round Hessian; vanishing through degree 3
  forces W_zz^2 = 1/8 (as the lane says); degree 4 forces W_zz^2 = 3/28. So no solution with W_zz != 0 even over C
  (X79 REVIEW, verdict 3). Elimination degree by degree in the Taylor coefficients of W = int d psi / I, in the
  referee's own cylindrical strain and perpendicular frame. The lane's statement (real data) is weaker than what
  holds.
- Notes: With Finite type of V(B) at ordinary centres (X79) [936d52e4, proved] it gives ordinary centres next to every
  axis of class T.

#### Two-row axis test for class T (X79) [0f918f54]: partial
For a member of class T (Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B) germ (X79)
[54ffed61, proved]) let M_n be the meridional strain matrix of X79's axis/reduction.md (4) at the axis point and
delta_n the rank increase when the two rows A_x, A_y + Z_x (the meridional strain at the axis point) are appended. The
member is regular iff delta_n = 0 for some n. On a round axis, nullity 5L + 15 at one L >= 7 already implies
regularity, and a round exception has stage-9 axis rank <= 670.
- [exact] Two-row axis test ... Grade: non-round axis: accepted in outline. Round axis: accepted in outline, except on
  the subfamily whose normalized flux s is divisible by (R - rho)^2 + z^2 (both complex separatrices of the axis
  straight isotropic lines), where it is CLAIM (X79 REVIEW, verdict 8). Covers: every member of T whose normalized
  flux is not divisible by (R - rho)^2 + z^2 near the axis. The inverse-limit step (nested nonempty affine spaces give
  one formal germ with the given axis strain) is sound; "a non-Killing axis germ gives one with nonzero strain at the
  axis point" was re-derived and is ACCEPTED; the equivalence uses the E_all = E_15 fact off round and the
  continuation of Non-Killing strain germs at the axis of class T: angular spectrum, continuation, data (X79)
  [8e514852, proved] on round axes. Reproduced: strain_test.py, query.py --stages 7 8 9; the referee's engine gives
  delta = 2, 1, 0 at L = 7, 8, 9 for Solov'ev c = 4. axis/query.py is exact over Q in seconds for rational data: a
  positive certificate of regularity at the axis without guarded centres. Level exact: footing rule (the E_all = E_15
  fact rests on an exact elimination). Uses: Exceptional tokamaks: E_all = E_15, and exceptional iff an actual
  non-Killing V(B) germ (X79) [54ffed61]; Round axes of class T: excess nullity 5L + 15 at every stage (X79)
  [d458f1f4]; Non-Killing strain germs at the axis of class T: angular spectrum, continuation, data (X79) [8e514852].
- Round axis: accepted in outline, except on the subfamily whose normalized flux s is divisible by (R - rho)^2 + z^2
  (both complex separatrices of the axis straight isotropic lines), where it is CLAIM (X79 REVIEW, verdict 8). Covers:
  round members whose normalized flux is divisible by (R - rho)^2 + z^2 near the axis. Rests on the CLAIM sections 2-4
  of X79's continuation.md (X79 REVIEW, verdict 10(b)).
- Notes: Whether that subfamily exists: Class T: are there members whose normalized flux is divisible by (R - rho)^2 +
  z^2? (X79) [5362666b, open]. Whether one order n0 suffices for all regular members: Class T: is there a uniform
  order n0 with delta_(n0) = 0 at every regular member? (X79) [c3599c9c, open].

#### Off-round stage-9 axis rank drops in class T (X79) [deae1a77]: proved
For every a, d > 0 there is an analytic member of class T (Exceptional tokamaks: E_all = E_15, and exceptional iff an
actual non-Killing V(B) germ (X79) [54ffed61, proved]) with axis Hessian diag(a, d) and stage-9 axis rank <= 672 (a
truncated invariant shear through degree 8). The explicit member with (a, d) = (1, 2) has axis Jacobian nullities 59,
64, 68 at L = 9, 10, 11 and is regular at stage 11. So axis rank 673 at stage 9 is not necessary for regularity, and
the axis drop locus is not the round stratum.
- Off-round stage-9 axis drops ... Grade: ACCEPTED (exact) for the (1, 2) member; accepted in outline for all (a, d).
  ... This refutes the brief's working hypothesis (BRIEF.md part 1, BRIEF_NOTES "drop set is the round stratum") (X79
  REVIEW, verdict 5). Covers: the explicit member with (a, d) = (1, 2). The lane's X18 ranks at two primes and its
  exact meridional rank over Q (rerun); independently the referee's engine, from the normalized flux only (own
  Cauchy-Kovalevskaya solver): dim V_8, V_9, V_10 = 24, 25, 25 at 40009 and 40031, i.e. nullities 59, 64, 68 by the
  strain form. Rank over Q >= 672 from the primes and <= 672 from the exact jet. Checked by: X18's stage-L criterion
  in strain form: dim ker J_L = 4L - 1 + dim V_(L-1)(B) (X79) [96de3ac4, proved].
- [proved] Grade: ACCEPTED (exact) for the (1, 2) member; accepted in outline for all (a, d). ... The general
  construction (two 2x2 determinants -168d^2, -672ad^2) I read; X18 ranks at (a, d) = (3, 1) and (2, 5) are also 672
  at both primes (X79 REVIEW, verdict 5).
- Notes: A brief's working hypothesis ("the drop set is the round stratum", from random-line scans) is refuted;
  nothing in the graph stated it. Random-line scans cannot see a drop family fixed by data of degrees 5-8 (X79 REVIEW,
  Important). Inverse design against a proposed finite criterion is the cheap test before a brief adopts it.

#### Round axes of class T: excess nullity 5L + 15 at every stage (X79) [d458f1f4]: proved
At the magnetic axis of every round member (a = d, b = 0) of class T (Exceptional tokamaks: E_all = E_15, and
exceptional iff an actual non-Killing V(B) germ (X79) [54ffed61, proved]) and every L >= 7, dim ker J_L >= 5L + 15; at
L = 9 the axis rank is <= 671 on the whole round locus.
- [proved] Excess nullity at every round axis ... Grade: accepted in outline. The argument (two harmonic streams
  survive two prolongations when sigma = 0, plus 5 + (n+4) higher directions and 6 Killing fields) follows from item
  2's calculation ... Missing: the round second-obstruction statement written for all m with the same care as item 2
  (X79 REVIEW, verdict 6). The L = 9 certificate (determinants c_n d D^2, exact) reran. Referee's engine on Solov'ev c
  = 4 and a random round member: V_n - W_n = n + 11 and dim V_n >= n + 17 for n = 6..12, equality from n = 8. The two
  extra directions are high tails that never carry axis strain (X79 REVIEW, What it answers); elementary divisors 2j,
  2j along rays: CLAIM (verdict 7). Uses: X18's stage-L criterion in strain form: dim ker J_L = 4L - 1 + dim
  V_(L-1)(B) (X79) [96de3ac4]; Finite type of V(B) at ordinary centres (X79) [936d52e4].
- Notes: Round axes therefore never pass the axis-rank test; the axis strain decides: Two-row axis test for class T
  (X79) [0f918f54, partial].

#### Non-Killing strain germs at the axis of class T: angular spectrum, continuation, data (X79) [8e514852]: proved
For members of class T (Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B) germ (X79)
[54ffed61, proved]): (a) at the axis the strain germ space (germs of V(B) along the axis) is finite-dimensional,
annihilated by some p(L_K) of degree <= 165, and a germ is fixed by its meridional one-jet along the axis arc; (b)
every exceptional member whose normalized flux s is not divisible by (R - rho)^2 + z^2 near the axis has an analytic
non-Killing strain germ at its magnetic axis, round axes included, and formal axis germs converge; (c) for such
members, the Cauchy and profile data of a member with a non-Killing axis germ are fixed above flux degree 7 by
finitely many scalars, and with profiles and all other coefficients fixed, on every nonzero real Cauchy line at a
degree m >= 10 at most 330 settings can be exceptional (at most 165 circles in the harmonic plane), off round at most
8 from m >= 7. So E_all has unbounded codimension, and if E_all meets T no uniform stopping order exists for the
two-row test.
- [exact] Axis germs: finite angular spectrum and continuation across a round axis ... (a) accepted in outline ... (b)
  Section 1 of continuation.md accepted in outline for every member whose normalized flux is not divisible by (R -
  rho)^2 + z^2 ... Sections 2-4 (both separatrices straight isotropic ...) are CLAIM (X79 REVIEW, verdict 10); Inverse
  design at the axis ... (a) accepted in outline: structure and the h-coefficient checked; the closure formulas (3),
  (4) not re-derived. (b) accepted in outline ... for round axes conditional on item 10(b). These are bounds on
  candidates; no exceptional member is produced (verdict 11). (a): injectivity and mode equations checked by hand; an
  independent angular pencil confirms ker M(t) in ker P for n = 5..9 on generic, round and four special fluxes, and t
  = 0, +-i give exactly the Killing modes; missing an independent derivation of the curvature identities (3), (4).
  (b): symbol (B x n)(n.X)^j, non-characteristic crossing det = 2(B . xi)^3, characteristic divisors through the axis
  are components of s = 0, Hartogs on the punctured bidisk. Non-round axes need no continuation. The subfamily with s
  divisible by (R - rho)^2 + z^2 (both axis separatrices straight isotropic lines) is CLAIM (continuation.md Sections
  2-4). A finite semialgebraic test of unknown order decides the joint formal problem: CLAIM (verdict 11(c)). Level
  exact: footing rule ((b) rests on Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B)
  germ (X79) [54ffed61, proved], level exact). Uses: Exceptional tokamaks: E_all = E_15, and exceptional iff an actual
  non-Killing V(B) germ (X79) [54ffed61]; Finite type of V(B) at ordinary centres (X79) [936d52e4].
- Notes: The CLAIM-level exception must stay in every round-axis statement that uses the continuation (X79 REVIEW,
  Important): Class T: are there members whose normalized flux is divisible by (R - rho)^2 + z^2? (X79) [5362666b,
  open]. The angular decomposition by exponent lambda: Angular sectors of a non-Killing axis germ in class T (X79)
  [6d396765, partial].

#### Angular sectors of a non-Killing axis germ in class T (X79) [6d396765]: partial
Decompose a non-Killing strain germ at the axis of a member of class T (Exceptional tokamaks: E_all = E_15, and
exceptional iff an actual non-Killing V(B) germ (X79) [54ffed61, proved]) by its angular exponent lambda (Non-Killing
strain germs at the axis of class T: angular spectrum, continuation, data (X79) [8e514852, proved], (a)). No such germ
has a component in any of these sectors: (i) round rotational Jordan (lambda = 0, source alpha d_phi + beta d_z, alpha
!= 0) at a round axis; (ii) tilted translational Jordan; (iii) centred tilted lambda != 0 with zero axis value; (iv)
real lambda != 0 with pure meridional shear at a round axis; (v) round lambda = +-i generalized eigenspaces beyond the
Killing fields; and in the invariant-shear sector (lambda = 0, strict) only finitely many candidates over (f3, V0, S2)
exist at every admissible axis Hessian, with candidate fibre dimension <= 1 at generic Hessian.
- [accepted in outline] Round rotational Jordan (lambda = 0, source alpha d_phi + beta d_z, alpha != 0), h = 0
  excluded ... ACCEPTED (exact, computer-assisted; single implementation of the recursion) ...; Tilted translational
  Jordan, generic Hessian excluded ... ACCEPTED (exact, computer-assisted ...); Centred tilted lambda != 0 with zero
  axis value: slice (l, beta, g) = (3, 1, 4) excluded; generic Hessian excluded ... ACCEPTED (exact ...); Invariant
  shear: finitely many candidates over (f3, V0, S2) at every admissible Hessian ... ACCEPTED (exact, computer-assisted
  ...); Real lambda != 0, pure meridional shear, round axis ... generic (lambda^2, d^2) excluded: ACCEPTED (exact,
  computer-assisted ...) (X79 REVIEW, verdict 14). Covers: (i) for h = 0 (round axis, all g > 0, all profiles and mode
  data); (ii) and (iii) at generic Hessian, (iii) also on the slice (l, beta, g) = (3, 1, 4); the finiteness of
  invariant-shear candidates; (iv) at generic (lambda^2, d^2) on the sub-chart A_x(0) = 0. Necessary-condition
  (candidate) results. The sector computations themselves are ACCEPTED (exact, computer-assisted) (verdict 14); the
  grade is in outline by footing: the angular decomposition, Non-Killing strain germs at the axis of class T: angular
  spectrum, continuation, data (X79) [8e514852, proved] (a), is in outline. The first-order reductions were checked
  independently (sympy, the referee's own cylindrical strain formulas: the centred and Jordan modes reduce exactly to
  the lane's equations); the higher-degree recursions (slot bookkeeping) were not re-derived; the lane's rational
  residual checks at witnesses pass on rerun. Single implementation of the recursions. Uses: Non-Killing strain germs
  at the axis of class T: angular spectrum, continuation, data (X79) [8e514852].
- [exact] Same, pressure relation at degree 4 and proper (h, g)-only obstruction for h != 0 ... accepted in outline;
  ... Same, line (l, t) = (3, 1) for all g != 0; candidate Hessians of dimension <= 1 in (l, t, g) ... accepted in
  outline ...; lambda = -2b and the six-scalar reduction accepted in outline; ... Invariant shear: nine necessary
  equations in eight numbers ... accepted in outline; Invariant shear: candidate fibre dimension <= 1 at generic
  Hessian and at (1, 2) ... accepted in outline (X79 REVIEW, verdict 14). Covers: (ii) on the line (l, t) = (3, 1) for
  all g != 0, candidate Hessians of dimension <= 1; the candidate fibre dimension <= 1 in the invariant-shear sector
  at generic Hessian. Level exact: footing rule (rests on Non-Killing strain germs at the axis of class T: angular
  spectrum, continuation, data (X79) [8e514852, proved], level exact). Uses: Non-Killing strain germs at the axis of
  class T: angular spectrum, continuation, data (X79) [8e514852].
- TSC1/2, JTR1/2, ROR1/2 "UNIT" from msolve -g 1 -l 44 at 40009 and 40031, guards as Rabinowitsch inverses ...; read
  correctly (two-prime CLAIM each, as the lane says) (verdict 15); Invariant shear at (a, d) = (1, 2), six inputs
  free: unit ideal at 40009 and 40031 ... two-prime CLAIM (verdict 14). Covers: (ii) and (iii), and (i) for h != 0,
  off the Rabinowitsch guards: ell V0 t g (ell - t) != 0 (TSC, JTR), mu a b (1 - b) (-a - 2 mu (1 - a)^2) != 0 (ROR)
  (verdict 15); the invariant-shear sector at (a, d) = (1, 2) with six inputs free (no candidate). Primes: 40009,
  40031. Inputs regenerated from the pinned commits reproduce bit for bit; each slurm log's checkout line matches its
  pin. SHU1/2 (the universal invariant-shear system): killed at the 348 GB cap, no answer. Requests: X79/TSC1,
  X79/TSC2, X79/JTR1, X79/JTR2, X79/ROR1, X79/ROR2, X79/SHU1, X79/SHU2.
- Round lambda = +-i generalized eigenspaces are Killing ... Grade: CLAIM. Two reproductions rerun and match ...
  Missing: an independent engine for the lambda = i Jordan system and a check that the case split is exhaustive (X79
  REVIEW, verdict 13). Covers: (v). Discarding a degree-32 factor and a quadratic mod 40009 is valid only if reduction
  mod p commutes with the resultants (leading coefficients nonzero mod p), not verified.
- Missing: Characteristic-zero certificates for the two-prime units TSC, JTR, ROR (lift a sparse Nullstellensatz
  identity or use exact low-dimensional minors; X79 REVIEW, open question 5); (v) CLAIM (verdict 13: an independent
  engine for the lambda = i Jordan system and a check that the case split is exhaustive are missing); (iv) off the
  sub-chart A_x(0) = 0 and at special (lambda^2, d^2); the invariant-shear sector itself: the universal
  eight-parameter system (SHU1/2 ran out of memory at 348 GB) -- is it empty over Q (X79 REVIEW, open question 4)?
- Notes: No exceptional member was found and none was excluded in general (X79 REVIEW, What it answers). The
  recommended next step is the exceptional-direction-field system: exceptionality at an ordinary centre is a parallel
  subbundle of rank > 6 for an explicit connection on the <= 14-dimensional bundle W_6, PDE in the normalized flux and
  the profiles U = I', V = P'/I (X79 REVIEW, Next steps 1).

#### Finite sampling cannot certify exceptionality in class T (X79) [464b3852]: proved
The round member of class T (Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B) germ
(X79) [54ffed61, proved]) with R0 = 2, I = 1, P(psi) = 3/2 - 3/[2 (1 - 2 psi)^2] and Cauchy data on R = 2
interpolating a guarded hyperboloidal exception (axis Hessian 12 Id) has Jacobian nullities 59, 74, 89 at L = 9, 12,
15 at both z = 7/240 and z = 9/380 on R = 2, while it is stage-9 regular at z = 1/200 (G = 23/4, dF ^ dG(d_R, d_z) =
414, nullity 58). The construction interpolates the exception to any prescribed order at any finitely many points of
the Cauchy line, with a regular member.
- A family that defeats any finite sampling ... Grade: ACCEPTED (exact) for the rational example; construction
  accepted in outline. Lane rerun PASS (1.7 s). Independent: the check agent rebuilt the fields from the closed-form
  hyperboloid ... 59, 74, 89 at both sample points and 58 at the witness, two primes; G and dF^dG exact in sympy (X79
  REVIEW, verdict 12). Covers: the rational example. Every member is regular at the witness because the perturbation
  carries (z - z*)^15. Scope: sample points on the Cauchy line R = R0; no lower bound on the nested-torus tube, so the
  samples need not lie inside it.
- [proved] Grade: ACCEPTED (exact) for the rational example; construction accepted in outline (X79 REVIEW, verdict
  12).
- Notes: A caution: excess nullity at finitely many centres, at any stages, does not show that a member is
  exceptional.

#### Class T: are there members whose normalized flux is divisible by (R - rho)^2 + z^2? (X79) [5362666b]: open
(X79 REVIEW, open question 2.) Are there members of class T (Exceptional tokamaks: E_all = E_15, and exceptional iff
an actual non-Killing V(B) germ (X79) [54ffed61, proved]) whose normalized flux s is divisible by (R - rho)^2 + z^2
near the axis (both complex separatrices of the axis straight isotropic lines)? If there are none, or all of them are
regular, the round-axis continuation and the two-row test on round axes hold without the CLAIM-level exception.
- Notes: Small: if they form a small family, run the two-row test on it in exact arithmetic (X79 REVIEW, Next steps
  2). It is the only CLAIM-level exception in Two-row axis test for class T (X79) [0f918f54, partial] and Non-Killing
  strain germs at the axis of class T: angular spectrum, continuation, data (X79) [8e514852, proved].

#### Class T: is there a uniform order n0 with delta_(n0) = 0 at every regular member? (X79) [c3599c9c]: open
(X79 REVIEW, open question 3.) Is there a uniform order n0 such that the two-row axis increment delta_(n0) of Two-row
axis test for class T (X79) [0f918f54, partial] vanishes at every regular member of class T? If E_all meets T there is
none; the moving-centre stage 15 of Exceptional tokamaks: E_all = E_15, and exceptional iff an actual non-Killing V(B)
germ (X79) [54ffed61, proved] is uniform.

## Closed elliptic axes: (N), (N_sigma) (the geometric route, round 13)

(N) is the closed-axis conclusion of Theorems G, G* and (with stellarator symmetry) Theorem 1 without their finite
inputs; parts are classes on which it is proved. The degenerate-axis route is stopped (X62 REVIEW).

### (N), (N_sigma): no exactly QS vacuum field with a closed elliptic axis (M126 brief; statements/N_closed_axis.md)

#### (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88]: partial
(N) (`swarm/M126/BRIEF.md`): no pair (B, u) of C^2 fields near an embedded closed curve Gamma has curl B = 0, div B =
0, div u = 0, [u, B] = 0, u.B = 1, B != 0 tangent to Gamma and u || B on Gamma, and Gamma elliptic (the Hessian of psi
on the normal planes definite, where d psi = (B x u).dx). Equivalently (N_h) of `statements/N_closed_axis.md`: h_F >=
0 for every QS germ along a closed axis. It is the closed-axis conclusion of Theorem G [6493f896, proved] and Theorem
G* [d9e8e3c6, proved] without (AXG'_L) and (A*_L).
- Missing: The generic case: axes far from circles, noncircular spherical curves and Killing jets along the whole axis
  (near noncircular planar curves bound-free only where the closure-moment test holds; rotationally symmetric planar
  curves, ellipses and field-period shapes included, and curves of constant width only with a sextupole bound, in
  outline); thin tubes (unbounded multipoles near the circle). A proof must use levels >= 3, the definiteness of the
  metric and Euclidean flatness beyond the scalar Bochner identity; through level 4 it must use (III) pointwise.
- Notes:
  - (N) <=> u is Killing (M126 brief); (N) <=> h_F >= 0 is a restatement, not a reduction: Loop identities (S4.1) and
    (LM) on a closed QS axis (M126) [4e61c220, proved]. Any proof must use the definiteness of the metric: Signature:
    a Killing pair with an elliptic closed axis in R^{2,1} (M126 Theorem 2) [1120cdc4, proved], and flatness beyond
    the scalar Bochner identity: Scalar Bochner is not enough: positive-definite curved QS tubes with h_F < 0 (X65)
    [3ce08a68, proved].
  - Sufficient conditions, not shown equivalent: (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044,
    partial] and the stronger (R4^hel): non-Killing solutions of levels <= 4 other than the four helical points (M132)
    [85a384b9, partial]; (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361, refuted] is refuted by P*: a
    real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c,
    proved], which does not touch (N). (R5) holds iff every solution of levels <= 5 has constant curvature (X73). The
    degenerate-axis system (Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]) is only a
    corner: a complete limit theorem gives (N) for small W|_Gamma with bounded constants, and only after the
    bound-free scaling step at level 4 (Level-4 regularised limit: the degenerate-axis system without assumed bounds
    (X60 open question 3) [15799ba1, open]; X63 REVIEW, What it answers); the passage to the limit by compactness is
    modelled on Circle isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e, proved].
    Near the circle without a tube bound: (N) near the circle without a tube bound (thin tubes; M126 open question 3)
    [9ff16166, open].
  - Structure at W != 0: Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f,
    proved], Level-3 loop identity and its W -> 0 limit criterion (X60) [bb2e13e1, proved], Level 3 on the curve of
    metrics at W != 0: the work term (X63) [bfab2817, proved]; X59's limit mechanics does not lift: No finite-order
    first integral of level 3 at W != 0 (X63) [7fe43306, proved]. Level-2 sign criteria (Loop identities (S4.1) and
    (LM) on a closed QS axis (M126) [4e61c220, proved], Level-2 sign criterion, strain beats rotation (X63; no QS
    input beyond level 2) [db986b4a, proved]) cannot decide (N). Averaging the metric over the circle action gives a
    strict area excess on shrinking elliptic flux tori, but its limit depends only on the level-2 curve of metrics; it
    decides nothing beyond level 2 (X65 REVIEW, verdict 5).
  - The formal near-axis question in X28's formulation: Q8. Near-axis closed non-planar curves at third order
    [4b1dee36, partial]. Pressure: not touched by the lanes of round 13 (M126 REVIEW, What it answers).
  - New classes (round 14): (N) for axes of constant curvature on an arc (X73 referee) [9a2c8571, proved]; (N) near
    noncircular planar axes passing the closure-moment test, bound-free (X65) [a136e2f9, proved], open where the test
    loses rank: (N) near rank-loss planar axes without a sextupole bound (X65 open question 1) [b8ef555f, open].
  - What a proof through level 4 must use: (III) pointwise. Closed embedded elliptic axes satisfy (L2), (I), (II) with
    nonconstant Xi4 (Closed embedded elliptic axes carry the level-<=4 flow X without (III) (X67) [4f93b5f8, proved]);
    the closure functionals, the mean and the Maxwell pressure moments do not detect (III) (The closure functionals
    and the mean do not detect (III) (X67) [9ca6d183, proved]). The closure differential (delta kappa, delta tau) ->
    se(3) has rank six on every closed curve with kappa > 0 (X67 REVIEW, verdict 3, ACCEPTED): closure in R^3 adds
    only two scalar conditions per field period.
  - The hypothesis kappa > 0 of the near-axis hierarchies is automatic: an (N)-pair has u != 0 tangent to the axis and
    u(|B|) = 0, which force nowhere-zero axis curvature (Axis dichotomy for a smooth (W) generator at a nondegenerate
    elliptic axis (X76 Section 2) [d062b43e, proved], X76 REVIEW verdicts 3-4).
  - Component map of the flatness system relative to B (X77): curved non-Killing models exist for {Ric(B, B), R} at
    all matched elliptic data (Two scalar curvature equations are not enough: curved non-Killing tubes with Ric(B, B)
    = R = 0 (X77) [3533ee53, proved]), for the traceless transverse block D (a matched elliptic tube with resonant
    return, ACCEPTED for curvature and bundle structure; closure and embedding on finite covers CLAIM; X77 REVIEW
    verdict 10) and for the mixed block C (a shell with W nowhere zero, no regular core; ACCEPTED, verdict 11); with
    pressure an umbilic F = 0 shell with C = 0 (ACCEPTED, verdict 16). Implications: Bianchi reductions of the
    flatness system in the bundle form (X77) [8c538d6a, proved]. Open (X77 REVIEW, open questions 4, 5): {C, D} in
    vacuum (non-Killing QS metrics with Ric = c g + h dchi^2, (c, h) != 0, closed fibres and a regular elliptic
    core?), the pairs {A, C}, {A, D}, {R, C}, {R, D} (A = Ric(B, B)) and X65's pair {Ric(B, B), Ric(B, K)} at a closed
    elliptic core; and, for a flat metric at noncentral return, is the Hessian work in X77's closed-fibre index
    identity (7) signed (open question 6; the identity lives on the core, at level-2 axis data)?

##### (N_sigma): (N) for stellarator-symmetric fields [7f470209]: partial
(N_sigma) (`swarm/M126/BRIEF.md`): (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial]
with the extra hypothesis of stellarator symmetry: sigma a rotation by pi about a line, sigma(Omega) = Omega,
sigma(Gamma) = Gamma, d sigma B(x) = -B(sigma x). It is the conclusion of Theorem 1 [c288533e, proved] without (AX).
- Is "the conclusion of Theorem 1" the statement (N_sigma) [7f470209]? Yes, the same statement. ... Theorem 1 is
  slightly stronger, so Theorem 1 => (N_sigma) holds exactly. ... CLAIM (composed here; inputs CLAIM). Theorem 1's
  finite input, (AX) at finite stages [71997388], holds at CLAIM level on its whole domain, with no exceptional set
  ... Hence, by Theorem 1 [c288533e] (ACCEPTED as an implication), (N_sigma) [7f470209] holds at CLAIM level for every
  field. The composition is a pointer argument, and I accept it. The conclusion's grade is CLAIM
  (swarm/ORCH/review_R14_composed_claim.md, verdicts 3, 4). The R14 strategy panel's composed claim
  (rounds/R14/strategy/opus.md Sec. 1), refereed read-only. Inputs: (i) at stage 11 on all complex (h0, g0, s0) with
  g0 s0 != 0, which contains D_ell, unit mod 65521 and 65519 (0ff527cf, d8c90967); the (ii-a) first target at stage 17
  on all (h0, g0) with g0 != 0, mod 2147483647 only, a membership, not a unit (7be14893); the (ii-a) second target and
  (ii-b) exact at stage 10 (dc3f3ff7, cefabb8d); each part at its own stage (X40 REVIEW verdict 13). g0 = 0 cannot
  occur at a crossing of a field as in Theorem 1 (definiteness gives g v > 0). Two different gaps to exact: for (i)
  the characteristic-0 lift of a unit ideal (X50's valuative criterion; M93's cases), for (ii-a) an exact certificate
  (CERT21D), since a membership mod p does not imply one over Q. Uses: Theorem 1 [c288533e]; Scope of (AX) in Theorem
  1: the elliptic region D_ell (M65) [6394de0d]; (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf]; (AX)(i) at
  stage 11 on the plane h0 = 0 (M88 referee, confirmed) [d8c90967]; (AX)(ii-a) first target at stage 17 on the whole
  plane (M120 part (b)) [7be14893]; (AX)(ii-a) second target [dc3f3ff7]; (AX)(ii-b) [cefabb8d].
- Missing: As for (N), on the stellarator-symmetric class; at CLAIM through Theorem 1, exact only off the set S0 =
  pi(E_T(R)) cap Z(R) cap D_ell of crossing data with s0 != 0, of dimension <= 2 (evidence and notes below).
- Notes:
  - Every part of (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] gives it on its
    symmetric members; in the symmetric class near symmetric helical Killing jets: (N_sigma) near symmetric helical
    Killing jets (M126 Theorem 7, Corollary 7.3) [fca6d7dc, proved].
  - X60's corollary for orientation-reversing symmetries does not cover stellarator symmetry (X60 REVIEW, Errors 2).
    The symmetric degenerate-axis system has a_G = d_FG = 0 (Stellarator-symmetric degenerate-axis system: a_G = d_FG
    = 0 and corollaries (X59 referee) [a385a5cf, proved]); it is settled at a_F = 0 (Degenerate-axis system at a_F =
    a_G = 0: every periodic solution is a circle (X62) [409e2084, proved]) and open at a_F != 0 (Degenerate-axis
    system: is every closed solution a circle? [7e947c5b, partial]).
  - At CLAIM through Theorem 1 [c288533e, proved], with no exceptional set: its hypothesis (AX) at finite stages
    [71997388, partial] has CLAIM evidence on all of D_ell (evidence above). Exact today, with no CLAIM used:
    (N_sigma) holds for every field whose normal-form data at one of its two crossings lie outside S0 = (pi(E_T(R))
    cap Z(R) cap D_ell) cup ((pi(E_A(R)) cap D_ell,0) x {0}), of dimension at most 2 (Theorem 1, container form:
    (AX)(i) replaced by pi(E_T(R)) [30948700, proved] Remark C1, Theorem 1, restricted container form: pi(E_T(R)) cup
    (pi(E_A(R)) x {0}) [4fdfb117, proved]); its s0 != 0 part lies in the unexpanded hypersurface {h0 g0 s0 Delta = 0}
    of degree <= 39,259. (`swarm/ORCH/review_R14_composed_claim.md`, verdict 4.) The s0 = 0 piece has dropped out
    (round 15): (AX)(ii-a) first target at stage 17 on the whole plane (M120 part (b)) [7be14893, proved] is exact
    (CERT21F), so of the two gaps to exact in the composed claim only (i) on pi(E_T(R)) cap D_ell is left, the
    characteristic-0 lift of (AX)(i) at stage 11 on h0 g0 s0 != 0 (M88) [0ff527cf, open] and (AX)(i) at stage 11 on
    the plane h0 = 0 (M88 referee, confirmed) [d8c90967, open] (M120 REVIEW, Addendum 2026-12-03, What it means 1).
    Exact today: (N_sigma) for every field whose data at one crossing lie outside S0.
  - Through the near-axis route: sufficient is (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044,
    partial] for symmetric germs ((R5_sigma)); (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361, refuted]
    is refuted by a symmetric point. Proved on further classes: (N) for axes of constant curvature on an arc (X73
    referee) [9a2c8571, proved] (all axes of constant curvature) and (N) near noncircular planar axes passing the
    closure-moment test, bound-free (X65) [a136e2f9, proved] (its example curve is stellarator-symmetric, a mirror
    line in its plane; its neighbourhood contains stellarator-symmetric nonplanar axes on which level 2 allows
    ellipticity; planar references with N_fp-fold field-period symmetry lose rank in the test; X65 REVIEW, verdict 4).
  - M128's Job S (one random symmetric constant point, CLAIM) is not evidence for (N_sigma): it is blind to special
    constants, where P* lies (M128 REVIEW_JOBS, Relation to the graph); it is kept under (R4^hel): non-Killing
    solutions of levels <= 4 other than the four helical points (M132) [85a384b9, partial].

###### (N_sigma) near symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3) [fca6d7dc]: proved
A stellarator-symmetric QS germ (vacuum, W != 0 on the axis) whose 12-jet of axis data at a symmetric axis point is
near M126's jets A, B, C, D (elliptic), E or H (hyperbolic), or near an open set of symmetric Killing jets around
them, has u Killing. Hence (N_sigma): (N) for stellarator-symmetric fields [7f470209, partial] holds on that open
class. Jet order 11 is not enough.
- Lemma 7.1, Lemma 7.2 (symmetric germs have symmetric jets; the detuned direction makes every symmetric Killing jet
  degenerate) ... ACCEPTED (M126 REVIEW, verdict 11); Theorem 7 and Corollary 7.3 (in the stellarator-symmetric class
  the symmetric helical Killing germs are isolated; (N_sigma) on the corresponding open class) ... ACCEPTED (exact +
  proof) (verdict 12). Own code: rank dF_12(p_B) = 28 = dim - 10, kernel Killing (9) + R v_e, D^2F_12[v_e, v_e] not in
  Im dF_12 (in the image at m = 11). The proof of (c) uses constant rank along the symmetric Killing family, a
  one-variable reduction and ODE uniqueness through Proposition 7.1. Uses: Levels <= 4: a flow on 9 dimensions with
  one conserved function (M126 Prop. 7.1) [7f4c1a9f]. Tools: M126's near-axis hierarchy, levels <= 4 (vacuum,
  strong-QS form).
- Notes:
  - Lemma 7.2: within levels <= 4 every symmetric Killing jet has one first-order deformation (the detuned direction),
    so the stage-11 injectivity at the symmetric jets of the (AX) programme (Normalized Gamma11 is finite (X41)
    [a43ac028, proved], The v_s0 = 0 half of J11 along the symmetric jets is injective [5dcb6653, proved], Local
    rigidity at the constructed Gamma11 backgrounds (X41) [812095de, proved]) must use higher levels. Theorem 7
    corroborates those facts and covers less; the truncations differ (M126 REVIEW, Relation to the graph).
  - Non-symmetric germs near a symmetric Killing jet: M126 open question 4 (Remark 7.4).

##### (N) near the circle without a tube bound (thin tubes; M126 open question 3) [9ff16166]: open
(N) near the circle for fields bounded on a fixed tube (M126 Theorem 13) [bebcf961, proved] without the hypothesis
that B is a bounded vacuum field on a tube of fixed radius around the axis; equivalently Circle isolated among
level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e, proved] without its frequency hypothesis
||dev||_H9 <= Lambda ||dev||_H8 (unbounded sextupole or octupole). Also Theorem 13(b) without its logarithmic
condition (a possible resonance at nu = +-kappa^2/W|_Gamma).
- Missing: The regime of unbounded multipoles: a degenerate quasilinear system with real characteristics near nu ~
  1/|Q| (M126 REVIEW, open question 3 and Next steps 3).
- Notes: X59 REVIEW open question 5 and Next steps 2: in M126's sheared X1 the coefficient of Q'''' is exactly
  -8i|K|^2 conj(Q), so the derivative estimate of Degenerate-axis system: the circle is isolated in C^11 (X59, first
  target) [6fe77f98, proved] should remove the frequency hypothesis for C^k-close axes with bounded sextupole and
  octupole; not checked. At W = 0 and a_F = a_G = 0 the circle is isolated in C^0 of kappa (Degenerate-axis system at
  a_F = a_G = 0: uniform and C^0 rigidity (X59) [9b6d2132, proved]); whether that survives at small W != 0: X59
  REVIEW_2, open question 4.

##### (N) near the circle for fields bounded on a fixed tube (M126 Theorem 13) [bebcf961]: proved
For N >= 1 and r0, Bmax > 0 there is delta > 0 such that no pair as in (N): no exactly QS vacuum field with a closed
elliptic axis [2f15dd88, partial], with |B| = 1 on an axis of length 2 pi N and B a vacuum field with |B| <= Bmax on
the tube of radius r0 around the axis, has ||kappa - 1||_H8 + ||tau||_H8 <= delta (equivalently, sup-norm closeness
with another delta). Nothing is assumed about the region where u exists; delta is not explicit.
- [proved] Theorem 13 ((N) near the circle for fields that are bounded vacuum fields on a tube of fixed radius) ...
  Accepted in outline ... Missing for ACCEPTED: written proofs of the quoted analytic facts (analyticity of X1^reg
  from H^10 x H^9 to H^5 with a uniform remainder bound; the solution operators of the two scalar ODEs; the bound on
  R(nu) including the terms from y1, y2 and the implicit function of (R)) (M126 REVIEW, verdict 22). The two exact
  facts behind step (3), the principal symbol and the coefficient -8i|K|^2 conj(Q) of the fourth derivative of Q, are
  confirmed by `review/C_thin/`; they are inputs (M126 REVIEW, Errors 1). Part (b): u is Killing under a logarithmic
  condition. Uses: Circle isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e]; Loop
  identities (S4.1) and (LM) on a closed QS axis (M126) [4e61c220]. Tools: M126's near-axis hierarchy, levels <= 4
  (vacuum, strong-QS form).
- Notes:
  - M126's headline unconditional partial result for (N) (M126 REVIEW, Important); it gives the conclusion of Theorem
    G [6493f896, proved] near circles without (AXG').
  - Open: thin tubes, i.e. without the tube bound ((N) near the circle without a tube bound (thin tubes; M126 open
    question 3) [9ff16166, open]). X60's neighbourhoods ((N) near noncircular spherical axes (X60 sign theorem)
    [545314ce, proved]) degenerate exactly at the circle; uniformity: X60 REVIEW open question 5.

##### (N) near the circle in formal and finite-dimensional families (M126 Theorems 9-11) [58c23834]: proved
Formal families of solutions of levels <= 4 along closed axes converging to a circle, with W|_Gamma not identically 0
and bounded sextupole and octupole, have h_F > 0; if W|_Gamma -> 0 they are circles with constant data to all orders
(M126 Corollary 9.1, Theorem 10). In every finite-dimensional real-analytic family of closed curves a neighbourhood of
a circle contains no axis of a pair as in (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88,
partial] with bounded sextupole and octupole (Theorem 11, Corollary 11.1).
- [proved] Theorems 9, 9', 9'', Corollary 9.1, Theorem 10, Corollary 10.1 ... Accepted in outline ... Missing for
  ACCEPTED: a line-by-line check of the order and frequency bookkeeping (M126 REVIEW, verdict 19); Theorem 11 and
  Corollaries 11.1, 11.2 ... Accepted in outline ... It rests on Theorem 10 (verdict 20). Exact inputs ACCEPTED:
  Propositions 7.10, 7.12, 7.14, 7.15 (verdicts 17-18); Propositions 7.8, 7.9, 7.11, 7.13 are CLAIM (lane engine) and
  not needed beyond 7.12. Missing: Theorem 10 steps (3)-(4), Theorem 9' Steps 0-1, Theorem 9'' Steps 1-2. Uses: Loop
  identities (S4.1) and (LM) on a closed QS axis (M126) [4e61c220]. Tools: M126's near-axis hierarchy, levels <= 4
  (vacuum, strong-QS form).
- Notes: M126 Proposition 7.8(d) and Theorem 9(i) correspond to X28's nearly circular vacuum axes (Nearly circular
  vacuum axes: nu = O(eps^2) with an indefinite coefficient (X28) [cfe5763e, proved]). The stronger near-circle
  results: Circle isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e, proved], (N)
  near the circle for fields bounded on a fixed tube (M126 Theorem 13) [bebcf961, proved].

##### (N) near nondegenerate Killing axis jets (M126 Theorem 5, Corollary 5.1) [07a01a20]: proved
A QS germ (vacuum, W != 0 on the axis) whose 11-jet of axis data at one axis point is near a nondegenerate Killing jet
has u Killing. Hence no pair as in (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] has
an axis point at which the 12-jet of B is that close to such a germ. The nondegenerate Killing jets (two rank
conditions) are an open subset of the Killing family; it contains the exact jets p0, p1 (elliptic helices), a
hyperbolic helix and a hyperbolic axisymmetric circle without up-down symmetry, but not the Q = 0 jets nor the
stellarator-symmetric ones.
- Theorem 5 and Corollary 5.1 (local rigidity at third order near nondegenerate Killing axis jets; (N) on the open set
  of tubes C^12-close at one axis point to such a germ) ... ACCEPTED (exact + proof) (M126 REVIEW, verdict 8). Ranks
  of the prolonged jet map for m = 5..13 recomputed with own code over Q(i), twice; the kernel at m = 11-13 is exactly
  the 9-dimensional Killing tangent space; 12 random rational Killing jets are nondegenerate. Q = 0 jets have rank dim
  - 11, symmetric ones dim - 10 (at the tested jets and on an open subset: M126 REVIEW, Errors 2). Tools: M126's
  near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - Re-derives M23 Lemma 4 (Helices are isolated third-order vacuum solutions (M23 Lemma 4) [b353ee87, proved]) and
    adds the germ statement and the open class.
  - The analogue at axis points (G = 0) of Near-symmetry rigidity: X15, X18 Theorem 1 [795c032a, proved], which works
    on U (G != 0).

##### (N) for quadrupole-free axes (M126 Theorem 6) [5c076437]: proved
An elliptic QS germ (vacuum, W != 0 on the axis) with Q = 0 on an arc of the axis (vanishing normal Hessian of the
potential) has u Killing. So (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] and
(N_sigma) hold for pairs whose potential has vanishing normal Hessian along an arc of the axis.
- [proved] Theorem 6 (quadrupole-free axes: Q = 0 on an arc of an elliptic germ => u Killing; (N), (N_sigma) for such
  pairs) ... ACCEPTED. The two polynomial identities used are confirmed with the independent polynomials and with the
  lane's (M126 REVIEW, verdict 5). Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes: Re-derives M23 Lemma 5 (Zero-quadrupole vacuum axes fail third order unless helical (M23 Lemma 5, X31)
  [999338b7, proved], accepted in outline there) with an independent check. Extended to every sign of h_F (real data,
  level 4; complex data, level 5): Quadrupole-free axes at every sign of h_F: Killing at level 4 (real), at level 5
  (complex) (X73) [8af2d63b, proved].

##### No analytic family of (N)-pairs starts at an axisymmetric field (M126 Theorems 8-8'') [eb26a91d]: proved
Let (B_eps, u_eps) satisfy items 1-2 of (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88,
partial] on a fixed solid torus, real-analytic in (x, eps), with B_0 axisymmetric. Then no sequence eps_j -> 0 gives
pairs as in (N) with axes converging in the torus. For B_0 = c grad(phi) the family consists of symmetric fields, and
the hypotheses may be put on B_eps alone (non-collapsing QS tubes); for limit fields phi + f with f = O(dist^3) (a
hexapole or higher) the proof rests on M126's Proposition 7.6 (linearised rigidity).
- Proposition 7.6 (linearised rigidity at chi0 = phi + f, f = O(dist^3)) ... ACCEPTED (exact + proof) (M126 REVIEW,
  verdict 15); Theorem 8', Corollary 7.7 (no analytic family of counterexamples starts at an axisymmetric vacuum
  field) ... ACCEPTED (proof read; Proposition 7.6 accepted) (verdict 16). Independent derivation of the linearised
  system from the four QS conditions and own elimination; at degree 5 the resultant 20736 n^6 (16 n^6 + 725 n^4 - 2214
  n^2 + 1664) has no real root (stronger than the lane's integer check).
- [proved] Lemma 7.5, Theorem 8 (an analytic family of pairs on a fixed solid torus starting at c grad(phi) consists
  of symmetric fields) ... ACCEPTED (M126 REVIEW, verdict 13); Theorem 8'' (toroidal field: hypotheses on B_eps only,
  with non-collapsing tubes) ... ACCEPTED (verdict 14). Covers: B_0 = c grad(phi) (Theorems 8, 8''). First-order step:
  Plunk and Helander, J. Plasma Phys. 84 (2018) 905840205, eqs. (34), (82), (83), checked by the referee.
- Notes:
  - Open: a neighbourhood version without an analytic family (M126 open question 5), now in the flux-torus topology
    Vacuum QS rigidity near every torus of revolution, in the flux-torus topology (X72 Section 12) [3a5d9eb7, proved]
    (in outline), in the field topology Vacuum QS rigidity near c grad(phi) in the field topology (M126 open question
    5, X72 open question 1) [f9b10ec8, open]; Theorem 8' at every axisymmetric field with an X-point circle (open
    question 6): three sample fields by the lane's engine only (M126 REVIEW verdict 16, remark (vi): CLAIM).
  - Compare the global-mode arguments for MHS, Near-symmetry rigidity: global modes, all Solov'ev c > 0 (X25 Theorem
    G) [95164b5b, proved] and Near-symmetry rigidity: tokamak-like seeds (X26) [2abeef12, proved] (not compared in
    detail).

##### (N) near noncircular spherical axes (X60 sign theorem) [545314ce]: proved
Let Gamma_0 be a closed, embedded, real-analytic curve on a round sphere, not a circle. There is a neighbourhood U of
Gamma_0 in H^4 (arclength parametrisations, length normalised to that of Gamma_0) such that every solution of levels 2
and 3 along a closed axis in U with W|_Gamma != 0 has h_F > 0; in particular no QS germ with h_F <= 0 has its axis in
U (no pair as in (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial]). Nothing is assumed
about the field, the multipoles or the constants; U depends on Gamma_0 and degenerates as Gamma_0 approaches a circle.
- [exact] Sign theorem near spherical curves ... ACCEPTED (X60 REVIEW, verdict 6); The neighbourhoods contain axes
  that level 2 allows to be elliptic ... ACCEPTED (verdict 7). Level 3 does the work: U contains nonspherical axes
  with nonzero integral of tau/kappa^2, where level 2 alone allows elliptic data (shown for the lane's example).
  Embeddedness is used only in Section 4 (E constant). Level exact, not proved as X60 REVIEW fact 1 proposes: the
  proof rests on the exact identities (9), (10) of bb2e13e1 (graph README, level propagation). Uses: Level-3 loop
  identity and its W -> 0 limit criterion (X60) [bb2e13e1].
- Notes: Complementary to (N) near the circle for fields bounded on a fixed tube (M126 Theorem 13) [bebcf961, proved]
  (near the circle, bounded fields); independent of (N) near nondegenerate Killing axis jets (M126 Theorem 5,
  Corollary 5.1) [07a01a20, proved], (N) for quadrupole-free axes (M126 Theorem 6) [5c076437, proved], (N_sigma) near
  symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3) [fca6d7dc, proved] (X60 REVIEW, What it answers).

##### (N) near noncircular planar axes with a bounded sextupole (X60) [ec46046f]: proved
For every noncircular closed planar curve of positive curvature and every Lambda there is an H^4 neighbourhood in
which every solution of levels 2 and 3 with |harmonic sextupole| <= Lambda and W|_Gamma != 0 has h_F > 0 (so no pair
as in (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] with that sextupole bound has
its axis there).
- [exact] Rank loss with a bounded sextupole; planar references ... Accepted in outline ... Missing for ACCEPTED: a
  written proof that W_1 is bounded in H^-1 (stated in three sentences), with the norm in which the sextupole is
  bounded made explicit (X60 REVIEW, verdict 5). Level exact, not proved as X60 REVIEW fact 3 proposes: the proof
  rests on the exact identities (9), (10) of bb2e13e1 (graph README, level propagation). Uses: Level-3 loop identity
  and its W -> 0 limit criterion (X60) [bb2e13e1].
- Notes: Without the sextupole bound: (N) near noncircular planar axes passing the closure-moment test, bound-free
  (X65) [a136e2f9, proved] for planar curves passing the closure-moment test; open for rotationally symmetric and
  constant-width planar curves, (N) near rank-loss planar axes without a sextupole bound (X65 open question 1)
  [b8ef555f, open] (X60 REVIEW open question 2).

##### (N) near noncircular curves with tau = (Phi(kappa))', bound-free (X59 referee, X60) [9379e94a]: proved
Every smooth noncircular closed curve with kappa > 0 and tau = (Phi(kappa))' for a smooth Phi, or with kappa constant
and zero total torsion, whose curve of metrics mu = m + iu does not lie on a hyperbolic geodesic, has an H^4
neighbourhood in which every solution of levels 2 and 3 with W|_Gamma != 0 has h_F > 0 (no pair as in (N): no exactly
QS vacuum field with a closed elliptic axis [2f15dd88, partial]). No bound on the field, the multipoles or the
constants.
- [exact] Corollary with X60: bound-free neighbourhoods (X59 + X60, referee) ... Grade: proved | accepted in outline.
  It composes X60's criterion (ACCEPTED) with fact 2 (ACCEPTED). The composition is mine and has had no second reader
  (X59 REVIEW, Relation to the graph, fact 7; Comparison with X60, item 1). The excluded geodesic members are the
  planar curves and the curves with tau = +-((1/2) arcsec(r kappa^2))'. Uses: Level-3 loop identity and its W -> 0
  limit criterion (X60) [bb2e13e1]; Degenerate-axis system, first equation alone: rigid classes (X59) [909e4afc].

##### Closed level-3 axes with constant kappa and |M| are circles (X60) [20a837b9]: proved
A closed axis carrying a solution of levels 2 and 3 with W|_Gamma != 0, with kappa and |M| constant (M the normal
Hessian of the potential on the axis), is a circle, with h_F > 0; so no such axis carries a pair as in (N): no exactly
QS vacuum field with a closed elliptic axis [2f15dd88, partial].
- [proved] Constant curvature and constant |M| (Section 5, l. 238-269). A closed level-3 axis with kappa and m
  constant is a circle, with h_F > 0. Accepted in outline ... Missing for ACCEPTED: an independent check of (18) (X60
  REVIEW, verdict 8). The trigonometric-torsion statement (verdict 9, CLAIM, incidental) is not entered. Tools: M126's
  near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).

##### (N) near noncircular planar axes passing the closure-moment test, bound-free (X65) [a136e2f9]: proved
Let Gamma_0 be a closed planar curve of positive curvature, with Frenet normal n, y = kappa^-2, E = (kappa'/kappa)^2 +
kappa^2/4, A_* = 2(yE')' (primes in arclength) and M(f) = (mean(f n), mean(f n.gamma)) in P + R. Suppose C0 = M(1/y),
C1 = M((y^2)'/y) and C2 = M(A_*/y) are linearly independent, and the coefficient c0 in M(y) = c0 C0 + c1 C1 + c2 C2
satisfies 3 c0 > mean(y^2). Then there is an H^4 neighbourhood U of Gamma_0 (arclength parametrisations, length
normalised) such that every solution of levels 2 and 3 along a closed axis in U with W|_Gamma != 0 has h_F > 0; in
particular no pair as in (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] has its axis
in U. Nothing is assumed about the field, the multipoles or the constants. The hypotheses hold for the curve whose
radius of curvature in the normal angle t is 1 + cos(2t)/4 + cos(3t)/8; its U contains stellarator-symmetric nonplanar
axes with nonzero integral of tau/kappa^2.
- Planar moment criterion ... ACCEPTED (X65 REVIEW, verdict 2); The example curve passes ... exact | ACCEPTED (verdict
  3); The neighbourhood contains axes that level 2 allows to be elliptic ... ACCEPTED for the variation statement
  (verdict 4). Level exact: the proof rests on the exact identities (9), (10) of bb2e13e1. The closure identities
  mean(tau n.e) = mean(tau n.gamma) = 0, the cokernel of linearised torsion at a planar curve, control the coefficient
  that forced X60's sextupole bound. The example: lane's exact enclosure and the referee's independent 40-digit
  computation (c0 = 0.98966, mean(y^2) = 11517/8192). The stellarator-symmetric axes are the referee's observation
  (verdict 4). Uses: Level-3 loop identity and its W -> 0 limit criterion (X60) [bb2e13e1].
- Notes:
  - Rank is lost (the hypotheses fail) for every planar curve with a rotational symmetry of order >= 2 (ellipses,
    field-period shapes) and every curve of constant width (X65 REVIEW, Errors 3). Numerically the test holds for most
    moderately deformed asymmetric curves and fails for strongly elongated ones (verdict 3, `review/scan_planar.py`;
    numerical). U degenerates as Gamma_0 approaches a circle.
  - Positivity enters only through the mean of the level-2 Riccati equation, as in X60 (X65 REVIEW, Summary): no new
    positivity mechanism. Like X59, X60, X62 it lives near Sigma = {mean(y tau) = 0}, where (LM) forces W -> 0.
  - Open: is the test sharp at level 3 (closed axes with h_F <= 0 converging to full-rank curves that fail it)? Do
    closure moments restore a criterion at the geodesic references excluded from 9379e94a? (X65 REVIEW, open questions
    2, 3.)

##### (N) near rank-loss planar axes without a sextupole bound (X65 open question 1) [b8ef555f]: open
Is there a bound-free (no bound on the field, the multipoles or the constants) H^4 neighbourhood free of pairs as in
(N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] around a noncircular closed planar
curve of positive curvature with a rotational symmetry of order >= 2 (an ellipse, an N-fold field-period shape) or of
constant width, where the closure-moment test of X65 loses rank?
- Notes:
  - There two of the three closure rows vanish (or C1 does), and level 3 leaves the limiting torsion profile
    underdetermined; candidates: the level-4 scalars (Level-4 regularised limit: the degenerate-axis system without
    assumed bounds (X60 open question 3) [15799ba1, open]) or second-order closure information. These are the
    physically relevant planar shapes (X65 REVIEW, open question 1, Important).
  - With a sextupole bound, in outline: (N) near noncircular planar axes with a bounded sextupole (X60) [ec46046f,
    proved]; bound-free off the rank-loss set: (N) near noncircular planar axes passing the closure-moment test (X65).

##### (N) for axes of constant curvature on an arc (X73 referee) [9a2c8571]: proved
No pair as in (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] with W|_Gamma != 0 has
an axis of constant curvature on an arc; in particular (N_sigma): (N) for stellarator-symmetric fields [7f470209,
partial] holds for such axes. Without ellipticity: a closed axis of constant curvature on an arc carrying a QS vacuum
germ with W|_Gamma != 0 is a circle with constant axis data and h_F > 0.
- [exact] New, ACCEPTED: a new part of (N) [2f15dd88] and (N_sigma) [7f470209]. "No pair as in (N) with W != 0 on
  Gamma has an axis of constant curvature on an arc." Proof: verdict 5 makes the data constant on the arc, so S = 0
  there; M126 Cor. 3.1 gives a circular helix with tau = Omega cosh d != 0, analytic continuation along the closed
  axis gives a closed circular helix with tau != 0, which does not exist. ... This is the referee's corollary; the
  lane did not state it (X73 REVIEW, Relation to the graph; verdict 5). The referee's corollary of verdict 5 and M126
  Cor. 3.1 (ACCEPTED, M126 REVIEW verdict 3; in 4e61c220's notes), graded ACCEPTED in the review (Relation to the
  graph; Important 1). Level exact: it rests on the constant-curvature theorem. Uses: (R5) for constant curvature:
  solutions of levels <= 5 with constant curvature are Killing (X73) [90f798f4]; Loop identities (S4.1) and (LM) on a
  closed QS axis (M126) [4e61c220].
- Notes: Compare Closed level-3 axes with constant kappa and |M| are circles (X60) [20a837b9, proved] (level 3, |M|
  constant as well, in outline): this fact needs no condition on M but uses level 5, which every QS field satisfies.

#### Circle isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e]: proved
For N >= 1 and M, Lambda > 0 there is delta > 0 such that every solution of levels <= 4 of the vacuum near-axis
hierarchy along a closed curve of length 2 pi N with |<kappa> - 1| <= delta, ||dev||_H8 <= delta, ||dev||_H9 <= Lambda
||dev||_H8, 0 < |W|_Gamma| <= delta, |<Re(g/K)>| <= delta, and sextupole and octupole bounded by M, is a circle with
constant data K, g, Q (dev = (kappa - <kappa>, tau)).
- Part of: Q8. Near-axis closed non-planar curves at third order [4b1dee36, partial]
- [proved] Theorem 12 (the circle is isolated among axes with ||dev||_H9 <= Lambda ||dev||_H8) ... Accepted in
  outline, independent of Theorems 9-11 ... The exact inputs are Propositions 7.12(b), 7.14, 7.15 (all confirmed
  independently, verdict 18). Missing for ACCEPTED: a written proof that the map frakF of Theorem 11's proof is
  analytic from H^8 x H^8 (and the constants) to H^1 with bounded second derivative, and of its equivalence with
  levels <= 4 for e > 0 (M126 REVIEW, verdict 21); Propositions 7.12-7.15 (the J-eliminated level-4 equations E_1,
  E_2, E_3; the two first-order certificates -Gamma a_G P_nu and Q_nu; the second-order obstruction Phi with R(x) > 0;
  the shear) ... ACCEPTED (exact) (verdict 18). The exact inputs (Propositions 7.12(b), 7.14, 7.15) are ACCEPTED: the
  referee's own Laurent-polynomial code on flint from the confirmed base polynomials; the dictionary P_n = n^2 P/8,
  Q_n(9t) = n^2 q_n(t)/2 with Proposition 7.6 makes the near-axis and the Cartesian computations meet in the same
  polynomials. Proposition 7.13: CLAIM, not needed. The analytic part of the proof is what is in outline. Tools:
  M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - Answers Q8. Near-axis closed non-planar curves at third order [4b1dee36, partial] near the circle, in vacuum (M126
    REVIEW, Relation to the graph).
  - At W = 0 its compactness argument gives the first target of the degenerate-axis system (Degenerate-axis system:
    the circle is isolated in C^11 (X59, first target) [6fe77f98, proved]).
  - Open: without the frequency hypothesis and the multipole bound ((N) near the circle without a tube bound (thin
    tubes; M126 open question 3) [9ff16166, open]); without the frequency hypothesis at bounded sextupole and
    octupole, for C^k-close axes: X59 REVIEW open question 5 (the derivative estimate; not checked).

#### Signature: a Killing pair with an elliptic closed axis in R^{2,1} (M126 Theorem 2) [1120cdc4]: proved
In R^{2,1} the pair chi = phi + (R^2 - R0^2) z/2 + z^3/3, u = d_phi satisfies items 1-4 of (N): no exactly QS vacuum
field with a closed elliptic axis [2f15dd88, partial] with Killing u, a closed axis and h_F = -R0^2 < 0; equivalently
a complex-valued solution on a real Euclidean tube. So a proof of (N) must use the definiteness of the metric.
- [proved] Theorem 2 (the signature must enter) ... ACCEPTED. My sympy check (`review/thm2/check_thm2.py`): div B = 0,
  u.B = 1, [u,B] = 0, d psi as stated, Hessian of psi on Gamma = R0^2 (dR^2 + dz^2) ... (M126 REVIEW, verdict 2). W =
  4/R0^6 on Gamma in the referee's orientation (the lane has -4/R0^6). "No argument using only identities can prove
  (N)" is a correct meta-remark, not a theorem.
- Notes: Euclidean exact QS fields that are not answers: Exact QS fields that are not answers [fd225ecb, proved].
  Positive-definite curved counterpart, Killing variant included: Scalar Bochner is not enough: positive-definite
  curved QS tubes with h_F < 0 (X65) [3ce08a68, proved].

#### Scalar Bochner is not enough: positive-definite curved QS tubes with h_F < 0 (X65) [3ce08a68]: proved
For every closed embedded curve Gamma in R^3 and every real-analytic level-2 datum on it with h_F < 0 and W|_Gamma !=
0 there are a real-analytic positive-definite metric g on a tube about a circle, a g-harmonic s and u = d_s with div u
= 0, [u, grad s] = 0, g(u, grad s) = 1, H = h(F, G) and W = w(F, G) != 0, such that: h_F < 0; Ric_g(grad s, grad s) =
0 throughout, hence Delta F = 2|Hess s|^2; along the core the metric, its Levi-Civita connection, the curvature, the
torsion and the normal Hessian M agree with those of Gamma (Fermi identification); u is not Killing, and no Killing
field preserves grad s. So no argument whose only inputs are the Riemannian strong-QS equations, the scalar Bochner
identity, the axis 1-jet and the rigid-motion conclusion for isometric symmetries proves (N): no exactly QS vacuum
field with a closed elliptic axis [2f15dd88, partial]. With s-independent data the same construction has a Killing u
and h_F < 0: definiteness without flatness does not suffice even for Killing u.
- [proved] Insufficiency theorem ... For every real-analytic elliptic level-2 datum (h_F = b < 0, W_0 != 0) on a
  closed embedded Euclidean curve there are: a positive-definite analytic metric on a tube about a circle; a harmonic
  s, B = grad s, u = d_s with the full strong-QS structure and H = b(F - 1), W = w0; Ric(B,B) = 0 throughout. ...
  ACCEPTED (X65 REVIEW, verdict 7). Exact identities in `check_bochner_model.py` (arbitrary functions A, C;
  noncharacteristic equation; Bochner identity at rational points; the core matching for three normal extensions); the
  rest is the analytic implicit function theorem, Cauchy-Kovalevskaya and Fermi coordinates. The Killing variant
  (s-independent data) is the referee's addition, by inspection. The model does not satisfy Euclidean level 3: it does
  not block arguments using levels >= 3.
- Notes: Positive-definite, curved counterpart of Signature: a Killing pair with an elliptic closed axis in R^{2,1}
  (M126 Theorem 2) [1120cdc4, proved]. It rules out maximum principles for |B|^2 on the quotient and averaging of the
  metric over the circle action as complete proofs; the Killing proof uses positivity (ellipticity of the quotient
  equation) and flatness (its divergence form: u^flat/|u|^2 closed) together (X65 REVIEW, verdicts 6, 7). Two scalar
  equations are not enough either: Two scalar curvature equations are not enough: curved non-Killing tubes with Ric(B,
  B) = R = 0 (X77) [3533ee53, proved]. The pair {Ric(B, B), Ric(B, K)} is still open (X77's integral identities have a
  boundary shear flux of no sign; X77 REVIEW, verdict 21, CLAIM). The pressure analogue of this model is the bundle
  form Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4) [bfb4fc4c,
  proved].

#### Two scalar curvature equations are not enough: curved non-Killing tubes with Ric(B, B) = R = 0 (X77) [3533ee53]: proved
For every analytic elliptic level-2 datum on a closed embedded Euclidean curve there are positive-definite analytic
tubes with the full vacuum strong-QS structure of Scalar Bochner is not enough: positive-definite curved QS tubes with
h_F < 0 (X65) [3ce08a68, proved], Ric(B, B) = 0 and scalar curvature R = 0, whose metric and connection match those of
the curve on the core, with nonconstant core loop and nonzero mixed Ricci curvature at a chosen core point; the same
with magnetic shear (rotation number strictly monotone), and in the pressure bundle with arbitrary analytic profiles
and P'(0) != 0. So no argument whose only curvature inputs are Ric(B, B) = 0 and R = 0, with definiteness and the core
data, proves (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial].
- [proved] {A, R}: curved non-Killing vacuum tubes for every matched elliptic datum (cauchy.md ...), the sheared
  variant ..., and the pressure analogue (pressure.md first section). Accepted in outline. ... It extends [3ce08a68]
  from one to two scalar equations (X77 REVIEW, verdict 9). Exact: the prolonged determinant -(C^2 + w^2)/(2A^2) != 0
  from the full metric with polynomial normal data and exact Ricci at two core points (`review/ref_models.py`); the
  Cauchy-Kovalevskaya step, the gluing and the curvature witness were read.
- Notes: The pair {Ric(B, B), Ric(B, K)} of X65 (its open question 4) is still open: X77's `original_pair.md` gives
  integral identities only, with a boundary shear flux of no sign (CLAIM, X77 REVIEW verdict 21).

### (N): the near-axis hierarchy at W != 0 (identities, reductions, what does not lift)

#### Loop identities (S4.1) and (LM) on a closed QS axis (M126) [4e61c220]: proved
For every QS germ along a closed axis (`statements/N_closed_axis.md`, |B| = 1 on the axis): -h_F oint kappa^2 = oint
(kappa'^2 + kappa^2 tau^2 - 4 kappa^2 |Q~|^2) (S4.1), with Q~ the quadrupole in the Frenet frame, and h_F =
<Re(g/K)>^2 + <rho^2> + omega0^2 <kappa^-4> - 2 omega0 <tau kappa^-2> (LM), with rho = Re(g/K) - <Re(g/K)>, omega0 =
W|_Gamma/4. Consequences: a planar closed axis is never elliptic; an elliptic closed axis has Omega^2 <= <tau
kappa^-2>^2/<kappa^-4> <= <tau^2> (Omega = sqrt(-h_F)), |W|_Gamma| < 8 sup|tau| sup kappa^2 and |<Re(g/K)>| < 2
sup|tau|.
- [proved] The loop identity (S4.1) and the loop identity (LM) ... Both ACCEPTED. Hand derivation re-done; the two
  derivative identities checked symbolically from (L2) alone (`review/hand/loop_identity.py`), and (L2) is
  independently confirmed (verdict 4). Consequences of (LM), checked by hand ... (M126 REVIEW, verdict 6). Tools:
  M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - Level-2 (first-order) identities: (N) <=> h_F >= 0 is a restatement, not a reduction, and level 2 alone allows
    elliptic closed axes on every closed curve with <tau kappa^-2> != 0, so a proof of (N): no exactly QS vacuum field
    with a closed elliptic axis [2f15dd88, partial] must use levels >= 3 (M126 REVIEW, The loop identity, (1)).
  - The underlying equation is the vacuum sigma equation (Garren-Boozer; Landreman-Sengupta 2018, (5.68)-(5.69)); the
    kappa^2-weighted mean (S4.1) was not found in print (same section, (2)).
  - Use: they turn rigidity into (N) (M126 Corollary 11.1, Theorems 12-13). S4 items 2-4 and S5 are no realistic route
    to the inequality as they stand (same section, (3)).
  - Also M126 Corollary 3.1 (ACCEPTED, M126 REVIEW verdict 3): S = 0 on an arc of an elliptic axis gives a circular
    helix, so a closed elliptic axis is never Killing.

#### Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f]: proved
Vacuum, W != 0 and Q != 0 on the axis: the QS germs through level 4 are the integral curves of an explicit vector
field X on the 9-dimensional space {(K, g, Q, Q', J)}, J = Im(conj(Q) Q''), depending on the 7 constants h_F, h_FF,
omega_F, omega_G, l_FF, l_FG, l_GG, along which one explicit function Xi_4 is constant (= h_FFF); equivalently they
lie in {X^k Xi_4 = 0, k >= 1}. For the curve z(s) of level-2 data in the hyperbolic plane: a third-order system (two
branches) and one scalar constraint of second order.
- Proposition 7.1 (levels <= 4 are three real ODEs; the reduced problem (R4)) ... ACCEPTED (exact, lane engine on
  confirmed polynomials; `reduce4.py` rerun). (R4) itself is an open question (below) (M126 REVIEW, verdict 9). Tools:
  M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - Re-derives, in strong-QS form, M23 Thm 3 (vacuum third order as a flow on 7 numbers inside one hypersurface):
    Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23) [5b666e97, proved].
  - The question it reduces to: (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361, refuted], refuted by P*:
    a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c,
    proved]; at P* an independently derived h_FFF equals Xi_4 exactly, confirming "Xi_4 = h_FFF" there (M132 REVIEW,
    verdict 1). Level 5 adds rational first integrals of X: Level 5 as rational first integrals of the level-<=4 flow
    X (X73) [d5aef20e, proved].
  - At a symmetry point of a stellarator-symmetric solution: Symmetric level-<=4 solutions at a symmetry point: Fix, a
    free sign group, Killing points (M128) [fa5003f0, proved]. Export: X64's export of M126's field X and of X^k Xi_4
    (r4_exact.json, r4_mod.py) [6ef55225, proved].

#### Level 5 as rational first integrals of the level-<=4 flow X (X73) [d5aef20e]: proved
On M126's chart K Kb Q Qb w_0 != 0, with a = g/K, b = gb/Kb and D(a) D(b) != 0, the five level-5 constants are
rational functions of the state of the field X of Levels <= 4: a flow on 9 dimensions with one conserved function
(M126 Prop. 7.1) [7f4c1a9f, proved]: M (the third derivatives of log w) and L (h_FFFF). The seven level-5 rows have
coefficient rank 3 + 1_{Da != 0} + 1_{Db != 0} in the five new constants, and they are consistent where Da Db != 0;
along an X-orbit in that set, levels <= 5 hold iff Phi = (w_0, Xi_4, M, L) is constant. Every moving real orbit has a
subarc in that set.
- [exact] Cubic recovery and the compatibility lemma ... along an X-orbit in that set, levels <= 5 <=> Phi = (w_0,
  Xi_4, M, L) constant. ... ACCEPTED (proof read line by line; inputs confirmed by verdict 0) (X73 REVIEW, verdict 1);
  Stationary slope (one_slope.md). Real case (b = conj(a)): elementary, ACCEPTED (verdict 2). The proof uses the
  vacuum identity {F, R} = B(E) - h_G E + w_G R (from M126 Prop. 2.2 and div B = 0), re-derived by the referee;
  `compatibility_check.py` reproduces ranks 3, 4, 4, 5 on the four strata. Level exact, not proved: it rests on
  7f4c1a9f and the exported rows. The complex case of the stationary slope is accepted in outline (verdict 2; missing:
  an own recomputation of the d > 0 faces and of the l ~ -k table). Uses: Levels <= 4: a flow on 9 dimensions with one
  conserved function (M126 Prop. 7.1) [7f4c1a9f]. Tools: Level-5 near-axis rows: M126's engine with the quintupole
  (X73's export res_L45.json).
- Notes: Refines Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f, proved]:
  level 5 adds first integrals of X; the same argument should make every level n >= 5 add rational first integrals
  (X73 REVIEW, Tools; M126 Remark 5.2 structurally). The question it reduces to: (R5) ((R5): non-Killing solutions of
  levels <= 5 (X73, M132) [4033d044, partial]). At a symmetry point of a stellarator-symmetric solution the rank
  formula refines: the first independent W12 row is at the order of stationarity of a ((R5_sigma) at a symmetry point,
  by the order of stationarity of the slope (M136) [e4580e3d, partial], (i)).

#### Closed embedded elliptic axes carry the level-<=4 flow X without (III) (X67) [4f93b5f8]: proved
For every sufficiently large N there is a real-analytic closed embedded axis in R^3 with N field periods (C_N
rotational symmetry, stellarator-symmetric cells), kappa, tau > 0, and a real-analytic Euclidean vacuum potential
along it with |B| = 1 on the axis, W0 = 6, h_F = -3/4 (elliptic), Q nowhere zero, constants omega_F = omega_G = ell_FG
= 0 and h_FF, ell_FF, ell_GG tending to -111/16, 10469/5248, -119693/11808 as N grows, that satisfies (L2), (I), (II)
of Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f, proved]: level 2, all
of level 3 and both W-equations of level 4. Xi4 is nonconstant, so (III) fails: H - h(F, G) = (Xi4 - h_FFF)(F - 1)^3/6
+ O(4). Hence (L2), (I), (II), closure in R^3 and the reality bound h_FFF >= Xi4^min do not imply h_F >= 0; a proof of
(N) through level 4 must use (III) pointwise.
- [exact] Closed axes passing (I), (II) with nonconstant Xi4 ... Statement: for every sufficiently large N, a
  real-analytic closed embedded curve with N-fold rotational symmetry, kappa near 1, tau near 1, a real-analytic
  Euclidean harmonic potential along it with |B| = 1 on the axis, W0 = 6, h_F = -3/4, ... satisfying (L2), (I), (II)
  everywhere; Xi4 nonconstant ... ACCEPTED (X67 REVIEW, verdict 1). Level exact: it rests on the field X (7f4c1a9f).
  Mechanism: a helical equilibrium of X whose linearisation has the eigenvalue +- i sigma, sigma = sqrt(kappa^2 +
  tau^2) the helix's spatial frequency (a "spatial resonance"), a bifurcating periodic orbit with nonzero bending (k
  dtau - tau dk), zero screw pitch and cell angle 2 pi/N. The exact linear data were reproduced with the referee's own
  engine; the shooting argument, the half-turn symmetries and the Cauchy-Kovalevskaya realisation read line by line;
  an actual example (N = 20, multiple shooting, residual 2e-13; the curve closes to 1.7e-7, Xi4 in [59.98, 81.85])
  built independently. Uses: Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1)
  [7f4c1a9f]. Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - What a proof of (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] through level 4
    must use: (III) pointwise. The examples fail (III), so they do not show that level 4 cannot prove (N) (X67 REVIEW,
    Errors).
  - Closed orbits of the 7-number flow off the hypersurface Xi-hat = const; Q8. Near-axis closed non-planar curves at
    third order [4b1dee36, partial] (orbits in it) stays open.
  - Closure differential (verdict 3, ACCEPTED): on every closed curve with kappa > 0 the map (delta kappa, delta tau)
    -> se(3), (int U, int gamma x U), U = delta kappa b + delta tau T, is onto (an annihilating Killing field is f n,
    and (xi.T)' = kappa xi.n forces f = 0); on C_N-symmetric variations it reduces to the cell's rotation angle and
    pitch.

#### The closure functionals and the mean do not detect (III) (X67) [9ca6d183]: proved
For all large N there are closed embedded axes as in Closed embedded elliptic axes carry the level-<=4 flow X without
(III) (X67) [4f93b5f8, proved] with W0 = 6, h_F = -191/256 (non-reversible helical control, a degree-10 real algebraic
point of (omega_F, omega_G)), h_FFF = <Xi4> > Xi4^min(s) for all s, and, for one prescribed (alpha, beta) != 0, all
six closure functionals D H_Gamma[alpha r, beta r] = 0, r = Xi4 - h_FFF (or instead int r xi(gamma).n ds = 0 for the
six Euclidean Killing fields); Xi4 has a nonzero second harmonic. Also: on the model tori |psi| = rho^2 the six
Maxwell pressure moments vanish through rho^4 for every field satisfying (L2), (I), (II), and through any finite order
after choosing higher multipoles. Not covered: several insertions at once, data-dependent weights.
- [exact] Six closure functionals and the ordinary mean ... Accepted in outline (X67 REVIEW, verdict 2); Maxwell
  stress ... (a) Identity (1) ... and (2) ... ACCEPTED ... (b) For every finite M, higher even multipoles can be
  chosen so that all six moments vanish through rho^M on the axes of verdict 2. Accepted in outline (verdict 6). Level
  exact: it rests on the field X (7f4c1a9f). Missing for ACCEPTED: the Lyapunov-Schmidt step with (a, g) as extra
  parameters and the uniformity of the divided moment equations are only sketched; a written version, or one numerical
  closed example satisfying the mean and the six rows, would close it. Checked: the lane's root of m(u) to 30 digits
  with the referee's engine (both real roots of m work), the second-harmonic coefficient 783 mod 65521 by two
  computations, formula (1) against finite differences. The pressure moments through rho^4 (identity (1), (2)) are
  ACCEPTED: they cannot see h_FFF at leading order. The symmetry group of these examples is exactly C_N, with no
  reversing half-turn (X67 REVIEW, verdict 7, CLAIM; `swarm/X67/result.md` item 1). Uses: Levels <= 4: a flow on 9
  dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f]. Tools: M126's near-axis hierarchy, levels <= 4
  (vacuum, strong-QS form).
- Notes: At the two degree-10 controls the second-order coefficient c2 is nonzero (X67 REVIEW, verdict 2; second root,
  `numeric_main_other_root.txt`): an obstruction for a periodic orbit of (R4^hel) near these jets.

#### The signed tangent projection is not a first-power consequence of level 4 (X67) [4334e3e6]: proved
Let R = tau U' - tau' U + tau^3 A'/kappa (R = 0 iff a constant P has P.T = A, A = Omega cosh d). At X64's rational
Killing control there are real elliptic states with X^j Xi4 = 0 (j = 1..6) and R != 0 (X and Xi4 of Levels <= 4: a
flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f, proved]); at a spatially resonant helical
Killing jet no identity R = c0 (Xi4 - h_FFF) + sum_j c_j X^j Xi4 with C^1 coefficients holds near the jet, for any
number of prolongations. (R = 0 on solutions is not excluded.)
- Projection, finite jets ... Hence real elliptic states with X^j Xi4 = 0 (j <= 6) and R != 0. ACCEPTED (exact) (X67
  REVIEW, verdict 4); Projection, all prolongation orders ... no identity R = c0 (Xi4 - h_FFF) + sum_{j<=m} c_j X^j
  Xi4 with C^1 coefficients near the jet, for any m. ACCEPTED (verdict 5). The referee's engine reproduces dR and all
  four determinants digit for digit (`check_projection.txt`). Scope: ideal membership with regular coefficients; R
  could still vanish on the solution set (it does, trivially, where every solution is Killing). The quantitative
  corollary on the closed family (||Xi4 - <Xi4>||_{C^m} = O(eps^2), ||R|| >= c|eps|) is accepted in outline (verdict
  5). Uses: Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f]. Tools: X64's
  export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py).
- Notes: Astra's route to (N) through the signed tangent projection (X67 brief) needs R = 0 as a consequence of level
  4 on solutions, not as a first-power identity.

#### Level-3 loop identity and its W -> 0 limit criterion (X60) [bb2e13e1]: proved
With y = kappa^-2, p = <k, Dk> y, q = omega_0 y and b = h_F, level 3 (sextupole eliminated) is A = h_FF + omega_F (p^2
- 3q^2 + 4q tau) + omega_G (2bp + 4pq tau + 2qq'), with A free of the level-3 constants; at Dk = 0, b = 0: A = 2(y
E')', E = |nabla k|^2/kappa^2 + kappa^2/4. Criterion: let Gamma_0 be closed with kappa > 0 and v the mean-zero
primitive of 2(y tau - mean(y tau)); if 1, v', (v^2 + y^2)' are independent and y E' is not in span{1, v, v^2 + y^2},
there are an H^4 neighbourhood U and w_0 > 0 with h_F > 0 for every level-3 solution along an axis in U with 0 <
|W|_Gamma| < w_0; if mean(y tau) = 0 on Gamma_0, the bound w_0 is not needed.
- Loop identity (9), (9a) ... ACCEPTED (exact) (X60 REVIEW, verdict 2); Singular limit (10), (10a) ... ACCEPTED
  (exact) (verdict 3); Limit criterion (11) ... ACCEPTED ... I read the proof line by line and found it correct and
  complete in its essentials (verdict 4). Checked against M126's C3 by the referee's own loader; the regularised basis
  1, X1, X2 converges to 1, 4y tau, (v^2 + y^2)' however h_FF, omega_F, omega_G diverge. One entry at level exact: X60
  REVIEW fact 2 grades the identities exact and the criterion proved, and the criterion's proof rests on the
  identities. Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - The limit law (11) is the first equation, I constant, of the degenerate-axis system (Degenerate-axis system: is
    every closed solution a circle? [7e947c5b, partial]), here without an assumed scaling of the constants. In the
    hyperboloid model E' is the restriction of a fixed linear function on R^{2,1} to the curve of metrics; the
    rank-loss locus is that curve lying on a hyperbolic geodesic (X60 REVIEW, Tools and techniques).
  - Level 4 in the same limit (does Phat = 0 follow without bounds?): Level-4 regularised limit: the degenerate-axis
    system without assumed bounds (X60 open question 3) [15799ba1, open]. Away from small W, (9) gives no sign (open
    question 4). At the circle the linearisation of (9) is M126's known result 7(b): level-3 loop projections alone
    cannot decide there (verdict 10).

#### Level-4 regularised limit: the degenerate-axis system without assumed bounds (X60 open question 3) [15799ba1]: open
Does the regularised-limit argument of Level-3 loop identity and its W -> 0 limit criterion (X60) [bb2e13e1, proved],
applied at level 4, force the remaining scalings of M126's small-W limit, so that the whole system of Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial] (I constant and Phat = 0) holds in the limit W|_Gamma
-> 0 without bounds on the field, the multipoles or the constants?
- Notes:
  - With the classifications in the parts of Degenerate-axis system: is every closed solution a circle? [7e947c5b,
    partial] it would give bound-free (N) neighbourhoods of the curves they exclude: the geodesic references, all
    planar curves included (Degenerate-axis system: geodesic, mirror-symmetric, constant-speed solutions are circles
    (X59) [dd891620, proved]), the families of Degenerate-axis system, first equation alone: noncircular closed
    solutions (X59 referee) [21721278, partial], mirror-symmetric curves with E constant (X59 REVIEW, Comparison with
    X60, item 4, and Next steps 3).
  - X62 REVIEW open question 4: with Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle
    (X62) [409e2084, proved] the limit input at a_F = a_G = 0 is global, so this scaling step is what separates it
    from a corner of (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] (small W|_Gamma,
    bounded constants). The degenerate-axis route itself is stopped (Degenerate-axis system: is every closed solution
    a circle? [7e947c5b, partial]).
  - For planar references, level 3 with the closure identities already gives bound-free neighbourhoods off the
    rank-loss set ((N) near noncircular planar axes passing the closure-moment test, bound-free (X65) [a136e2f9,
    proved]); the level-4 step remains needed for rotationally symmetric and constant-width planar curves (X65 REVIEW,
    Relation to the graph 6).

#### Level 3 on the curve of metrics at W != 0: the work term (X63) [bfab2817]: proved
In the notation of `swarm/X63/lane/result.md` (1)-(4), level 3 with the sextupole eliminated is, exactly and for all
constants, Lambda' + 2uq Im(conj(sigma) sigma') = P(zeta, zeta'), with zeta = m + iu the curve of metrics and sigma
the quadrupole in the Frenet frame. Along a path the middle term is (c/2) Im(conj(b) b'), b = zeta' - K(zeta) = 2iu
sigma, K(zeta) = h_F/c - c zeta^2, c = W_0/4; its vertical curvature on each velocity plane is c u^2 times the
hyperbolic area form, invariant under Lambda -> Lambda + f(zeta, zeta'). Around a closed axis, oint P ds = c (signed
area of the hodograph b).
- The finite-W level-3 balance (3)-(4) ... ACCEPTED (exact) (X63 REVIEW, verdict 1); The obstruction (6) and the
  period identity ... ACCEPTED (exact) (verdict 2). A second derivation in the global parallel frame; U = U_0, V = V_0
  of X60's (9), so (3) is the explicit form of X60's constant-free A. For c -> 0 it becomes X59's I-law at a_F = a_G =
  0. The period identity has no sign; it fixes the mean of h_FF. Tools: M126's near-axis hierarchy, levels <= 4
  (vacuum, strong-QS form).

#### No finite-order first integral of level 3 at W != 0 (X63) [7fe43306]: proved
For W_0 != 0 and fixed constants, every smooth local first integral of finite order of level 3 on its regular part M
!= 0 is locally constant; it may depend on s, the jets of the curve of metrics, and the position and Frenet frame of
the axis. No finite-order quantity has its rate prescribed by position: this includes linear Killing moments with
coefficients chosen per solution and any finite-dimensional space of analytic moment functions; not even a first-order
deformation in omega_0 of X59's limiting integral 2uE' exists, along h_F = -omega_0^2. Scope: level 3 alone, local,
regular data.
- [exact] No finite-order local first integral of level 3 ... ACCEPTED. I checked every step (X63 REVIEW, verdict 3);
  First-order failure along h_F = -c^2 ... Accepted in outline (verdict 4); Prescribed rates, Killing moments with
  coefficients chosen per solution, other groups ... Accepted in outline (verdict 5). Level exact, not proved as X63
  REVIEW fact 2 proposes: the proof rests on the exact balance (3) of bfab2817 (graph README, level propagation). Both
  entries. Uses: Level 3 on the curve of metrics at W != 0: the work term (X63) [bfab2817].
- [exact] No finite-order local first integral of level 3 ... ACCEPTED (X63 REVIEW, verdict 3). Covers: the first
  sentence (no first integral of finite order). Uses: Level 3 on the curve of metrics at W != 0: the work term (X63)
  [bfab2817].
- Notes:
  - So X59's energy law, its magnetic coefficient and its dilation drift are artefacts of the limit W -> 0
    (Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]); the limit facts stand as facts
    about the limit (X63 REVIEW, Important).
  - Not covered: levels 3 and 4 jointly (first integrals of the flow of Levels <= 4: a flow on 9 dimensions with one
    conserved function (M126 Prop. 7.1) [7f4c1a9f, proved] exist trivially; what would matter is (R4): non-Killing
    solutions of levels <= 4 (M126) [da2ce361, refuted] or a monotone function, X63 REVIEW open question 1), nonlocal
    quantities, identities only on closed trajectories, complex data. A resume on joint level-4 identities is not
    worthwhile (X63 REVIEW, Next steps 1).

#### Level-2 sign criterion, strain beats rotation (X63; no QS input beyond level 2) [db986b4a]: proved
On a closed axis with level-2 data, W_0 != 0 and M nowhere zero, write r = |M|, S = M/r. If ||nabla S||_op <= 2r
everywhere, then h_F >= 0; strict inequality at one point gives h_F > 0. Equivalently, with Z(s) = Phi_{-s}(zeta(s))
the development of the curve of metrics by the Killing flow of K(zeta) = h_F/c - c zeta^2, |k_g(Z)| <= 1 everywhere
implies h_F >= 0 (Z has speed 2r and k_g = (theta' + 2 tau)/(2r)). For h_F < 0, at the point of the loop farthest from
the centre o = i sqrt(-h_F)/|omega_0|, |k_g(Z)| >= coth(d_max) > 1. Sharp: on helical Killing data h_F = r^2 - tau^2.
- [proved] Sign criterion (10)-(11) ... ACCEPTED. I read the proof (X63 REVIEW, verdict 6); The developed curve (12)
  ... ACCEPTED (verdict 7); Comparison at the farthest point (13), and the boundary case ... ACCEPTED (verdict 8).
- Notes:
  - A level-2 statement: it uses no quasisymmetry beyond D^2 k = h_F k, nothing from X59's mechanics and nothing at W
    != 0 beyond k, Dk independent. In general form it is the classical invariant-cone (quadratic Lyapunov form)
    criterion for the linearised field-line flow, valid on a closed field line of any vacuum field (X63 REVIEW,
    verdict 6 and Errors 1). Level 2 is a free curve, so it is no progress on (N): no exactly QS vacuum field with a
    closed elliptic axis [2f15dd88, partial].
  - Independent of Loop identities (S4.1) and (LM) on a closed QS axis (M126) [4e61c220, proved] (neither implies the
    other; X63 REVIEW, Tests on examples); it does not explain (N) near noncircular spherical axes (X60 sign theorem)
    [545314ce, proved]. Further criteria of this type are not recommended (X63 REVIEW, Next steps 4).
  - Speculative (X63 REVIEW, open question 2): whether level 3 or 4 bounds k_g(Z) at a distance maximum on closed
    axes, the only place where this criterion could meet levels >= 3.

### (R4), (R5): the local germ questions at W != 0 ((R4) refuted by P*; (R4^hel), (R5) open)

#### (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361]: refuted
(R4) (M126 Proposition 7.1, open question 1): does the vector field X of Levels <= 4: a flow on 9 dimensions with one
conserved function (M126 Prop. 7.1) [7f4c1a9f, proved] have an integral curve, other than the Killing ones, along
which Xi_4 is constant? (Real data; over C also open.) None with h_F < 0 would make every elliptic QS germ Killing,
hence (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial] and (N_sigma).
- P* is genuine: (R4) [da2ce361] as posed is false (ACCEPTED, exact) (M132 REVIEW, Important 1); Theorem A ... X^j
  Xi_4 = 0 for every j >= 1, and P* is not Killing; in the embedding sigma+ all data are real, h_F < 0, W = 4 gam !=
  0, Q != 0. ACCEPTED (exact) (verdict 1). The answer is yes: a real elliptic stellarator-symmetric non-Killing
  integral curve, at special constants. It does not extend to level 5, so the sufficient condition for (N) through
  (R4) is unavailable and nothing follows for (N) or (N_sigma) (M132 REVIEW, verdicts 1, 2b, Relation to the graph).
  Uses: P*: a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132)
  [42a45e8c].
- Notes:
  - Refuted by P*: a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132)
    [42a45e8c, proved]. Open replacements: (R4^hel): non-Killing solutions of levels <= 4 other than the four helical
    points (M132) [85a384b9, partial] and the weaker (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044,
    partial]; both are sufficient for (N), (N_sigma) as (R4) was. The evidence gathered for (R4) (X64's census and
    slices, M128's Job S, M132's census and ladder) is kept there.
  - Known classes without non-Killing solutions, still valid: near a nondegenerate Killing solution ((N) near
    nondegenerate Killing axis jets (M126 Theorem 5, Corollary 5.1) [07a01a20, proved]), Q = 0 ((N) for
    quadrupole-free axes (M126 Theorem 6) [5c076437, proved]; every sign of h_F: Quadrupole-free axes at every sign of
    h_F: Killing at level 4 (real), at level 5 (complex) (X73) [8af2d63b, proved]), near symmetric helical Killing
    jets in the symmetric class ((N_sigma) near symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3)
    [fca6d7dc, proved]). Non-symmetric germs near a symmetric Killing jet: M126 open question 4 (Remark 7.4).
  - The same question for closed curves in X28's formulation: Q8. Near-axis closed non-planar curves at third order
    [4b1dee36, partial]. Through level 4, (N) is essentially (R4) on periodic orbits: closure in R^3 adds only two
    scalar conditions per field period (X67 REVIEW, What it answers).

#### P*: a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c]: proved
There is a point P* of the state space of the field X of Levels <= 4: a flow on 9 dimensions with one conserved
function (M126 Prop. 7.1) [7f4c1a9f, proved], at constants with omega_G = l_FG = 0, defined over Q(sqrt D), D =
42749544067441 = 71 * 593 * 1015356247 (`swarm/M132/lane/exact_point.json`, chart k = 1), with X^j Xi_4(P*) = 0 for
every j >= 1, and not Killing. In the real embedding sigma+ every datum is real, h_F = -0.2805 < 0, W = 4 gam != 0 and
Q != 0: a real elliptic stellarator-symmetric non-Killing solution of levels <= 4. Its axis is a helix (curvature 1,
torsion (51/14) gam = 0.0317), and Re(g/K) = -sqrt(-C) tan(sqrt(-C) s) with C = -0.2801 (a pole at s = 2.968). P* and
its three companions (Galois conjugate, sign images) satisfy the level-5 conditions for no value of the five new
constants (h_FFFF and the third derivatives of log w).
- Theorem A ... at P* ..., X^j Xi_4 = 0 for every j >= 1, and P* is not Killing; in the embedding sigma+ all data are
  real, h_F < 0, W = 4 gam != 0, Q != 0. ACCEPTED (exact) (M132 REVIEW, verdict 1); P* and its three companions do not
  satisfy the level-5 conditions for any values of the five new constants (verdict 2b); Verdict 2b: ACCEPTED (exact).
  At all four points ..., the level-5 conditions are inconsistent for every value of the five new constants (Addendum,
  second referee); The real solution ... helix with curvature 1 and torsion (51/14) gam = 0.0317; x = -sqrt(-C)
  tan(sqrt(-C) s), C = -0.28007, first pole at s = 2.968. ACCEPTED (verdict 4). Levels <= 4: an independent derivation
  from the definitions (Bishop coordinates; no code shared with M126, X64 or the lane): all 72 conditions vanish
  exactly over Q(sqrt D)(gam), both conjugates; its h_FFF = -1.38970288619894 equals the lane's Xi_4(P*); M126's
  engine gives residuals <= 2.2e-13 along P*. Level 5: rank 5, augmented rank 6, exact, in the first referee's two
  engines and the second referee's Frenet engine (58 equations; the W-equation alone is inconsistent: its x^7 y1^2 y2
  coefficient is 5760). Controls: Killing data consistent at levels 3-5 (ranks 1, 2, 3). Uses: Levels <= 4: a flow on
  9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f].
- Notes:
  - Refutes (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361, refuted] as posed. A truncation artefact: not
    the 4-jet of any QS vacuum germ, not even formally to the next order; nothing follows for (N) or (N_sigma). It is
    no closed axis either: a helix with tau != 0 does not close, and Re(g/K) has a pole (a pole of g/K and of Q; |K| =
    1 throughout; M132 REVIEW, verdicts 4, 5).
  - Found by M132's brief writer's census at p = 13 (`swarm/M132/BRIEF_NOTES.md`); the route (13-adic lift, LLL
    recognition, orbit ideal) is accepted in outline (M132 REVIEW, verdict 6). The k = 1 census chart missed its
    second conjugate (verdict 8: twisted charts).
  - With a statement that uses levels <= 4 alone, P* must be allowed; with level 5 or an actual field it need not
    (M132 REVIEW, Important 2).

#### (R4^hel): non-Killing solutions of levels <= 4 other than the four helical points (M132) [85a384b9]: partial
(R4^hel) (M132 REVIEW, open question 2): is every integral curve of the field X of Levels <= 4: a flow on 9 dimensions
with one conserved function (M126 Prop. 7.1) [7f4c1a9f, proved] (W != 0, Q != 0) along which Xi_4 is constant either
Killing or the orbit of one of the four points of Helical-axis solutions of levels <= 4: four points, none of which
satisfies level 5 (M132) [828a3af9, proved]? (R4_sigma^hel): the same for stellarator-symmetric solutions with W != 0
and Q != 0 at a symmetry point. It is what remains of (R4): non-Killing solutions of levels <= 4 (M126) [da2ce361,
refuted] after P*.
- Census. p = 13 (both charts), p = 17 (both), p = 29 (both, cluster): the non-Killing F_p-points of V(30) are exactly
  the helical ones (none at 17 and 29). CLAIM per prime ... (M132 REVIEW, verdict 7); The censuses C29t, C37, C37t,
  C41, C41t, C53, C61 ... For p = 29, 37, 41 in both charts and p = 53, 61 in the k = 1 chart: the non-Killing
  F_p-points of V(30) with gam bet != 0 are exactly the reductions of P*. ... Grade: CLAIM per prime, as before (M132
  REVIEW, addendum 3, verdict 12). Covers: (R4_sigma^hel): all F_p-points of V(30) on Fix with gam bet != 0 at all
  symmetric constants; p = 13, 17, 29, 37, 41 (both charts), p = 53, 61 (k = 1 chart). Primes: 13, 17, 29, 37, 41, 53,
  61. Engines: M132's census (census_slice.py; fast phase 1 at 53, 61); referees reran p = 13 (brute) and p = 17
  (fast). The non-Killing survivors are exactly the reductions of P*: 2 + 2 at 13, 4 at 41 (k = 1), 2 at 53 (k = 1),
  none at 17, 29, 37, 61; at 37 P* reduces to bet = 0, outside the domain. Every survivor equals, coordinate for
  coordinate, a reduction predicted from the first referee's own characteristic-0 basis; every prediction is met,
  including those written before the runs. Controls: (p-1)^2 p^2 Killing points, all surviving, in every run. In the k
  = 1 chart alone only F_p-orbits with a point at k = 1 are seen (about half). A census sees only orbits defined over
  fields with a degree-1 prime at the tested primes (M132 REVIEW, open question 3). C53t and C61t were rerunning (a
  later addendum). Since a level-5 solution is a level-4 one, the same census answers (R5_sigma) at these primes and
  charts: see (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044, partial]. Uses: Symmetric level-<=4
  solutions at a symmetry point: Fix, a free sign group, Killing points (M128) [fa5003f0]. Tools: X64's export of
  M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py). Requests: M132/C29, M132/C29t, M132/C37, M132/C37t,
  M132/C41, M132/C41t, M132/C53, M132/C61.
- Ladder rung 2 ... Over the random integer 2-plane of seed 7 (k = 1 chart), every point of V(14) with gam bet != 0 is
  Killing, up to non-Killing points where the one random target T vanishes. Hence no non-Killing component of V(14),
  and so of V, has an image of codimension <= 2 in the symmetric constant space (generic-plane caveat, about
  deg/10^6). Grade: CLAIM (two primes) (M132 REVIEW, addendum 3, verdict 13). Covers: (R4_sigma^hel): non-Killing
  components of V whose image in symmetric constant space has codimension <= 2 (generic-plane and random-target
  caveats). Primes: 65521, 65537. Engines: msolve -g 1 -l 44 (Rabinowitsch target), 32 cores. rab [1] at 65521 (5.2 h,
  268 GB) and 65537 (7.7 h, 290 GB). Inputs regenerated in a clean archive (6 of 6 sha256 equal); their seven
  equations agree with X64's r4_mod (another prolongation code) at 96 points. kill and ctl: 27 elements each, with the
  same leading elements in the logs. It contains rung 1 (R1: codimension <= 1, the random line of seed 7, [1] at both
  primes; M132 REVIEW, verdict 9). The helical points (codimension 5) are invisible below rung 5, consistent with P*.
  Rung 3 is out of reach by plain F4: about 800-2500 h and 20 TB by the measured growth (heuristic, verdict 14). Uses:
  Symmetric level-<=4 solutions at a symmetry point: Fix, a free sign group, Killing points (M128) [fa5003f0].
  Requests: M132/R1, M132/R2.
- The result stands as read: rab = [1] at seed 7 in the quotient chart, mod 65537 and mod 65521. ALL KILLING, CLAIM.
  ... At the symmetric constants h_F = -320874, h_FF = 987817, omega_F = -683647, l_FF = -171996, l_GG = 365108
  (omega_G = l_FG = 0), every point of Fix with k gam bet != 0 and X^(2m) Xi_4 = 0 (m = 1..6) is a symmetric Killing
  point (20 with multiplicity, 5 orbits of the sign group), over C (M128 REVIEW_JOBS, Verdict; Relation to the graph).
  Covers: (R4_sigma^hel) at one random symmetric constant point (Job S, M128 seed 7). Primes: 65537, 65521. Engines:
  msolve -g 1 -l 44, quotient chart (X, B, Z, rho); admitted master builds, 32-bit and 16-bit arithmetic. A detector
  result: with probability at least 1 - deg/10^6 over the point, no non-Killing component dominates the symmetric
  constants; false-answer probability at most n/10^6 + (n/p)^2 (same target integers at both primes; M128 REVIEW
  verdict 3). Blind by design to non-Killing solutions over a proper subset of constants, where any genuine one lies
  (P* does), to Q = 0 at both symmetry points, to W = 0 and to non-symmetric germs. Not evidence for (N_sigma). Runs:
  3.7 and 5.5 min, 11.8 and 12.9 GB on 32 cores (256 GB were requested). Uses: Symmetric level-<=4 solutions at a
  symmetry point: Fix, a free sign group, Killing points (M128) [fa5003f0]. Tools: X64's export of M126's field X and
  of X^k Xi_4 (r4_exact.json, r4_mod.py); M60's weighted F4. Requests: M128/JOBS.
- [CLAIM] All rational points over F_13 and F_17, all delta ... the survivors are exactly the Killing equilibria.
  ACCEPTED as stated: V(F_p) = Killing(F_p) at these two constant points. Its weight as evidence: "What it answers"
  (3) (X64 REVIEW, verdict 7). Covers: the general class at one random constant point over F_13 and one over F_17, all
  W: all F_p-points of V. Primes: 13, 17. Engines: X64's rational_r4.py (exhaustive enumeration). Exact over F_p as
  stated; for the question over C a census (README: at most CLAIM). The counts follow the random-condition model, so
  the census sees no structure beyond the Killing points: fairly strong against a geometrically irreducible family
  over the W-line at generic constants, weak against isolated orbits at special W, silent on special constants (X64
  REVIEW, What it answers 3). Tools: X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py).
- Sliced ideals ... (u, j) unit at k = 3 ..., (u, v, j) unit at k = 4 ..., (a, u, v, j) unit at k = 5 ..., Killing
  control 69 -> 1; the five-free fibre (delta, t, cd fixed) unit at k = 8 (msolve, 116 s). CLAIM (exact over the
  algebraic closure of F_65537 for the named fibres; one prime, one point each) (X64 REVIEW, verdict 6). Covers: the
  general class at one constant point and one W mod 65537: fibres with 2 to 5 free coordinates. They exclude only
  components of dimension >= 2 at that W; a decision at one constant point needs the t = t0 slice with W free (seven
  free coordinates; beyond a 1 TB node in this formulation) and the constant-curvature branch at all (|K|, W) (X64
  REVIEW, Feasibility). Tools: X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py).
- Missing: Non-helical non-Killing points of V at special constants (M132 REVIEW open question 3; a census sees only
  orbits with an F_p-rational member); the exceptional constants E_sigma, which contain P*'s (M128 REVIEW open
  question 1); at generic constants, components of V over finitely many W, which fixed-W tests miss (X64 REVIEW open
  question 1); periodic orbits near spatially resonant helical Killing jets (X67 REVIEW open question 1); Q = 0 at
  both symmetry points (M132 REVIEW open question 4).
- Notes:
  - With Helical-axis solutions of levels <= 4: four points, none of which satisfies level 5 (M132) [828a3af9, proved]
    it implies (R5) (below), so all evidence here is evidence for (R5) as well (M132 REVIEW, open question 1).
  - Dimension (X64 REVIEW verdicts 4-5, ACCEPTED at one point mod 65537, in outline for generic constants in
    characteristic 0): X^k Xi_4 = 0 for k = 1, 2, 3 are independent on the whole chart, so 2 <= dim V <= 6 at fixed
    constants; the Killing family has dimension 2. No bearing on the question by itself.
  - V_sigma(12) is zero-dimensional at two random symmetric constant points (seeds 7, 13), mod 65537 and 65521: a
    random hyperplane misses it in seconds, with a positive control on a curve. CLAIM (M128 REVIEW, verdict 6;
    `swarm/M128/review/hyperplane_probe.txt`). So a non-Killing answer of Job S would have been finitely many points.
  - Any genuine non-Killing symmetric solution lies on an excess component of {N_2 = N_4 = ... = 0} (M128 REVIEW, What
    it answers; open question 2). X67's mechanism: a non-Killing periodic orbit near a spatially resonant helical
    Killing jet, with nonzero bending, would close in R^3 for all large N; c2 != 0 at X67's two degree-10 controls
    (X67 REVIEW, verdict 2, Relation to the graph).
  - Are the Killing points double points of V_sigma at c7, as M126 Theorem 7 suggests (vdim(main) = 2 vdim(kill) = 40,
    weighted, in the quotient chart)? An exact `main` run would answer it (M128 REVIEW_JOBS, open question 2).
  - Method note (X68 first test, refereed; `swarm/X68/REVIEW.md` verdicts 1-6): the argument at infinity (initial
    degenerations of an orbit closure Z in X64's quotient chart, invariant under the initial derivation) excludes no
    weight of Trop(V), since V is itself X-invariant (verdict 2, ACCEPTED); it constrains algebraic orbits, through
    Kovalevskaya balances. At X64's seed-64 constants (mod 65537, W fixed), balances survive the level-4 conditions
    N_1..N_8 in 6 directions of {-2..2}^7, all at complex zeros of Q or Qbar (6 survive, 2 excluded, 16 undecided;
    verdicts 3, 4, ACCEPTED, exact mod one prime at one constant point, sampled directions). P*'s orbit has an end (a
    pole of g/K), so no such argument is uniform in the constants at level 4 (verdict 6). Files: `swarm/X68/brief/`,
    `swarm/X68/review/`.
  - Next steps named: the level-5 W-equation as a filter after any census (it removes the helical points; M132 REVIEW,
    Addendum); no more sampling of constant points (M128 REVIEW_JOBS, Next steps 3).

##### Constant-curvature solutions of levels <= 4 at M126's control data are Killing (X64) [eb8bf9bd]: proved
At M126's rational helical Killing constants (h_F, h_FF, omega_F, omega_G, l_FF, l_FG, l_GG) = (-4/5, -616/125, 3/10,
-1/5, -11241/700, 2/5, 1/2), with K conj(g) - conj(K) g = -14i/5 (W|_Gamma = 28/5) and |K| = 1 along the axis, every
complex analytic solution of (L2), C3 = 0, w11 = 0 with K conj(K) Q conj(Q) != 0 is Killing (z(s) constant). Xi_4 is
not used.
- Constant curvature at the control data ... Only C3 and w11 enter, not Xi_4, which makes the statement stronger.
  Rerun (1 s); my re-implementation (review/curv_general.py, own derivation code, mod 65537) gives the unit ideal on
  the open branch at the same point (curv_control_point.txt). ACCEPTED (exact, characteristic 0). Scope: one point ...
  (X64 REVIEW, verdict 8). Exact characteristic-0 elimination in r = (a + b)/2 and its jets (resultants coprime in
  Q(r)[x], degree-preserving specialisation), read line by line and rerun. Referee extension, CLAIM (mod 65537, at
  these constants and at one random constant point; verdict 9): with |K| and W free, the sub-branch c = d is Killing
  for every (|K|, W), and non-Killing constant-|K| solutions can exist at most at finitely many (|K|, W) (unit ideals
  on two random lines). Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form).
- Notes:
  - At P*'s constants the statement fails: P* has constant curvature (P*: a real elliptic non-Killing
    stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c, proved]). At level 5 constant
    curvature is rigid at all constants: (R5) for constant curvature: solutions of levels <= 5 with constant curvature
    are Killing (X73) [90f798f4, proved].
  - Open at this point (X64 REVIEW, open question 2): the finitely many (|K|, W) left by the referee's extension; a
    five-variable basis (r, x, y, |K|, W), beyond 5 GB.

##### Helical-axis solutions of levels <= 4: four points, none of which satisfies level 5 (M132) [828a3af9]: proved
Every non-Killing integral curve of the field X of Levels <= 4: a flow on 9 dimensions with one conserved function
(M126 Prop. 7.1) [7f4c1a9f, proved] (all seven constants, W != 0) with a helical axis (K Kb and K'/K constant) along
which Xi_4 is constant is the orbit of one of four points: P*: a real elliptic non-Killing stellarator-symmetric
solution of levels <= 4 that fails level 5 (M132) [42a45e8c, proved], its Galois conjugate and their sign images;
omega_G = l_FG = 0 there. No guard Q != 0 is needed. None of the four satisfies level 5.
- Helical classification at all constants ... every non-Killing integral curve of X (all seven constants, W != 0, Q !=
  0) with a helical axis ... along which Xi_4 is constant is the orbit of one of the four points (P*, its Galois
  conjugate, their sign images); omega_G = l_FG = 0 there. ACCEPTED (exact). ... Scope widened by the referee: ... the
  classification also holds without the guard Q != 0 (M132 REVIEW, verdict 2); P* and its three companions do not
  satisfy the level-5 conditions ... (verdict 2b); Verdict 2b: ACCEPTED (exact) (Addendum). The referee's own system
  (all 10 constants with h_FFF, guard y != 0): msolve vdim 8 = 4 x 2 at 65521 and in characteristic 0, the char-0
  basis certified by Singular (both inclusions) and equal to the lane's; the lane's four certificates rerun. Layers
  level 3 / + W_11 / + H_3 have dimensions 5, 2, 0 in (w, y, h_F, h_FF, omega_F, l_FF, l_GG) (Singular, char 0,
  saturated by y; verdict 3, ACCEPTED): on the helical family level 4 is a square system. Uses: Levels <= 4: a flow on
  9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f].
- Notes: On the whole helical family the level-5 W-equation alone excludes non-Killing germs: a germ with a helical
  axis and W != 0 with W - w(F, G) = O(|zeta|^4) is Killing at every value of the constants, over C (the top
  x-coefficient of [W - w]_3 at the pole of the Riccati solution is 5760). Exact, two engines; the second referee's
  own result, not graded (M132 REVIEW, Addendum, "New"). For solutions of levels <= 5 it is contained in the
  constant-curvature theorem of X73 (R5) for constant curvature: solutions of levels <= 5 with constant curvature are
  Killing (X73) [90f798f4, proved].

#### (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044]: partial
(R5) (M132 REVIEW, open question 1; `swarm/X73/BRIEF.md`): is every solution of levels <= 5 Killing? A solution of
levels <= 5 is the axis data (K, g, Q) on an arc, with W != 0 there, and twelve constants (h_F, h_FF, omega_F,
omega_G, h_FFF, l_FF, l_FG, l_GG, h_FFFF and the third derivatives m_FFF, m_FFG, m_FGG, m_GGG of log w) with (H - h(F,
G))_m = 0 for m <= 4 and (W - w(F, G))_m = 0 for m <= 3 along the arc, c_3, c_4, c_5 eliminated by M126 Lemma 4.2.
Real data are what (N) needs; also over C. (R5_sigma): the same for stellarator-symmetric solutions with W != 0 and Q
!= 0 at a symmetry point. By M126 Cor. 3.1, (R5) gives (N): no exactly QS vacuum field with a closed elliptic axis
[2f15dd88, partial] and (R5_sigma) gives (N_sigma): (N) for stellarator-symmetric fields [7f470209, partial], as (R4):
non-Killing solutions of levels <= 4 (M126) [da2ce361, refuted] would have.
- Census. p = 13 (both charts), p = 17 (both), p = 29 (both, cluster): the non-Killing F_p-points of V(30) are exactly
  the helical ones (none at 17 and 29). CLAIM per prime ... (M132 REVIEW, verdict 7); The censuses C29t, C37, C37t,
  C41, C41t, C53, C61 ... the non-Killing F_p-points of V(30) with gam bet != 0 are exactly the reductions of P*. ...
  Grade: CLAIM per prime, as before (verdict 12) ... M136's brief writer derives a corollary (swarm/M136/BRIEF.md,
  "Known" 4): a level-5 solution is a level-4 solution, so the level-5 set lies inside V, and its F_p-points lie
  inside the census sets checked here. The inclusion argument is sound. With verdict 12 it shows that an (R5_sigma)
  census at these primes and charts would repeat M132's (M132 REVIEW, addendum 3, What it answers). Covers:
  (R5_sigma): all F_p-points on Fix with gam bet != 0 at all symmetric constants; p = 13, 17, 29, 37, 41 (both
  charts), 53, 61 (k = 1 chart): every non-Killing one is a reduction of P*, which fails level 5 over C (mod p the
  reductions at 13, 41 and 53 fail the level-5 W-filter: the brief writer's test, unrefereed). Primes: 13, 17, 29, 37,
  41, 53, 61. The census of (R4^hel): non-Killing solutions of levels <= 4 other than the four helical points (M132)
  [85a384b9, partial] finds only the reductions of P*, which fails level 5. A level-5 census can only add primes or
  the twisted charts at 53 and 61; new information comes from elimination with the level-5 conditions (M136). Uses:
  (R4^hel): non-Killing solutions of levels <= 4 other than the four helical points (M132) [85a384b9]; P*: a real
  elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c].
- Missing: After X73, X75 and M137 a counterexample lives only (a) on a transcendental orbit: (T): no transcendental
  level-5 orbit closure (X78) [a6f912ca, open]; or (c) on the complex stratum K Kb = 0, or on one-sided Q = 0 for
  transcendental orbits (X73 REVIEW, open questions 1-5; X75 REVIEW, open question 3). (b), algebraic orbits, is
  settled: (R5) for algebraic orbits (X75) [c398917b, proved]. (R5_sigma) at k gam bet != 0 is reduced (CLAIM) to the
  finite set (R5_sigma) on the stratum D a = 0 != D^2 a: is V5 empty there? (M136) [7e390078, open] and to components
  over constant sets of codimension >= 3 in the generic stratum D a != 0: (R5_sigma) at a symmetry point, by the order
  of stationarity of the slope (M136) [e4580e3d, partial].
- Notes:
  - (R5) holds iff every solution of levels <= 5 has constant curvature, iff it has a helical axis (constant-curvature
    part below; M132 REVIEW, Addendum, with M126 Cor. 3.1). Level 5 is needed: P*: a real elliptic non-Killing
    stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c, proved].
  - (R5) is weaker than (R4^hel): non-Killing solutions of levels <= 4 other than the four helical points (M132)
    [85a384b9, partial], which implies it; that fact's evidence (census, ladder, Job S) bears on (R5) as well.
  - Structure at level 5: Level 5 as rational first integrals of the level-<=4 flow X (X73) [d5aef20e, proved], Level
    5: orbits are algebraic off E_6, the upper values have dimension <= 4 (X73 Theorem 2, Proposition 3) [145cd31a,
    proved], Level 5: zeros and poles of the curvature on an algebraic non-Killing orbit (X73) [58f63063, proved].
  - Round 15: algebraic orbits settled ((R5) for algebraic orbits (X75) [c398917b, proved], ACCEPTED with the upgrade
    of Level 5: zeros and poles of the curvature on an algebraic non-Killing orbit (X73) [58f63063, proved] by M137);
    what is left on the guarded chart is (T), with restrictions Restrictions on a transcendental level-5 closure (X75,
    X78) [29f45d4d, partial] and Constant centre at a logarithmically regular polar prime with bounded quadrupoles
    (X78) [a5f03b8f, proved] and sampled evidence at generic constants (CLAIM). "Is dim {D Phi = 0} = 1 at all
    constants?" is answered no at level 5 (V(G) has three-dimensional components, accepted in outline); level 6: Level
    6 at generic constants: does V(G, D Phi_6) have dimension <= 1? (X78) [051b4d93, open], with rows Level-6
    near-axis rows: M126's engine with the sextupole (X78 brief's export_L6.py) [195cd454, proved].
  - The level-5 constants enter linearly at fixed level-4 data (M132 REVIEW, Next steps 3).
  - Is the count on the helical family (square at level 4, one excess condition at level 5) an instance of a general
    count for one-parameter ansaetze (|K| constant with tau not constant; u on a conic)? If so, sporadic level-4
    solutions are expected and level 5 is the first useful truncation (M132 REVIEW, open question 5).

##### (T): no transcendental level-5 orbit closure (X78) [a6f912ca]: open
(T) (`swarm/X78/BRIEF.md`): for every choice of the lower constants and of w_0 != 0 there is no irreducible
X-invariant subvariety S of dimension >= 2 of the fixed-w_0 chart K Kb Q Qb != 0 on which Phi = (w_0, Xi_4, M, L) of
Level 5 as rational first integrals of the level-<=4 flow X (X73) [d5aef20e, proved] is constant. The Zariski closure
of a transcendental level-5 orbit is such an S; with algebraic orbits excluded and (R5) for constant curvature:
solutions of levels <= 5 with constant curvature are Killing (X73) [90f798f4, proved], (T) is equivalent to (R5):
non-Killing solutions of levels <= 5 (X73, M132) [4033d044, partial] on that chart.
- The invariant part on the two sections ... At the same profile and primes: G, Psi, N_u, N_v and D^k Xi (2 <= k <=
  8), without guard, have no common zero on t = 7633, c = 44486 (a, d, u, v, e free); the same holds on the product
  section. ... G, D^2..D^8 Xi (level five) ... unit ... G, D^2..D^8 Xi at omega_G = l_FG = 0 ... unit ... Grade.
  CLAIM. Every row is necessary on an invariant S (X78 REVIEW, addendum 2026-12-03, verdict C2). Covers: at one random
  profile (delta = 1, lower constants (21788, 6888, 19272, 13681, 21986, 33157, 57281)) and at it with omega_G = l_FG
  = 0, mod 65521 and 65537: no closure whose (t, c) or (t, cd) projection meets the sampled points. Primes: 65521,
  65537. Engines: msolve -g 1 -l 44. The level-5 invariant equations G = 0 and D^k Xi_4 = 0 (2 <= k <= 8) have no
  common zero, without the guard, on t = 7633, c = 44486 (a, d, u, v, e free) and on t = 7633, cd = 44486 * 52806 (a,
  c, u, v, e free); on the product section D^k Xi_4 = 0 (1 <= k <= 8) alone suffice. Level 6 is not needed there (the
  lane's runs with Psi, N_u, N_v added are also unit). By X75 (CLAIM) a closure has t nonconstant and a position image
  of dimension >= 2, so its (t, c) or (t, cd) projection is dominant: at this profile it exists only if a sample point
  lies in the exceptional set of that projection. No probability bound at these primes; nothing about exceptional
  constants (compare P* at level 4). Uses: Restrictions on a transcendental level-5 closure (X75, X78) [29f45d4d].
  Tools: X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py); Level-5 near-axis rows: M126's
  engine with the quintupole (X73's export res_L45.json).
- Dominance sampling (sample_dominance.md) ... Grade. Accepted in outline as a probability statement: at p =
  2013265921 and this profile, "a component of V(G, Psi) dominates (t, c, d)" has probability <= 4.2e-9 given the
  observations. Consequence. With verdict 1 of the first review (every threefold dominates the positions), a threefold
  closure at that profile and prime is excluded at the same level. It is CLAIM as evidence for characteristic 0 (X78
  REVIEW, addendum 2026-12-03, verdict C6). Covers: threefold closures (dim S = 3), at the profile above and p =
  2013265921, with probability <= 4.2e-9. Three random position fibres of V(G, Psi) are empty (draws from OS
  randomness; the protocol's registration order is taken at its word, git cannot confirm it). The bound: a component
  of codimension c is a component of c generic combinations (refined Bezout), integrality over k[y, 1/b], lying over
  and Schwartz-Zippel. Uses: Restrictions on a transcendental level-5 closure (X75, X78) [29f45d4d]. Tools: Level-6
  near-axis rows: M126's engine with the sextupole (X78 brief's export_L6.py).
- Missing: (1) Exceptional constants: the profiles where the sampled sections below fail form a proper Zariski-closed
  set at delta = 1, not located (X78 REVIEW, addendum, open question 3; a line of profiles with s symbolic on the (t,
  c) section, a cluster job); P* shows such sets carry structure at level 4. There only the uniform local analysis
  applies (Restrictions on a transcendental level-5 closure (X75, X78) [29f45d4d, partial]), with these cases left:
  varying-centre square-root walls at h_F != 0; h_F = 0 (bounded positions with centre residue 0, unbounded
  quadrupoles); intermediate centres 0 < -v(x) < 1 at p = 1; the supercritical tie p - m_+ = 1/2 with omega_F != 4;
  irregular polar primes; surfaces (p = 1 off a generic position prime, polar leaves with infinite holonomy, non-tree
  fibres) (X78 REVIEW, open questions 3-7, addendum 4-6). (2) At the sampled profile: surfaces on exceptional sets of
  the tested projections (a probability bound with r = 2 on (t, c) and (t, d); addendum, open question 1). (3) Leaf
  convergence at alternatives 1 and 3, extending X75's argument at alternative 2 (X75 REVIEW, open question 4); which
  of M137's exclusions survive for real exponents (M137 REVIEW, open question 1). Level 6 without towers: Level 6 at
  generic constants: does V(G, D Phi_6) have dimension <= 1? (X78) [051b4d93, open].
- Notes:
  - At generic constants the evidence is X64's level-4 (t, cd) fibre, X78's two level-5 sections at two primes (also
    with omega_G = l_FG = 0, the setting of P*) and the threefold probability bound: no transcendental closure at
    generic constants, unless sample points fall on exceptional sets (CLAIM; X78 REVIEW, addendum, What it answers).
    The hard part of (T) is uniformity in the constants; a brief for (T) should aim at exceptional constants.
  - Restrictions on a closure: Restrictions on a transcendental level-5 closure (X75, X78) [29f45d4d, partial],
    Constant centre at a logarithmically regular polar prime with bounded quadrupoles (X78) [a5f03b8f, proved].
  - No trajectory, algebraic or transcendental, approaches the alternative-2 (principal) balance at finite complex
    arclength: the logarithmic principal balance is accepted in outline (X75 REVIEW, verdict 7), the asymptotic
    argument (normal hyperbolicity in log time) is CLAIM (verdict 8). This rules out holomorphic sectorial ends with
    the alternative-2 limits.
  - The complex strata K Kb = 0 and one-sided Q = 0 on transcendental orbits are outside (T) (X75 REVIEW, open
    question 3).

##### (R5) for algebraic orbits (X75) [c398917b]: proved
Every solution of levels <= 5 in the sense of (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044,
partial] with w_0 != 0 whose orbit in the frame quotient is algebraic is Killing, at all twelve constants: for real
data, and over C with independent bars when k = K Kb is not identically 0.
- [exact] Main theorem: algebraic (R5) at level five ... Every solution of levels <= 5 with w0 != 0 has constant
  curvature, and is therefore Killing, if: its orbit in the frame quotient is algebraic; either the data are real, or
  the data are complex with independent bars and k = K Kb not identically 0. ... Grade. Accepted in outline. ...
  Missing for ACCEPTED: ACCEPTED for [58f63063] ...; an independent re-derivation of the hF = 0 face classification on
  its whole range of decay orders r (X75 REVIEW, verdict 1); [58f63063] can be upgraded to ACCEPTED, and X75's
  algebraic (R5) fact can be entered as ACCEPTED. Both missing items of X75 REVIEW verdict 1 are now met (M137 REVIEW,
  Important 1; verdict 2: (B) X75's h_F = 0 classification, ACCEPTED). On the compact normalization of the orbit a
  nonconstant k has a pole, and X73's three pole types are each excluded at level 5: alternative 2 (k ~ -4/sigma^2,
  Laurent in complex arclength; the arclength lemma, X75 verdict 2, ACCEPTED) by six exact rational unit identities
  (verdict 3); alternative 1 with h_F != 0 (bounded spin R = 1, 2; square-root spin R = 4/3, 2 with denominators 1, 2,
  5) by exact units (verdict 5); alternative 1 with h_F = 0, where the faces leave decay orders 1/4 (only with q =
  1/2), 1/2 and 1 (parametric in (r, q), all strata X = 0, L = 0, V = 0 and z identically 0; M137), by the corner
  unit, beta^2 = 0 and three units (verdict 6 (a)-(c)); alternative 3 at its three residues by nonzero remainders
  (verdict 4). Then the constant-curvature theorem applies; zeros of k need no analysis. Real data meet K Kb != 0
  automatically (w_0 = -2i(g Kb - gb K)). Cross-checks: the alt-2, alt-3 and h_F != 0 exclusions in X75's referee's
  own Bishop and Frenet engines (mod 2 primes; alt 3 exact over Q at the two zero-spin residues); the raw rows agree
  with the referee's moving frame through relative order 10; the h_F = 0 corner faces re-derived exactly. The pole
  table and the h_F = 0 classification were recomputed parametrically by M137 and checked by M137's referee in a third
  engine at every stratum (M137 REVIEW, verdicts 1-3). Uses: Level 5: zeros and poles of the curvature on an algebraic
  non-Killing orbit (X73) [58f63063]; (R5) for constant curvature: solutions of levels <= 5 with constant curvature
  are Killing (X73) [90f798f4]. Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form); Level-5
  near-axis rows: M126's engine with the quintupole (X73's export res_L45.json). Checked by: msolve [cf2727dc, open].
- Notes:
  - With (R5) for constant curvature: solutions of levels <= 5 with constant curvature are Killing (X73) [90f798f4,
    proved], (R5) on the chart K Kb Q Qb != 0 reduces to transcendental orbits: (T): no transcendental level-5 orbit
    closure (X78) [a6f912ca, open]. For (N): a real counterexample at level 5 must have a transcendental orbit closure
    (M137 REVIEW, What it answers). Not covered: the complex stratum K Kb = 0, and one-sided Q = 0 on transcendental
    orbits (X75 REVIEW, open question 3).
  - Sharpenings at an h_F = 0 alternative-1 pole (M137, ACCEPTED; none needed here): r = 1 forces q = -1 with Z = V !=
    0; r = 1/2 forces V = 0; r = 1/2 with z = 0 identically forces omega_G = 0. At the vertex r = 1, q = -1, omega_F
    satisfies a degree-9 polynomial (M137 REVIEW, open question 2).
  - The decisions use rational roots of the eliminants in the exponents (valid for algebraic orbits). Which exclusions
    survive for real exponents, and so which pole balances a transcendental orbit could still approach, is open (M137
    REVIEW, open question 1; a real-root rerun of M137's certificates, about 1 h).

##### (R5_sigma) at a symmetry point, by the order of stationarity of the slope (M136) [e4580e3d]: partial
Let a stellarator-symmetric solution of levels <= 5 in the sense of (R5): non-Killing solutions of levels <= 5 (X73,
M132) [4033d044, partial] have k gam bet != 0 at a symmetry point, where K = Kb = k, g = i gam, Q = i bet, and let a =
g/K and D the derivative along the orbit. For j = 1..4 let S_j be the set of such points with D^m a = 0 for m < j and
D^j a != 0; a point with D a = ... = D^4 a = 0 is Killing (Symmetric level-<=4 solutions at a symmetry point: Fix, a
free sign group, Killing points (M128) [fa5003f0, proved]). Let V5 be the set of such points satisfying the level-4
conditions N_2, N_4, N_6 and the level-5 W-equation along the orbit (rows r_0, ..., r_7 of L5_W12, each linear in the
symmetric cubic (m_FFF, m_FGG)); V5 contains the solutions of levels <= 5. At all symmetric constants, over C: (i) on
S_j the coefficient parts of r_1, ..., r_(j-1) are proportional to that of r_0 and the coefficient minor of r_0, r_j
is nonzero, so on S_j a point lies in V5 iff N_2 = N_4 = N_6 = 0, the pure conditions E_1 = ... = E_(j-1) = 0 hold
(r_n = lam_n r_0 + (0, 0, E_n)) and det(r_0, r_j, r_n) = 0 for j < n <= 7; (ii) every point of V5 with D a = D^2 a = 0
is Killing (V5 misses S_3 and S_4); (iii) V5 meets S_2 in finitely many points, the five symmetric constants free;
(iv) no component of V5 in S_1 has an image of codimension <= 2 in the space of the five symmetric constants.
- The exact stratified formulation ... Grade: ACCEPTED (exact mod p on every input used; the proof is elementary; the
  rows and the strata are confirmed by an independent derivation from the definitions, exactly over Q at sample
  points, sharing only the accepted field X). As polynomial identities over Q the pivot factorisations are confirmed
  at sample points and mod two primes, not proved symbolically (M136 REVIEW, verdict 2); Strata = orders of
  stationarity of the slope ... Grade: ACCEPTED for j = 1, 2 (by hand) (verdict 3). Covers: (i) for j = 1, 2. Primes:
  65537, 65521. Level exact as the referee writes it: exact mod 65537 and 65521 on every input (the generator asserts
  every proportionality and the factorisation of each pivot minor), confirmed exactly over Q at random rational points
  of each stratum. The strata of the lane are cut by polynomials KC_1, ..., KC_4 (S_j: KC_1 = ... = KC_(j-1) = 0 !=
  KC_j); D a = KC_1 and, on KC_1 = 0, D^2 a = 4 i gam KC_2, by hand. Independent rows: X73's referee engine (written
  from the definitions; shares only X64's field X with the lane) run along exact X-orbits through rational Fix points
  equals the lane's rows r_0..r_9 up to n! bet^(7+2n) at 3 points per prime, and N_2, N_4 up to a unit; the engine's
  KC agrees with the lane's KC_1..KC_4 up to units at all 15 stratum points per prime (`review/indep_rows.py`,
  `kc_check.txt`). At a symmetry point this refines the rank formula of Level 5 as rational first integrals of the
  level-<=4 flow X (X73) [d5aef20e, proved]: the first independent W12 row is at the order of stationarity of a. Uses:
  Symmetric level-<=4 solutions at a symmetry point: Fix, a free sign group, Killing points (M128) [fa5003f0]; Level 5
  as rational first integrals of the level-<=4 flow X (X73) [d5aef20e]. Tools: X64's export of M126's field X and of
  X^k Xi_4 (r4_exact.json, r4_mod.py); Level-5 near-axis rows: M126's engine with the quintupole (X73's export
  res_L45.json).
- Strata = orders of stationarity of the slope ... On S_j, D^k a = 0 at the Fix point for k < j and D^j a = KC_j times
  a unit (j = 1..4). ... Grade: ACCEPTED for j = 1, 2 (by hand); accepted in outline for j = 3, 4 (exact mod two
  primes, sample points over Q) (M136 REVIEW, verdict 3); the exact stratified formulation: ACCEPTED (verdict 2).
  Covers: (i) for j = 3, 4. Primes: 65537, 65521. The stratification by KC_3, KC_4 is ACCEPTED (verdict 2); their
  identification with D^3 a, D^4 a (needed for this statement's form) is accepted in outline: exact mod two primes and
  at two rational points per stratum over Q. Uses: Symmetric level-<=4 solutions at a symmetry point: Fix, a free sign
  group, Killing points (M128) [fa5003f0]; Level 5 as rational first integrals of the level-<=4 flow X (X73)
  [d5aef20e]. Tools: X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py); Level-5 near-axis
  rows: M126's engine with the quintupole (X73's export res_L45.json).
- Stratum 4 at the top: [1] ... Every point of V5 with k = 1, gam bet != 0, KC1 = KC2 = KC3 = 0 is Killing, at all
  symmetric constants. ... Grade: CLAIM (two primes; two solvers; inputs independently confirmed) (M136 REVIEW,
  verdict 4); Stratum 3 at the top: [1] ... Grade: CLAIM (two primes; inputs regenerated and independently confirmed)
  (verdict 5). Covers: (ii). Primes: 65537, 65521. Engines: msolve -g 1 -l 44 (S3 on the cluster, about 24 GB; S4
  local); Singular std for S4. On S4 every equation is divisible by KC_4 (N_2, N_4, N_6, E_1..E_3 once, D_5..D_7
  twice) and the cofactors have no common zero with gam bet != 0. EQX (N_2..N_8, rows 0..9) gives [1] on S3 again. All
  9 inputs regenerated with equal sha256. Requests: M136/ST3, M136/EQX.
- Stratum 2: V5 meets S_2^o in finitely many points ... no point on the random line (rung 1), 2-plane (S2R2), 3-plane
  (S2R3) of its free constants, and none on each of the 7 coordinate slices x = c (S2C). Hence its non-Killing part
  has no positive-dimensional component: V5 meets {KC1 = 0 != KC2} in a finite set. ... Grade: CLAIM (two primes),
  with the genericity of the slice values (heuristic) (M136 REVIEW, verdict 6). Covers: (iii). Primes: 65537, 65521.
  Engines: msolve -g 1 -l 44 (S2R3: 148-164 GB; S2C: 7 slices, 102-108 GB). Seven unknowns gam, bet, rho, h_FF,
  omega_F, l_FF, l_GG; guard gam bet, target KC_2. Slice values drawn from [2, p - 1): the miss probability is about
  (number of exceptional values)/6.5e4 per coordinate. result.md's "isolated points of V5" overstates it (M136 REVIEW,
  Errors 1). Requests: M136/S2R2, M136/S2R3, M136/S2C.
- Stratum 1 on rungs 1 and 2 ... No non-Killing component of V5 in S1^o has an image of codimension <= 2 in the space
  of the five symmetric constants (generic-plane caveat). Grade: CLAIM (two primes) (M136 REVIEW, verdict 7). Covers:
  (iv). Primes: 65537, 65521. Engines: msolve -g 1 -l 44 (S1R2: 20-23 GB). The S1R2 input is byte-identical whether
  built before or after the prolongation (two code paths). Positive control: at P*'s constants level 4 keeps P*'s pair
  and level 5 gives [1] (verdict 8, CLAIM, one prime); no positive control exists for strata 2-4. Requests: M136/S1R2,
  M136/ST1.
- Missing: (i) as identities over Q (proved symbolically), (ii)-(iv) at characteristic 0. (ii): the S4 equations over
  Q(i) and a characteristic-0 certificate (S4: seconds; S3: a cluster job), or a hand proof from the S4 cofactors (E1'
  is affine in Lam = l_FF + omega_F^2 + gam^2 l_GG with a constant coefficient) (M136 REVIEW, open question 3, Next
  steps 3). (iii): emptiness, (R5_sigma) on the stratum D a = 0 != D^2 a: is V5 empty there? (M136) [7e390078, open].
  (iv): S_1 at codimension >= 3 in the constants, isolated points included (as P* was at level 4); the top of S_1 is
  out of reach for plain F4 (ST1 killed at 380 GB in degree 22); rung 3 (S1R3), coordinate slices of S_1, level-6 rows
  as extra equations, a census of S_1 with the W conditions in the enumeration (M136 REVIEW, open question 2, Next
  steps 1, 2, 4).
- Notes:
  - Where a stellarator-symmetric level-5 counterexample must sit (CLAIM; k gam bet != 0 at its symmetry point): D a
    != 0 at its symmetry point, except a finite set with D a = 0, on a family of codimension >= 3 in the constants
    (M136 REVIEW, What it answers). Not yet (N_sigma) (N_sigma): (N) for stellarator-symmetric fields [7f470209,
    partial].
  - The brief's determinants W_n = det(r_0, r_1, r_n) are degenerate where D a = 0: every W_n is +-E_1 mu_n there, so
    a rung or top input built from the W_n cannot give [1] once N_2, N_4, N_6 meet {D a = E_1 = 0} with T != 0, as
    they do at the top (L2's read-out (A)) (identities ACCEPTED, exact mod 65537, 65521, confirmed over Q at sample
    points; L2's read-out accepted in outline; M136 REVIEW, verdict 1). Every [1] obtained with them stands; their
    non-unit answers carry no meaning.
  - Open: does the same stratification (orders of stationarity of a and of b) cut the non-symmetric (R5) (M136 REVIEW,
    open question 4)?

###### (R5_sigma) on the stratum D a = 0 != D^2 a: is V5 empty there? (M136) [7e390078]: open
(M136 REVIEW, open question 1.) With V5 and S_2 as in (R5_sigma) at a symmetry point, by the order of stationarity of
the slope (M136) [e4580e3d, partial]: is V5 cap S_2 empty at all symmetric constants, over C? For real germs (M136
REVIEW, open question 5): is it empty at real points, where D a = KC_1 is real and S_2 means that the real part of the
slope has a double zero at the symmetry point?
- Missing: The finite set itself: (R5_sigma) at a symmetry point, by the order of stationarity of the slope (M136)
  [e4580e3d, partial] (iii), CLAIM. The top of S_2 at two primes (M136/ST2; at 65521 out of memory at 398 GB,
  `rounds/R15/JOBS.md` 12-03 18:37; 65537 running) would decide it at CLAIM level (M136 REVIEW, open question 1, Next
  steps 1).
- Notes: Together with (iv) of the same fact this is all that separates (R5_sigma) at k gam bet != 0 from the strata
  already decided (CLAIM).

##### (R5) for constant curvature: solutions of levels <= 5 with constant curvature are Killing (X73) [90f798f4]: proved
Every solution of levels <= 5 in the sense of (R5): non-Killing solutions of levels <= 5 (X73, M132) [4033d044,
partial] whose axis has constant curvature K Kb != 0 on an arc is Killing, at all constants, over C (independent bars)
and for real data; the torsion is arbitrary, and Q or the Frenet quadrupoles may vanish. Hence (R5) holds iff every
solution of levels <= 5 has constant curvature (Killing germs have helical axes, M126 Cor. 3.1). Level 5 is needed:
P*: a real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that fails level 5 (M132) [42a45e8c,
proved] has constant curvature.
- Constant curvature (constant_curvature.md): every solution of levels <= 5 with w_0 != 0 and K Kbar constant != 0 is
  Killing, at all constants, over C with independent bars and on real arcs; torsion arbitrary; c, d or u = 0 allowed.
  ... ACCEPTED (exact; independent re-derivation from independently confirmed equations) (X73 REVIEW, verdict 5). The
  referee's own re-derivation (`review/cc_indep.py`): two level-4 equations make u algebraic over C(x) when x moves
  (leading resultant 398856092112); every place over x = infinity, with face bookkeeping on weight intervals
  (arbitrary Puiseux denominators). The face e < 1 is the x^7 coefficient 2880/k of W_12, independent of u, so the
  helical case u = 0 is included: this contains the level-5 statement of Helical-axis solutions of levels <= 4: four
  points, none of which satisfies level 5 (M132) [828a3af9, proved]. Tools: M126's near-axis hierarchy, levels <= 4
  (vacuum, strong-QS form); Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json).
- Notes:
  - The consequence for closed axes: (N) for axes of constant curvature on an arc (X73 referee) [9a2c8571, proved].
  - At level 4 constant curvature is not rigid (P*); X64's level-4 statement at one constant point, which needs only
    C3 and w11: Constant-curvature solutions of levels <= 4 at M126's control data are Killing (X64) [eb8bf9bd,
    proved].

##### Quadrupole-free axes at every sign of h_F: Killing at level 4 (real), at level 5 (complex) (X73) [8af2d63b]: proved
Vacuum, W != 0 on the axis, Q = Qb = 0 identically on an arc: real data are Killing at level 4 for every sign of h_F.
Over C the only moving level-4 family (up to exchanging bars and the frame: h_F = 0, g = 0, gb != 0, omega_F = 17/4,
h_FF = h_FFF = 0, l_FF = -73/16, l_FG = -11 omega_G/4) fails level 5: H_04 = (28 delta^3 omega_G - 35 delta^2 k - 64
h_FFFF k^3)/(1536 k^3) != 0. So (R5) holds on the stratum Q = Qb = 0.
- [exact] Both quadrupoles zero (zero_quadrupole.md): Q = Qbar = 0 identically, w_0 != 0: real data are Killing at
  level 4 for every sign of h_F; over C the only moving level-4 family ... fails level 5 ... ACCEPTED. It extends M126
  Theorem 6 [5c076437] (elliptic, level 4) to all signs of h_F (X73 REVIEW, verdict 6). The referee's own check
  (`review/zq_indep.py`): the conic reduction of C3/k, of the trace and of H_03, the reducible case, the vanishing of
  C3 and all level-4 rows on the complex family, and H_04 reproduce exactly. Tools: M126's near-axis hierarchy, levels
  <= 4 (vacuum, strong-QS form); Level-5 near-axis rows: M126's engine with the quintupole (X73's export
  res_L45.json).
- Notes: Extends (N) for quadrupole-free axes (M126 Theorem 6) [5c076437, proved] (elliptic, level 4) to every sign of
  h_F, and Zero-quadrupole vacuum axes fail third order unless helical (M23 Lemma 5, X31) [999338b7, proved].

#### Symmetric level-<=4 solutions at a symmetry point: Fix, a free sign group, Killing points (M128) [fa5003f0]: proved
For the field X of Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f, proved]
at symmetric constants (omega_G = l_FG = 0): the state of a stellarator-symmetric solution at a symmetry point lies in
Fix = {K = Kb = k, g = i gam, Q = i bet, Q' = Qb' = rho, J = 0}, because the involution sigma reverses X with J -> -J
and fixes Xi_4; X^k Xi_4 o sigma = (-1)^k X^k Xi_4, so the odd prolongations vanish on Fix for every k. The rotation
by pi and the reversor (g, Q) -> -(g, Q) act on Fix as a group G of order 4, freely on k gam bet != 0; every even X^k
Xi_4 and every Killing condition is G-semi-invariant, and the question descends to (X, B, Z, rho) = (k^2, bet^2, k gam
bet, rho) with the same points and multiplicities. On Fix with k bet != 0 the symmetric Killing points (relative
equilibria of the U(1) rotation) are the common zeros of the four conditions KC1..KC4.
- The sign-group reduction (quotient chart X = k^2, B = bet^2, Z = k gam bet, rho). ACCEPTED (exact). ... Fix and the
  reduction. ACCEPTED. ... J is sigma-odd and the fixed set is {K = Kb, g = -gb, Q = -Qb, Q1 = Qb1, J = 0} ... The
  read-out. ACCEPTED, with one correction to the probability statement. ... So {KC1 = ... = KC4 = 0} on Fix and the
  torus is exactly the set of symmetric Killing points (M128 REVIEW, verdicts 1-3). Exact identities of Laurent
  polynomials mod 65521 and 65537 at random symmetric constants on the raw field X and on Xi_4 (sigma, the reversor,
  the rotation D1, the U(1) weights: `field_symmetries.py`); exact pull-back identities on the 32 input files of Job S
  (`chart_check.py`); N_2..N_12 against Taylor series of x' = X(x) at random Fix points, a derivation sharing only the
  field (`series_fix_check.py`). The proposal is X64's referee's (X64 REVIEW, Feasibility). Uses: Levels <= 4: a flow
  on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f]. Tools: X64's export of M126's field X and
  of X^k Xi_4 (r4_exact.json, r4_mod.py).
- Notes: The frame of M128's Job S and M132's census (truncations V_sigma(K) = Fix cap {N_2 = ... = N_K = 0};
  V_sigma(K) contains V_sigma(infinity), so a unit ideal at K = 12 is the full statement).

#### Level 5: orbits are algebraic off E_6, the upper values have dimension <= 4 (X73 Theorem 2, Proposition 3) [145cd31a]: proved
At every vector of lower constants and every w_0 != 0, on M126's chart K Kb Q Qb != 0, with Phi = (w_0, Xi_4, M, L) of
Level 5 as rational first integrals of the level-<=4 flow X (X73) [d5aef20e, proved] and E_j = {rank d(Phi, D Phi) <=
j}: every moving orbit of a solution of levels <= 5 lies in E_7; an orbit meeting the complement of E_6 has an
algebraic curve as its Zariski closure (orbits with closure of dimension >= 2 lie in E_6); E_7 is a proper subset of
each fixed- w_0 chart and of the symmetric section. {D Xi_4 = 0} is an irreducible hypersurface of the 7-dimensional
fixed-w_0 quotient, {D Xi_4 = D^2 Xi_4 = 0} has dimension <= 5, and the Zariski closure of the upper values (h_FFF, m,
h_FFFF) supporting a moving solution has dimension <= 4 (<= 3 for orbits with closure of dimension >= 2).
- [exact] Theorem 2 (fibers.md): every moving orbit on the guard lies in E_7 ...; an orbit meeting the complement of
  E_6 has an algebraic curve as Zariski closure ... Accepted in outline (logic read; certificates rerun, not
  re-implemented) (X73 REVIEW, verdict 3); Proposition 3 ... Accepted in outline, as X64's universal computation was
  (verdict 4). Rank-8 determinants 2575051 (ordinary section) and 55513663 (symmetric section) mod 67108837, and
  35282989 mod 67108709 at P*, rerun identically; a state scaling makes the highest parts free of the lower constants,
  so one nonvanishing gives all constants. Missing for ACCEPTED: an independent rank-8 minor and an own computation of
  the top parts. The confinement to E_7 is weaker than it reads: every moving orbit already lies in the explicit
  proper hypersurface {D Xi_4 = 0} (X73 REVIEW, Errors 1). Uses: Level 5 as rational first integrals of the level-<=4
  flow X (X73) [d5aef20e]. Tools: X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py); Level-5
  near-axis rows: M126's engine with the quintupole (X73's export res_L45.json).
- Notes: Answers M128 REVIEW open question 2 at level 5 off E_6: the equations force an algebraic relation along every
  orbit that meets the complement of E_6 (X73 REVIEW, What it answers). Related: X64's codimension 3 of the first
  three prolongations (X64 REVIEW, verdict 5). X75 bounds the upper values of orbits with closure of dimension >= 2 by
  dimension <= 1 (CLAIM): Restrictions on a transcendental level-5 closure (X75, X78) [29f45d4d, partial] (a).

#### Level 5: zeros and poles of the curvature on an algebraic non-Killing orbit (X73) [58f63063]: proved
Let a solution of levels <= 5 (vacuum, w_0 != 0, K Kb != 0 on the germ) have an algebraic orbit with nonconstant
curvature k = K Kb; put a = g/K, b = gb/Kb, x = (a + b)/2, l = Dk/k, beta = k(a - b)/2 != 0, and take limits at the
places of the compact normalization of the orbit. Then k has a zero and a pole; at every zero of k, A = lim kx/beta
and B = lim Dk/beta are finite with (A^2 - 1)((B - A)^2 - 1) = 0; at a pole with x, l bounded, (lim x)^2 = h_F, and
for h_F != 0 lim l/x is 1, 4/3 or 2 (at most six values of h_FFF at fixed lower constants); at a pole with x bounded
and l unbounded, l^2/k -> -1 and the torsion is bounded; at a pole with x unbounded, Dx/x^2 -> -1, l/x -> -2, (lim
k/x^2, omega_F) is one of (-9, 40/9), (583/5, -200/583), (-57904/3711, -145/8), 2 l_FG + omega_F omega_G = 0 and m_FGG
= -l_GG omega_F. For real elliptic constants (h_F < 0) a pole with x, l bounded requires 81 h_F l_FG + 23 (h_F omega_F
+ h_FF) omega_G = 0.
- [exact] Places over infinite curvature (curvature_ends.md) and zeros of curvature (small_curvature.md), on an
  algebraic orbit with nonconstant k: the table of result.md, the bound of six h_FFF values, and the real elliptic
  corollary ... Case structure read; coverage complete ... Certificates rerun identically. Accepted in outline (X73
  REVIEW, verdict 7). The referee's spot checks: the residue polynomial factors, the tie resultant, resultant 81684.
  The missing own recomputation of the leading faces is now done (M137, the entry below). Tools: M126's near-axis
  hierarchy, levels <= 4 (vacuum, strong-QS form); Level-5 near-axis rows: M126's engine with the quintupole (X73's
  export res_L45.json).
- [exact] (A) The pole part of X73's table [58f63063] ... Grade. ACCEPTED. ... (C) X73's zeros of k ... Grade.
  ACCEPTED. ... Optional parts of (A): the h_FF formula, the h_FFF count, the real elliptic corollary ... Grade.
  ACCEPTED (M137 REVIEW, verdicts 1, 3, 4). Recomputed in full by M137 in its own parametric faces engine (symmetric
  Frenet section; exponents and Euler-derivative corrections as ring symbols; exact tropical refinement; lex Groebner
  decisions): the pole part (families U, U1, U2, B, B2 with their vanishing components), the zeros of k (CU, CU1, CU2,
  CB, CB3, CB4, C1), the h_FF formula, the six-value h_FFF bound and the real elliptic corollary. No disagreement with
  X73. M137's referee checked the faces in a third engine (X73's section K = 1, own code) at a point of every stratum
  (506 strata), re-decided every stratum in Singular with all six rows at once, and checked the partitions of the
  exponent triangles. Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form); Level-5 near-axis rows:
  M126's engine with the quintupole (X73's export res_L45.json). Checked by: Singular [8940ea6a, open].
- Notes: Sharper than stated (M137, ACCEPTED): in alternative 3 (x unbounded) the residue with S = 0 occurs only for q
  <= 0 or z identically 0; X73 allowed every q < 1/2 (the faces W11 + P + N are inconsistent on m = 1/2, 0 < q < 1/2,
  also for real exponents). Off the hypersurface above and the three lower loci, every pole of an algebraic real
  elliptic counterexample to (R5) has bounded x, tau and (Dk)^2/k^3 -> -1: a real germ sees its curvature blow up only
  at nonreal places (X73 REVIEW, What it answers).

#### Restrictions on a transcendental level-5 closure (X75, X78) [29f45d4d]: partial
Let S be an irreducible X-invariant subvariety of dimension >= 2 of the fixed-w_0 chart on which Phi of Level 5 as
rational first integrals of the level-<=4 flow X (X73) [d5aef20e, proved] is constant, at fixed complex constants,
with positions (t, c, d), t = 1/k. Then: (a) dim S <= 3, every divisor of S over k = infinity is invariant, the values
of (Xi_4, M, L) on such S range over a set of dimension <= 1 (finite if dim S = 3), and S has degree <= 23 over the
positions (21 if omega_F = 4); (b) if dim S = 3, S dominates the positions with degree <= 17 over C(t, c, d); at every
prime over the generic point of t = 0 one of x, Dc, Dd has pole order >= that of k; a centre x of maximal pole order
forces that order to be that of k, omega_F = 4 and l_FG = -2 omega_G; and no such prime has the pole order of k with x
bounded; (c) at a logarithmically regular polar prime (D preserves the valuation ring and its maximal ideal) with h_F
!= 0, x and Dk/k are bounded, c and d have poles of the order of sqrt(k) with opposite leading coefficients, and the
residue of x is not constant; (d) every formal invariant curve that leaves a polar fibre with formal generic point in
the guarded chart obeys X73's pole alternatives and their exclusions at level 5; no smooth compact polar leaf with
finite holonomy exists; on a surface S, a polar fibre that is SNC with reduced singularities and a tree dual graph and
meets no horizontal invariant boundary component has holomorphic residue differentials and nondegenerate corners.
- Orbit-closure restrictions (orbit_closure.md, height_projections.py, mixed_velocity.md, velocity_ends.md,
  regular_position_prime.md) ... Grade. CLAIM. ... The transfer principle is valid as stated (X75 REVIEW, verdict 9).
  Covers: (a). Finite-prime lengths transferred to characteristic 0 by upper semicontinuity of fibre length on proper
  (projective) families; not checked: the truncation order 5547, the degree bound 23, the dimension bounds, the
  dimension <= 1 of the upper values (which would sharpen the bound 4 of Level 5: orbits are algebraic off E_6, the
  upper values have dimension <= 4 (X73 Theorem 2, Proposition 3) [145cd31a, proved]). X75's velocity-boundary inputs
  were rerun identically by X78's referee.
- Every threefold dominates the positions ... Grade. Accepted in outline, as a reduction to X75's velocity-boundary
  classification. That input is CLAIM (X75 REVIEW, verdict 9) (X78 REVIEW, verdict 1); Degree at most 17 over the
  positions ... Grade. Accepted in outline (verdict 2); The generic pole of a threefold: p >= 1 ... Grade. Accepted in
  outline (verdict 4). Covers: (b) except the last clause (bounded centre). Level CLAIM: a reduction to X75's CLAIM
  inputs (entry (a)): the velocity-boundary classification, the degree bound 23 (ramification denominators) and X75's
  velocity-leading field (for p > 1). The decisive case of (b), x bounded with 0 < p < 1, re-derived in the referee's
  own mu-lambda expansion; the tie check reran through e = 23, so p >= 1 needs only X75's bound 23, not the bound 17.
  Upper bound 42 for the corrected projective scheme (valid upper bound by semicontinuity); lower bound 8 on the
  boundary from the constant two-minor coefficient -1536.
- No bounded-centre critical prime at p = 1 ... At a generic position prime of a dominant threefold there is no prime
  with p = 1 and bounded centre x, uniformly in profiles and ramification. ... Grade. CLAIM; the decisive computations
  are reproduced in an independent engine (X78 REVIEW, addendum 2026-12-03, verdict C7). Covers: (b), the last clause:
  no prime with x bounded and the pole order of k. The leading classification reduces to the curve Ec = (c+g)/(8d), Ed
  = (d-g)/(8c), Eg = Ex = 0 (the residue curve of X78 REVIEW verdict 6; its diagonal g = d - c, c' = d' = 1/8 is the
  "g-family" that survived all highest rows through level six); two transverse determinants force d_inf = g on its
  regular level curves, a syzygy gives -c^2/6 = 0 on the diagonal g = d - c, and 38 = 0 at the crossings. Missing for
  accepted in outline: a line-by-line read of the valuation argument.
- Stationary center at h_F != 0 and the square-root spin ... Grade. CLAIM (X78 REVIEW, verdict 5); No logarithmically
  regular polar prime with stationary centre at h_F != 0 ... Grade. CLAIM; the decisive computations are reproduced in
  an independent engine (addendum 2026-12-03, verdict C8). Covers: (c). The wall determinant -B(B - 4)(B - 1) and the
  two transverse layers recomputed in the referee's own Frenet face and Taylor engine; missing for accepted in
  outline: a line-by-line read of D_0 B = 0 and of the Taylor flow at arbitrary ramification.
- [exact] Formal separatrices: accepted in outline ... As a reduction, it inherits the grades of [58f63063] and of
  X75's verdicts 1-6. (b) Reeb stability: accepted in outline. ... (c) Tree fibres: accepted in outline (X78 REVIEW,
  verdict 7). Covers: (d). The inherited inputs are now ACCEPTED (M137). (b): holomorphic Reeb stability gives nearby
  compact leaves, algebraic by Chow's theorem, which the algebraic case excludes. (c): inequality propagation on the
  tree, reciprocity at nondegenerate corners, zero strong index at saddle-nodes. Polar leaves with infinite holonomy,
  non-tree fibres and fibres met by a horizontal boundary component remain. Uses: Level 5: zeros and poles of the
  curvature on an algebraic non-Killing orbit (X73) [58f63063]; (R5) for algebraic orbits (X75) [c398917b].
- Notes:
  - Such an S is the closure of a counterexample to (T): no transcendental level-5 orbit closure (X78) [a6f912ca,
    open]. Also ACCEPTED: Constant centre at a logarithmically regular polar prime with bounded quadrupoles (X78)
    [a5f03b8f, proved].
  - The local programme assumes regularity or a pole regime at a prime; the global configurations (infinite holonomy,
    non-tree fibres) need another argument (X78 REVIEW, What it answers).

#### Constant centre at a logarithmically regular polar prime with bounded quadrupoles (X78) [a5f03b8f]: proved
Let v be a divisorial valuation, with valuation ring O and maximal ideal m, of a level-5 invariant variety (an
X-invariant subvariety of the fixed-w_0 chart on which Phi of Level 5 as rational first integrals of the level-<=4
flow X (X73) [d5aef20e, proved] is constant) above t = 1/k = 0. If the quadrupole positions c, d lie in O and the
arclength derivation D preserves O and m, then x = (a + b)/2 has constant residue. This holds at all profiles,
ramification indices and residue dimensions.
- [exact] Logarithmically regular polar prime with bounded quadrupoles: constant center ... Then x = (a+b)/2 has
  constant residue. This holds at all profiles, ramification indices and residue dimensions. Grade. ACCEPTED.
  Evidence: every computational step was re-derived in the own Frenet engine from the raw rows (X78 REVIEW, verdict
  3). Re-derived in the referee's own Frenet engine (shares only the raw row files with the lane): X75's
  leading-position inputs (the C3 leading form, X75's mixed cubic, the trace form, the profile values at h_F != 0 and
  h_F = 0), the first transverse coefficients, and the flat parabolic recursion through n = 3 (W30 at t^3 is -32
  beta^3); the valuation logic read line by line (t^j O is a differential ideal; the cubic's cofactor is a unit; the
  recursion is solved as congruences). Scope: primes where D is irregular, or where c, d have poles, are not covered.
  Tools: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form); Level-5 near-axis rows: M126's engine with
  the quintupole (X73's export res_L45.json).
- Notes: It excludes X75's zero-sum residue family (c + d = 0, c - d = X/sqrt(h_F - X^2) at elliptic constants) at
  every profile: X75 REVIEW, open question 2, is answered negatively (X78 REVIEW, Important 1). With X78 verdict 5(a)
  (CLAIM), at h_F != 0 a logarithmically regular polar prime has unbounded quadrupoles (Restrictions on a
  transcendental level-5 closure (X75, X78) [29f45d4d, partial] (c)); at h_F = 0 with bounded positions the Riccati
  equation forces the residue X = 0 (X78 REVIEW, verdict 5, CLAIM). Context: (T): no transcendental level-5 orbit
  closure (X78) [a6f912ca, open].

#### Level 6 at generic constants: does V(G, D Phi_6) have dimension <= 1? (X78) [051b4d93]: open
(X78 REVIEW, addendum, open question 2.) At generic constants and w_0 != 0, does the first-derivative locus V(G, D
Phi_6) of the fixed-w_0 chart, without Lie prolongations, have dimension <= 1? Here V(G) = {D Phi_5 = 0} with Phi_5 =
Phi of Level 5 as rational first integrals of the level-<=4 flow X (X73) [d5aef20e, proved], G = (D Xi_4, W12[2],
W21[2], H22[1]), and D Phi_6 adds Psi, N_u, N_v and Dh5 (eight first-derivative equations on the sevenfold). If so,
level 6 excludes transcendental closures of solutions of levels <= 6 at generic constants without towers.
- The full level-six first-derivative locus on the product section (TP21, TP37) ... On the guarded chart over t =
  7633, cd = 44486 * 52806, the eight equations have no common zero ... Grade. CLAIM: a unit ideal at two primes on a
  sampled section (X78 REVIEW, addendum 2026-12-03, verdict C1). Covers: one profile (delta = 1, lower constants
  (21788, 6888, 19272, 13681, 21986, 33157, 57281)), one five-dimensional section: no component on which t and cd are
  independent passes through the sampled point. Primes: 65521, 65537. Engines: msolve -g 1 -l 44 (cluster, 14 GB; rows
  balanced with the Rabinowitsch inverse). Inputs regenerated bit for bit from the code at HEAD; the guard inverts g_a
  g_b = (Da)(Db), the physical chart guard. SL21/SL37 (the unbalanced pencil) gave no answer (memory and time caps);
  TP21/TP37 replace them. Tools: Level-6 near-axis rows: M126's engine with the sextupole (X78 brief's export_L6.py).
  Requests: X78/TP21, X78/TP37.
- Notes:
  - At level 5 the count is unfavourable: V(G) has three-dimensional components dominating the positions, and the
    level-6 obstruction Psi ((Dn)(A,A,B,B), the first-order component of D Phi_6) is nonzero on them: the fibre over a
    position point has 1226 guarded points at two rational profiles and two primes, each lifting to characteristic 0
    (accepted in outline, X78 REVIEW addendum, verdict C4). So "is dim {D Phi = 0} = 1 at all constants?" of (R5):
    non-Killing solutions of levels <= 5 (X73, M132) [4033d044, partial] has the answer no at level 5. A smooth
    two-dimensional component of V(G, Psi) carries a nonzero further level-6 derivative (C5, accepted in outline).
  - The sampled invariant sections that bear on (T) need only level 5 (towers of D^k Xi_4): (T): no transcendental
    level-5 orbit closure (X78) [a6f912ca, open]. Initial forms at the weight vector of `invariant_bounds.md` cannot
    separate the Xi tower (C9, CLAIM).

### The degenerate-axis system (M126's small-W limit; statements/degenerate_axis.md; route stopped)

#### Degenerate-axis system: is every closed solution a circle? [7e947c5b]: partial
For the system of `statements/degenerate_axis.md` (M126's small-W limit of levels <= 4 near a closed axis: a closed
curve with kappa > 0, m' = 2u tau, u = kappa^-2, seven real constants a_F, a_G, d_FG, d_GG, eta, a_FF, a_FFF; I
constant and Phat = 0): is every closed solution a circle? First target: near a circle, with L = 2 pi N, closeness in
C^k, sup|m| and the constants bounded.
- Parts: Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084]: proved
- Missing: (a_F, a_G) != (0, 0) apart from the special classes of its parts (X62 REVIEW, What it answers); in
  particular the stellarator-symmetric case a_G = d_FG = 0, a_F != 0 (case A), the only stellarator-symmetric case
  without a proof.
- Notes:
  - Route stopped: X62's referee recommends stopping the degenerate-axis route (`swarm/X62/REVIEW.md`, Next steps 2),
    and X61's numerical search is not to be continued (`swarm/X61/REVIEW.md`, Next steps). Recorded here, not new
    work.
  - Value for (N): no exactly QS vacuum field with a closed elliptic axis [2f15dd88, partial]: a corner only (small
    W|_Gamma, bounded constants), through the compactness argument of Circle isolated among level-<=4 solutions with a
    frequency bound (M126 Theorem 12) [0b48df7e, proved] or a regularised limit (Level-4 regularised limit: the
    degenerate-axis system without assumed bounds (X60 open question 3) [15799ba1, open]); the limit mechanics does
    not lift to W != 0 (No finite-order first integral of level 3 at W != 0 (X63) [7fe43306, proved]).
  - Settled at a_F = a_G = 0: Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62)
    [409e2084, proved]. M126 Proposition 7.14 settles formal families through the circle (exact inputs of Circle
    isolated among level-<=4 solutions with a frequency bound (M126 Theorem 12) [0b48df7e, proved]).
  - Open questions the referees name: case A, finite type (X61 REVIEW open question 1, X62 REVIEW open question 1; the
    3-dimensional section test of X62 REVIEW Next steps 2 is the one diagnostic allowed); an algebraic-trajectory
    theorem at variable energy (X62 REVIEW open question 2); a_G != 0 off geodesics (X59 REVIEW open question 3);
    weak-norm closeness near the circle (X59 REVIEW open question 4).

##### Degenerate-axis system: the circle is isolated in C^11 (X59, first target) [6fe77f98]: proved
For N >= 1 and M > 0 there is delta > 0 such that every closed solution of the degenerate-axis system (Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial]) with L = 2 pi N, ||kappa - 1||_C11 + ||tau||_C11 <=
delta and sup|m| and the seven constants <= M is a circle. Ingredient: on the C^11 unit ball, ||p||_H9 <= C(N, M)
||p||_L2 (p = kappa'/kappa + i tau).
- [proved] First target ... Accepted in outline. The step from (3) to known result 3 is correct ... It inherits the
  grade of known result 3. That result is M126's Theorem 12 at W = 0, c1 = 0, which M126's review accepted in outline
  for small W != 0 (verdict 21) (X59 REVIEW, verdict 2). The compactness argument of M126's Theorem 12 applies
  verbatim to the limit map (I - <I>, Phat). The C^11 hypothesis makes 8u^2 conj(p) p'''' a lower-order term, so the
  target was soft (X59 REVIEW, What it answers). Uses: Circle isolated among level-<=4 solutions with a frequency
  bound (M126 Theorem 12) [0b48df7e].
- [proved] Jet structure and the periodic derivative estimate (2)-(3) ... ACCEPTED. I read it line by line (X59
  REVIEW, verdict 1). Covers: the derivative estimate ||p||_H9 <= C(N, M) ||p||_L2 on the C^11 unit ball.
- Notes:
  - At a_F = a_G = 0, closeness in C^0 of kappa alone suffices, independently of M126's Theorem 12 (Degenerate-axis
    system at a_F = a_G = 0: uniform and C^0 rigidity (X59) [9b6d2132, proved]), and every periodic solution is a
    circle (Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084, proved]).
  - Open: weak-norm closeness for (a_F, a_G) != 0 (X59 REVIEW open question 4); the transfer to small W != 0: (N) near
    the circle without a tube bound (thin tubes; M126 open question 3) [9ff16166, open].

##### Degenerate-axis system, first equation alone: rigid classes (X59) [909e4afc]: proved
The first equation of the degenerate-axis system (Degenerate-axis system: is every closed solution a circle?
[7e947c5b, partial]) (I constant), with any real constants, has no periodic solution (kappa > 0, tau, m periodic)
other than circles in two classes: kappa constant; m a smooth function of u, equivalently tau = (Phi(kappa))' for a
smooth Phi (planar curves and spherical curves whose geodesic curvature has one sign included).
- [proved] E and the virial for m = f(u) ... ACCEPTED. Multiply (4) by r' (X59 REVIEW, verdict 3); Constant curvature
  ... ACCEPTED. It uses the first equation alone (verdict 4).
- Notes: Complements Degenerate-axis system, first equation alone: no noncircular spherical or planar solution (X60)
  [b950f2bd, proved]. Outside these classes the first equation alone has noncircular closed solutions (Degenerate-axis
  system, first equation alone: noncircular closed solutions (X59 referee) [21721278, partial]).

##### Degenerate-axis system, first equation alone: no noncircular spherical or planar solution (X60) [b950f2bd]: proved
The first equation of the degenerate-axis system (Degenerate-axis system: is every closed solution a circle?
[7e947c5b, partial]), I = u(|p|^2)' + Re(p)/2 - a_F m - a_G(m^2 + u^2)/2 constant (m' = 2u tau, u = kappa^-2, real
constants), equivalently X60's (11), has no closed solution that is a noncircular embedded spherical curve or a
noncircular planar curve. Phat = 0 is not used.
- Spherical and planar closed solutions of the I-law ... Grade: proved | ACCEPTED (X60 REVIEW, Relation to the graph,
  fact 4); Limit criterion (11) ... ACCEPTED (verdict 4); Correct: ... the planar two-extrema argument: y E' = C_0 +
  C_2 y^2 vanishes at both extrema of kappa, so C_0 = C_2 = 0, while E = kappa^2/4 differs there (verdict 5); Sign
  theorem near spherical curves ... ACCEPTED (verdict 6). Identification: u(|p|^2)' + Re(p)/2 = y E' and span{1, m,
  m^2 + u^2} = span{1, v, v^2 + y^2}. Verdict 5's 'in outline' grades the sextupole-bounded neighbourhood, not the
  planar step. For spherical curves E constant follows without embeddedness (X59 REVIEW, Comparison with X60, item 2).
- Notes: Complements Degenerate-axis system, first equation alone: rigid classes (X59) [909e4afc, proved]. Spherical
  solutions of the full system, all seven constants: Degenerate-axis system: spherical solutions are circles, all
  seven constants (X62, X60) [59fe5345, proved].

##### Degenerate-axis system: geodesic, mirror-symmetric, constant-speed solutions are circles (X59) [dd891620]: proved
For any constants, a closed solution of the degenerate-axis system (Degenerate-axis system: is every closed solution a
circle? [7e947c5b, partial]) is a circle if mu = m + iu lies on a hyperbolic geodesic, or kappa is even and tau odd
about one point (mirror symmetry), or the hyperbolic speed 2|p| is constant.
- [proved] Mirror symmetry ... ACCEPTED (X59 REVIEW, verdict 7); Geodesics ... ACCEPTED (verdict 8); Constant
  hyperbolic speed ... ACCEPTED (verdict 9). Only periodicity of kappa, tau, m is used. Mirror symmetry is not
  stellarator symmetry; an orientation-reversing symmetry preserving the axis would force W|_Gamma = 0 (X59 REVIEW,
  Stellarator symmetry).

##### Degenerate-axis system: solutions with an elliptic image are circles (X62) [4bdb6ed3]: proved
For all seven constants, a closed solution of the degenerate-axis system (Degenerate-axis system: is every closed
solution a circle? [7e947c5b, partial]) whose image mu = m + iu lies on a Euclidean ellipse (every hyperbolic circle
and ellipses meeting the boundary included) is a circle. For a_G = 0, a_F != 0 the same holds for any nondegenerate
Euclidean conic.
- [exact] Euclidean ellipses, all seven constants ... proved | ACCEPTED (X62 REVIEW, verdict 15); Conic images in the
  stretch sector a_G = 0, a_F != 0 ... proved | ACCEPTED (verdict 13). On a fixed shape the speed is algebraic by the
  top coefficient of w Im(Phat) (degree 6 in the speed, confirmed from Phat by the referee); residues at infinity
  decide. Boundary cases use X59's geodesic and constant-speed theorems. At a_G = 0 the speed is algebraic by the top
  coefficient of X59's imaginary flux (5) (verdict 13): level exact, as that identity. Uses: Degenerate-axis system:
  geodesic, mirror-symmetric, constant-speed solutions are circles (X59) [dd891620]; Degenerate-axis system: second
  first integral J at a_G = 0 (X59) [7ea4274c].

##### Degenerate-axis system: spherical solutions are circles, all seven constants (X62, X60) [59fe5345]: proved
For all seven constants, a closed solution of the degenerate-axis system (Degenerate-axis system: is every closed
solution a circle? [7e947c5b, partial]) whose space curve lies on a round sphere is a circle; no embeddedness is
needed.
- [exact] Spherical axes, all seven constants ... proved | ACCEPTED (X62 REVIEW, verdict 12). The (a_F, a_G) != 0 part
  is X60's convexity argument (X62 REVIEW, Errors 4); the a_F = a_G = 0 part follows from X62's main theorem. Uses:
  Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084]; Degenerate-axis
  system, first equation alone: no noncircular spherical or planar solution (X60) [b950f2bd].

##### Degenerate-axis system at a_G = 0, a_F != 0: Fourier or elliptic curvature (X62) [62437be3]: proved
For a_G = 0, a_F != 0 and any other constants: if w = kappa^2 is a finite Fourier series, or algebraic over an
elliptic function field of arclength, the closed solution of the degenerate-axis system (Degenerate-axis system: is
every closed solution a circle? [7e947c5b, partial]) is a circle. If w is algebraic over C(e^(i nu s)) and the
solution is not a circle, then a_FFF = 3I^2 - 9 nu^2 l^2/16 for a nonzero rational l.
- [exact] Stretch sector, temporal obstruction ... accepted in outline ... Missing for ACCEPTED: a second reader of
  the j = 2 borderline cases with fractional subleading exponents (X62 REVIEW, verdict 16); Necessary value a_FFF =
  3I^2 - 9nu^2l^2/16 ... accepted in outline (verdict 17). The referee counts the a_F != 0 special classes as
  patchwork-type: no route to the general case (X62 REVIEW, Summary). Uses: Degenerate-axis system: second first
  integral J at a_G = 0 (X59) [7ea4274c]; Degenerate-axis system at a_G = 0: period balance (X59) [f9a28a36].

##### Stellarator-symmetric degenerate-axis system: a_G = d_FG = 0 and corollaries (X59 referee) [a385a5cf]: proved
The system of Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial] is covariant under s ->
-s, p -> -conj(p), m -> -m together with (a_G, d_FG, I) -> -(a_G, d_FG, I), so the stellarator-symmetric system has
a_G = d_FG = 0 and I = 0. A closed solution with kappa and tau even about one point is a circle if a_G != 0; if a_G =
0, after a shift of m it has m odd, I = 0 and d_FG = 0, or it is a circle; it is a circle if moreover a_F = d_GG = 0.
- Stellarator-symmetric limit system (X59 referee) ... Grade: covariance: exact | ACCEPTED
  (`review/check_stellsym.py`); corollaries: proved | accepted in outline (my derivation from facts 4-5; a second
  reader is missing) (X59 REVIEW, Relation to the graph, fact 6; Stellarator symmetry). The referee assumed that a_G,
  d_FG are the limits of omega_G, l_FG and did not check M126's definitions. Checked since (record's referee of round
  13's close, from swarm/M126/lane/result.md): a_G = eps^4 omega_G and b_FG = eps^6 l_FG (scaling (T), (S)); d_FG =
  delta_1/eps^2 with delta_1 = alpha_1 + a_F a_G = 2 a_F a_G + b_FG (Props 7.8, 7.10, 7.12), so d_FG is the rescaled
  limit of eps^4(2 omega_F omega_G + l_FG), not of l_FG alone. M126 Lemma 7.1 (ACCEPTED, M126 REVIEW verdict 11;
  evidence of (N_sigma) near symmetric helical Killing jets (M126 Theorem 7, Corollary 7.3) [fca6d7dc, proved]): sigma
  flips omega_G and l_FG, and a symmetric germ has omega_G = l_FG = 0. Hence sigma flips a_G and d_FG, and a symmetric
  family has a_G = d_FG = 0 exactly: the reading holds. Uses: Degenerate-axis system: circles at a_F = a_G = d_FG =
  d_GG = 0 by the dilation drift (X59) [bc616f4f]; Degenerate-axis system: geodesic, mirror-symmetric, constant-speed
  solutions are circles (X59) [dd891620].
- covariance: exact | ACCEPTED (`review/check_stellsym.py`) (X59 REVIEW, Relation to the graph, fact 6). Covers: the
  covariance only: s -> -s, p -> -conj(p), m -> -m with (a_G, d_FG, I) -> -(a_G, d_FG, I).
- Notes: The open part a_G = d_FG = 0, (a_F, d_GG) != 0 of the proposal is settled at a_F = 0 by Degenerate-axis
  system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084, proved]; a_F != 0 (case A) stays open
  (Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]; numerics: Degenerate-axis system:
  closed reduced solutions fail only the real equation (X61) [15ea52c8, open], Degenerate-axis system: no closed
  non-circular solution in bounded searches of cases A and B (X61) [e113248d, open]).

#### Degenerate-axis system: second first integral J at a_G = 0 (X59) [7ea4274c]: proved
For the degenerate-axis system (Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]) put p
= x + iy, R = |p|^2, E = R + kappa^2/4, Z = Im(conj(p) p'), S = Z + (E + R)y, V = I + a_F m, w = kappa^2, H = E' - wV.
At a_G = 0, w Im(Phat) = 8J' + u[-16yH'' + 32(xy - y')H' + (16Z - 24y'')H], with J = uS'' - 3V(y' + 2xy) + a_F u(3x' +
(x^2 - 11y^2)/2) + d_FG m + d_GG(m^2 + u^2)/2; so J is constant on solutions. Geometric form, with v = mu' (mu = m +
iu): E = (|v|^2 + w)/4 and S = g(Jv, nabla_s v)/4 + g(d_m, v)/8.
- Second first integral J at a_G = 0, identity (5) ... exact | ACCEPTED (X59 REVIEW, verdict 5); (6)-(8) and global
  rigidity for a_F = a_G = d_FG = d_GG = 0 ... ACCEPTED ... (6): `check_geometry.py`, from the Christoffel symbols
  (verdict 6). Second route: the first equation solved as an ODE for kappa by exact power series at random rational
  data, w Im(Phat) - 8J' = 0 checked on these solutions. Only a_F, d_FG, d_GG enter Im(Phat) at a_G = 0. The geometric
  form is the lane's (6) (verdict 6).

#### Degenerate-axis system at a_G = 0: period balance (X59) [f9a28a36]: proved
At a_G = 0, every solution of the degenerate-axis system (Degenerate-axis system: is every closed solution a circle?
[7e947c5b, partial]) with periodic kappa, tau, m satisfies a_FFF L = int [12V^2 - 6a_F mV + 3a_F^2 q + 3a_F(4uE +
u'')m'] ds over a period, with V = I + a_F m, q = m^2 + u^2.
- Period balance (21) at a_G = 0 ... exact | ACCEPTED (X59 REVIEW_2, verdict 10). No conclusion yet: in the
  stellarator geometry (m odd, I = 0) the last integral has no sign; X62's example takes either sign (X62 REVIEW,
  verdict 19, CLAIM).

#### Degenerate-axis system at a_G = 0, a_F != 0: forced stops (X61) [00c47e17]: proved
In the degenerate-axis system (Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]) with
a_G = 0 and a_F != 0, at a stop (p = 0): m = -I/a_F and |p'|^2 + kappa^2 (kappa'/kappa)'/4 = 0.
- Forced stops in case A ... exact | ACCEPTED (re-derived ...) (X61 REVIEW, verdict 7). At a symmetry section of case
  A: x' = 0 or x' = -w/4.

#### No natural magnetic flow conserves I when (a_F, a_G) != 0 (X62) [1d1ce746]: proved
No flow nabla_s v = -grad U + B J v on the hyperbolic plane (the kinetic metric of the system of Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial], any potential U, any field B) conserves I on an open
set of TH^2 unless a_F = a_G = 0.
- Magnetic obstruction for (a_F, a_G) != 0 ... proved | ACCEPTED (X62 REVIEW, verdict 10).
- Notes: A precise negative in a narrow class: X59's magnetic mechanics (Degenerate-axis system: circles at a_F = a_G
  = d_FG = d_GG = 0 by the dilation drift (X59) [bc616f4f, proved]) does not extend in this form.

#### Degenerate-axis system, first equation alone: noncircular closed solutions (X59 referee) [21721278]: partial
The families (a) mu oscillating on a semicircle (m = c + r tanh t, u = r sech t, t'' = -sinh t/(2r), a_G != 0, a_F =
-a_G c) and (b) mu moving at constant speed on a hyperbolic circle (a_G = 0, a_F = -beta/2) solve the first equation
of the degenerate-axis system (Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]) (I
constant) identically, and contain closed space curves, e.g. r = 1, E = 0.6092767028 (3 periods) and q = 1, c =
1.718285067, beta = 14.48442934 (7 periods).
- both families solve the first equation identically (exact) (X59 REVIEW, Comparison with X60, item 3). Covers: the
  two families solve the first equation identically. The referee's own computation; no grade of the four.
- closure is numerical, to 1e-12 ... Embeddedness ... It is not established (X59 REVIEW, Comparison with X60, item 3).
  Covers: the closed space curves (closure to 1e-12). The referee's own computation; no grade of the four.
- Notes: So X60's level-3 criterion alone cannot decide closed curves, even off its rank-loss locus; Phat excludes
  both families (Degenerate-axis system: geodesic, mirror-symmetric, constant-speed solutions are circles (X59)
  [dd891620, proved]). Embedded members: X59 REVIEW open question 7.

#### Degenerate-axis system: closed reduced solutions fail only the real equation (X61) [15ea52c8]: open
In the stellarator-symmetric case A of the degenerate-axis system (Degenerate-axis system: is every closed solution a
circle? [7e947c5b, partial]) (a_G = d_FG = 0, I = 0, a_F != 0) the first equation and the imaginary equation (J
constant) admit non-circular periodic solutions that close in space: a four-period quarter-turn closed curve with a_F
= -0.0039, d_GG = 0.0967, J = 0.0581 at w(0) = 1, on which Re(Phat) is -2.279 at the symmetry sections and +0.737 at
the midpoint, so it is no solution for any a_FFF. The same holds at a_F = a_G = 0 for an orbit without stellarator
symmetry, along which the real moment K varies by 62.
- Reduced shooting systems ... exact derivation | ACCEPTED (X61 REVIEW, verdict 2); Rejected case-A quarter-turn
  return ... numerical (to 1e-29 in my check, 1e-44 in the lane's) | ACCEPTED (verdict 3); Rejected case-B asymmetric
  quarter-turn return ... numerical | ACCEPTED (verdict 4). Two engines: the lane's and the referee's mpmath Taylor
  integration with symbolic jets and Phat read from the statement; Im(Phat) and I' vanish to 1e-26 along both orbits.
  a_F is small; one orbit of a 3-parameter family, chosen for closure.
- Notes: So a proof for case A must use the real equation essentially (X61 REVIEW, What it answers). The case-B orbit
  is moot after Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084, proved].

#### Degenerate-axis system: no closed non-circular solution in a bounded search (X61) [232385f4]: superseded
In cases A (a_G = d_FG = 0, a_F != 0, stellarator-symmetric) and B (a_F = a_G = 0) of the system of Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial], shooting, continuation, range-minimising and spectral
fits found no closed non-circular solution in the region w(0) = 1, y(0) in [0.12, 1.55], half-period in [0.4, 16],
|a_F| up to about 4, d_GG in (-0.08, 23), mostly on regular arcs; the smallest real-equation residuals there are
0.04-0.3, unnormalised, in the similarity gauge.
- Superseded by: Degenerate-axis system: no closed non-circular solution in bounded searches of cases A and B (X61)
  [e113248d, open]
- Search coverage: no closed non-circular solution ... CLAIM (numerical, finite search) (X61 REVIEW, verdict 5).
  Byte-reproducible with one BLAS thread. Nothing about exceptional constants, large forcing, long periods or general
  stop patterns. The dimension count predicts no solutions generically (heuristic, X61 REVIEW verdict 1), so finding
  none is the expected outcome. Scope caveat: the region in the statement is case A's ('Region (A)' of verdict 5,
  'roughly', the d_GG range on the continuation records); case B's records differ (periods 0.289-6.119, d_GG roughly
  in (-1924, 485): lane result.md l. 104); restated by e113248d.
- Notes:
  - Superseded by Degenerate-axis system: no closed non-circular solution in bounded searches of cases A and B (X61)
    [e113248d, open] (the region of this statement is case A's only).
  - Not to be continued (X61 REVIEW, Next steps). Case B is settled by Degenerate-axis system at a_F = a_G = 0: every
    periodic solution is a circle (X62) [409e2084, proved].

#### Degenerate-axis system: no closed non-circular solution in bounded searches of cases A and B (X61) [e113248d]: open
In cases A (a_G = d_FG = 0, a_F != 0, stellarator-symmetric) and B (a_F = a_G = 0) of the system of Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial], shooting, continuation, range-minimising and spectral
fits found no closed non-circular solution in the regions searched, mostly on regular arcs: in case A roughly w(0) =
1, y(0) in [0.12, 1.55], half-period in [0.4, 16], |a_F| up to about 4 and, on the continuation records, d_GG in
(-0.08, 23); in case B the oval and continuation records (periods 0.289 to 6.119, d_GG roughly in (-1924, 485)) and
180 further starts. The smallest real-equation ranges found are 0.135 (case A, simultaneous fits) and 0.038 (case B,
approximate fits that violate continuity), unnormalised, in the similarity gauge.
- Supersedes: Degenerate-axis system: no closed non-circular solution in a bounded search (X61) [232385f4, superseded]
- Search coverage: no closed non-circular solution ... CLAIM (numerical, finite search) (X61 REVIEW, verdict 5).
  Byte-reproducible with one BLAS thread. Nothing about exceptional constants (dedicated strata such as d_GG = 0 in
  case A), large forcing, long periods or general stop patterns. The dimension count predicts no solutions generically
  (heuristic, X61 REVIEW verdict 1), so finding none is the expected outcome. Restates 232385f4, whose region was case
  A's only (verdict 5, 'Region (A)'); case B's region from the lane's records (result.md l. 104).
- Notes: Not to be continued (X61 REVIEW, Next steps). Case B is settled by Degenerate-axis system at a_F = a_G = 0:
  every periodic solution is a circle (X62) [409e2084, proved].

### The degenerate-axis system at a_F = a_G = 0 (settled: only circles, X62)

#### Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084]: proved
At a_F = a_G = 0, with any d_FG, d_GG, eta, a_FF, a_FFF, every solution of the degenerate-axis system (Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial]) with periodic kappa, tau, m is a circle. Stops of mu
are allowed; closure of the space curve is not used. In particular the stellarator-symmetric system at a_F = 0 (d_FG =
0) has only circles.
- Part of: Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial]
- Global theorem ... proved | ACCEPTED. Periodicity gives I = 0 and a_FFF = 0 (fact 9). Verdicts 5 and 6 then leave
  only the stationary case (X62 REVIEW, verdict 7); Drift identity (5), quadrature (4), elliptic curvature ... exact |
  ACCEPTED (verdict 6). Drift: P_0[m(s+L) - m(s)] = (1/2) int w over any period. Alternative route: the dimension
  theorem of Degenerate-axis system at a_F = a_G = 0: local classification on the energy level (X62) [379126e2,
  proved] with Degenerate-axis system at a_F = a_G = 0: algebraic trajectories are circles (X59) [642cf922, proved]
  for (d_FG, d_GG) != 0, and Degenerate-axis system: circles at a_F = a_G = d_FG = d_GG = 0 by the dilation drift
  (X59) [bc616f4f, proved] for d_FG = d_GG = 0. Uses: Degenerate-axis system at a_F = a_G = 0: local classification on
  the energy level (X62) [379126e2]; Degenerate-axis system at a_F = a_G = 0: real first integral and a_FFF = 0 (X59)
  [355c98bb].
- Notes:
  - Settles the question of Degenerate-axis system: is every closed solution a circle? [7e947c5b, partial] in this
    sector; the exact-elimination lane proposed in X59 REVIEW_2 (Next steps 1) is unnecessary (X62 REVIEW, Important).
  - X59 REVIEW_2's proposed fact 13 (finite type at sampled constants, CLAIM) is superseded by this theorem and not
    entered; its mod-p runs are evidence on Degenerate-axis system at a_F = a_G = 0: local classification on the
    energy level (X62) [379126e2, proved].
  - The lane's 'two variational branches' are one family, the constant-b magnetic flow, which exists only at d_FG =
    d_GG = c = k = 0 and never has periodic m (X62 REVIEW, Errors 1).

##### Degenerate-axis system: circles at a_F = a_G = d_FG = d_GG = 0 by the dilation drift (X59) [bc616f4f]: proved
At a_F = a_G = d_FG = d_GG = 0, with any eta, a_FF, a_FFF (all seven constants zero included, where helices solve the
equations locally), every solution of the degenerate-axis system (Degenerate-axis system: is every closed solution a
circle? [7e947c5b, partial]) with periodic kappa, tau, m is a circle: mu = m + iu moves by nabla_s v = -grad w/2 + bJv
with constant b, and the dilation moment drifts, (g(D, v) - b m/u)' = w/2 > 0.
- [exact] (6)-(8) and global rigidity for a_F = a_G = d_FG = d_GG = 0 ... ACCEPTED (X59 REVIEW, verdict 6). Uses:
  Degenerate-axis system: second first integral J at a_G = 0 (X59) [7ea4274c].
- Notes: Contained in Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084,
  proved], whose main route does not use it.

##### Degenerate-axis system at a_F = a_G = 0: algebraic trajectories are circles (X59) [642cf922]: proved
At a_F = a_G = 0 with any d_FG, d_GG, a solution of the degenerate-axis system (Degenerate-axis system: is every
closed solution a circle? [7e947c5b, partial]) with periodic kappa, tau, m is a circle if w = kappa^2 and w' satisfy a
nonzero polynomial relation on an open interval; in particular if an open arc of mu = m + iu lies on a real algebraic
curve.
- [exact] Algebraic-trajectory theorem ... proved | ACCEPTED. I read every case (X59 REVIEW_2, verdict 8); Real
  analyticity, including at stops ... proved | ACCEPTED (verdict 5). A transcendence argument: an identity on a real
  arc of an algebraic orbit continues to a compact Riemann surface, where S has no pole. Only periodicity and
  analyticity are used. Verdict 8 states the theorem for (d_FG, d_GG) != 0; the lane's proof takes w constant and D_0
  = 0 (d_FG = d_GG = 0) from turn 1 (result.md l. 426); analyticity at stops (verdict 5) carries the identity around
  the loop. Uses: Degenerate-axis system at a_F = a_G = 0: real first integral and a_FFF = 0 (X59) [355c98bb];
  Degenerate-axis system: circles at a_F = a_G = d_FG = d_GG = 0 by the dilation drift (X59) [bc616f4f];
  Degenerate-axis system, first equation alone: rigid classes (X59) [909e4afc]; Degenerate-axis system at a_F = a_G =
  0: stops are cusps, solutions analytic (X59) [18c10092].
- Notes: Temporal variant (tau, m or S'' algebraic over a differential field of transcendence degree 1): accepted in
  outline (X59 REVIEW_2, verdict 8). Made local and extended to multiple roots in Degenerate-axis system at a_F = a_G
  = 0: local classification on the energy level (X62) [379126e2, proved].

##### Degenerate-axis system at a_F = a_G = 0: uniform and C^0 rigidity (X59) [9b6d2132]: proved
At a_F = a_G = 0, with D_0 the centered forcing size of Degenerate-axis system at a_F = a_G = 0: real first integral
and a_FFF = 0 (X59) [355c98bb, proved], for closed solutions of the system of Degenerate-axis system: is every closed
solution a circle? [7e947c5b, partial]: for every B there is delta(B) > 0 such that L^5 D_0 <= B and L^2 osc(kappa^2)
< delta(B) give a circle; for every K there is c(K) > 0 such that max kappa^2/min kappa^2 <= K and L^3 D_0/min kappa^2
< c(K) give a circle. So at a_F = a_G = 0 the circle is isolated in C^0 of kappa alone.
- [exact] Uniform rigidity at a_F = a_G = 0 ... proved | ACCEPTED (X59 REVIEW_2, verdict 6); Extensions of Verdict 6
  ... proved | ACCEPTED (traced step by step, including the eps >= 1 case) (verdict 7). Uses closure of the space
  curve (int kappa^2 >= 4 pi^2/L); D_0 depends on the solution (X59 REVIEW_2, Errors 2-3). The referee calls these
  estimates patchwork, a by-product (Progress or patchwork?). Uses: Degenerate-axis system at a_F = a_G = 0: real
  first integral and a_FFF = 0 (X59) [355c98bb].
- Notes: Implied by Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084,
  proved]; kept as a second proof under its own hypotheses.

#### Degenerate-axis system at a_F = a_G = 0: local classification on the energy level (X62) [379126e2]: proved
At a_F = a_G = 0 with E, C = c and K = k constant (as on every periodic solution of the system of Degenerate-axis
system: is every closed solution a circle? [7e947c5b, partial], with I = a_FFF = 0; notation of Degenerate-axis system
at a_F = a_G = 0: real first integral and a_FFF = 0 (X59) [355c98bb, proved]), a nonstationary local solution exists
only if d_FG = d_GG = c = k = 0; it is then a circular helix or the constant-b magnetic flow on the momentum level H =
0 (P_0 = 8E^2/b - 4Eb), and on both m is never periodic. For (c, d_FG, d_GG) != 0, m and kappa^2 are algebraically
dependent on every moving arc (algebraic dimension theorem).
- Algebraic dimension theorem ... proved | ACCEPTED (X62 REVIEW, verdict 2); Meromorphic step on an algebraic arc ...
  proved | ACCEPTED (verdict 3); Completing the classification ... proved | ACCEPTED (verdict 4); Local classification
  on the energy level ... proved | ACCEPTED (verdict 5); Drift identity (5), quadrature (4), elliptic curvature ...
  exact | ACCEPTED (verdict 6). Newton polygon of the compatibility condition at a place over m = infinity (one edge,
  b^5 <-> m^(2n)), then a chart adapted to the horizontal Killing momentum; no exceptional parameter (Q_n, P_n, J_0(E)
  never vanish). Uses: Degenerate-axis system at a_F = a_G = 0: real first integral and a_FFF = 0 (X59) [355c98bb];
  Degenerate-axis system at a_F = a_G = 0: algebraic trajectories are circles (X59) [642cf922].
- The a_F = a_G = 0 system is of finite type with one-dimensional fibres (CLAIM: evidence at sample parameters) ...
  with N4 the ideal is the unit ideal, for all four coordinates ... Meaning: at these constants, with I = a_FFF = 0,
  no non-stationary solution exists, closed or not ... Grade: CLAIM (mod p, sample parameter points) (X59 REVIEW_2,
  verdict 11). Covers: no non-stationary solution (C_4 test) at three sampled constants: generic, d_FG = k = 0
  (stellarator slice), d_GG = c = 0; the fibre test (dimension <= 1 per energy level, not this statement) ran at 7
  points. Primes: 32003, 1000003. Engines: Singular: fibre and invariance tests of the prolonged conditions N1-N4. A
  second engine and formulation; the positive control at c = d_FG = d_GG = k = 0 (helices) finds 2-dimensional
  invariant sets. Proposed by its referee as REVIEW_2 fact 13, which X62's referee declares superseded by this fact
  and Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084, proved] (X62
  REVIEW, Relation to the graph, fact 16; Important); not entered as a fact, so no supersedes edge.
- [CLAIM] Mod-p corroboration at P constant, P linear and a triple root: `review/rerun.log` (X62 REVIEW, verdict 4).
  Covers: sampled constants on the loci P constant, P linear, P with a triple root: no non-stationary orbit; at c =
  d_FG = d_GG = k = 0 every invariant set lies in {H = 0} or {x = 0}. Primes: 32003, 1000003. Engines: X59 REVIEW_2's
  fibre and invariance test, Singular through qslib.singular. The referee's own runs (X62 REVIEW, header and Summary),
  graded by no word of the four; mod p at sample points, so level CLAIM. Tools: qslib.singular.
- Notes: Answers X59 REVIEW_2 open question 1 (finite type for all constants) more strongly: no moving local solution
  at all off d_FG = d_GG = c = k = 0 (X62 REVIEW, Relation to the graph, fact 16).

#### Degenerate-axis system at a_F = a_G = 0: real first integral and a_FFF = 0 (X59) [355c98bb]: proved
At a_F = a_G = 0 in the degenerate-axis system (Degenerate-axis system: is every closed solution a circle? [7e947c5b,
partial]), with any d_FG, d_GG, eta, a_FF, every solution with periodic kappa, tau, m has a_FFF = 0, E constant, and
S'' = w(c - d_FG m - d_GG q/2), T' = w(k + 2cm - d_FG q/2) with real constants c, k, where T = uH - mS', H = 2E^2 +
w^2/16 - |p' + 2iyp|^2, q = m^2 + u^2 (notation of Degenerate-axis system: second first integral J at a_G = 0 (X59)
[7ea4274c, proved]). Conversely, at a_FFF = 0 these two equations and E constant imply Phat = 0. After centering (oint
m kappa^2 = 0): c = d_GG rho^2/2, k = d_FG rho^2/2 and m/u = (d_GG T - d_FG S')'/D_0^2, with D_0^2 = d_FG^2 + d_GG^2
rho^2.
- Real first integral and a_FFF = 0 ... exact | ACCEPTED (X59 REVIEW_2, verdict 1); Normalisation (12), the primitive
  of the dilation moment, (13) ... proved | ACCEPTED (elementary; rechecked by hand) (verdict 2). Second route: exact
  series solutions over Q and jets by differentiation, independent of the magnetic parametrisation (7). Uses:
  Degenerate-axis system: second first integral J at a_G = 0 (X59) [7ea4274c].

#### Degenerate-axis system at a_F = a_G = 0: stops are cusps, solutions analytic (X59) [18c10092]: proved
At a_F = a_G = 0 with D_0 > 0 (Degenerate-axis system at a_F = a_G = 0: real first integral and a_FFF = 0 (X59)
[355c98bb, proved]), every zero of p of a nonconstant solution of the system of Degenerate-axis system: is every
closed solution a circle? [7e947c5b, partial] is an ordinary semicubical cusp of mu, where S'' != 0 and b has a simple
pole; solutions are real analytic, also at stops.
- [exact] Stops ... proved | ACCEPTED. I read the argument and recomputed every jet relation symbolically (X59
  REVIEW_2, verdict 4); Real analyticity, including at stops ... proved | ACCEPTED (verdict 5). Corollary: a
  stellarator-symmetric solution cannot stop at a symmetry section. Uses: Degenerate-axis system at a_F = a_G = 0:
  real first integral and a_FFF = 0 (X59) [355c98bb].

#### Degenerate-axis system at a_F = a_G = 0: jet restriction at stops (X61) [d4784140]: proved
At every stop of a periodic solution of the degenerate-axis system (Degenerate-axis system: is every closed solution a
circle? [7e947c5b, partial]) with a_F = a_G = 0 and (d_FG, d_GG) != 0, after normalising E = 1 (h and Phi_0 as in
Degenerate-axis system at a_F = a_G = 0: stops are cusps, solutions analytic (X59) [18c10092, proved]): Phi_0^2 (1 +
h^2)^2 (1 + 4h^2) = 6h^4, and the next two conditions (K_2, K_3) are affine in (d_FG, d_GG) with determinant Phi_0 h^2
(240h^4 + 57h^2 + 5)/(1536(8h^2 + 1)(15h^2 + 1)) != 0, so they fix (d_FG, d_GG) in terms of h.
- Cusp restriction in case B ... exact | ACCEPTED (second route, `review/indep_cusp.py` part 1, sympy) (X61 REVIEW,
  verdict 8); Rank of (K_2, K_3) in (d, g) ... exact | ACCEPTED (verdict 9). Uses: Degenerate-axis system at a_F = a_G
  = 0: stops are cusps, solutions analytic (X59) [18c10092].
- Notes: The fourth condition fails numerically, sgn K_4 = -sgn(h Phi_0) (CLAIM, two engines; X61 REVIEW, verdict 10).
  Moot for the question: Degenerate-axis system at a_F = a_G = 0: every periodic solution is a circle (X62) [409e2084,
  proved] excludes every non-circular solution at a_F = a_G = 0.

### Near-axis expansion about closed axes (rounds 1-7: X28, M23, X30, X31, X35, X8; QA floors)

#### Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23) [5b666e97]: proved
X28's formal near-axis (Garren-Boozer) hierarchy about a smooth regular closed axis (kappa > 0, eta nu != 0,
prescribed quasisymmetric B_n; with pressure on the phi-independent particular beta branch): after the periodic sigma
Riccati equation the third- and fourth-order compatibility conditions are explicit ODEs on the axis, with an explicit
pressure extension. In vacuum, in M23's quadrupole variables P, T, second order is Q2 = (8/3) Theta'' + lower order,
and third order holds iff the 7 numbers (kappa, kappa', P, P', P'', T, T') move along an explicit rational vector
field inside one explicit hypersurface Xi-hat = 0 (1698 terms).
- [proved] Explicit axis-only hierarchy (smooth regular closed axis, non-vanishing curvature, eta nu != 0): after the
  periodic sigma Riccati equation, the third / fourth order compatibility conditions are explicit ODEs on the axis
  ...; pressure extension with the explicit terminal identity: ACCEPTED in outline. No sign argument found
  (referee_round3 X28); Quadrupole variables (Lemma 1) and the vacuum second-order form Q2 = (8/3) Theta'' + lower
  (Thm 2): ACCEPTED in outline. Vacuum third order as a flow on 7 numbers inside one hypersurface (Thm 3, 1698 terms):
  accepted in outline (engine reproduced; `xi_polys.txt` not regenerated here) (referee_round3 M23). Checked by:
  Levels <= 4: a flow on 9 dimensions with one conserved function (M126 Prop. 7.1) [7f4c1a9f, proved]; M126's
  near-axis hierarchy, levels <= 4 (vacuum, strong-QS form) [64f35a61, proved].
- Notes:
  - Re-derived in M126's strong-QS form: M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form) [64f35a61,
    proved] (M126 Theorem 4 ~ M23 Thm 2) and Levels <= 4: a flow on 9 dimensions with one conserved function (M126
    Prop. 7.1) [7f4c1a9f, proved] (~ M23 Thm 3), ACCEPTED there. Closed orbits of the 7-number flow in vacuum: Q8.
    Near-axis closed non-planar curves at third order [4b1dee36, partial]; M23 found no sign, Lyapunov or Fredholm
    argument.
  - Function count (X8; referee_round3 X8): cumulative balances +1, -1, -4 at orders 2, 3, 4, so third order is
    already overdetermined by one function (bookkeeping, not an independence proof).
  - With pressure (particular beta branch), at orders 2 and 3 (M126 levels 3, 4) every condition and the free
    functions f_2, f_3 have the vacuum jet orders and the vacuum separants, and the pressure terms have strictly lower
    jet order; the order-3 conditions carry 11 constants (b20, b11, b02, c30, c21, c12, c03, j2, I2, pp, I4). Exact
    (M23's EngineP), one engine; refereed first test of X71 (`swarm/X71/brief/sep_p.py`, `sep_p_order3.txt`;
    `swarm/X71/REVIEW.md` verdicts 3-4, ACCEPTED). The separants of the conditions vanish on P0 = T0 = 0: the reduced
    flow is singular on the zero-quadrupole set, where M23 Thm 6's class lies (X71 REVIEW, Errors). The reduction of
    levels <= 4 with pressure to a flow on M23's 7 numbers is heuristic (verdict 5); Lemma 4.2 with pressure is a
    CLAIM (verdict 6).
  - The hypothesis kappa > 0 holds for every actual QS field with a closed elliptic axis: Axis dichotomy for a smooth
    (W) generator at a nondegenerate elliptic axis (X76 Section 2) [d062b43e, proved].

#### Helices are isolated third-order vacuum solutions (M23 Lemma 4) [b353ee87]: proved
In X28's vacuum hierarchy (Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23)
[5b666e97, proved]) a helix p, a fixed point of M23's 7-number flow X, at which the observability matrix of (DX(p), d
Xi-hat(p)) has rank 7 is an isolated solution of the third-order conditions; the rank is 7 at 6 rational helices
(generic helices).
- [proved] Helices isolated (Lemma 4): ACCEPTED ... Vacuum third order as a flow on 7 numbers inside one hypersurface
  (Thm 3, 1698 terms): accepted in outline (referee_round3 M23). The referee grades Lemma 4 ACCEPTED
  (`helix_rigidity.py` rerun); the entry is in outline because the lemma is a statement about the flow of M23 Thm 3,
  accepted in outline (graph README, Evidence). Uses: Near-axis hierarchy about closed axes; vacuum third order a
  7-number flow (X28, M23) [5b666e97]. Checked by: (N) near nondegenerate Killing axis jets (M126 Theorem 5, Corollary
  5.1) [07a01a20, proved].
- Notes: Re-derived (ACCEPTED, exact) and extended to a germ statement on an open class by (N) near nondegenerate
  Killing axis jets (M126 Theorem 5, Corollary 5.1) [07a01a20, proved].

#### Zero-quadrupole vacuum axes fail third order unless helical (M23 Lemma 5, X31) [999338b7]: proved
In X28's vacuum hierarchy (Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23)
[5b666e97, proved]), on M23's zero-quadrupole class P = T = 0 (kappa^2 = A + B cos 2 nu s, tau = -nu/kappa^2) second
order holds identically and third order fails unless the axis is a helix (M23 Lemma 5). At one normalised
stellarator-symmetric zero-quadrupole slice (kappa(0) = nu = 1, T(0) = 0) the analytic germs are helices, and the
constant-quadrupole and matching-frequency ellipse ansaetze are excluded (X31).
- [proved] Zero-quadrupole class P = T = 0 ...: vacuum passes second order identically, never third unless helix
  (Lemma 5): accepted in outline (referee_round3 M23); Vacuum: complementary P != 0 flow chart; formal rigidity at one
  normalised stellarator-symmetric zero-quadrupole slice (analytic germs there are helices); constant-quadrupole and
  matching-frequency ellipse ansaetze excluded: accepted in outline (referee_round3 X31). X31's slice
  (`vacuum_theorem.md` V2) also prescribes b2 = u^2/2, the gauge c21 = c03 = 0 and stellarator parity (kappa even, P
  odd, T even), which the statement leaves out; its conclusion is the circular helix kappa = 1, tau = -1. The
  constant-quadrupole and matching-frequency exclusions are proved with pressure (X31 `result.md` Sec. 5), so they
  hold in vacuum. Uses: Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23)
  [5b666e97]. Checked by: (N) for quadrupole-free axes (M126 Theorem 6) [5c076437, proved].
- Notes: M126 re-derives the vacuum statement as germ rigidity, ACCEPTED: (N) for quadrupole-free axes (M126 Theorem
  6) [5c076437, proved]. The general vacuum third-order question on closed axes stays open: Q8. Near-axis closed
  non-planar curves at third order [4b1dee36, partial]. All signs of h_F, and the complex quadrupole-free stratum at
  level 5: Quadrupole-free axes at every sign of h_F: Killing at level 4 (real), at level 5 (complex) (X73) [8af2d63b,
  proved].

#### Nearly circular vacuum axes: nu = O(eps^2) with an indefinite coefficient (X28) [cfe5763e]: proved
For vacuum axes eps-close to a circle, the helical transform nu of X28's near-axis expansion (first order, the sigma
equation) is O(eps^2), with an exact quadratic coefficient that is indefinite (mode integrals 42, 408, 1860 pi A Z for
modes 2, 3, 4).
- Nearly circular vacuum axes: nu = O(eps^2) with the exact quadratic coefficient (indefinite): ACCEPTED (reproduced)
  (referee_round3 X28). Checked by: (N) near the circle in formal and finite-dimensional families (M126 Theorems 9-11)
  [58c23834, proved].
- Notes: M126 Proposition 7.8(d) and Theorem 9(i) correspond ((N) near the circle in formal and finite-dimensional
  families (M126 Theorems 9-11) [58c23834, proved]).

#### Near-circle mode-2 variations obstructed at second order, all eta (X30, X35) [3e52eddd]: partial
The statement of Near-circle mode-2 variations obstructed at second order, eta = +-1 (X28, X30) [549701ca, proved] for
every real eta nu != 0: no non-zero mode-2 first variation of the unit circular stellarator-symmetric base passes
second order in the axis amplitude (particular beta branch).
- Part of: Q8. Near-axis closed non-planar curves at third order [4b1dee36, partial]
- [exact] Pure-torsion first variations of modes 2, 3, 4 obstructed for every eta nu != 0: ACCEPTED; Mode 2, non-zero
  curvature: the divisors D1 = 2y-1-w, D2 = 2y-2-w, D3 = y-1-w, Z = x(y-1)(3y-2w) - y and E = y-1-3w (including the
  pressure degree drop L = 0) are excluded: ACCEPTED (referee_round3 X30, restarted). Covers: pure-torsion mode-2
  variations, and the divisors D1, D2, D3, Z, E of the mode-2 non-zero-curvature chart.
- CLAIM (exact mod p at two primes, two equivalent formulations): with X30's exact exclusions of D1, D2, D3, Z, E and
  the eta = +-1 theorem, no non-zero mode-2 first variation of a circular stellarator-symmetric base passes second
  order in the axis amplitude, for any eta nu != 0 (particular beta branch) (referee_round3, Cluster addendum to X30);
  the generic part of the all-eta mode-2 statement is a CLAIM (two primes, two equivalent formulations, char-0
  msolve); a Q certificate is still missing (Cluster addendum to X30 / X35). Covers: the generic set x y D1 D2 D3 Z E
  != 0, y != 1. Primes: 32003, 65521. Engines: msolve (X30's generic system and X35's toric form). X35's toric model
  is isomorphic over Q to X30's saturated generic ideal (ACCEPTED, referee_round3 X35), so a Q certificate for it
  settles the generic set; exact-Q liftstd timed out at 3 h.
- Missing: A Q certificate for the generic set (X35's toric form).
- Notes: Pure-torsion first variations of modes 3 and 4 are obstructed for every eta nu != 0 too (ACCEPTED,
  referee_round3 X30, restarted). Modes 3 and 4 at eta = +-1 (full non-zero-curvature chart cover): unit at 32003 and
  65521, CLAIM (referee_round3 X30, restarted). Open: mixed or infinite Fourier support, resonant beta branches,
  asymmetric bases, sigma0 != 0. The second part of Q8. Near-axis closed non-planar curves at third order [4b1dee36,
  partial].

##### Near-circle mode-2 variations obstructed at second order, eta = +-1 (X28, X30) [549701ca]: proved
Finite formal near-axis P5 system about a unit circular base, stellarator symmetry, eta = +-1, real nu != 0, the
non-resonant particular beta branch (m nu not an integer for m = 1, 2, 3): every non-zero mode-2 first
curvature/torsion variation (a, b) cos(2 phi) is obstructed at second order in the axis amplitude, allowing arbitrary
second-order axis corrections and profile variations; likewise first variations with Fourier support |m| <= 2.
- Main theorem (finite formal near-axis P5, circular base, stellarator symmetry, eta = +-1, real nu != 0, the
  non-resonant particular beta branch ...): every non-zero mode-2 first curvature/torsion variation (a, b) cos(2 phi)
  is obstructed at second order in the axis amplitude, allowing arbitrary second-order axis corrections and profile
  variations: ACCEPTED ... Extends to first variations with finite Fourier support |m| <= 2 (referee_round3 X30);
  Exact exclusion at (eta, nu, P) = (-1, 1/4, 1/8) ...; both exceptional divisors z = 0 and z = nu excluded for every
  real nu != 0 (eta = -1): ACCEPTED (referee_round3 X28). The generic eta = -1 ideal is (1) over Q (exact resultants,
  Toeplitz-kernel degree certificates, degree-preserving modular coprimality; audited and rerun); X28's exceptional
  divisors and the pure-torsion case complete it; eta's sign is a gauge.

#### With pressure, closed non-planar axes pass third order (M23 Theorem 6, X31) [e9ddaa30]: proved
With pressure and current (X28's hierarchy, particular beta branch), on M23's class P = T = 0, kappa^2 = A + B cos 2
nu s, tau = I2 - nu/kappa^2, third order holds identically for every (nu, A, I2) with explicit constants (M23 Thm 6);
M23's members with rho = I2/nu = 0, 1/5, 2/5 are closed, embedded, non-planar regular axes (X31, certified). So third
order does not obstruct closed non-planar axes with pressure.
- With pressure and current, third order holds identically for every (nu, A, I2) with explicit constants (Thm 6):
  ACCEPTED (independent exact substitution reproduced) (referee_round3 M23); M23's three closed examples (rho = I2/nu
  = 0, 1/5, 2/5): closed, embedded, non-planar regular axes, certified (Arb + interval Newton); independent P2
  assembly confirms third order: ACCEPTED (referee_round3 X31). The proof applies X28's level-n conditions (X28's
  hierarchy, accepted in outline); the referee's ACCEPTED rests on the independent substitution of the constructed map
  into the five Boozer equations E1-E5 without X28's recurrence logic (M23's `g0_direct.py`: [E2]_(n+1) = q times the
  level-n conditions, n = 2, 3, 4, with nu, A symbolic and the other constants random rationals; [E2]_k = 0 for k <= 4
  exactly at one rational point with Thm 6's constants) and on P2's independent E1-E5 assembly at 80 digits on the
  three closed axes (X31). So X28's hierarchy is not taken as footing. The class is isolated among third-order MHS
  solutions at the tested rational point (M23 Lemma 9, ACCEPTED, one point).

#### Both explicit families of third-order closed axes with pressure fail at fifth order (M23, X31) [1c5c866f]: proved
In X28's hierarchy with pressure (Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23)
[5b666e97, proved]): on M23's class of With pressure, closed non-planar axes pass third order (M23 Theorem 6, X31)
[e9ddaa30, proved] fourth order holds iff F4(nu, A, I2) = D4(nu, A, I2) = 0 (M23 Thm 7), and the whole non-constant
class fails fifth order for every A > 1, nu != 0, I2, even on open arcs (X31, rational Bezout identity over Q). X31's
third-order MHS component outside zero quadrupole (third order iff one explicit polynomial H = 0) has no member
passing fifth order: fourth order forces nu = 2 omega, which excludes its seven certified closed branches and leaves
one physical point, certified non-closing, which fails fifth order.
- [exact] Fourth order iff F4 = D4 = 0 (Thm 7): accepted in outline (referee_round3 M23); New third-order MHS
  component outside zero quadrupole ...: third order iff one explicit polynomial H = 0; seven certified branches on
  the certified closed axes: ACCEPTED in outline ... On that component fourth order forces nu = 2 omega ... it fails
  fifth order (certified non-zero coefficient): ACCEPTED ... M23's entire non-constant zero-quadrupole class fails
  fifth order for every A > 1, nu != 0, I2, even on open arcs (rational Bezout identity over Q): ACCEPTED. Supersedes
  M23's numerical fifth-order statement (referee_round3 X31). The fifth-order exclusions are ACCEPTED (exact over Q
  and interval-certified, rerun). The entry is in outline because the statement includes M23 Thm 7 (fourth order iff
  F4 = D4 = 0) and the characterisation of the new component (third order iff H = 0), both accepted in outline, and
  the component's fourth/fifth-order decision rests on that characterisation. X28's terminal identity is the setting,
  checked directly on E2 (X31 `fifth_direct_audit.py`), as for M23 Thm 6. No all-order statement; other MHS components
  are open. Uses: Near-axis hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23) [5b666e97];
  With pressure, closed non-planar axes pass third order (M23 Theorem 6, X31) [e9ddaa30].
- Notes: M23's three closed examples (rho = 0, 1/5, 2/5) already fail fourth order: F4 is rigorously separated from
  zero (referee_round3 X31; X31 `result.md` Sec. 1). Whether M23's fourth-order locus F4 = D4 = 0 has a closed member
  was not settled; the fifth-order exclusion covers it (X31 `result.md` Sec. 6).

#### Exact vacuum fields near precise QA stall at a near-axis floor (L1, M5, M13) [358b7994]: open
Exact vacuum fields optimised towards precise quasi-axisymmetry (one stellarator-symmetric QA basin, that of L1 and
M5) stall at a floor of the Boozer symmetry breaking that scales with the minor radius: 2.47e-7, 1.85e-8, 1.26e-9,
1.05e-10 at rho_max = .3, .15, .075, .0375; the m = 0, 2, 4 content scales as rho_max^(3.8..4.2) and the (1,-2)
harmonic as rho^3 (about 8e-7 rho^3); the optima are rescaled copies, so the floor is set by third- and fourth-order
near-axis content, not by the representation or the optimiser.
- QA floor is a near-axis obstruction (CLAIM, accepted as the reading of the data): floors 2.47e-7, 1.85e-8, 1.26e-9,
  1.05e-10 at rho_max = .3, .15, .075, .0375 (one basin, the precise-QA basin of L1/M5) ... Third-order m = 1 term:
  CLAIM, partly confirmed (referee_round3 M13); All numerical, CLAIM level (referee_round3 M5). Float64. QH not
  validated (partial runs). M5 corrected L1's radius labels (lines traced from fixed points while the axis moved).
  Validate at 2x NSTEP (an order-0 RK4 bias otherwise).
- Notes: Consistent with the third-order count of Near-axis hierarchy about closed axes; vacuum third order a 7-number
  flow (X28, M23) [5b666e97, proved] and with X8's third-order residual (Vacuum near-axis tower about a non-planar QA
  axis: third order not met (X8) [b328041e, open]). More 'make it exact' runs in these basins measure the same floor
  (old knowledge base, K11).

#### Vacuum near-axis tower about a non-planar QA axis: third order not met (X8) [b328041e]: open
For a stellarator-symmetric non-planar closed axis in one QA basin (nfp = 2), the vacuum near-axis tower is solved at
second order (terminal residual 2e-6, 2e-8, 3.6e-11 at nf = 9, 13, 17) but not at third order: the terminal residual
converges in nf to a positive stationary value with a positive-definite scaled Hessian, 1.278e-5 at fixed axis
amplitude and 4.636e-6 with the amplitude free (nf 17 and 21 agree to 0.02%); fourth order is unresolved.
- Second order: CLAIM, accepted ... Third order: CLAIM (numerical, one stellarator-symmetric QA basin, nfp = 2),
  accepted as stated ... A resolved positive local minimum: third order is obstructed in this basin ... Fourth order:
  unresolved (referee_round3 X8). A local minimum in one basin, not a lower bound elsewhere; consistent with M13's
  cubic (1,-2) term. X8's formal lemmas (terminal completion, highest-harmonic cancellation, odd-order gauge, Fourier
  isometry) were graded in outline.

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
- **M35's line system with pressure** [992e4afc]: proved. M35 Prop. 1 (a), (b): necessity of the conditions at every
  level, for a smooth stellarator-symmetric solution of (S) near a segment I with B != 0, K != 0, and P(psi) != 0 near
  I (or div u = 0 imposed, as in vacuum's system E). ACCEPTED (proved) (M134 REVIEW, verdict 4); Consequences of (S)
  ... ACCEPTED (verdict 1). [proved] Normalised system (S): ACCEPTED (re-derived by hand) (M35 REVIEW, verdict 1)
  (covers: (S)).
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
- **M104's Kummer re-weighting and line restriction (cal104.py, prof104.py)** [f254848b]: proved. the tool cal104.py
  (with prof104.py --rekummer): ACCEPTED as a tool for what results rest on: writing Kummer variants and restricting a
  plane input to a line, exactly, and computing lambda* (M104 REVIEW, verdict 8).
- **qslib.weights and qslib.calibrate (Kummer re-weighting, guard weights, line restriction, the line check)**
  [4a7cd524]: proved. The writers (`kummer`, `reweight`, `guard_reweighted`, `write_input(..., guard_weight=)`) and
  `restrict_to_line`: ACCEPTED (exact, as a tool). (M105 REVIEW, verdict 2).
- **M40's engine** [388e24d8]: open. The 536 jets of the two engines agree through nr2 = q/2, ni2 = -r/2 ... This also
  supports the identification ni2 = -r/2, which M40 had from one engine only. CLAIM (M63 REVIEW, verdict 9) (covers:
  the identification of its invariant stage-9 points with CORE10's through nr2 = q/2, ni2 = -r/2 (equal minimal
  polynomials of nr2 + 7 ni2, degree 536) at (3, 5, 7) mod 65521, (2, -3, 5) mod 65519, (61513, 34525, 11447) mod
  65497, and with M52's chart AN through nr2 (degree 338) at (1, 6) mod 65521, (1, 7) mod 65519; primes: 65521, 65519,
  65497). Second engine JetSys (`s12_jetsys.py`, rerun, identical, 184 s): residuals of levels <= 8 below 1e-697, rank
  A_odd = 332, v_P r_P + v_u r_u = 0 to 645 digits with an O(1) control: numerical (2400 bits) (M65 REVIEW, verdict
  4); the two models carry the same jet to 361 digits (verdict 5) (covers: M56's Q-model of this engine at the real
  E_T jet over (1, 2.98762817..., 1.15386001...): the same jet as M36's JetSys at levels <= 8 (645 digits) and as
  CORE10's certified stage-9 point through nr2 = q/2, ni2 = -r/2 (361 digits)). EC9's jets = CORE10's stage-9 jets
  through nr2 = -e3_3 - 2hs, ni2 = -e3_1 (equal characteristic polynomials of nr2 + 7 ni2) at 14 slices: CLAIM (mod p,
  slices) (M70 REVIEW, verdict 3) (covers: the identification of its invariant stage-9 jets (through M70's exact even
  core EC9) with CORE10's at 14 slices mod 37, 43, 53, 65521 (534-536 jets each); control: with nr2 = -e3_3 - 2s
  instead, the polynomials differ at (3, 5, 7), (2, -3, 5) mod 65521 and (23, 26, 11) mod 43; primes: 37, 43, 53,
  65521). JetSys (mine, 16 jets + 4 over h = 0) ... rank C, dim Pi and "v in Pi" agree with N at all 20 jets: the
  independent engine. CLAIM (mod p, sample jets) (M70 REVIEW, verdict 2) (covers: its odd sector at 16 F_p-rational
  invariant stage-9 jets of 8 slices mod 37, 43, 53, 65521 and 4 over h = 0 mod 31: the transported jets solve JetSys
  (qslib.engines.jetsys) at all levels <= 9, and rank C, dim Pi and "v in Pi" agree; primes: 31, 37, 43, 53, 65521).
- **X37's chart B** [f54f8dbc]: proved. [exact] Trust base, as for M31's certificates: qexp, the M25/M27 line system,
  and the reduction code (read) (X37 REVIEW, verdict 2); 'M31's qexp and X37's chart-B construction, as read by X37's
  referee' (M53 REVIEW, verdict 2); formulation read (X37 REVIEW, verdict 1).
- **astra-AX's selected stage-15/17 equations (M112; second exporter M120)** [c0905ea4]: proved. Reduction (PROOF.md
  Sec. 1): the identities (1), the parities, U_1 in (2), the recursion (3)-(5), and the necessity of every Delta P
  coefficient used, for k <= L - 3 = 12. ACCEPTED (proved). ... Equation selection and weighted truncation (Sec. 2),
  equation (6), pivots 2g and 6g. ACCEPTED (M112 REVIEW, verdicts 1-2). [exact] C1 (part (c)). "exporter2.py
  reproduces the selected equations": ACCEPTED as stated, and extended (M120 REVIEW, verdict 10).
- **M119's stage-10 presentation (alg_jets.py; gen_full.py's numerators)** [3ba63c5c]: proved. The reduction
  (AX_COMPUTATION.md, first section). ... the stage-L conditions are equivalent to the vanishing of c and of v|_{y=0}
  through degree L - 4. ... ACCEPTED (proved) (M119 REVIEW, verdict 1).
- **M119's referee's direct T/D engine (direct_engine.py)** [5ce237b1]: open. [CLAIM] an independent engine written
  here from the statement's definitions (review/direct_engine.py: T and D computed directly, no u-series, no row
  selection) agrees wherever it was run (M119 REVIEW, Short answer).
- **M122's resumable probe and LU file, with M124's fixes and resumable LU** [2a6a2474]: proved. [exact] R1. The
  resumable probe ... ACCEPTED. ... R2. Identical outputs on the real systems ... ACCEPTED (rerun, below) ... R4. The
  LU file of the certificate step ... ACCEPTED (M122 REVIEW, R1, R2, R4). [exact] R1. Item 1: RESULT lines reused only
  for the same question ... ACCEPTED for logs written by M124's code; accepted with two corrections for logs of M120's
  or M122's code (Errors 1, 2). ... R2. Item 2: the probe's messages ... ACCEPTED. ... R3. Item 3: a finished parity's
  checkpoint left behind is removed on reuse ... ACCEPTED. ... R4. Item 4: the LU file is checked ... ACCEPTED. ...
  R5. Without --lu-chunk the outputs and certificates are M122's (T1-T11). ACCEPTED. ... R6. Item 5: the resumable
  row-incremental LU ... ACCEPTED. ... R8. CERT21E: the switch and its When-rule ... ACCEPTED as a command and a rule,
  with the corrections of Errors 3, 4 (M124 REVIEW, R1-R6, R8).
- **M135's blocked lifting for M120's certificate pipeline (dixon_abcd.c, maccert.py)** [1f1d5e31]: proved. R2. The
  fix computes the same digits: lane/dixon_abcd.c with blocked sweeps (one parallel region per sweep, blocks of 512
  rows, two barriers per block), the level-parallel reduction by the triangular pivot rows (preduce), pass B and the
  exact residual update by columns, and the parallel LU read. ACCEPTED (exact). ... R3. lane/maccert.py: batches
  overlapped with Python, per-batch digit file, write-once checkpoint batch files, M122's checkpoint read and
  continued, LU file never deleted. ACCEPTED, with three remarks (Errors 3-5) (M135 REVIEW, R2, R3).
- **astra-AX0's jet system (jet_equations.py; M115)** [1c96d21a]: proved. [proved] The recursion (Sec. 1): every
  equation it produces is a necessary condition on stage-L jets. ACCEPTED. ... Equations (2) and (3). ACCEPTED (exact,
  by an independent derivation) (M115 REVIEW, verdicts 1-2).
- **M126's near-axis hierarchy, levels <= 4 (vacuum, strong-QS form)** [64f35a61]: proved. Theorem 4 and Proposition
  5.1 (levels 3 and 4) ... ACCEPTED (exact). `review/A_hierarchy/`: an independent derivation in real coordinates ...
  gives every one of c, C3, O, w11, e03, e12 equal to the lane's polynomial, difference exactly 0, with no
  normalisation factor ... Item 3 ...: ACCEPTED (exact, `theorem4_check.py` rerun; the C3-at-Q = 0 formula
  independently confirmed) (M126 REVIEW, verdict 4). Levels 3 and 4 in tube-operator form ... ACCEPTED (exact).
  Evidence: `check_levels.py` reproduces c, C3, O, w11, e03, e12 and w0 exactly from (2)-(6). Those polynomials are
  M126's, confirmed by two independent derivations, so this is a cross-check of two formulations (X60 REVIEW, verdict
  1).
- **X64's export of M126's field X and of X^k Xi_4 (r4_exact.json, r4_mod.py)** [6ef55225]: proved. Export,
  coordinates, prolongation recurrence; the two constructions of X^k Xi_4 ... r4_exact.json regenerates
  byte-identically. ... Independent check (review/series_check.py) ... X^k Xi_4 for k = 0..12 agrees exactly with the
  lane's raw and quotient numerators. ACCEPTED (formulas by hand; values by two independent constructions at random
  points modulo three primes ...) (X64 REVIEW, verdict 1).
- **Level-5 near-axis rows: M126's engine with the quintupole (X73's export res_L45.json)** [c0286807]: proved. The
  input equations (new, referee). X64's level-3 row C3 and all twelve exported rows (L4_W11, L4_H03..H30, L5_W12,
  L5_W21, L5_H04..H40) agree exactly with the independent engine at seven random rational points with non-helical,
  non-symmetric axes ... Evidence: sample-point identity test (exact over Q at 7 points), the standard for an exporter
  (X73 REVIEW, verdict 0).
- **Level-6 near-axis rows: M126's engine with the sextupole (X78 brief's export_L6.py)** [195cd454]: proved. Result
  ... Seeds 1-9, s-order 18 (seed 8 at 20). All 24 compared quantities agree exactly: the three coefficients of C3,
  the twelve level-4/5 rows and the nine level-6 rows. ... Negative controls ... Grade. Exact, by the standard for an
  exporter (X73 REVIEW, verdict 0, for `res_L45.json`). As there, this is the referee's own check and names no grade
  (X78 REVIEW, addendum 2026-12-03, The level-six rows: an independent engine).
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

#### Guarded diagonal rescaling keeps fixed-support certificate denominators (X38 Lemma 3) [5805cc5f]: proved
For a fixed-support certificate (support, pivots and column order fixed), a guarded diagonal rescaling of rows and
unknowns, A' = Rdiag A Cdiag with Rdiag e0 = e0 and monomial entries in guards, leaves every non-guard denominator
valuation and the pivot profile unchanged. A different support can lower the denominators, a diagonal rescaling
cannot.
- [proved] theorem.md Lemmas 1-5. ACCEPTED. ... Lemma 3 (guarded diagonal rescaling of rows and unknowns with fixed
  supports and pivots: A' = Rdiag A Cdiag, Rdiag e0 = e0, so every non-guard denominator valuation and the pivot
  profile are unchanged): read, correct (X38 REVIEW, verdict 2).
- Notes: Use: to shrink certificate denominators, change the support, not the scaling (old K65). Pipeline: X38's
  plane-certificate pipeline [eb84e467, proved].

- **OCERT's verifiers** [5883af2c]: proved. ACCEPTED (exact; two independently written verifiers; faults injected)
  (M49 REVIEW, verdict 1).
- **M120's certificate pipeline and checkers (maccert.py, dixon_abcd.c; certcheck.py, refcheck.py)** [30c53de1]:
  proved. E1, Theorem A (part (a)). ... ACCEPTED (exact, computer-assisted; relative to M112's recursion, PROOF.md
  Sec. 1-2, as M112's own result). Evidence: certificate scratch/lane/h0/h0_k11s5r2.cert (sha256 aae06976.., matches),
  both checkers (M120 REVIEW, verdict 1).
- **M123's family certificate tools (affcert.py, dixon_wide.c; refcheck.py)** [920606a2]: proved. Rays ... ACCEPTED
  (exact, computer-assisted), relative to M119's presentation. ... Tools. lane/dixon_wide.c ... and the resumable
  lifting ... are tools, not results. Their output is guarded by the exact checks: identical DEN on the point
  certificate, and every certificate above passes refcheck (M123 REVIEW, verdicts 1, 10).
- **M62's identity checkers** [a2adde55]: proved. ACCEPTED as checkers of these identities (exact) (M62 REVIEW,
  verdict 3).
- **qslib.singular** [2a76debd]: proved. P1 `qslib.singular` (`run`, `emit`, `ring`, `poly`, `ideal`,
  `from_msolve_input`, `check_basis`, `singular_version`, CLI). ACCEPTED (exact, as a tool; one engine, Singular),
  after the referee's fixes; as delivered it had an error that silently falsifies a check (Errors 1). (M90 REVIEW,
  verdict 1).

### External tools

- **python-flint** [e6534b44]: open, external tool.
- **Singular** [8940ea6a]: open, external tool.
- **msolve** [cf2727dc]: open, external tool.
- **sympy** [da8923c5]: open, external tool.
