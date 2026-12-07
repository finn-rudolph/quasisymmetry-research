# Review of M144 (Q2's reading check of [9ff16166], (N) near the circle without a tube bound), 6 Dec 21:28-21:40

Referee: Claude Opus 5.5, cores 14-15, 1 GB. Read: `BRIEF.md` (Q2's prompt) and `result.md` (Q2's review) line by
line; `swarm/M126/BRIEF.md` items 1-4; `swarm/M126/lane/result.md` Lemma 6.1 (l. 521-550), Theorem 11 with
Corollaries 11.1-11.2 and Remarks, Theorems 12-13 with proofs and Remarks (l. 2284-2516); `swarm/M126/REVIEW.md`
verdicts 7, 20-22, open questions, Next steps 3; `swarm/M142/REVIEW.md` in full; `rounds/R16/RESULTS_REVIEW.md`
Sec. 4; `statements/KNOWN_THEOREMS.md` Sec. 3; `rounds/R17/LANES.md`. Graph: [9ff16166], [2f15dd88], [bebcf961],
[0b48df7e], [42a45e8c], [aaa52484], [a282cf5c], [38754102], [30ee138c], [9307579c], [8af2d63b], [4e61c220],
[4033d044], [79ea58dd], [7e947c5b], [90f798f4], [c398917b], [d5aef20e], [9a2c8571], [06d4c149], [4b1dee36],
[f9b10ec8], [3a5d9eb7], [6fe77f98].

