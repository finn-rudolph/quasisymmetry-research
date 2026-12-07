# M147 result: the composition (N) <= (T) at h_F != 0, as a short text

**Headline.** The composition holds and is now one readable text, `composition.tex` / `composition.pdf` (7 pages). No
gap was found in the ACCEPTED composition. The text is shorter than M142's nine steps in its inputs:
- it cites three graph facts, (T) at h_F != 0 [a282cf5c], [c398917b] at h_F != 0 and [8af2d63b];
- it cites the rows [64f35a61], [c0286807] with X88's field, and M126 Lemmas 4.1, 4.2 and Theorem 3(a);
- for Killing in the stronger form it adds M126 Lemma 6.1(ii).

The endgame needs no constant-curvature theorem, no Cor. 3.1 and no Lemma K. It is the pointwise identity
h_F = x' + |a|^2 - 2 omega tau/kappa^2, which follows from (L2) alone, plus the fact that a closed curve with constant
curvature and torsion has tau = 0. So the stronger form costs nothing:

**Theorem 1.** Assume (T) at h_F != 0. Let (B, u) be a real C^2 pair with items 1-3 of (N) along a closed curve, with
W != 0 at **one** point of Gamma and h_F != 0. Then Gamma is a circle with constant data, h_F > 0, and u is Killing.
(N) follows, because an elliptic axis has W != 0 and h_F < 0.

Evidence level: CLAIM, a proof by hand that I checked myself. Two exact checks back it:
- `check/endgame.py` (`check/endgame.txt`) checks the identity and V' = 0 symbolically.
- `brief/first_test.py` was rerun and passes: D and the rows are Laurent in t, c, d only, and the interface identities
  hold.

