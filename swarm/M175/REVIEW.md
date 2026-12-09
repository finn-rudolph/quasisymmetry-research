# M175 review: statement referee of track H (levels, jet rows, genuine rows, discharges of Level2, Bridge, QZero)

Referee: Claude Opus 5.5, 2026-12-09, from 18:08 EST to 18:24 EST (`date`). Tiers (the user, 9 Dec): careful
(`rules/lean/STATEMENT_REFEREE_CAREFUL.md`) for `QS.GenuineRows` [9229f3d5], the definitions it uses (`Tube`,
`Levels`, the data `JetRowsL34`, `JetRowsW5`, `JetRowsH22`) and its two witnesses; light
(`rules/lean/STATEMENT_REFEREE_LIGHT.md`) for every other row `draft M175`. Lane head reviewed: `fed9047` (branch
`M175`, worktree clean apart from `swarm/M175/review/`).

Files of the review (`swarm/M175/review/`): `blind/` (the blind packet), `back_translation.md` (written blind,
18:13), `check.txt` (`lean/check.sh` at 2 GB), `decode_rows.py` with `decode_rows.txt` (blind data) and
`decode_rows_H5.txt` (H04, H13, H31, H40) (my own decoding of the stored rows, independent of the generator),
`chart_check_rerun.txt` and `convention_check_rerun.txt` (reruns of the lane's two checks).

## Verdicts

| Lean | Tier | Verdict |
|---|---|---|
| `QS/Defs/Tube.lean` (`tube`, `taylorCoeff`, `fibreCoeff`, `multipole`) | careful | **FAITHFUL** |
| `QS/Defs/Levels.lean` (`IsVacuumArc`, `profileDefect`, `IsFormalProfile`, `residualH`, `residualW`, `IsLevel`, `jetVal`, `axisJets`, `curveJets`, `curveChartPoint`, `jetValue`, `rowAt`, `complexConstants`) | careful | **FAITHFUL** |
| `QS/Data/JetRowsL34.lean`, `JetRowsW5.lean`, `JetRowsH22.lean` | careful | **FAITHFUL** (regenerated, sha256 identical) |
| `QS/Data/JetRowsH04.lean`, `H13`, `H31`, `H40` | light | **FAITHFUL** (regenerated, sha256 identical) |
| `QS.GenuineRows` [9229f3d5] | careful | **FAITHFUL** |
| `QS.GenuineRows_witness` | careful | **FAITHFUL**; proved from `QS.ProfileRelation` (unproved), as the lane says |
| `QS.GenuineRows_witness_levels` | careful | **FAITHFUL**; proved (status "proved", standard axioms) |
| `QS.Hierarchy` | light | **FAITHFUL** |
| `QS.LevelTwo` | light | **FAITHFUL** |
| `QS.ProfileRelation` | light | **FAITHFUL** |
| `QS.QuadrupoleIsC2` | light | **FAITHFUL** |
| `QS.Multipoles` | light | **FAITHFUL** |
| `QS.ChartIdentities` | light | **FAITHFUL** (reading ★7, see A1) |
| `QS.QZeroJets` | light | **FAITHFUL** |
| `QS.Level2OfLevels`, `QS.BridgeOfHierarchy`, `QS.QZeroOfHierarchy` | light | **FAITHFUL**; each plausibly true as stated (§4) |

No edit of a Lean file or of an English text is required.

## 1. Blind back-translation (careful step 1)

`back_translation.md` reads `GenuineRows` from the packet alone as: for a C^∞ curl-free, divergence-free B on an open
N, an arc-length field line σ on (a, b) with |B| = 1, a positively oriented parallel frame, (h, w) C^∞ at (1, 0) with
w(1, 0) ≠ 0 and h_G = Gℓ_F + hℓ_G to infinite order there (ℓ = log(w/w(1, 0))), and κ ≠ 0: level n − 1 implies
(level n iff, at every s, the z̄^(n−2) coefficient of W − w(F, G) and the genuine rows vanish), n = 3, 4, 5, rows
C3; W11, H03; W12, W21, H22. `taylorCoeff g a b` is the coefficient of z^a z̄^b, z = y₁ + i y₂ (checked on y₁, y₂).

Junk values: none reachable. F, G, H, W are C^∞ on the open N; (F, G)(σ(s)) = (1, 0) on the open interval, so
h(F, G), w(F, G) are C^m near the arc for every m although h, w are only C^∞ *at* (1, 0); w/w(1, 0) > 0 near (1, 0);
σ, e₁, e₂ (hence K, Q, g) are C^∞ on (a, b) by bootstrapping their ODEs, so `deriv` and `iteratedDeriv` are true
derivatives; K⁻¹ is excluded by K ≠ 0; the denominators are positive literals; a ≥ b makes every part vacuous.

Hypotheses satisfiable (the witnesses, §3); not trivially true or false. From the blind data alone: C3, W11, H22 and
w0 are real-valued (self-conjugate), W21 = conj W12, H30 = conj H03, H21 = conj H12 exactly (`decode_rows.txt`), so
"W12 = 0 ∧ W21 = 0" is one complex condition written twice (as in the source).

## 2. Comparison (careful step 2): Lean, `lean/statements/GenuineRows.md`, source

Source: [9229f3d5] = `swarm/M145/hierarchy.md` Theorem (H′) with §1, §4 (13), §5 (15), ACCEPTED (M145 REVIEW
verdicts 1, 2, 4; Errors 1 is wording only and does not touch the statement). Every difference:

| # | Difference | Kind | Flagged by the lane |
|---|---|---|---|
| D1 | B given as a C^∞ curl-free, divergence-free field instead of B = ∇χ, χ harmonic | harmless (local; every row and level is a germ along the arc) | yes, ★1 |
| D2 | "c_n = c_n*" written as "S_{0,n−2} = 0" | harmless: by M145 Lemma M (12) the pure coefficient is −2in(n−1)K̄²(c_n − c_n*); K ≠ 0; and c_n* is defined as the solution of exactly this | yes, ★2 |
| D3 | one step n − 1 → n; (H′) says "level n iff (L2), h(1,0)=0, c_j = c_j*, rows of 3..n" | harmless: with `LevelTwo` the induction gives (H′); and it is literally the first sentence of [9229f3d5] (moving c_n = c_n* from hypothesis into the right side is equivalent because level n contains S_{0,n−2} = 0) | yes, ★3 |
| D4 | h, w C^∞ at (1, 0) with (D) to infinite order, instead of formal series | harmless: only Taylor coefficients of order ≤ 4 enter; any formal pair is realized (Borel) | yes, ★4 |
| D5 | real data only (bars are conjugates) | harmless: a special case; the consumers are real | yes, ★5 |
| D6 | level n by fibre coefficients | exact: a homogeneous part vanishes iff its coefficients do | yes, ★6 |
| D7 | K ≠ 0 kept although level 2 with w(1,0) ≠ 0 implies it | harmless, as in the source ("assume K K̄ ≠ 0") | yes (Remarks, ★10) |
| D8 | `IsLevel n` defined for all n ∈ ℕ (source: n ≥ 2) | harmless (docstring says so) | yes |

Conventions checked by hand against §2 and §6 of the source: z = ξ₁ + iξ₂; K = κ₁ + iκ₂; (T, e₁, e₂) positive
(e₂ = T × e₁); Q = (M₁₁ − M₂₂ + 2iM₁₂)/4 = c₂, i.e. q₂ = (QZ̄² + Q̄Z²)/2; g = K' + 2K̄Q; W = det(∇F, ∇G, B); the
constants are ∂_F^k h(1, 0) and the derivatives of log(w/w₀); rows are monomial coefficients W_ab = [Z^a Z̄^b]S,
H_ab = [Z^a Z̄^b]R, C3 = K K̄ [ZZ̄]R₂, with w₀ = 2i(Kḡ − K̄g) substituted, so no `dl` in `jetVal` is right. All match.

Why the statement should be true: given S_m ≡ 0 and level m + 1, (14) gives [F₁, R_{m+1}] = 0, Lemma K gives
R_{m+1} = λF₁^{m+1}, and one coefficient decides: R₂ = C3·F₁²/(2K²K̄²), R₃ = (H03/K³)F₁³, R₄ = H22·F₁⁴/(6K²K̄²).
The mixed coefficients of S_m are the W rows after c_{m+2} = c*_{m+2} (W12, W21, H22 are quintupole-free, (17)).
Both directions need the lower levels on the whole open interval (c_n' = Dc_n*); the Lean has them.

## 3. Mechanical (careful step 3)

- **`lean/check.sh`** at `fed9047`, `SW_CORES=12-15 SW_MEM_GB=2 LEAN_NUM_THREADS=1`: **PASS** (exit 0;
  `review/check.txt`). 92 rows, 70 frozen, hashes match; 0 forbidden constructs; build exit 0; 2442 declarations,
  standard axioms only (sorryAx only in `QS/Proofs/`). 2 GB was enough (the worktree had the built modules).
- **Data.** I reran `lean/gen/jet_rows.py` in a copy tree (scratchpad; the worktree untouched): all seven
  `QS/Data/JetRows*.lean` and `QS/Tests/JetRows.lean` are byte-identical (sha256 as in the register rows). The inputs
  `swarm/X64/lane/polys/C3.txt` (= `swarm/M126/review/lanepolys/C3.txt`, same sha256 `56ef5b15…`) and
  `swarm/X73/brief/res_L45.json` (`70534653…`) are exactly the files M145's checker compared its own PDE derivation
  with (`swarm/M145/hierarchy_check.txt` l. 39–40, 50–51). So the stored rows are the accepted rows.
- **Witnesses.** `GenuineRows_witness` asserts every hypothesis of `GenuineRows` (vacuum arc, frame, formal profile,
  K ≠ 0) over a nonempty interval together with level 5, so the premise of each of the three conjuncts can hold. It
  is proved modulo `QS.ProfileRelation` only (`GenuineRows_witness_of_profileRelation`); `GenuineRows_witness_levels`
  (without (D), every level) is proved outright. Both use the frozen M171 example (unit circle in ∇(φ + z log R), K =
  1). No Lean witness makes a level fail; the lane's convention check does that outside Lean (below).
- **Reruns of the lane's checks.** `swarm/M175/check/chart_check.py`: all pass, the three controls fail, output
  identical to the committed log; it confirms R₀ = 6K⁻³H03, R₁ = −iK⁻¹W12, R₂ = −iK·W21, R₃ = K⁻⁴H04 at four random
  exact points. `swarm/M175/check/convention_check.py`: "ALL CHECKS PASS; every negative control fails on at least one
  field" (exact Killing fields; profiles changed so that level n − 1 holds and level n fails give nonzero genuine
  rows, a nontrivial test of the "if" direction's conventions).
- **Process.** The English text was committed before the Lean (393be4a, 17:32, then 3755612). After the Lean, only
  the witness paragraph changed (867e2c5): "every n ≥ 2" became "every n" plus the proof status; equivalent, since
  level 2 implies levels 0 and 1. The lane flagged it (★13). Harmless.

## 4. The three discharge statements: plausibly true

Each is an implication between Props; I checked that the glue goes through with the hypotheses as stated.

- **`Level2OfLevels`** (`ProfileRelation → LevelTwo → Level2`). A C^∞ pair and `IsAxisArc γ B σ I` give
  `IsVacuumArc N B σ I` (σ(I) ⊆ range γ ⊆ N). If a < b, `ProfileRelation` gives (D); R = S = 0 on the open U ⊇ σ(I),
  so every level holds (`isLevel_of_isProfile`, already proved by the lane); `LevelTwo` gives (L2) with
  4 Im(K̄g) = w(1, 0), and w(1, 0) = W(σ(s)) because (F, G)(σ(s)) = (1, 0) and σ(s) ∈ U. If a ≥ b, `Level2` is
  vacuous. True.
- **`BridgeOfHierarchy`**. Instantiate `ChartIdentities` with K = complexCurvature, K̄ = conj ∘ K, g = axisG,
  ḡ = conj ∘ g, Q = quadrupole, Q̄ = conj ∘ Q, k = profileConstants h w. Its hypotheses: C^∞ on (a, b) (bootstrapping,
  as above; conj preserves it); (L2) and the barred form (conj of `LevelTwo`'s; h_F real); Kḡ − K̄g = −2i Im(K̄g) =
  −i w(1,0)/2 = k.dl ≠ 0 (exactly M171's `dl`); K ≠ 0 (from w(1,0) ≠ 0) and Q ≠ 0 (hypothesis of `Bridge`); C3 = W11 =
  0 and H03 = W12 = W21 = H04 = 0 from `Hierarchy` at levels 3–5 (`curveJets` = `axisJets` since `iteratedDeriv`
  commutes with conj); `curveChartPoint` = `frameQuotient` (`deriv (conj ∘ Q) = conj ∘ deriv Q` everywhere). True.
- **`QZeroOfHierarchy`**. With Q ≡ 0 on the open interval all Q^(j)(s) = 0, so `axisJets` is `jetVal … 0 0`; `jetVal`
  ignores `dl`, so the real constants k of `QZeroJets` (any dl) give the same jets as `profileConstants`; (L2) at
  Q = 0 is K' = g, g' = h_F K; Im(K̄g) = w(1,0)/4 ≠ 0; the six rows of levels 3, 4 come from `Hierarchy`; the
  conclusion K K̄, g/K constant gives t = 1/(KK̄), a = g/K constant (`frameQuotient`). True.

Inputs: `Hierarchy` is (13) plus Lemma M of M145 (both directions; no Lemma L/K or (16) is needed when every row is
listed), ACCEPTED; `LevelTwo` is M145 (11) = M126 Theorem 3(a); `ProfileRelation` is M145 (2) (W ≠ 0 makes (F, G) a
submersion, so (D) holds on a neighbourhood of (1, 0), hence to infinite order); `QZeroJets` is M156 (C6) = X73,
ACCEPTED; `ChartIdentities` is X88 §1 [d25aee00] plus the row-by-row units (A1). The only delicate step common to all
three is regularity (σ, the frame, K, g, Q C^∞ from pointwise derivatives), which the lane names. None of the three
needs `GenuineRows`; a false `GenuineRows` would not affect them, and I see no reason to think it false.

## 5. The lane's ★ readings (result.md §3)

★1–★6: harmless, see D1–D6. ★7 (`ChartIdentities` with the four rows of the frozen (T*_4), and the conclusion row by
row): acceptable; see A1. ★8 (`QZeroJets` assumes all six rows of levels 3 and 4, where X73's proof uses C3, W11,
H03): harmless, it only weakens the statement, and M156 (C6) says "the rows of levels ≤ 4"; `Hierarchy` supplies all
six.

## 6. Light review, statement by statement

- **`Hierarchy`**: (H) of M145 at n = 3, 4, 5, as `GenuineRows` with every row (L4_H03..H30; L5_W12, W21, H04..H40);
  quantifiers, domains, reals/complexes as in `GenuineRows`.
- **`LevelTwo`**: M145 (11), level 2 ⟺ K' = g − 2K̄Q, g' = h_F K − 2ḡQ, 4 Im(K̄g) = w(1,0), h(1,0) = 0, for every s;
  2i(Kḡ − K̄g) = 4 Im(K̄g) checked; the first conjunct only asserts that K is differentiable (★11). No K ≠ 0, as in
  the source. (D) at order 0 is what gives h_G(1, 0) = 0, so `IsFormalProfile` is the right hypothesis.
- **`ProfileRelation`**: M145 §1 (2), with a < b (needed for a point of the arc).
- **`QuadrupoleIsC2`**: 2χ₀₂ = (χ₁₁ − χ₂₂ + 2iχ₁₂)/4 = Q, for any vectors e₁, e₂ (the Hessian of χ is DB,
  symmetric); true as stated.
- **`Multipoles`**: χ₀₁ = 0 (∇χ = T ⊥ e₁, e₂), χ₁₁ = 0 (trace of DB on the normal plane = div B − ⟨T', T⟩ = 0); the
  pure coefficients −12i(K̄²c₃ − `sextupole`), −24iK̄²(c₄ − `octupole`) given level 2, 3 (M145 (12), pivots
  −2in(n−1)K̄²; `c.txt` stores K̄²c₃*).
- **`ChartIdentities`**: X88 §1 with independent bars, C^∞, δ = Kḡ − K̄g ≠ 0, KK̄QQ̄ ≠ 0 (the pivots 16cd/t, 32cd),
  C3 = W11 = 0 on the interval ⟹ P' = D(P); plus the four rows (A1).
- **`QZeroJets`**: M156 (C6) for real data, as above.
- **Data H04, H13, H31, H40**: regenerated, identical; H40 = conj H04 and H31 = conj H13 exactly on the stored lists
  (`review/decode_rows_H5.txt`), M145 (13)'s σ-symmetry.

## Ambiguities for the user (one line each)

- **A1** `ChartIdentities` concludes R₀..R₃ = 0 from H03, W12, W21, H04 (the frozen rows, row by row), where the source
  concludes from all eight rows; the units (6K⁻³, −iK⁻¹, −iK, K⁻⁴) are M145's "6H03, W12/i, W21/i, H04 in the
  section K = 1", and the identity is tested exactly at four random points (rerun here), not yet proved:
  recommendation, accept; the proof lane of H3 must certify these four identities on the C3 = W11 = 0 jets.
- **A2** `GenuineRows_witness` rests on `QS.ProfileRelation` (unproved): recommendation, accept; it becomes a full
  witness when `ProfileRelation` is proved (the same lane as H2).
- **A3** `GenuineRows` and `Hierarchy` are for real data only (★5): recommendation, accept; a complexified version
  is not needed by any consumer.

## Graph and other lanes

- No change to the graph. `GenuineRows` is [9229f3d5] as accepted; when frozen, the fact can cite `QS.GenuineRows`.
- For the proof lanes of track H: the discharges need `Hierarchy`, `LevelTwo`, `ProfileRelation`,
  `ChartIdentities`, `QZeroJets`, never `GenuineRows`. `Hierarchy` in both directions needs only M145 (13) and
  Lemma M; the delicate (16) belongs to `GenuineRows` alone.
- Memory: the full check passed at 2 GB here only because the worktree had the built modules (the lane's §8: a
  fresh worktree's `QS/Proofs/CertA1.lean` does not build at 2 GB). This matters for every referee or lane that
  starts from a fresh worktree.
- Rules (the lane's §8, which I support): `lean/README.md` should say that `lake build` of several targets on several
  cores runs several Lean processes and needs `LEAN_NUM_THREADS=1` at 2 GB; that `#guard` on data in a module needs
  `meta import`; and that `QS/Tests/` may hold `example`s about definitions, not only `#eval` tests of data.
