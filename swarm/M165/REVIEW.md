# M165 REVIEW: N = 0 as a readable text (X89-a)

Referee: Claude Opus 5.5, 2026-12-07 (21:15 onwards), cores 4-7, 2 GB. Read: `BRIEF.md`, `BRIEF_NOTES.md`,
`NOTES.md`, `result.md`, `n0.tex` (all 565 lines, line by line), `verify.py`, `verify.txt`, `brief/vertex.py` and
its transcripts. Sources checked against every citation of the text: X89 `proof.md` (all) and `REVIEW.md` (verdicts
1-5, errors, open questions); M160 `REVIEW.md` verdicts 1-5 and the M160-a addendum in progress; M162 `REVIEW.md`
1.1-2.9 and addendum A1-A5, `q.md` §3-6, `q/layer1_16_3_5.txt`; M159 `REVIEW.md` verdicts 1-4 and addendum A1-A5;
X88 `proof.md` §3-4 (the Hilbert polynomials 4n+72, 4n+30); M148 `lane/result.md` Prop. 2 (l. 180-190); graph facts
[866bc8b6], [bd5c8b3e], [beca9ab9], [5d4db2d5], [6bf976cc]. Every file the text cites as evidence is in git
(`git ls-files`), except `n0.pdf` itself, which `.gitignore` l. 27 (`*.pdf`) excludes.

**Headline.**
- **The text is a correct and complete proof of N = 0 for rows 0-8: ACCEPTED (proved).** Every [H] step was read and
  holds; every [A] citation says what the text uses; every [C] certificate reruns identically (63 s). Nothing changes
  in truth; the text does what the brief asked (statement, map, lemmas, (T₃), certificate table with one command,
  notation table, "what remains computational"), in 9 pages.
- **The boundary function (Lemma 12): ACCEPTED (exact).** Φ(z,0) = r₀r_U, ord_z = 10, 12, ∞ for k ≠ 0; k = 0 ≠ g;
  g = k = 0. Parts (a), (b), (d) are correct hand proofs from accepted facts. The separate factors
  (43g+42 at (0,U,−U/2), 47g−6 at (U,0,U/2) on (3,5); 22g+15, 164g−15 on (2,3)) are now exact by **three
  implementations**: the lane's, the brief writer's, and mine, by a different method (first-order solve at each
  isolated boundary point, no quadratic algebra, no Newton series).
- **New (mine, CLAIM):** on every line (1,C,D)/z, [z⁶]r₀ = −g[2(36C−13D)g + 3(11D−9C)]/(80CD) and r_U the same with
  C ↔ D (interpolated from 6 directions, confirmed exactly at 3 more). So each boundary point has one special g per
  direction, a Möbius function of C/D. That is the precise form of the lane's "why a second direction".
- No error in the main chain. Five small precisions (below).

## Reruns and own checks

All from the repository root, `swarm/sw run M165 ...`, SW_MEM_GB=2. Transcripts in `swarm/M165/review/` (not
committed).

| What | Command | Time, peak | Result |
|---|---|---|---|
| Lane verifier, from a copy (`review/verify_copy.py`: only the root depth and the rows' output path changed, rows written to my scratchpad) | `review/verify_copy.py` | 63 s, 0.44 GB | **identical** to `verify.txt` up to time stamps (`review/rerun_verify.txt`); part 1 identical to `swarm/M160/n0/verify9.txt` except its last line |
| Brief writer's vertex test (X89 referee's engine, X88 `raw.py` rows) | `brief/vertex.py 3 5` | 44 s, 0.52 GB | **identical** to `brief/vertex_3_5.txt` (`review/rerun_vertex_3_5.txt`) |
| **Own check of the factorization, another method** | `review/split_points.py <rows> C0 D0 seed` | 1 s per line | (3,5), (2,3), two random profile seeds (g, k symbolic): rows 0-8 vanish at both points; det J = ±1701000 g z³ (3,5), ±272160 g z³ (2,3) at lowest order; r₀, r_U have no z^{≤4} term, [z⁵] = −9k/4 at both points, [z⁶] exactly the lane's four factors (`review/split_points.txt`) |
| Same, 9 more directions | same, (4,7), (7,2), (1,2), (5,3), (1,1), (5,11), (9,4), (13,6) | 1 s each | the closed form above (`review/split_points_dirs.txt`); (5,3) is (3,5) with the two points swapped |
| LaTeX build | `pdflatex n0.tex` (twice, in scratch) | seconds | 9 pages, no undefined references |

