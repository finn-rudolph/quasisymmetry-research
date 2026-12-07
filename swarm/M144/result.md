Last updated 2026-12-06 21:28 by Q2, checking agent of round 17 (Claude Opus 5.5); moved here as lane M144's result.md
by the orchestrator (the user's decision).

# Q2: the status of [9ff16166], (N) near the circle without a tube bound

## Verdict

1. **(N) gives the field form, and the Killing clause holds at h_F != 0 without any of Theorem 13's bounds.**
   - **(a)** Theorem 13(a) [bebcf961] without the tube bound is a special case of (N) [2f15dd88]. No pair as in (N)
     exists, for every N, every delta and every norm, for C^2 pairs as in (N). ACCEPTED (exact, through (N)).
   - **(b) at h_F != 0.** Theorem 13(b) holds for every closed axis with W != 0 and h_F != 0: u is Killing. No
     closeness to a circle, tube bound or logarithmic condition is needed. The proof composes [38754102] (real
     (R5) at h_F != 0), M142's steps 1-3 with W != 0 assumed instead of derived, and M126 Lemma 6.1(ii).
     ACCEPTED (exact). This is my own composition; every link is ACCEPTED in its review.
   - **(b) at h_F = 0.** Here the conclusion "u Killing" is impossible: a Killing pair about a circle with W != 0
     has h_F = 4|Q~|^2 > 0. So (b) says that no such pair exists.
     - With the tube bound, this is Theorem 13 itself, because (LM) makes the logarithmic condition automatic at
       h_F <= 0. Accepted in outline (Theorem 13's footing).
     - Without the tube bound it is **open**, the only part of the field form still open. It would follow from
       real (R5) at h_F = 0, that is, from (T) at h_F = 0 [30ee138c] through M142's steps 4-8.
   - **Theorem 13(b) without its logarithmic condition** (tube bound kept) is therefore proved: at h_F != 0 by the
     composition, at h_F = 0 by Theorem 13. The possible resonance at nu = +-kappa^2/W blocks none of the
     statements in [9ff16166].
2. **The stated equivalence is not a theorem. As graph text it is rejected.**
   - One direction holds. The level-<=4 form without the multipole bound implies the field form: (a), and (b) with
     |W| + |c1| <= delta in place of the logarithmic condition. If the multipole bound is kept, the implication
     covers only pairs with bounded sextupole and octupole.
   - The converse has no proof and no mechanism. A level-<=4 solution need not be the jet of a field, not even to
     level 5 (P* [42a45e8c]). Also, the level-<=4 form covers every sign of h_F, while field form (a) covers only
     h_F < 0.
   - The field form is now proved, so the equivalence holds if and only if the level-<=4 form holds, and that form
     is open.
   - The word "equivalently" comes from M126 REVIEW open question 3. It described M126's route (tube bound, then
     analyticity, then a frequency bound), not a logical equivalence.
3. **Proposed change.**
   - Mark [9ff16166] superseded.
   - Replace it by (F), proved: the field form, (a) together with (b) at h_F != 0.
   - Add (L), open: the level-<=4 form, as a part of Q8 [4b1dee36] next to Theorem 12.
   - Optionally add (D), open: no closed axis with W != 0 and h_F = 0. This is the home for the remainder of (b).
   - Statements, edges and pointer edits are in the last section.

## What I read

- The facts:
  - [9ff16166], [2f15dd88], [bebcf961], [0b48df7e], [42a45e8c], [aaa52484], [a282cf5c], [38754102];
  - [30ee138c], [9307579c], [8af2d63b], [90f798f4], [4e61c220], [4033d044], [79ea58dd];
  - the seven facts that reference [9ff16166].
- From M126:
  - `swarm/M126/BRIEF.md`;
  - `swarm/M126/lane/result.md`: Lemma 6.1 (l. 521-550), Theorem 11 with Corollaries 11.1 and 11.2
    (l. 2284-2310), Theorems 12-13 with their proofs and remarks (l. 2364-2516), "What this says" 6, and Sec. 8.2;
  - `swarm/M126/REVIEW.md`: verdicts 6, 7 and 17-22, open questions, Important, Next steps.
- From M142: `swarm/M142/REVIEW.md`, in full.
- From the rounds: `rounds/R16/RESULTS_REVIEW.md` (Sec. 4), `statements/KNOWN_THEOREMS.md` Sec. 3 and
  `rounds/R17/LANES.md`.
- No computation was needed. The inequalities below were checked by hand.

## The forms

The theorems below are M126's and the facts are those of the graph. Notation: d = ||dev||_H8 with
dev = (kappa - <kappa>, tau), c1 = <Re(g/K)>, omega0 = W|_Gamma/4, and |B| = 1 on Gamma.

- **(F_a)**: Theorem 13(a) without the tube bound. For N >= 1 there is delta > 0 such that no pair as in (N) with
  an axis of length 2 pi N has ||kappa - 1||_H8 + ||tau||_H8 <= delta.
- **(F_b)**: Theorem 13(b) without the tube bound. Take a pair satisfying items 1-3 of (N) (not necessarily
  elliptic) near a closed Gamma, with W != 0 on Gamma, the closeness above and
  (|W| + |c1|)(1 + log 1/d) <= delta. Then u is Killing.
  - **(F_b')**: (F_b) without the logarithmic condition.
- **(L_M)**: Theorem 12 without the frequency hypothesis ||dev||_H9 <= Lambda ||dev||_H8, with the bound M on the
  sextupole and octupole kept.
- **(L_oo)**: (L_M) without the bound M.

[9ff16166] states (F_a) and calls it equivalent to "(L), unbounded sextupole or octupole", which reads most
naturally as (L_oo). Its last sentence adds (F_b'), with or without the tube bound. (L_M) and (L_oo) are treated
separately below.

## Verdicts

1. **The hypotheses: Theorem 13's pairs are pairs of (N). ACCEPTED.**
   - **Regularity.** Theorem 13's "pair satisfying 1-2" is the brief's pair of C^2 fields (`swarm/M126/BRIEF.md`).
     (N) [2f15dd88] is stated and proved for C^2 pairs (M142 Link 1). X53 v4 extends it to a C^1 witness with
     definiteness at one point.
   - **Closed axis.**
     - A closed integral curve of B != 0 is an embedded periodic orbit, and an axis of "length 2 pi N" traversed
       several times has the same image (M142 Link 1).
     - The normalisation |B| = 1 comes from (B, u) -> (B/b, b u) (M142 step 2).
     - W != 0 on Gamma is automatic for pairs as in (N) [9307579c].
     - Theorem 13 assumes nothing about the region where u exists. The same holds in (N), where the pair lives on
       some neighbourhood of Gamma.
   - **Ellipticity.** Theorem 13(a) concludes "not elliptic", which is (N)'s conclusion. Its ellipticity is the
     definite normal Hessian along Gamma, as in (N).

2. **(F_a) follows from (N). ACCEPTED (exact, through (N)).**
   - (N) asserts that no pair exists, so (F_a) holds for every N and delta, and with no bound on multipoles or
     frequencies.
   - There is no circularity. The proof of (N) is M142's steps 1-9 with (T) at h_F != 0. It works on arcs, and
     closedness enters in step 9 (and in the tube coordinates of step 2). It does not use [bebcf961], [0b48df7e]
     or [9ff16166]. I checked the uses of [aaa52484] and [38754102] and the text of M142 REVIEW.
   - Level: exact, the level of (N).

3. **(F_b') at h_F != 0 holds for every closed axis with W != 0. ACCEPTED (exact).**
   - The setting: a real C^2 pair with items 1-3 of (N), no ellipticity assumed, W != 0 on the closed Gamma, and
     h_F != 0.
   - The composition is a referee's own; each link is ACCEPTED in its review.
     1. **M142 step 1, with W != 0 assumed.**
        - L_u(B.dx) = d(u.B) = 0 and [u, B] = 0 give u(F) = u(G) = u(H) = 0.
        - With u.B = 1 this gives W u = grad F x grad G, so u is analytic, and div u = 0 gives u(W) = 0.
        - In M142, definiteness is used only to produce W != 0: "W = dG(Z) != 0 by definiteness".
     2. **M142 step 2.** There are product coordinates (chi, F, G) (the determinant is W), and H = h(F, G),
        W = w(F, G) with h, w analytic and h_F real. Definiteness is used only for the sign: "Thus h_F < 0".
     3. **M142 step 3.** The levels of every order hold on every arc, with real data: Kb = conj(K),
        gb = conj(g), Qb = conj(Q), and thirteen real constants.
     4. **[38754102]** (exact, ACCEPTED, M142 REVIEW "Errors, grades and implications").
        - Every real solution of levels <= 5 with W != 0 and h_F != 0 is Killing: kappa, tau and the Frenet
          quadrupole c = Q Kb/K are constant on an arc.
        - Arcs with Q = 0 are covered at every sign of h_F by [8af2d63b].
        - The dilation issue of Link 4 is covered because (T) holds at every complex h_F != 0.
     5. **M126 Lemma 6.1(ii)** (ACCEPTED, M126 REVIEW verdict 7). Constant kappa, tau and Q~ on an arc make u a
        Killing field. By analyticity it is Killing on the connected tube.
     6. **The closed axis.** A Euclidean Killing field with a closed orbit of positive length generates rotations,
        and the orbit is a circle about the rotation axis. Since [u, B] = 0, B is invariant under these rotations.
   - Not used: closeness to the circle, N, the tube bound, the multipole bounds and the logarithmic condition. Steps
     1-5 on an arc also give a local form: a real QS vacuum germ along an arc with W != 0 and h_F != 0 has u
     Killing, a screw motion.
   - Consistency check (Lemma 6.1(i)): Killing germs have h_F = 4|Q~|^2 - tau0^2 and
     w0 = 4 kappa0^2 (tau0 + 2 Im Q~). On a circle tau0 = 0, so W != 0 forces Q~ != 0 and h_F = 4|Q~|^2 > 0.
     Hence the Killing pairs about circles that the composition produces all have h_F > 0. The case h_F < 0
     contains no pair at all, which is (N) again.

4. **(F_b') at h_F = 0, with the tube bound, is M126 Theorem 13 itself. Accepted in outline.**
   - From (LM) [4e61c220], h_F = c1^2 + <rho^2> + omega0^2 <kappa^-4> - 2 omega0 <tau kappa^-2>. At h_F <= 0 this
     gives the following.
     - omega0^2 <kappa^-4> <= 2 |omega0| sup|tau| <kappa^-2>. Hence
       |W| = 4|omega0| <= 8 sup|tau| <kappa^-2>/<kappa^-4> <= 8 sup|tau| sup kappa^2, using
       <kappa^-2>^2 <= <kappa^-4>.
     - c1^2 <= 2 |omega0| sup|tau| <kappa^-2> <= 4 sup|tau|^2.
     - These are Corollary 11.1's bounds, with "<=" in place of "<".
   - With sup|tau| <= C ||tau||_H8 <= C d this gives (|W| + |c1|)(1 + log 1/d) <= C d (1 + log 1/d). That is below
     delta once the closeness delta' is small, so Theorem 13(b) applies.
   - Theorem 13(b) then makes Gamma a circle with constant data. But a planar closed axis with W != 0 has h_F > 0 by
     (LM) with tau = 0, a contradiction.
   - So in Theorem 13's class (tube bound, H^8-close to the circle) every pair has h_F > 0. This is Theorem 13(a)
     with "h_F > 0" in place of "not elliptic". Together with verdict 3, (F_b') holds with the tube bound kept.
   - The grade is limited by Theorem 13 (accepted in outline, M126 REVIEW verdict 22). The (LM) step is ACCEPTED
     (by hand, above).

5. **(F_b) and (F_b') at h_F = 0 without the tube bound: open. No grade.**
   - By verdict 3, the open statement is: no real pair along a closed axis that is H^8-close to a circle, with
     W != 0 and h_F = 0. By verdict 4 the logarithmic condition is automatic there.
   - It would follow from real (R5) at h_F = 0, which [38754102] leaves out. M142's steps 4-8 at h_F = 0 would need
     two things:
     - (T) at h_F = 0 [30ee138c] in step 8;
     - the step 4-7 inputs at h_F = 0: [8af2d63b] states every sign; I did not check [c398917b], [90f798f4] and
       [d5aef20e] at h_F = 0.
   - This is a remark, not a verdict.

6. **The level-<=4 form implies the field form. ACCEPTED (by hand; moot now).**
   - The data of a pair as in (N) satisfy levels <= 4 with real constants (M142 step 3).
   - ||kappa - 1||_H8 + ||tau||_H8 <= delta' gives |<kappa> - 1| <= C delta' and d <= C delta'.
   - W != 0 by [9307579c], and |W|, |c1| <= C d by the bounds of verdict 4.
   - Then (L_oo) makes Gamma a circle, which has h_F > 0: this gives (F_a). With Lemma 6.1(ii) it also gives (F_b)
     with |W| + |c1| <= delta in place of the logarithmic condition.
   - From (L_M) the same follows only for pairs with sup|C|, sup|O| <= M along the axis. This is Theorem 12's
     "Consequently" clause and step (4) of Theorem 13's proof.

7. **The "equivalently" of [9ff16166] is not proved. Rejected as a statement of the graph.**
   - **The field form does not imply (L).** (F) constrains only the level-<=4 data of real fields, while (L)
     concerns every solution of the truncated system.
     - A level-<=4 solution need not extend: P* [42a45e8c] (exact, ACCEPTED) is a real level-<=4 solution that
       satisfies level 5 for no value of the new constants.
     - P* is a helix with a pole of Re(g/K), not a closed curve near the circle. So it does not refute (L). It
       shows that the passage from fields to level-<=4 solutions has no converse.
     - (F_a) also speaks only about h_F < 0, while (L) covers every sign of h_F.
   - **Logical status.** (F) is proved (verdicts 2 and 3, and (N)), so "(F) <=> (L)" is now the same statement as
     (L). Keeping it would record the open (L) as proved.
   - **Origin.**
     - M126 REVIEW open question 3 reads "Theorem 13 without the tube bound. Equivalently, Theorem 12 without the
       frequency bound".
     - M126's Remark (1) after Theorem 13 (l. 2504-2506) says that the tube enters only through the multipole
       bounds and analyticity, and these supply Theorem 12's hypotheses.
     - On M126's route, then, the two questions are the same obstacle. That remark about the route is correct, but
       it is not an equivalence of the statements.
     - (N) was proved by another route, M142's level-5 orbit closures, which never passes through Theorem 12.

## Proposed graph change

1. **[9ff16166]**
   - Set status superseded. The statement is frozen.
   - Replace its first note by: "Split by Q2, round 17 (`swarm/M144/result.md`). The field form is
     proved: [F]. The level-<=4 form is open: [L]. The equivalence was a remark about M126's route (verdict 7)."
   - Move the X59 note to [L].

2. **New fact (F)**
   - Header fields:
     - status = "proved"; kind = "side result"; group = "(N)"; tags = ["N", "vacuum", "near-axis"];
     - supersedes = ["9ff16166|(N) near the circle without a tube bound (thin tubes; M126 open question 3)"];
     - no part_of, because (b) concerns non-elliptic pairs and is not part of (N).
   - Title: "Field form of M126 Theorem 13 without the tube bound: no elliptic axis; Killing at h_F != 0".
   - Statement:
     > (a) No pair as in [[2f15dd88]] exists. In particular [[bebcf961]] holds without its tube hypothesis, for every
     > N and delta. (b) Let (B, u) be a real C^2 pair near a closed curve Gamma with curl B = 0, div B = 0, div u = 0,
     > [u, B] = 0, u.B = 1, B != 0 tangent to Gamma and u || B on Gamma, with W != 0 on Gamma and h_F != 0. Then u
     > is a Killing field: Gamma is a circle and the pair is invariant under the rotations about its axis. Neither
     > closeness to a circle, nor a bound on B on a tube, nor Theorem 13(b)'s logarithmic condition is assumed.
   - Evidence:
     - level = "exact"; grade = "ACCEPTED";
     - verdict quoted from verdicts 2 and 3; verdict_refs =
       ["swarm/M144/result.md#2", "swarm/M144/result.md#3"];
     - depends_on = 2f15dd88, 38754102 and aaa52484 (its steps 1-3 are used);
     - files = `swarm/M126/lane/result.md` (Lemma 6.1, l. 521-550) and `swarm/M142/REVIEW.md` (steps 1-3);
     - the note says it is a referee's own composition of ACCEPTED links. See the grade question in R16
       RESULTS_REVIEW Sec. 4 on [df5cb0e8]: the merge may enter grade none with this note instead.
   - Notes:
     - The local form: an arc with W != 0 and h_F != 0 gives a screw motion (verdict 3).
     - h_F = 0 has no Killing pair about a circle with W != 0, so (b) there means "no pair".
       - With the tube bound and H^8-closeness, Theorem 13 (accepted in outline) excludes it, because the
         logarithmic condition is automatic at h_F <= 0 (verdict 4). So Theorem 13(b) holds without its
         logarithmic condition.
       - Without the tube bound it is open: [D] if added, else [30ee138c] (verdict 5).

3. **New fact (L)**
   - Header fields: status = "open"; kind = "open question"; group = "(N)";
     part_of = "4b1dee36|Q8. Near-axis closed non-planar curves at third order"; supersedes = [9ff16166] as in (F).
   - Title: "Circle isolated among level-<=4 solutions without a frequency bound (M126 open question 3)".
   - Statement:
     > For N >= 1 and M > 0, is there delta > 0 such that every solution of levels <= 4 of the vacuum near-axis
     > hierarchy along a closed curve of length 2 pi N with |<kappa> - 1| <= delta, ||dev||_H8 <= delta,
     > 0 < |W|_Gamma| <= delta, |<Re(g/K)>| <= delta, and sextupole and octupole bounded by M, is a circle with
     > constant data K, g, Q (dev = (kappa - <kappa>, tau))? This is [[0b48df7e]] without its frequency hypothesis
     > ||dev||_H9 <= Lambda ||dev||_H8. Stronger form: the same without the bound M, with delta depending on N only.
   - Missing: the text of [9ff16166]'s missing field, plus: "Without the frequency bound the normalised deformations
     may converge weakly to zero (M126 result, Remark (2) after Theorem 12)."
   - Notes:
     - (L) is not needed for (N), and neither (N) nor [F] implies it: level-<=4 solutions need not be jets of fields
       (P* [42a45e8c]).
     - The stronger form would have given [F](a) by M126's route (Q2 verdict 6).
     - Move the X59 note here: the C^k-close case with bounded M through the derivative estimate of [6fe77f98]
       (X59 REVIEW open question 5), and [9b6d2132].

4. **Optional new fact (D)**
   - Header fields: status = "open"; kind = "open question"; group = "(N)".
   - Title: "No closed QS vacuum axis with W != 0 and h_F = 0".
   - Statement:
     > Is there no real C^2 pair (B, u) near a closed curve Gamma with curl B = 0, div B = 0, div u = 0, [u, B] = 0,
     > u.B = 1, B != 0 tangent to Gamma, u || B on Gamma, W != 0 on Gamma and h_F = 0?
   - Notes:
     - Near the circle, with the tube bound: excluded by Theorem 13 (verdict 4, in outline).
     - It would follow from real (R5) at h_F = 0, which [38754102] leaves out, through (T) at h_F = 0 [30ee138c]
       (verdict 5).
     - It is the W != 0 half of "degenerate axes (semidefinite Hessian)", which `statements/KNOWN_THEOREMS.md`
       Sec. 3 lists as not covered by (N).
   - Without (D), the same text goes into [F]'s note.

5. **Pointer edits** (text only; no status changes):
   - **[2f15dd88]**: replace the note "Near the circle without a tube bound: [9ff16166, open]" by [F] and [L].
   - **[bebcf961]**:
     - replace "Open: thin tubes ... [9ff16166]" by "Without the tube bound: [F]";
     - add to the note on (b): "the logarithmic condition is automatic at h_F <= 0 (LM) and unneeded at
       h_F != 0 (Q2 verdicts 3-4)".
   - **[0b48df7e]**: point the "Open: without the frequency hypothesis ..." note to [L].
   - **[6fe77f98]**: point "the transfer to small W != 0" to [L].
   - **[4b1dee36]**: "without these bounds" points to [L] for level <= 4. For fields it is settled: [F].
   - **[3a5d9eb7]** and **[f9b10ec8]**: for QS pairs with an elliptic closed axis, thin tubes are settled ([F],
     (N)). What stays open there is (W) and fields without an axis.

## Outside the task

- **(T) at h_F = 0 has a second payoff.** Through (D), (T) at h_F = 0 [30ee138c] would close the W != 0 part of
  the degenerate-axis gap in KNOWN_THEOREMS Sec. 3. These are vacuum QS fields with nested tori around an axis
  where the Hessian is semidefinite, for instance h_F = h_FF = 0 with h_FFF of the right sign. X89 (N = 0
  uniformly, candidate 1) would give the threefold half at h_F = 0, which leaves the surfaces of [30ee138c].
- **[f9b10ec8]** (a C^k neighbourhood of c grad(phi) free of non-symmetric QS vacuum fields with nested tori) may
  now reduce to degenerate axes and (W) by (N). I have not checked this.
- **Rule question.** A referee's own composition gets grade none under the graph README but ACCEPTED in practice
  ([38754102] and [df5cb0e8]). This review's verdict 3 is another case, so the user's answer to R16's question
  decides its grade in the graph.
