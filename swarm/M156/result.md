# M156 result: the composition (N) <= (T) for C^6 fields, without analyticity

**Headline.**
- (N) holds for pairs with B in C^6 and u in C^1, and with definiteness at a single point of the axis. Like
  M147's, the top layer assumes (T) at h_F != 0 and the other cited inputs.
- The top layer uses no analyticity. It uses no analytic continuation, no analytic ODE theory and no tube primitive
  psi.
- **k = 6.** The level-five rows set it: they contain h_FFFF and the fibre-degree-4 part of H - h(F, G). For B in C^k,
  H and h are only C^(k-2).
- All lower jets are free. On an arc with Q != 0 the orbit solves P' = D(P), so it is C^infinity (a bootstrap).
- (N) for C^2 fields, as stated in the graph, needs one cited regularity input on top: Weyl's lemma.
- M153 had guessed k of about 8-10, and the brief writer 6 or 7.

Text: `swarm/M156/composition.tex` (10 pages). `composition.pdf` is a build product of the tracked `.tex`
(`latexmk -pdf composition.tex`: only hyperref's cosmetic duplicate-destination warning from `\tag{L2}`, as in M147); `*.pdf` is gitignored.

## Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | Theorem 1 (k = 6): a C^6 pair along a closed curve with W(p) != 0 at one point has W = w_0 != 0 on Gamma. If h_F != 0, the frame quotient (t, a, c) is constant on all of Gamma, Gamma is a circle, and h_F > 0. Corollary 2: (N) for C^6 pairs, elliptic at one point. Corollary 3: (N) for C^2 (indeed C^1) pairs via Weyl's lemma. | proof, internally checked. A critical read by a sub-agent re-derived every step by hand and found no substantive error; its 7 small gaps are fixed in the text. An implication from (C1)-(C6) in their C^6 form | `composition.tex` |
| 2 | k = 6: the raw identities of levels <= 3, 4, 5 are classical exactly from k = 4, 5, 6. The binding entry is q_4''' in R_4 (q_4 in C^(k-3)), together with the floor m + 2 from H, h in C^(k-2); q_5' needs only k >= 5. | exact symbolic count (copy of M145's engine), internally checked | `count/jet_count.py`, `count/jet_count.txt` (53 s) |
| 3 | The bootstrap (Lemma 10): on an arc with Q != 0, (L2), C3 and W_11 give P in C^1 with P' = D(P). So P, K, g and Q are C^infinity, and all 13 rows are classical. At Q = 0 on an arc, (L2) is linear. | proof (a few lines), internally checked | `composition.tex` §4 |
| 4 | psi-free ellipticity. beta_p(v, w) = <D_v(B x u)(p), w> is symmetric because alpha = (B x u).dx is closed. G = alpha(Z) gives W(p) = -beta_p(Z_p, Z_p). In the flow box, symmetry gives h_G(1, 0) = 0, and beta_p = (h_F dF^2 - dG^2)/w_0. | proof, internally checked | `composition.tex` Props. 6, 8 |
| 5 | M153's (a) and (b) are written into the text: the maximal subarc ideal, and ODE uniqueness at the zero P* of D. Together they give constancy on the whole axis and remove M147's subarc bookkeeping. | proof; M153 REVIEW verdict 6 accepted the outline | `composition.tex` Prop. 11 |

### Derivative orders (from `count/jet_count.txt`)

- **The raw identities, with q_j free functions** (the classical reading; q_j in C^(k+1-j)). The highest
  s-derivatives of (q_2 = Q, q_3, q_4, q_5) are:
  - R_2: 3, 1. S_1: 2, 0.
  - R_3: 3, 3, 1. S_2: 2, 2, 0.
  - R_4: 3, 3, 3, 1. S_3: 3, 2, 2, 0.
  - So k = 4, 5, 6 for levels <= 3, 4, 5. Laplace at fibre degrees <= 3 needs k <= 4.
- **The solved multipoles.** c_3*, c_4*, c_5* have highest Q-derivatives 2, 4, 6, both before and after cancellation.
- **Rows, Q-order after cancellation, then before cancellation:**
  - C3: 2, 2. W11: 3, 3.
  - H03: 4, 5. H12: 4, 4. H21: 4, 4. H30: 4, 5.
  - W12: 5, 5. W21: 5, 5. H22: 5, 5.
  - H13: 6, 6. H31: 6, 6. H04: 6, 7. H40: 6, 7.
  - The after-cancellation column matches `brief/jet_orders.txt`.
- **Read classically without the bootstrap,** H13 and H31 would need B in C^7, and H04 and H40 B in C^8. The brief's
  "k = 7 classically" counted only after cancellation. The bootstrap, or the genuine rows plus M145's Corollary, makes
  this moot at k = 6.

## The C^6 interface of each input

"Restated" inputs are labelled in the text. Each is a reading of the source at finite regularity, internally
checked by this lane.

- **(C1) Jets** (M126 L. 4.1-4.2 = M145 (8), (10), (12); ACCEPTED). New claim (finite-regularity reading). In a C^6
  flow box:
  - c_n = c_n* holds on the whole arc for n = 3, 4, and for n = 5 on subarcs where Q is C^6.
  - Only fibre-part identities of degree <= 3 are used. Lemma 5(d) makes them classical. The solve divides by
    Kb^2 pointwise.
- **(C2) Level 2** (M126 Thm 3(a) = M145 (11); ACCEPTED). Same reading. It uses F_1, G_1, H_1, W_0 only, hence K', g'.
- **(C3)(i) The rows** (M145 Theorem (H); ACCEPTED, exact). New claim. In a C^6 flow box:
  - C3 and W_11 hold on the whole arc.
  - All 13 rows hold on every subarc where K and Q are C^infinity. There all c_j and P_j are smooth, so M145's
    induction is verbatim.
  - Only Q-jets of order <= 6 (7 before cancellation) enter.
- **(C3)(ii) The chart** (X88 §1; exact). Literally what X88 does, read with K, g in C^1 and Q in C^3. It is algebra on
  jets plus the chain rule.
- **(C4) (T) at h_F != 0.** Algebraic and unchanged. The ideal form is noted, but the text uses the variety form, with
  the Nullstellensatz once.
- **(C5) [c398917b]** at h_F != 0. The source's statement, read for C^infinity data on an interval; the reading is
  internally checked.
  - X75 and X73's pole table work at places of C(S), S the orbit closure. The arclength lemma's holomorphic expansions
    are at a place of the complex curve.
  - The constant-curvature theorem [90f798f4] argues in C(S): "x moves" means x not in C, and "a subarc where u != 0"
    means u != 0 in C(S).
  - The helical branch (X73's u = c - d = 0 in C(S)) uses M132's helical mixed-cubic identity. It is polynomial in x
    (the critical reader found its x^7 coefficient 5760 in M132 REVIEW's addendum), hence algebraic too.
  - Reality enters through K Kb not identically 0 (automatic on M) and through the reality of the profile constants
    and of omega (X75 `alt3.md`); all hold for the field's own data (Prop. 8(d)).
  - **No use of analyticity of the real data was found.**
- **(C6) [8af2d63b].** The source's statement, read for C^infinity data, with the conclusion on the whole arc.
  - X73's "k moves": if k'(s_1) != 0, then on a subarc with k' != 0 the orbit (k, r) is an infinite subset of one
    irreducible component of the conic, and Bezout applies.
  - So k' = 0 on the whole arc. No analyticity is used.
- **(C7)** M126 L. 6.1(ii): it has no C^k form, since it determines chi from all of its multipoles. It is used only for
  the Killing remark, for analytic pairs.

## Analyticity uses removed, and kept

Removed: M147 l. 42-56, 85, 112, 172-179, 190-191, 198-205, 221, 240-250, 285, 308-312, 347-349, 365-370. Each is
listed with its replacement in `composition.tex` §8.

Kept: M147's Theorem 1(iii), now Remark 4, "u is Killing" for analytic pairs ((C7) and the continuation of the
strain). Corollary 3 cites Weyl's lemma. Neither is used by Corollary 2.

## Corrections

**To M147 `composition.tex`:**
1. **l. 110-112.** The level-4/5 rows [c0286807] are graded ACCEPTED (exact) by M145 REVIEW, verdicts 1-2, through M145's
   Theorem (H) with two engines; the graph entry reads "no referee grade" until round 17's merge. At the time of M147 they had no referee grade.
2. **§7, [38754102].** M147's proof gives constant data on a subarc, and on the whole arc only for analytic data.
   The present Steps 1-3, run on an arc in place of Gamma, give the whole arc without analyticity.
3. **Definiteness at one point and a C^1 witness** suffice: Corollaries 2 and 3. kappa > 0 on all of Gamma comes from
   the u-flow and closedness.

**To M153 (scoping Sec. 5 item 4):**
- k is 6, not about 8-10.
- Step (b)'s closedness uses |Q| = |c|, which holds for real data. The text spells this out.
- Step (a)'s case trdeg >= 1 needs D != 0 on Frac(Lambda/I_J). It follows because P is then not constant, which the
  text shows.
- Nothing in (a) or (b) was wrong.

**To the brief:**
- "k = 7 classically" holds only after cancellation. Before cancellation H04 and H40 need k = 8.
- The regularity chain it gives (gamma in C^(k+1), ..., h, w in C^(k-2)) is confirmed.

## Proposed graph text

**[2f15dd88] (N), new evidence item.** Level: exact through its inputs. Grade: none yet (internally checked;
needs a referee).
- Verdict:
  - "M156 `composition.tex`: (N) for pairs with B in C^6 and u in C^1, definiteness at one point. The top layer has no
    analyticity, no analytic continuation and no tube primitive.
  - Inputs (C1)-(C6) restated with a C^6 interface; k = 6 is set by h_FFFF and the fibre-degree-4 part of H - h(F,G)
    (`count/jet_count.txt`).
  - The C^2 statement follows by Weyl's lemma, the only regularity input."
- depends_on: as M147's item ([a282cf5c], [c398917b], [8af2d63b], [64f35a61], [c0286807]).
- Files: `swarm/M156/composition.tex`, `swarm/M156/count/jet_count.py`, `swarm/M156/count/jet_count.txt`.

**[aaa52484], note.**
- "The composition holds for C^6 pairs without analyticity (M156). Definiteness at one point and a C^1 witness are
  proved in the text (Prop. 6(c), Cor. 2). This replaces the X53 v4 reference for that extension once refereed."

**[38754102], C^k scope note.**
- "On the whole arc, not only a subarc, for real data with w_0 h_F != 0:
  - satisfying (L2) with K, g in C^1, and the rows of levels <= 5 classically with Q in C^6;
  - in particular for the data of any C^6 vacuum field (M156 Prop. 11, Steps 1-3 on an arc, and Lemma 10).
- No analyticity is used: M153 (a), (b) and the bootstrap P' = D(P)."

**[2f15dd88] / M153 milestone M1.** The statement to formalize is Theorem 1 and Corollary 2 for C^6 pairs, with (C1)-(C6)
as axioms in their C^6 form (Section 1 of the text). Weyl's lemma is a separate library item, needed only for the C^2
form.

## Structure (heuristic)

- The analyticity in M147 was bookkeeping. Every use was either "nonzero on a subarc" or "constant on a subarc,
  hence everywhere".
- Two facts replace all of it:
  - Noetherianity, which gives a prime from a maximal subarc;
  - the fact that P solves a polynomial ODE, which gives uniqueness at an equilibrium and smoothness by bootstrap.
- The only finite-regularity cost is the jet depth of the level-5 rows. That is the depth (T) itself needs, since
  h_FFFF is one of its profile values.
- Side observation, not used: c_n* has Q-order 2(n-2), while c_n is C^(k+1-n). So c_3 = c_3* forces Q'' in
  C^(k-2), if the coefficient of Q'' in c_3* is invertible. This suggests a regularity gain along the axis that
  elliptic theory would give anyway.

## What failed, scope

- Nothing failed.
- The C^6 readings of (C5) and (C6) rest on this lane's reading of
  - X75 `result.md` and `arclength.md` (lemma and proof head);
  - X73 `curvature_ends.md` (theorem statement and introduction);
  - X73 `constant_curvature.md` and `zero_quadrupole.md`.
  The pole exclusions (X75 `alt1*.md`, `alt2.md`, `alt3.md`) were not read line by line. They are place computations
  in C(S), by their own description.
- "(T) at h_F = 0 implies (D)" for C^6 pairs also needs the h_F = 0 part of [c398917b] read for C^infinity data.
  Accepted in outline by M156 REVIEW verdict 11: those proofs (X75 alt1_zero/half/rone, M137 b_proof) are place
    computations too.
- The bootstrap alone needs only k = 4 (C3 and W_11); (C6) needs k = 5 (levels <= 4); the field step needs k = 3.
- Theorem 1(iii) (Killing) is not available for C^k pairs. That is expected: it determines chi from all of its jets.

## Unfinished runs, pending requests

None. No cluster request.

## Next steps

- **A referee** for `composition.tex`, especially:
  - Lemma 5(d) (the fibre-part calculus);
  - the C^6 statements of (C1)-(C3)(i);
  - the readings of (C5) and (C6).
  About 2 h.
- **For a formalization (M1):**
  - Lemma 5(d) is the only new analytic bookkeeping.
  - The tube formulas at finite fibre degree are polynomial identities, given the Schwarz and Leibniz rules at y = 0.
  - The rest is algebra and ODE uniqueness.