**What `split_points.py` does** (my code, 137 lines). On the line, chart a = 1, it loads rows 0-8 from X89's export
(h⁰ part and h¹ coefficient only; X89's normalization, rows times C₀D₀), puts the profiles to random rationals except
ω_F = 4+g and ℓ_FG = (k − ω_Fω_G)/2, evaluates at P₀ = (0,U,−U/2) and P_U = (U,0,U/2), U = gz³/(12C₀D₀), and computes
r_P = ∂_h f₁ − ∇f₁·J⁻¹∂_h(f₀,f₃,f₆) at P (J the 3×3 Jacobian of rows 0, 3, 6 in u, v, η). This is d/dh of row 1 along
the branch of rows 0, 3, 6 through P, i.e. the value of A₁ + B₁x at that point. The series of r_P = N/det J in z is
taken over Q(g,k). It shares only the row export with the lane (the brief writer used the other exporter; the two
agree exactly on rows 0-8, M160 REVIEW 1).

## Verdicts

### 1. Theorem 1 (N = 0, rows 0-8) and Corollary 2, as proved in `n0.tex`

**Statement.** Fix the 13 complex profile constants and w₀ ≠ 0 (δ = 1). At the generic point of the position torus,
h ∈ √I for the nine homogenized rows 6H₀₃, W₁₂/i, W₂₁/i at orders 0-2 on the cover η = 2w². No exceptional set. The
24-row theorem follows (Corollary 2).

**Grade: ACCEPTED (proved).** Not new in truth (M160 REVIEW 1). Read line by line:
- **Lemma 3** (radial family). The exponent m = σ_i − α − β − γ − e is the substitution; (a)-(d) are M159 REVIEW 1,
  [beca9ab9] and the additive depth rule with a depth-0 Jacobian (M162 REVIEW A1). Correctly cited.
- **Lemma 4** (boundary). (a), (b) are M160 REVIEW 3; (c) solves the two linear generators. Correct.
- **Lemma 5** (lifting), **Lemma 6** (closed fibre). The monomial counts 581, 161, 203 are right; the induction from
  degrees 10, 11 uses the weights correctly; hT_n has length 17−10 = 9−2 = 7. Correct.
- **Lemma 8** (finite family). Proper and quasi-finite over a local base, idempotents over the complete base,
  Nakayama, colon along the flat extension (the rescaling is h ↦ zh, z a unit in 𝔨). Correct.
- **Lemma 9** (p_u, p_v). Rank bounds both ways, then the length comparison. The phrase "its generic point lies on Y
  by what follows" is correct (hO_X ≠ 0 because hT₄ has length 7). Correct.
- **Lemma 10, Lemma 11.** See verdict 2. The norm and minor identities check (x(s₁−x) = −s₀).
- **Lemma 13** and the paragraph after it. Orders i + rj lie in (1/n)Z with finitely many below any bound; the three
  cases are right. Correct.
- **Proposition 14.** Reduction to a line by Nakayama at 𝔭 = (C−C₀, D−D₀); the three cases use C8's faces, Lemma 12
  for the vertices, and Lemma 13. At g = k = 0: P(y,0) has the y⁴ vertex, Res_y ≠ 0 at g = 0 (constant term
  −15558498²·7758441869633816752406568960 on (3,5), `verify.txt`), Δ' = Δ_*/h has face Q(H²,0) with Q(0,0) = −5670,
  then Δ' is a unit at every h = 0 point and B₁(z,0) = 18z³ + … forces x = 0. Correct.
- **Proof of Theorem 1, by-product paragraph.** Correct; the local algebra K[x,h]/(x,h)² follows from M = (x,h),
  s₀ = O(h²), s₁ = O(h).

The four precisions of X89 REVIEW (Errors 1-4) are all made: Lemma 9 rescales a, the slope and η; Lemma 10 gives the
free-rank-2 reason; Lemma 6 says why the map factors through the local ring; Table 2 fixes notation and lists the
clashes (g, k, G, U, F/Φ, D/Δ/𝒟, P, Q, A, Y, β).

### 2. Lemma 10: the h = 0 restriction at q, and local generation

**Statement.** Λ = 𝔬[[x,v,η,h]]/(f̂₀,f̂₃,f̂₆) is free over 𝔬[[h]] with basis 1, x; at h = 0, s₀ = 0, s₁ = U, v = U−x,
η = x−U/2; every other row is h(A_i + B_i x). Rows 0, 3, 6 generate 𝔟 in 𝔬[[x,v,η]], although not in Q[u,v,η,G].

**Grade: ACCEPTED (proved).** Λ/hΛ = 𝔬[[x,v,η]]/(b₀,b₃,b₆) is free of rank 2 by the presentation and surjects onto
𝔬[[x,v,η]]/𝔟 = 𝔬[x]/(x²−Ux), free of rank 2; a surjection of free modules of equal finite rank is an isomorphism, and
it fixes x. The local equality does not contradict M160 REVIEW 3 (a global statement in Q[U,V,E,G]). This is the reason
X89 REVIEW verdict 1 asked for, now on rows 0-8 with M160 REVIEW 3.

### 3. Lemma 12: one function on the boundary

**Statement.** On the line (C₀,D₀) ∈ {(3,5),(2,3)}: (a) Φ(z,0) = r₀r_U with r₀ = A₁(z,0), r_U = A₁(z,0) + UB₁(z,0),
the first-layer values of row 1 at (0,U,−U/2) and (U,0,U/2); (b) r₀, r_U ∈ z⁵C[[z]], [z⁵] = −9k/4 at both;
(c) at k = 0, Φ(z,0) = κg²(43g+42)(47g−6)z¹² + O(z¹³) on (3,5), κ′g²(22g+15)(164g−15)z¹² + … on (2,3);
(d) at g = k = 0, A_i(z,0) = 0, ∂_hs₀(z,0) = 0, x = h = 0 is a section, B_i(z,0) = c_iβ(z), B₁(z,0) = 18z³ + O(z⁴)
on (3,5).

**Grade: ACCEPTED (exact).**
- (a) is two lines given Lemma 10.
- (b) is correct as written. Ã₁(z,0) has nothing below depth 5 and c₁k at depth 5, at every g: the Q1(b) table of
  `q.md` §6, ACCEPTED in M162 REVIEW A2 (the g-truncation is rigorous by A1). B₁(z,0) starts at z³ for every g: at
  g = 0 by A3 (ACCEPTED), and its z^{≤2} coefficients are g-free by depth, hence zero. With U ∈ z³, UB₁ = O(z⁶).
- (c) is read off C8 (the face's y⁰ coefficient is the z¹² term at h = 0). With the X89 referee's face constants
  1/5880000, 1/3763200 (X89 REVIEW 4) and C8's P(0,g) = 49g²(…), κ = 49/5880000 = 1/120000 and
  κ′ = 49/3763200 = 1/76800, exactly the coefficients `verify.txt` prints.
- (d) is Q1 and A3 at k = 0 plus C7. 4c₁(C₀−D₀) = 18 and 9; [z⁴]B₁ = −6c₁ŵ_GG = (27/2)ŵ_GG (ŵ_GG = ℓ_GG + ω_G²), as
  printed.
- **The separate factors** (the text's grey box; result.md row 9): **ACCEPTED (exact)**. Two symbolic
  implementations (lane: X89's `radial.py`, X89's rows; brief writer: X89 referee's `indep_face.py`, X88 `raw.py` rows),
  both rerun identically, and my third by another method at two random profile points (table above). The product
  matches C8 through κ. Which factor sits at which point is confirmed by my run, which evaluates at the points
  explicitly.

### 4. Remark 15: the z⁹ vertex at g = k = 0

**Statement.** At g = k = 0, Δ₁ⱼ/h at h = 0 equals β(c_jA₁′ − c₁A_j′), the visible second layer times the boundary
series; it starts at z⁹; Δ_* kills the h_FGG, ŵ_GGG plane; [hz⁹]Δ_* = Σ_j m_j([z⁶h]A₁[z³]B_j − [z⁶h]A_j[z³]B₁),
= −2592/25 on (3,5), −405/8 on (2,3).

**Grade: ACCEPTED (exact).** The form follows from Q2 at g = 0 (A1: complete at g = 0, nothing below depth 6 at
k = 0), A3, and c_jÃ₁′ − c₁Ã_j′ = c_jA₁′ − c₁A_j′ at g = 0 (the ½s₁′B_i term is ∝ c_i). I checked by hand that the
printed [z⁶h]A_j carry ω_Gŵ_GG exactly with coefficient c_j (−9/4, 189/8, 45/4, −45/4), so it cancels in the
minors, and that 20·(4/7)c₁c₂ − 9·(4/3)c₁c₄ + 9·(4/3)c₁c₇ = 0 and the ŵ_GGG parts cancel (β₁ = β₂ = 0,
β₄ = β₇). The values are exact in two implementations (both rerun) and equal (16/875)·(−5670) and (1/2800)·(−141750),
i.e. Q(0,0) times the X89 referee's D_* constants (X89 REVIEW 4). The proof uses only Q(0,0) ≠ 0 (C8).

### 5. Remark 7: 42 = 72 − 30 and V(J₀) = V(I₀ : h) at (3,5)

**Grade: ACCEPTED (proved).** X88 §4's special scheme (P = T(1,3,5), V ↦ TV, T⁻¹ = 0) is X89's state limit at
(3,5); its Hilbert polynomial 4n+72 on the cover is part of [bd5c8b3e]'s accepted evidence, and 4n+30 is [beca9ab9]'s
boundary at G = 0. The exact sequence of multiplication by h gives length 42 for V(I₀⁽²⁴⁾ : h), and the inclusions
V(I₀⁽²⁴⁾:h) ⊆ V(I₀⁽⁹⁾:h) ⊆ V(J₀⁽⁹⁾) of equal-length finite schemes are equalities. Scope: the direction (3,5) only, as
the text says. Consequence (noted by the lane): M160's CLAIM 4n+32 for the 9-row boundary at G = 0 is equivalent to
the Hilbert polynomial 4n+74 of the 9-row state limit at (3,5).

### 6. Theorem 16, (T₃)

**Grade: ACCEPTED**, as a faithful restatement of M160 REVIEW 5 (with verdicts 2-4). Lemma H″'s coefficients
(t²/6, 2t/3, 2/(3t), 1/(6t²)), the identity for E₃, the top form m⁵t³cd(c+d)/48 and 64t²T₅ − 384T₃ = −384 top(E₃)
(= −8m⁵t³cd(c+d), M148 l. 188) agree with the sources. The remark on DΞ₅ agrees with the M160-a addendum ("not
settled"; not used).

### 7. The certificate table and `verify.py`

**Grade: ACCEPTED.** One command reruns C1-C8 and V; my rerun from a copy is identical (63 s, 0.44 GB). Sizes, times
and accepting verdicts in Table 1 agree with `verify.txt`, X89 REVIEW and M160 REVIEW (C3: 742×581, 336×161, 512×203,
2025-7934 bits; C4: 70/126 columns; C5: 1 s; C2-C4: 18 s; C6+C8: 13 s). Row V's "none yet" is superseded by
verdicts 3-4.

### 8. The readings ("what remains computational", result.md §2)

- "X89's three cases are the three vanishing orders of one boundary function": **ACCEPTED** (it is Lemma 12).
- "The face weights are forced by the two vertices": correct as a reading (the h⁸ and z¹⁰/z¹² vertices fix the
  slope); the absence of terms below the segment stays computed (C8), as the text says.
- "The second direction is needed only because the special g … depends on the line": **accepted in outline.** For
  the vertex part it is now exact (verdict 3) and, by my closed form (CLAIM), each special g is a non-constant Möbius
  function of C/D. The resultant part of the guard is computed on two lines only.
- "The resistant step is the four-jets at p_u, p_v": agreed; it matches M159 verdict 3 and M162 A4.

## Errors and overstatements

No mathematical error. Precisions:
1. **`result.md` l. 3, 20, 81 (graph pointer):** `n0.pdf` is not in git (`.gitignore` l. 27, `*.pdf`). The graph text
   should point to `swarm/M165/n0.tex` (build: `pdflatex n0.tex` twice).
2. **`n0.tex` l. 233-234 (grey box):** "At p_u, p_v … h_F acts by the shift η ↦ η ∓ ½h_Fh²". Read in the order
   p_u, p_v, the signs are the reverse of M159 A2's heading (−½h²∂_η at p_v, +½h²∂_η at p_u); the sources' sign
   convention (field on the ideal vs. shift of the zero set) is itself ambiguous. State the sign per point with the
   convention, or drop it. CLAIM box; no step depends on it.
3. **`n0.tex` l. 497-498:** "Its length 42 is explained at (3,5)". It is *identified with* 72 − 30, two accepted
   Hilbert polynomials that are themselves standard-basis computations (X88 §3-4). Say "identified with".
4. **`n0.tex` l. 413 and Lemma 12(c):** "up to the normalization", "κ, κ′ ∈ Q^×" can be made exact: κ = 1/120000,
   κ′ = 1/76800, and [hz⁹]Δ_* = (16/875)Q(0,0), (1/2800)Q(0,0) (X89 REVIEW 4).
5. **`n0.tex` Table 1, C7, "Accepted by":** add M160 REVIEW 1 (the 9-row version holds a fortiori). And
   `verify.py` l. 26-30: importing M160's `common.py` creates `swarm/M160/scratch/rows` before the override
   (git-ignored, harmless).

## Relation to the graph

N = 0 with rows 0-8, Lemma H″, (T₃) and Prop. 2 with E₃ come from M160 REVIEW 1-5 and are not yet merged ([6bf976cc]
is still open in the graph); this lane adds nothing to them in truth. Proposed texts:

1. **[866bc8b6] (proved), note.** "Readable proof (rows 0-8; X89's 24-row theorem as Corollary 2):
   `swarm/M165/n0.tex`, verifier `swarm/M165/verify.py` (63 s; `swarm/M165/verify.txt`, part 1 identical to
   `swarm/M160/n0/verify9.txt`). M165 REVIEW verdict 1, ACCEPTED (proved). At q the norm Φ of row 1's residual
   restricts on the velocity boundary to r₀r_U, the first-layer values of row 1 at the two isolated boundary points
   (0,U,−U/2), (U,0,U/2); ord_z Φ(z,0) = 10 ((81/16)k², k ≠ 0), 12 (k = 0 ≠ g, outside g ∈ {−42/43, 6/47} on (3,5),
   {−15/22, 15/164} on (2,3)), ∞ (g = k = 0): X89's three cases. [exact | ACCEPTED] (M165 REVIEW verdict 3; three
   implementations: `swarm/M165/verify.py` part 2, `swarm/M165/brief/vertex.py`, `swarm/M165/review/split_points.py`)."
   Open question 4 of the note (second direction): add "the zeros of P(0,g) are the g at which one boundary point's
   residual vanishes to order > 6 (M165 REVIEW 3)".
2. **M162's proposed (P4) (first layer at q), new evidence:** "On the lines (3,5), (2,3) the first layer at the two
   split boundary points is r₀ = −(9/4)kz⁵ − g(43g+42)z⁶/600 + …, r_U = −(9/4)kz⁵ − g(47g−6)z⁶/200 + … (resp. 22g+15
   /160, 164g−15 /480). [exact | ACCEPTED] (M165 REVIEW 3). On every line, [z⁶]r₀ = −g[2(36C−13D)g + 3(11D−9C)]/(80CD),
   r_U with C ↔ D [CLAIM: exact at 9 directions, interpolated] (`swarm/M165/review/split_points_dirs.txt`)."
   The file would have to be committed by the merge (it is in my uncommitted `review/`).
3. **[bd5c8b3e] / [866bc8b6], note:** "At (3,5) the corrected closed fibre V(J₀) is V(I₀ : h) for the 24 rows and for
   rows 0-8, of length 72 − 30 = 42 (X88's state-limit and G = 0 boundary Hilbert polynomials). [proved | ACCEPTED]
   (M165 REVIEW 5)."
4. The lane's edits 2 and 3 (`result.md` §5: M148 Prop. 2 with E₃; Lemma H″ into M145 `hierarchy.md` §5) are correct
   transcriptions of M160 REVIEW 2, 4.

## Open questions

1. **One direction suffices?** On (3,5) at the guard zeros (g = −42/43, 6/47, the roots of 188960459g² − 125216643g
   + 15558498 and of the octic), does the next edge of Φ's Newton polygon and a minor still exclude every point? (X89
   REVIEW open question 4.) Alternatively: since the direction may be chosen per profile, does the resultant
   Res_y(P,Q) also have a closed form in C/D, so that for every g ≠ 0 some direction works for a stated reason?
2. **Closed form at all positions.** Prove the formula for [z⁶]r₀, [z⁶]r_U (verdict 3, CLAIM) at all positions, and
   find the first layer at a split point in closed form in (t, c, d, g) (M162 REVIEW addendum, next step 1).
3. **A local reason for 7** at each of p_v, p_u, q (closed fibre), e.g. an intersection multiplicity of the residual
   scheme of the state limit with the boundary.
4. **Four-jets at p_u, p_v** uniformly in the profile (X89 open question 1; M159 verdict 3).

## What it answers

- The brief's question: yes. N = 0, the hardest step of (N)'s shortest route to read, now has a text that a referee
  can read in one sitting; I did. The premise was right: the round's aim is conceptual proofs, and this node was the
  least readable.
- The case split at q is one boundary function whose two factors are the first-layer residuals at the two isolated
  boundary points. The vertex values are accepted layer data (z¹⁰: Q1) or exact boundary data (z¹²: the two points;
  z⁹: second layer against boundary). What stays computed is named: the profile-free closed fibre (C3, C4), the
  four-jets (C5), the face interiors and resultants (C8).
- Nothing changes in truth. The threefold half (T₃) with rows 0-8 stands as in M160 REVIEW 5; the surface half and
  everything off the chart remain as before.

## Tools and techniques

- **First-order solve at a split boundary point** (`review/split_points.py`, 1 s per line). Where the two isolated
  boundary points separate (g ≠ 0), each is a reduced point of rows 0, 3, 6, and the first layer there is one 3×3
  linear solve: no quadratic algebra, no Newton series, no weights. It gives r₀, r_U exactly as rational functions,
  so the vertices of Φ at g ≠ 0 become values at two points. It is the method M162 REVIEW's addendum suggested
  for the first layer at g ≠ 0; with (t, c, d) symbolic it would give that layer in closed form.
- Remark 7's identification: the corrected closed fibre is canonical (the residual scheme of the state limit), not a
  feature of the chosen lifts.

## Important

- **No accepted fact is contradicted.** Nothing urgent.
- For the merge: [866bc8b6]'s pointer should name `n0.tex`, not `n0.pdf` (not in git).

## Next steps

1. **Merge** as above (together with M160's pending items).
2. **Small fixes to `n0.tex`** (15 min, any agent): precisions 2-5.
3. **One direction** (small lane, 1-2 h): open question 1 on (3,5), or the resultant as a function of C/D.
4. **Closed-form first layer** (small, 1 h): `split_points.py` with C, D (or t, c, d) symbolic; proves the CLAIM of
   verdict 3 and gives the special g's per direction by formula.
5. **Four-jets** (research, route 2): unchanged from M159/M162.