A sub-agent read the text critically: no error outside (C1)-(C7), eleven small fixes, all applied ("Internal
reading" below).

## 1. The text and its structure

`composition.tex`, Sections:
- 0: the setting, Theorem 1 (the stronger form) and Corollary 2 ((N)).
- 1: the cited results (C1)-(C7), each with its hypotheses.
- 2: the field step, Props. 3 and 5.
- 3: the chart and the Riccati identity, Lemmas 6 and 7.
- 4: the trichotomy, Prop. 8.
- 5: the endgame, Prop. 9.
- 6: the proof of Theorem 1.
- 7: remarks: where the hypotheses are used, what is not used, what is open.

Route changes against M142, with reasons:
- **The field step is proved, not cited.** M24 Lemma N (a), (b) take about ten lines. The key identity is
  W u = grad F x grad G **everywhere** on N. So u(W) = 0 everywhere, W is constant on Gamma, and W != 0 at one point
  of Gamma gives W != 0 on Gamma. Definiteness then gives W = -Hess psi(Z, Z) with Z = grad F x B. This is the
  identity of [9307579c].
- **Flow boxes on arcs replace the global chart (chi mod circulation, F, G).** The Taylor coefficients of h and w do
  not depend on the arc, by connectedness. This is M143 v1's and M144 v3's local form.
- **The trichotomy is on dim S in {0, 1, >= 2}.**
  - S is the Zariski closure of P(A) = (t, c, d, a, u, v, eta)(A) on an arc with Q != 0.
  - dim 0 is constant data.
  - dim 1 is an algebraic orbit; [c398917b] makes the data Killing.
  - dim >= 2 is excluded by (T) in its rows form.
  - There is no slope guard, no recovery, no separate "t constant" case and no direct use of [90f798f4]. (T) does not
    assume that t varies, and [c398917b] covers algebraic orbits of constant curvature.
- **Q = 0 on an arc uses [8af2d63b]** (real data, every sign of h_F, level 4, constant frame quotient), not
  [5c076437], which is elliptic-only and concludes "u Killing" rather than constant data.
- **The endgame** (Prop. 9) uses no cited result:
  - kappa and tau are analytic on Gamma (kappa > 0), so constant on an arc means constant on Gamma;
  - V = tau T + kappa m is constant, so tau L = V . (gamma(L) - gamma(0)) = 0;
  - Lemma 6 then gives h_F = x^2 + omega^2/kappa^4 > 0.
  - Lemma 6 is (L2) in three lines. Averaged over a closed axis it is the loop identity (LM) [4e61c220]; it is its
    pointwise form.

## 2. Decisions on the prunings

**(a) Is step s6 needed (the slope guard and the recovery [d5aef20e])?**
- **In the composition: no. Decided.**
  - D and the eight rows lie in C[t^+-1, c^+-1, d^+-1, a, u, v, eta] (brief first test, rerun).
  - So the kernel I of evaluation along the orbit is a prime ideal of that Laurent ring. It is D-stable and contains
    the rows. S = V(I) is exactly an S of (T)'s graph statement (Prop. 8, three bullets).
  - No rational map with other denominators is evaluated, so no guard is needed.
- **In (N)'s dependency set: [d5aef20e] and the one-slope theorem stay, through [a282cf5c].** From the node statements
  and their roots:
  - The one-slope theorem is used directly by the surface node [0e11e0c0]: X84 `algebraic_centre.md` l. 7, "The
    limiting field", excludes f = +-1, a constant metric slope, by X73's stationary-slope theorem.
  - [0e11e0c0]'s graph statement and X83's root (`tree.md` l. 5) are phrased with "Phi constant". [a282cf5c]'s
    statement passes from the rows to Phi through the one-slope theorem and [d5aef20e].
  - The C7 node [28d6e278] computes on V(G) with recovered profiles frozen (X78 `critical_psi.md` l. 15 and 27). Its
    referee rebuilt the critical rows from the raw rows only (X78 REVIEW l. 755-758).
  - The threefold half is otherwise stated on [bd5c8b3e], which is in rows form.
- **The question that remains (not re-refereed):** does every node of (T)'s tree at h_F != 0 hold for S given only
  in rows form, without evaluating Phi on S?
  - If yes, [d5aef20e] (and [7f4c1a9f], which only it uses) leave (N)'s closure. The one-slope theorem stays.
  - The passage rows => generic guard => Phi constant costs two lines (M142 REVIEW, "Proposed statement"), so nothing
    mathematical is at stake. It is bookkeeping.
  - Recommendation: keep [d5aef20e] in [a282cf5c]'s Uses and record why (graph change 5).

**(b) Is [c398917b] needed only at h_F != 0?**
- **For the text: yes. Decided.**
  - The composition applies [c398917b] at the field's own constants. These are h_F < 0 for (N) and h_F != 0 for
    Theorem 1. No dilation is used in the text.
  - X75 `alt1.md` l. 3 splits on the profile constant ("first suppose h_F != 0. Then X^2 = h_F != 0"). Its internal
    dilation keeps h_F != 0.
  - `alt1.md`, `alt2.md`, `alt3.md` and `arclength.md` contain no reference to `alt1_zero.md`, `alt1_half.md`,
    `alt1_rone.md` or M137 (grep).
  - In [c398917b]'s evidence the h_F != 0 exclusion is X75 REVIEW verdict 5. The h_F = 0 face exclusions are verdict
    6 (a)-(c) with M137.
  - So the h_F != 0 part rests on: `arclength.md` (alt. 2), `alt2.md`, `alt1.md` (the h_F != 0 part), `alt3.md`,
    [58f63063] and [90f798f4].
- **For the graph: no.** The h_F = 0 branch is needed for (D) at h_F = 0 (M144 REVIEW v5; the text's Sec. 7 shows
  that (T) at h_F = 0 plus this branch gives (D)).
- A probable extension, not checked: inside (T)'s surface node the "local Puiseux-end exclusions" of X75 are applied
  at (T)'s profile, so also only at h_F != 0.

**(c) Should X73's one-slope theorem become its own graph fact? Yes.**
- It is a level-4 theorem at every profile, with its own grade: X73 REVIEW v2, complex case ACCEPTED by the addendum
  of 2026-12-05.
- It has its own files: `one_slope.md`, `one_slope_certificate.py`, `review/os_indep.txt`, `review/late/os_faces.txt`.
- It is used in three places, two of them independent of the level-five recovery:
  - (T)'s surface node (X84 `algebraic_centre.md` l. 7);
  - the rows-to-Phi passage in [a282cf5c];
  - [d5aef20e]'s guard ("every moving orbit has a subarc in that set").
- Filed as evidence of [d5aef20e], it hides that [0e11e0c0] depends on it but not on the recovery.
- The composition itself no longer uses it.

## 3. The cited results, their hypotheses, and where the text checks them

| # | Result | Hypotheses as quoted | Checked in |
|---|---|---|---|
| C1 | M126 Lemmas 4.1, 4.2 (and the definition of level n) | QS germ (analytic pair (1) near a compact arc of a field line, W != 0 on it), b = 1 | Prop. 5(d) |
| C2 | M126 Theorem 3(a), (L2) | the same | Sec. 3, first lines; Lemma 7 |
| C3 | rows [64f35a61], [c0286807]; field of X88 Sec. 1 (in [bd5c8b3e]'s files, X88 REVIEW v7) | analytic data with independent bars, (L2), delta = K gb - Kb g = w_0/(2i) != 0, raw rows of levels 3-5, K Kb Q Qb != 0 | Lemma 7 |
| C4 | (T) at h_F != 0 [a282cf5c], rows form, unnormalized constants | complex profile values with w_0 h_F != 0; S irreducible, D-invariant, in t c d != 0, dim >= 2, eight rows in C(S), D != 0 on C(S) | Prop. 8, first bullet of the case list (and the three properties of I above it) |
| C5 | [c398917b], part at h_F != 0 | solution of levels <= 5 in the sense of [4033d044], real data, w_0 != 0, h_F != 0, algebraic orbit in the frame quotient (t, c, d, a, u, v, eta) | Prop. 8, second bullet |
| C6 | [8af2d63b] | real solution of levels <= 4 on an arc, w_0 != 0, Q = 0 identically; any h_F | Prop. 8, case Q = 0 |
| C7 | M126 Lemma 6.1(ii), only for Theorem 1(iii) | QS germ, b = 1, kappa, tau, Q~ constant on an arc | Sec. 6 |

## 4. Dependency set of (N), before and after

**M142** (`aaa52484` Uses, plus the text of the nine steps):
- graph facts: a282cf5c, 4e61c220, 7f4c1a9f, d5aef20e (with the one-slope theorem), c398917b (all h_F), 5c076437,
  8af2d63b, 90f798f4, 9a2c8571;
- other results: M24 Lemma N (a), (b); M126 (S1)-(S3) and the torsion note; Theorem 3 (a), (b); Lemmas 4.1, 4.2;
  Cor. 3.1; X53 v4 (for the constancy of W); the rows 64f35a61, c0286807.

**M147** (direct inputs of the text):
- graph facts: a282cf5c; c398917b at h_F != 0; 8af2d63b;
- tools: 64f35a61 (with M126 Lemmas 4.1, 4.2 and Theorem 3(a), M126 REVIEW v3-v4); c0286807; X88's field (Sec. 1,
  files of bd5c8b3e);
- for Theorem 1(iii) only: M126 Lemma 6.1(ii).

**What leaves (N)'s transitive closure:** 4e61c220, 9a2c8571 and 5c076437, the h_F = 0 branch of c398917b, M24 Lemma
N (reproved), M126 Thm 3(b) and Cor. 3.1.
- `check/closure.py` computes this over the graph's Uses, Assumes and Tools lists (`check/closure.txt`). The new
  closure has 23 facts; the old one has 26, not counting aaa52484 itself. Nothing is added.
- 4e61c220 is (LM); the text uses its pointwise form, derived from (L2).
- [d5aef20e], [7f4c1a9f] and [90f798f4] are no longer direct inputs, but they stay in the closure: through
  a282cf5c (Uses d5aef20e, 90f798f4; d5aef20e Uses 7f4c1a9f) and through c398917b (Uses 90f798f4, 58f63063).

## 5. Proposed graph changes (graph style)

1. **[aaa52484] (T) at h_F != 0 gives (N) (M142).** New evidence item:
   - Grade and text: [CLAIM | internally checked] "Self-contained text (M147 `composition.tex`): field step proved
     (Lemma N (a), (b) reproved; flow boxes on arcs); trichotomy dim S = 0 / 1 / >= 2 on the closure of the
     frame-quotient orbit, by [8af2d63b] (Q = 0), [c398917b] at h_F != 0 (dim 1) and [a282cf5c] in its rows form
     (dim >= 2), with no slope guard, no recovery and no case 't constant'; endgame from (L2) alone:
     h_F = (Re g/K)' + |g/K|^2 - 2 omega tau/kappa^2, and a closed curve with constant curvature and torsion has
     tau = 0, so h_F > 0."
   - Uses: [a282cf5c], [c398917b], [8af2d63b]. Tools: [64f35a61], [c0286807], [bd5c8b3e].
   - Files: `swarm/M147/composition.tex`, `swarm/M147/check/endgame.py`, `swarm/M147/brief/first_test.py`.
   - After a referee reading, replace the fact's Uses by this list. That drops [4e61c220], [7f4c1a9f], [d5aef20e],
     [5c076437], [90f798f4] and [9a2c8571] as direct inputs.
2. **New fact (the stronger form; M144's proposed [F], sharpened).**
   - Statement: "Closed QS vacuum axes with W not identically 0 and h_F != 0 are Killing circles. A real C^2 pair with
     items 1-3 of (N) along a closed curve Gamma, with W != 0 at one point of Gamma and h_F != 0, has W constant on
     Gamma, constant axis data, Gamma a circle, h_F > 0 and u Killing."
   - Status: proved as an implication from [a282cf5c].
   - Evidence: M144 REVIEW v3 (ACCEPTED, with W != 0 on Gamma); M147 Theorem 1 (CLAIM: hypothesis at one point, new
     endgame).
   - Uses: [a282cf5c], [c398917b], [8af2d63b]; M126 Lemma 6.1(ii).
3. **New fact: "A stationary metric slope forces constant data (X73 one-slope)".**
   - Statement: on the complexified chart K Kb Q Qb w_0 != 0, a solution through level four with g/K or gb/Kb
     constant has constant data in the frame quotient, at every choice of the profile constants.
   - Grade: exact | ACCEPTED (X73 REVIEW v2 and addendum 2026-12-05).
   - Files: `swarm/X73/one_slope.md`, `one_slope_certificate.py`, `review/os_indep.txt`, `review/late/os_faces.txt`.
   - Used by: [0e11e0c0] (X84 `algebraic_centre.md`, "The limiting field"), [d5aef20e], [a282cf5c].
   - Remove it from [d5aef20e]'s evidence, or leave there a pointer to the new fact.
4. **[c398917b] note.** "The part at h_F != 0 uses `arclength.md`, `alt2.md`, `alt1.md` (h_F != 0 part), `alt3.md`,
   [58f63063] and [90f798f4] (X75 REVIEW verdicts 2-5). The h_F = 0 faces (`alt1_zero.md`, `alt1_half.md`,
   `alt1_rone.md`, M137) are needed for (D), not for (N) (M147 result, pruning (b))."
5. **[a282cf5c] note.**
   - "The composition uses this rows form directly: D and the rows are Laurent in t, c, d, so the closure of an orbit
     on t c d != 0 satisfies them with no guard (M147)."
   - "[d5aef20e] and the one-slope theorem enter through [0e11e0c0] (X84 `algebraic_centre.md` l. 7), the
     Phi-phrased roots (X83 `tree.md` l. 5) and the recovered-profile computations of [28d6e278] (X78
     `critical_psi.md`)."
   - "Open bookkeeping question: do all nodes hold in rows form without evaluating Phi on S?"
6. **[9307579c] note.**
   - "For every pair with items 1-3 of (N), W u = grad F x grad G on the whole neighbourhood, so u(W) = 0 and W is
     constant on Gamma (no definiteness)."
   - "W = 0 at one axis point forces W = 0 on all of Gamma. 'The case W = 0' for a closed axis is W identically 0 on
     Gamma (M147 Prop. 3(b))."
7. **[2f15dd88] note.** "A readable top layer: M147 `composition.tex` (seven pages; inputs exactly (C1)-(C6))."

## 6. Corrections to M142, its review and the graph

The four corrections listed in M142 REVIEW are carried out in the text:
- W is constant by div u = 0 (Prop. 3(b));
- the flux sign (Sec. 0);
- real A and Im z > 0 (the remark after Lemma 6);
- thirteen constants plus w_0 (C3).

New:
1. **M142 step 7, case "t constant on S": unnecessary.** (T)'s rows form does not assume that t varies, and
   [c398917b] covers algebraic orbits of constant curvature. Not an error.
2. **M142 steps 7 and 9: [90f798f4] is not a direct input.** The stationary case gives constant data at once, and
   [c398917b] concludes "Killing", not only constant curvature.
3. **M142 step 9, [9a2c8571] and M126 Cor. 3.1 are more than the endgame needs.**
   - Constant data on an arc of a closed axis give tau = 0, by analyticity of kappa and tau and V = tau T + kappa m.
   - Then h_F = |g/K|^2 > 0 follows by the pointwise (LM).
   - This is sign-free and gives the stronger form directly. M144 v3 reached it with Lemma 6.1(ii), a global
     Killing extension and Lemma 6.1(i).
4. **M142 step 4, "Q is analytic on the closed axis".** Q depends on the Bishop frame, which has holonomy around a
   closed curve. The text uses one arc A_0: either Q = 0 on A_0, or Q != 0 on a subarc. (M142 REVIEW step 4 says
   only arcwise frames are needed.)
5. **M142 step 2, the global chart (chi mod circulation, degree one).** Not needed; flow boxes on arcs suffice.
6. **[aaa52484] Uses [4e61c220].** The composition does not use the loop identities. (L2) belongs to [64f35a61]'s
   footing (M126 REVIEW v3).
7. **M144 REVIEW v3, "the normalised h_F is complex after the dilation ... so the positive physical h_F is covered
   too".** Correct but unnecessary. (T) is stated at unnormalized complex constants, so the field's own h_F of
   either sign is directly in its scope.
8. **The stronger form's hypothesis W != 0 on Gamma can be weakened to W != 0 at one point** (Prop. 3(b)). M143 and
   M144 state it with W != 0 on Gamma.

## 7. What this says about the structure (heuristic)

- (N) has a short top layer:
  - a field step that is pure vector calculus;
  - a trichotomy on the dimension of an orbit closure, where all the depth sits in (T) and [c398917b];
  - a one-line closure argument.
- **Definiteness enters twice, and only as signs:** W != 0 and h_F < 0.
- **Closedness enters once:** tau = 0, through V = tau T + kappa m.
- The real content is the local rigidity theorem [38754102]: real solutions of levels <= 5 at h_F != 0 have constant
  data. Its proof is Prop. 8.
- The endgame identity is the pointwise form of (LM). Its sign at tau = 0, x' = 0 is what makes closed axes circles
  with h_F > 0. That is why the parabolic case h_F = 0 needs its own (T).
- If the text is right, a counterexample to (N) can only live in an error in (C1)-(C6): the hierarchy and (L2), the
  rows and the field, (T)'s case tree, [c398917b] at h_F != 0, or [8af2d63b].

## 8. What failed, what is open

- Nothing failed.
- Pruning (a) inside (T) is not decided (Sec. 2). That is a bookkeeping question, not a mathematical gap.
- Open for closed axes (Theorem 1, Sec. 7):
  - W identically 0 on Gamma;
  - W != 0 with h_F = 0, which is (D). (D) follows from (T) at h_F = 0 [30ee138c] with the h_F = 0 branch of
    [c398917b].
- No cluster requests and no unfinished runs.

## 9. Ideas not pursued

- **Decide pruning (a) fully** (about 2 h, reading). For each node of (T) at h_F != 0 ([bd5c8b3e], [0e11e0c0],
  [5d4db2d5], [28d6e278], [669e3fa2], [5e09f856], [935284c5]), list whether its proof uses Phi on S or only rows.
  The X78 C7 files are the likely exception.
- **Formalization (S2-6).** The text's Secs. 0 and 2-6 need only:
  - vector calculus on R^3, analytic ODE facts and the Frenet equations;
  - the algebra of a prime ideal in a Laurent ring with a derivation.
  - All depth is in (C1)-(C6). A Lean formalization of the top layer with (C1)-(C6) as axioms looks small, about
    500-1000 lines.
- **An h_F = 0 version of the text.** Everything goes through except (T) at h_F = 0. Writing it would make (D) <= (T)
  at h_F = 0 a referee-checkable implication (M144 v5 is accepted in outline).

## Internal reading

A general-purpose sub-agent read `composition.tex` critically, with (C1)-(C7) as black boxes. It found no
mathematical error outside (C1)-(C7) and re-derived the signs and identities by hand and with sympy. It listed eleven
imprecisions or one-sentence gaps, all now fixed in the text. Examples: U chosen inside {W != 0}; grad F = 2 T'
rather than 2 kappa n before kappa > 0 is known; the barred (L2) for real data; the definition of "algebraic orbit"
in (C5); the Nullstellensatz for I(S) = I. The list is in `NOTES.md`, "Internal reading". This is an internal check,
not an independent one.