**In short.** Q2's three answers are right. (N) gives the field form of [9ff16166]; the "equivalently" of
[9ff16166] is not a theorem and must not be recorded (with the field form proved it would record the open
level-<=4 form as proved); the split is the right change. Q2's one new mathematical statement, that **every closed
axis with W != 0 and h_F != 0 of a real QS vacuum pair is a circle with u a rotation (and h_F > 0)**, I re-derived
link by link: ACCEPTED (exact). It also holds locally on arcs (u a screw motion). I close the one item Q2 left
unchecked: the graph's level-5 inputs hold at h_F = 0 for real data, so **(T) at h_F = 0 [30ee138c] implies (D):
no closed axis with W != 0 and h_F = 0**, the W != 0 half of the degenerate-axis gap that KNOWN_THEOREMS Sec. 3
lists as not covered. That gives (T) at h_F = 0 a payoff for fields, which its graph note denies ("Not needed for
(N)"); it bears on M146's scope (Important).

Scripts (not committed; `swarm/M144/review/`):
- `killing_lm_check.py` (`swarm/sw run M144 swarm/M144/review/killing_lm_check.py`, 19 s; output
  `killing_lm_check.txt`): Lemma 6.1(i) from (L2) symbolically, and the (LM) bounds at h_F <= 0 on 3179 random
  samples.
- `dep_closure.py` (`swarm/sw run M144 swarm/M144/review/dep_closure.py 2f15dd88 aaa52484 a282cf5c 38754102 --forbid
  bebcf961 0b48df7e 9ff16166 58c23834`, under 1 s; output `dep_closure.txt`): the evidence closure of (N) (29 facts
  through `depends_on` and `assumes`) contains none of M126's Theorems 9-13.

## Verdicts

Notation as in `result.md`: d = ||dev||_H8, dev = (kappa - <kappa>, tau), c1 = <Re(g/K)>, omega0 = W|_Gamma/4,
F = |B|^2, G = B(F), H = B(G), W = B.(grad F x grad G), H = h(F, G) near Gamma with |B| = 1 on Gamma.

1. **Theorem 13's pairs are pairs of (N) without item 4 (result.md verdict 1). ACCEPTED.** Theorem 13 takes a pair
   with items 1-2 of the M126 brief along a closed curve, B tangent and u || B on it ("a QS germ along Gamma"), W != 0.
   That is items 1-3 of (N) plus W != 0. For pairs as in (N), W != 0 is automatic [9307579c]. Normalisation, multiple
   traversal and regularity are as in M142 Link 1 and step 2, which I read.

2. **(F_a), Theorem 13(a) without the tube bound, follows from (N) (verdict 2). ACCEPTED (exact, through (N)).**
   It is a special case: (N) excludes every pair, at every N, delta and norm. No circularity: the evidence closure of
   [2f15dd88], [aaa52484], [a282cf5c] and [38754102] does not contain [bebcf961], [0b48df7e], [9ff16166] or
   [58c23834] (`dep_closure.txt`). M142's chain never passes through Theorem 12.

3. **(F_b') at h_F != 0: a real C^2 pair with items 1-3 of (N) along a closed curve, W != 0 on it, h_F != 0, has u
   Killing; Gamma is a circle, the pair is rotation-invariant and h_F > 0 (verdict 3). ACCEPTED (exact).** Re-derived
   link by link:
   - *M142 step 1 without definiteness.* With curl B = 0 and u.B = 1, L_u(B.dx) = i_u d(B.dx) + d(u.B) = 0, and
     [u, B] = 0. So u preserves F = (B.dx)(B), and then G and H: u(G) = (L_u dF)(B) + dF([u, B]) = 0. Hence u is
     orthogonal to grad F and grad G. Where grad F x grad G != 0, u.B = 1 gives Wu = grad F x grad G. W != 0 on Gamma
     makes this hold on a tube, so u is analytic there (B is harmonic), and div u = 0 gives u(W) = 0. M142 uses
     definiteness in step 1 only for "W = dG(Z) != 0". Here W != 0 is a hypothesis. It also gives kappa > 0, since
     grad F = 2 kappa N on Gamma.
   - *Step 2.* (dchi, dF, dG) has determinant W != 0 on the core, which gives product coordinates and H = h(F, G),
     W = w(F, G). Closedness of d psi = (h dF - G dG)/w gives h_G(1, 0) = 0, and the transverse Hessian of psi is
     diag(h_F, -1)/w_0. Definiteness is used only for "h_F < 0".
   - *Step 3* (levels with real data and real constants) uses no sign.
   - *[38754102]* (exact, ACCEPTED) covers real data at every h_F != 0. Through M142 step 4 the zero-quadrupole arc
     falls under [8af2d63b] at every sign of h_F. The normalised h_F is complex after the dilation (Link 4), and
     (T) [a282cf5c] holds at every complex h_F != 0, so the positive physical h_F is covered too. The conclusion:
     kappa, tau and c = Q~ are constant on a subarc.
   - *M126 Lemma 6.1(ii)* (ACCEPTED, M126 REVIEW verdict 7) makes u Killing near that subarc. By analyticity u is
     Killing on the connected tube.
   - *Closed axis.* A Killing field on a connected open subset of R^3 is the restriction of a global one (second
     derivatives vanish). A closed orbit of positive length forces a pure rotation, whose orbits are circles about
     its axis. [u, B] = 0 makes B invariant. The same follows without the Killing step from the non-elliptic clause
     of [9a2c8571]: a closed axis with constant data and W != 0 is a circle with h_F > 0.
   - *h_F > 0.* From (L2): for Killing data K = kappa0 e^{i tau0 s}, Q = Q~ e^{2 i tau0 s}, level 2 holds iff
     h_F = 4|Q~|^2 - tau0^2, and 4 Im(conj(K) g) = 4 kappa0^2 (tau0 + 2 Im Q~) = w_0 (`killing_lm_check.txt`, part 1,
     symbolic). On a circle tau0 = 0, so w_0 != 0 forces Q~ != 0 and h_F > 0. At h_F < 0 the statement is vacuous:
     that is (N) again.

   The composition was Q2's own. It has now been read by a referee: the grade question of R16 RESULTS_REVIEW
   Sec. 4 (on [df5cb0e8]) does not arise for this result.

   **Local form (result.md l. 122-124). ACCEPTED (by hand).** Let (B, u) be a real C^2 pair with items 1-3 of (N)
   along an arc, with W != 0 and h_F != 0 on the arc. Then u is Killing near the arc, a screw motion. The proof is
   the same. Step 2 is needed only in a flow box of u around a compact subarc, where H = h(F, G) holds because the
   u-orbits there are intervals. [38754102] and Lemma 6.1(ii) are local. The local form is the field-level
   reading of [38754102].

4. **(F_b') at h_F = 0 with the tube bound (verdict 4). Accepted in outline, limited by Theorem 13 (M126 REVIEW
   verdict 22).** The (LM) step is ACCEPTED (by hand; random check in `killing_lm_check.txt`, part 2).
   - *The bounds.* At h_F <= 0, (LM) [4e61c220] gives omega0^2 <kappa^-4> <= 2|omega0| sup|tau| <kappa^-2>. With
     <kappa^-2>^2 <= <kappa^-4> this gives |W| <= 8 sup|tau| sup kappa^2. For c1, maximising
     2|omega0| a - omega0^2 b over omega0 gives c1^2 <= a^2/b <= sup|tau|^2, with a = sup|tau| <kappa^-2> and
     b = <kappa^-4>. So |c1| <= sup|tau|, sharper than Q2's 2 sup|tau|. Either bound suffices.
   - *The logarithmic condition is automatic.* d = 0 together with h_F <= 0 would force W = 0, so d > 0. Then
     C d (1 + log 1/d) -> 0 makes Theorem 13(b)'s logarithmic condition automatic after shrinking delta.
   - *Conclusion.* The circle that Theorem 13(b) then yields has h_F > 0 ((LM) with tau = 0), a contradiction. So
     in Theorem 13's class (N, r0, Bmax, a possibly smaller delta) no pair with W != 0 has h_F = 0. With verdict 3,
     Theorem 13(b) holds without its logarithmic condition, at that delta.

5. **The h_F = 0 case without the tube bound is open (verdict 5).** Agreed. This is a remark, not a result. I close
   the item Q2 left unchecked.
   - *The inputs hold at h_F = 0.* By their graph statements, [c398917b] ("at all twelve constants: for real data")
     and [90f798f4] ("at all constants, over C ... and for real data") hold at h_F = 0, and [d5aef20e] carries no
     h_F condition. M142 step 6 needs no X73 v2 for real data: there Da = 0 identically gives a constant slope,
     hence constant k (k(conj(a) - a) = w_0/(2i)), whatever h_F is. The dilation keeps h_F = 0.
   - *The argument.* Steps 1-3 without definiteness, as in verdict 3, then M142 steps 4-7. A moving orbit closure
     of dimension >= 2 at h_F = 0 is exactly what [30ee138c] excludes. A stationary or algebraic orbit gives
     constant data, and [9a2c8571] (non-elliptic clause) then gives a circle with h_F > 0, a contradiction.
   - *Conclusion.* **(T) at h_F = 0 [30ee138c] implies (D): no real C^2 pair with items 1-3 of (N) along a closed
     curve with W != 0 and h_F = 0.** It also implies the real h_F = 0 part of (R5). Accepted in outline, as an
     implication. I traced it at the level of the fact statements and M142's steps, not node by node. It agrees with
     [4033d044]'s Missing (a).

6. **(L_oo) implies the field form; (L_M) implies it at bounded multipoles (verdict 6). ACCEPTED (by hand); moot
   for (N).** One use survives. Verdict 4's bounds make |W|, |c1| <= C d automatic at h_F <= 0. So (L_oo) excludes
   h_F = 0 near the circle, which is (D) near the circle without a tube bound, and (L_M) does so at bounded
   sextupole and octupole. Q2 does not say this.

7. **The "equivalently" of [9ff16166] is not a theorem; rejected as graph text (verdict 7). ACCEPTED (the
   verdict).** Only (L) => (F) holds. Because (F) is proved, "(F) <=> (L)" is equivalent to (L), which is open.
   There is no mechanism for (F) => (L): a level-<=4 solution need not be the jet of a field, not even to level 5
   (P* [42a45e8c]). Also, (F_a) speaks about h_F < 0 only. The origin is as Q2 says (M126 REVIEW open question 3;
   result.md Remark (1) after Theorem 13, l. 2503-2505): a remark about M126's route, where both questions meet the
   same obstacle (unbounded multipoles). It is not an equivalence of statements.

8. **The proposed graph change (result.md, last section). Accepted with the amendments below** (Errors 1-4,
   Relation to the graph).

## Errors and overstatements

1. **result.md l. 200-201** (proposed (F)(a)): "No pair as in [[2f15dd88]] exists" restates (N); one home per fact.
   Drop (a) from the new fact. [9ff16166]'s supersession note can say that its field form is (N) [2f15dd88] itself.
2. **l. 201-204** (proposed (F)(b)): W and h_F are used without definition. Add F = |B|^2, G = B(F), H = B(G),
   W = B.(grad F x grad G), H = h(F, G) near Gamma with |B| = 1 on Gamma. The sign of h_F and its vanishing do not
   depend on the normalisation (h_F -> h_F/b^2).
3. **l. 150-155** (verdict 5): "I did not check [c398917b], [90f798f4] and [d5aef20e] at h_F = 0". Their statements
   hold there for real data (my verdict 5), so the remark can be upgraded to "(T) at h_F = 0 implies (D)".
4. **l. 263-264** (pointer edit for [3a5d9eb7], [f9b10ec8]): "What stays open there is (W) and fields without an
   axis". This omits degenerate closed axes. The list should read: (W) generators, degenerate axes (h_F = 0 with
   W != 0, which is (D); W = 0 on the axis), and fields without an axis.
5. **l. 120-121**: "A Euclidean Killing field with a closed orbit ... generates rotations" skips the extension of a
   Killing field on a tube to R^3. The step is standard, and [9a2c8571]'s non-elliptic clause gives the same
   conclusion. Not an error in substance.
6. **l. 22-23**: "The possible resonance at nu = +-kappa^2/W blocks none of the statements". True. But the h_F = 0
   case without a tube bound is open because the multipoles are unbounded, not because of the resonance. At
   h_F <= 0 the logarithmic condition is automatic (verdict 4).

## Relation to the graph

Per result:
- **(F_a)**: already known; it is (N) [2f15dd88].
- **(F_b') at h_F != 0, closed and local**: new as a field statement. It is the field-level reading of [38754102]
  through M142 steps 1-3 without definiteness and M126 Lemma 6.1(ii). Proposed text below.
- **Theorem 13(b) without its logarithmic condition** (tube bound kept): new, accepted in outline. It goes into a
  note on [bebcf961].
- **The equivalence**: contradicts the statement text of [9ff16166]. That fact is superseded.
- **(T) at h_F = 0 => (D)**: new as an implication, accepted in outline. It is consistent with [4033d044] Missing (a)
  and contradicts [30ee138c]'s note "Not needed for (N)" only in emphasis: (D) is not part of (N).

Proposed changes. These are Q2's, amended; statements in graph style.

1. **[9ff16166]**: status superseded. Note: "Split in round 17 (M144: `swarm/M144/result.md`, `swarm/M144/REVIEW.md`).
   The field form is (N) [2f15dd88] itself; Theorem 13(b) at h_F != 0 holds without any bound [F]; the level-<=4 form
   is open [L]; h_F = 0 [D]. The 'equivalently' described M126's route, not an equivalence (M144 REVIEW verdict 7)."
   Move the X59 note to [L].

2. **New fact [F]**, status proved, kind side result, group (N), tags N, vacuum, near-axis; no part_of; supersedes
   [9ff16166].
   - Title: "QS vacuum axes with W != 0 and h_F != 0 are Killing; closed ones are circles with h_F > 0".
   - Statement:
     > Let (B, u) be a real C^2 pair on a neighbourhood of an arc or of a closed embedded curve Gamma with curl B = 0,
     > div B = 0, div u = 0, [u, B] = 0, u.B = 1, B != 0 tangent to Gamma and u || B on Gamma (items 1-3 of
     > [[2f15dd88]], no ellipticity), with W = B.(grad F x grad G) != 0 on Gamma (F = |B|^2, G = B(F), H = B(G)) and
     > h_F != 0, where H = h(F, G) near Gamma after |B| = 1 on Gamma. Then u is a Killing field near Gamma (a screw
     > motion; kappa, tau and the Frenet quadrupole are constant). If Gamma is closed, it is a circle, the pair is
     > invariant under the rotations about its axis, and h_F = 4|Q~|^2 > 0. In particular M126 Theorem 13(b)
     > [[bebcf961]] holds at h_F != 0 without its tube bound, its closeness to a circle and its logarithmic condition.
   - Evidence: level exact, grade ACCEPTED. The verdict quotes M144 REVIEW verdict 3; verdict_refs
     `swarm/M144/REVIEW.md#3`, `swarm/M144/result.md#3`. depends_on: [38754102], [aaa52484] (steps 1-3),
     [9a2c8571] (closed case). Files: `swarm/M126/lane/result.md` (Lemma 6.1, l. 521-550), `swarm/M142/REVIEW.md`
     (steps 1-3), `swarm/M144/result.md`, `swarm/M144/REVIEW.md`. Note: Q2's composition, re-derived by the M144
     referee.
   - Notes: h_F = 0 is [D]. With the tube bound and H^8-closeness to the circle, h_F = 0 is excluded by Theorem 13,
     because (LM) makes its logarithmic condition automatic at h_F <= 0 (accepted in outline; M144 REVIEW
     verdict 4).

3. **New fact [L]**: as in result.md item 3 (status open, part_of [4b1dee36], the statement with M kept and the
   stronger form without M). Add to its notes: "At h_F <= 0, (LM) bounds |W| and |c1| by C sup|tau|, so the stronger
   form excludes closed axes with W != 0 and h_F = 0 near the circle ([D] near the circle without a tube bound), and
   the form with M does so at bounded multipoles (M144 REVIEW verdict 6)."

4. **New fact [D]**, status open, kind open question, group (N).
   - Title: "No closed QS vacuum axis with W != 0 and h_F = 0".
   - Statement: as in result.md item 4.
   - Notes:
     - "Follows from (T) at h_F = 0 [30ee138c]: M142's steps 1-8 without definiteness, then [9a2c8571]
       (M144 REVIEW verdict 5, accepted in outline as an implication)."
     - "Near the circle with the tube bound: excluded (Theorem 13 with (LM), accepted in outline)."
     - "With [F] and (N): a QS vacuum pair along a closed axis with W != 0 is a circle with a hyperbolic axis
       unless h_F = 0. [D] is the W != 0 half of 'degenerate axes' in KNOWN_THEOREMS Sec. 3; the other half is
       W = 0 on the axis (W = 0 needs a degenerate normal Hessian, [9307579c])."
   - If the merge prefers no new open fact, this text goes into [30ee138c]'s note.

5. **Pointer edits**: as in result.md item 5, with Error 4 applied to [3a5d9eb7] and [f9b10ec8]. Also:
   - **[30ee138c]**: replace "Not needed for (N): ..." by "Not needed for (N) ... Needed for the real h_F = 0 part
     of (R5) and gives [D] (no closed axis with W != 0 and h_F = 0) (M144 REVIEW verdict 5)."
   - **[2f15dd88]**: in the note "(N) <=> u is Killing", add "Without ellipticity, W != 0 and h_F != 0: [F]."

## Open questions

1. **(D)**: is there a real QS vacuum pair (items 1-3 of (N)) along a closed curve with W != 0 and h_F = 0? Two
   routes: (T) at h_F = 0 (surfaces: X84 open question 2; threefolds: inputs stated at every profile, composition
   unstated), or, near the circle only, [L].
2. **[L]** (M126 Theorem 12 without the frequency bound). Its only remaining payoffs are [D] near the circle and Q8.
3. **W = 0 on a closed axis**, with psi having a strict transverse extremum: the other half of the degenerate-axis
   gap. I found no open fact for it (Q9 [06d4c149] names "degenerate axis with u.B = 0", a different case; the
   degenerate-axis system [7e947c5b] is the limit W -> 0 at levels <= 4).

## What it answers

The prompt's three questions are answered completely and correctly:
- (N) gives the field form.
- The equivalence fails as a statement.
- A split with exact statements.

The premise was right. R16's record referee asked for this decision, and without it the merge would either leave a
settled field question open or record the open level-<=4 question as proved. Beyond the prompt, Q2 found that the
(N) machinery classifies every closed axis with W != 0 except h_F = 0. With my verdict 5, the one remaining W != 0
case reduces to (T) at h_F = 0. For the goal: in vacuum, with a normalised witness, the closed-axis cases still
open are h_F = 0 with W != 0 (reduced to [30ee138c]) and W = 0. Pressure and non-Euclidean metrics are untouched.

## Tools and techniques

- **Definiteness enters M142's chain only twice** (W != 0 in step 1, the sign of h_F in step 2). The chain therefore
  applies to every axis with W != 0 and gives field-level classification results beyond (N). Worth stating once in
  the composition text (S2-4).
- **(LM) at h_F <= 0** bounds |W| and |c1| by the torsion, so smallness conditions of M126 type are automatic in the
  semidefinite case as well as the elliptic one.

## Important

1. **Do not mark [9ff16166] proved.** Supersede it by the split; the "equivalently" clause is unproved and with (N)
   would turn the open [L] into a proved fact.
2. **(T) at h_F = 0 now has a field payoff:** (D), the W != 0 half of the degenerate-axis gap (closed axes where
   nested tori are still possible). M146's brief writer (S2-1, running: one argument for invariant curves and
   surfaces) should keep h_F = 0 in scope, because the surface half at h_F = 0 is the open piece. X89 (threefolds,
   "every profile") and S2-9 (no non-stationary periodic real level-5 solution) bear on it as well.
3. [30ee138c]'s note "Not needed for (N)" should get the pointer to [D] (Relation to the graph, item 5).

## Next steps

1. Merge: the split above (graph merge of round 17).
2. Scope M146 (and any lane on (T) at h_F = 0) to include h_F = 0; the payoff is (D) and the real h_F = 0 part of
   (R5).
3. For the record writer: KNOWN_THEOREMS Sec. 3, "Not covered: degenerate axes", can now say: with W != 0, a closed
   axis is a circle with h_F > 0 unless h_F = 0 ([D], from (T) at h_F = 0); W = 0 is open.
4. No lane on [L]: it no longer serves (N), and its payoffs ([D] near the circle, Q8) are covered more cheaply by
   (T) at h_F = 0.
5. Ask the user whether the W = 0 closed-axis case should become a tracked open fact (open question 3).
