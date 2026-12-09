# M175 result: the statements of track H (levels and jet rows)

Lean statement lane, 9 Dec, 17:20 to 18:07. Nothing here is proved except one witness (and a second one from an
unproved statement); every other statement has a `sorry` stub in `QS/Proofs/`. `lean/check.sh` passes (18:06, the
state of the commit that adds this file).

**In one paragraph.** `QS/Defs/Tube.lean` and `QS/Defs/Levels.lean` define the tube, the fibre coefficients, the
multipoles, the levels and the value of a jet row along an arc. A generator writes the 16 jet polynomials of
levels 2 to 5 (15357 terms) into seven data files in M169's format. Thirteen statements are stated: the genuine rows
[9229f3d5] (careful) with two witnesses, and ten light ones (all rows, level 2, the profile relation, Q = c₂, the
multipoles c₃ and c₄, the chart identities, the quadrupole-free arcs on jets, and the three implications that give
the frozen `Level2`, `Bridge`, `QZero`). A computation on exact Killing fields and at random exact jets confirms the
conventions of every definition and data file against the PDE and against the frozen (T*_4) data.

## 1. Files

| File | Content |
|---|---|
| `lean/QS/Defs/Tube.lean` | `tube`, `taylorCoeff`, `fibreCoeff`, `multipole` |
| `lean/QS/Defs/Levels.lean` | `IsVacuumArc`, `profileDefect`, `IsFormalProfile`, `residualH`, `residualW`, `IsLevel`, `jetVal`, `axisJets`, `curveJets`, `curveChartPoint`, `jetValue`, `rowAt`, `complexConstants` |
| `lean/gen/jet_rows.py` | the generator; it checks the sha256 of its eight inputs and stops if one differs |
| `lean/QS/Data/JetRowsL34.lean`, `JetRowsW5`, `JetRowsH04`, `JetRowsH13`, `JetRowsH22`, `JetRowsH31`, `JetRowsH40` | the data (162 to 233 KB each); sha256 in the register rows |
| `lean/QS/Tests/JetRows.lean` | generated: Lean evaluates every stored list at two integer points and compares with the generator's values (`#guard`) |
| `lean/QS/Tests/Levels.lean` | the layout of `jetVal` (26 values by `rfl`); `taylorCoeff` in degrees 0 and 1 (`f₁₀ = (∂₁ − i∂₂)f/2`, `f₀₁ = (∂₁ + i∂₂)f/2`) |
| `lean/statements/GenuineRows.md` | the English text of the careful statement, written and committed before its Lean (393be4a) |
| `lean/QS/Statements/*.lean`, `lean/QS/Proofs/*.lean` | the statements below and their stubs |
| `swarm/M175/check/convention_check.py`, `.log` | the convention check on Killing fields (§5) |
| `swarm/M175/check/chart_check.py`, `.log` | the test of `ChartIdentities` at random exact jets (§5) |

Data: `swarm/sw run M175 lean/gen/jet_rows.py` (inputs `swarm/M126/review/lanepolys/{w0,c,C3,O,w11,e03,e12}.txt`
and `swarm/X73/brief/res_L45.json`). Each source polynomial `f` is stored as an integer list `X` and a denominator
`X_den` with `X = X_den · f`; nothing is simplified. The generator also checks that `w11.txt`, `e03.txt`, `e12.txt`
(M126) are the same polynomials as `L4_W11`, `L4_H03`, `L4_H12` (X73).

| Name | Source | Terms | den |
|---|---|---|---|
| `w0` | `w0.txt`: 2i(Kḡ − K̄g) | 2 | 1 |
| `sextupole` | `c.txt`: K̄²c₃* | 14 | 24 |
| `C3` | `C3.txt` | 35 | 2 |
| `octupole` | `O.txt`: c₄* | 159 | 384 |
| `W11`, `H03`, `H12`, `H21`, `H30` | `res_L45.json`, `L4_*` | 126, 363, 331, 331, 363 | 1, 24, 8, 8, 24 |
| `W12`, `W21` | `L5_W12`, `L5_W21` | 990, 990 | 8, 8 |
| `H04`, `H13`, `H22`, `H31`, `H40` | `L5_H*` | 2417, 2269, 2281, 2269, 2417 | 192, 48, 32, 48, 192 |

The symbols (`QS.jetVal`): 0 `I`; 1 `K`; 2 `K̄`; 3 `1/K`; 4 `1/K̄`; 5 `g`; 6 `ḡ`; 7 to 19 the thirteen constants
`hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG`; 20 + 2j `Q^(j)`; 21 + 2j `Q̄^(j)` (j ≤ 6 occurs).

## 2. The statements

Setting S (used by 1 to 3 and 6): an open set `N`, a field `B` that is C^∞, curl-free and divergence-free on `N`,
an arc `σ : (a, b) → N` with `σ' = B(σ)` and `|B(σ)| = 1` (`IsVacuumArc`), a parallel frame along it
(`IsBishopFrameOn`, frozen), and real functions `h`, `w` that are C^∞ at (1, 0) with `w(1, 0) ≠ 0` and satisfy
(D) `∂_G h = G ∂_F L + h ∂_G L`, `L = log(w/w(1,0))`, to infinite order at (1, 0) (`IsFormalProfile`).
`K`, `Q`, `g` and the constants are the frozen `complexCurvature`, `quadrupole`, `axisG`, `profileConstants`.

| # | Lean name (file `QS/Statements/<name>.lean`) | Tier | Source | What it says |
|---|---|---|---|---|
| 1 | `QS.GenuineRows` | careful | [9229f3d5] = M145 `hierarchy.md` Theorem (H′) | S with K ≠ 0; for n = 3, 4, 5: level n − 1 ⟹ (level n ⟺ at every point the ζ̄^(n−2) coefficient of S_(n−2) is 0 and the genuine rows of level n are 0): C3; W11, H03; W12, W21, H22 |
| 2 | `QS.Hierarchy` | light | M145 Theorem (H) = M156 (C3)(i); [64f35a61], [c0286807] | the same with every row: C3; W11, H03, H12, H21, H30; W12, W21, H04, H13, H22, H31, H40 |
| 3 | `QS.LevelTwo` | light | M145 §3 (11) = M126 Theorem 3(a) = M156 (C2) | S (K = 0 allowed): level 2 ⟺ along the arc K' = g − 2K̄Q, g' = h_F K − 2ḡQ, 4 Im(K̄g) = w(1,0), h(1,0) = 0 |
| 4 | `QS.ProfileRelation` | light | M145 §1 (2); M156 §1 | a profile `(U, h, w)` (frozen `IsProfile`) of such a field around a nonempty vacuum arc satisfies (D) to infinite order at (1, 0) |
| 5 | `QS.QuadrupoleIsC2` | light | M156 §1 (Q := c₂); M126 Lemma 4.1; plan H2 | if B = ∇χ on an open set where B is C^∞, the frozen `quadrupole` is `multipole χ … 2` at every point of the set, for any vectors e₁, e₂ |
| 6 | `QS.Multipoles` | light | M156 (C1) = M126 Lemmas 4.1, 4.2 = M145 (8), (10), (12) | S with K ≠ 0 and a potential χ of B on N: χ₀₁ = 0 and χ₁₁ = 0 (q₁ = 0, P₂ = 0); level 2 ⟹ S₀₁ = −12i (K̄²c₃ − `sextupole`); level 3 ⟹ S₀₂ = −24i K̄² (c₄ − `octupole`) |
| 7 | `QS.ChartIdentities` | light | M156 (C3)(ii) (X88 §1); [d25aee00] | C^∞ functions K, K̄, g, ḡ, Q, Q̄ (bars independent), complex constants, (L2) and its barred form, Kḡ − K̄g = δ ≠ 0, K K̄ Q Q̄ ≠ 0, C3 = W11 = 0 on the interval ⟹ P' = D(P) wherever P is a chart point; and if H03, W12, W21, H04 vanish on the interval, R₀ = R₁ = R₂ = R₃ = 0 at P |
| 8 | `QS.QZeroJets` | light | [8af2d63b] (X73) as M156 (C6) | C^∞ K, g with K' = g, g' = h_F K, Im(K̄g) ≠ 0, real constants, and the six rows of levels 3 and 4 zero at the jets with every Q^(j) = 0 ⟹ K K̄ and g/K are constant |
| 9 | `QS.Level2OfLevels` | light | plan H2 | `ProfileRelation → LevelTwo → Level2` (frozen) |
| 10 | `QS.BridgeOfHierarchy` | light | plan H3; M156 Lemma `lem:orbit` (a) | `ProfileRelation → LevelTwo → Hierarchy → ChartIdentities → Bridge` (frozen) |
| 11 | `QS.QZeroOfHierarchy` | light | plan H4; M156 `lem:orbit` (b), §5 | `ProfileRelation → LevelTwo → Hierarchy → QZeroJets → QZero` (frozen) |
| 12 | `QS.GenuineRows_witness` | careful | `GenuineRows.md`, Witnesses | all hypotheses of 1 can be met together over a nonempty interval, with level 5 |
| 13 | `QS.GenuineRows_witness_levels` | careful | `GenuineRows.md`, Witnesses | the same without (D), with every level |

## 3. Readings (★ changes the statement)

1. ★ **A field, not a potential.** The sources start from a harmonic χ near the arc. Statements 1 to 3 start from
   a field `B`, C^∞, curl-free and divergence-free on an open set. Near every point the two are the same (Poincaré).
   The frozen statements and every definition (F, G, H, W, K, Q, g) are in terms of `B`. A potential occurs only in 5
   and 6, as `∀ x ∈ N, HasGradientAt χ (B x) x`.
2. ★ **"c_n = c_n*"** is written as what defines c_n*: the ζ̄^(n−2) coefficient of `S_(n−2)` is zero. The explicit
   c₃*, c₄* are in `Multipoles`. Reason: c₅* is in no source file (§6).
3. ★ **One step at a time.** (H) and (H′) say "level n ⟺ (L2) and c_j = c_j* and the rows of levels 3..n". Statements
   1 and 2 say "level n − 1 ⟹ (level n ⟺ …)" for n = 3, 4, 5, and `LevelTwo` is n = 2. By induction this is the same.
   It is the first sentence of [9229f3d5] as written.
4. ★ **C^∞ in place of formal series and of finite orders.** `h`, `w` are functions, C^∞ at (1, 0), with (D) to
   infinite order there; M145 has formal power series, M156 a C⁶ flow box with h, w ∈ C⁴. The fields are C^∞
   (M156: C⁶). The functions in 7 and 8 are C^∞ (M156: C¹, C³, C⁶). The frozen statements are for C^∞ pairs, so this
   is what their discharge needs.
5. ★ **Real data** in 1, 2, 3, 6, 8: bars are complex conjugates and the constants come from real `h`, `w`. The
   sources also allow independent barred symbols; only 7 is stated that way (it is what `Bridge` needs after
   conjugation).
6. ★ **Level n by coefficients.** `IsLevel n`: every fibre coefficient `R_ab` with a + b ≤ n − 1 and `S_ab` with
   a + b ≤ n − 2 is zero at every point of the arc. The source says "R_m = 0, S_m = 0 identically in s" for the
   homogeneous parts; a part is zero exactly when its coefficients are. `IsLevel n` is defined for every n ∈ ℕ.
7. ★ **`ChartIdentities` has four rows**, those of the frozen (T*_4): from H03, W12, W21, H04 zero on the interval
   it concludes R₀ = … = R₃ = 0. The source has eight rows and concludes from "the eight rows hold". The row-by-row
   relation is stronger than both and was confirmed by computation (§5): R₀ = 6K⁻³·H03, R₁ = −iK⁻¹·W12,
   R₂ = −iK·W21, R₃ = K⁻⁴·H04 at the jets, which is the source's "6H03, W12/i, W21/i, H04 in the section K = 1".
   A proof lane may prefer to prove that form.
8. ★ **`QZeroJets` assumes all six rows of levels 3 and 4** (the source: "the rows of levels ≤ 4"; X73's proof uses
   C3, W11, H03). Its conclusion is K K̄ and g/K constant (the source: k = K K̄ constant, hence t and a).
9. **The arc** is over an open interval (a, b), any a, b (the sources: a compact arc A₀, or "an arc"). `IsVacuumArc`
   uses the frozen `IsAxisArc σ B σ I` (the arc as its own curve) and adds `σ '' I ⊆ N`.
10. **K ≠ 0** is a hypothesis of 1, 2, 6 (the source: "assume K K̄ ≠ 0"), not of 3.
11. **`LevelTwo`** writes w(1,0) = 2i(Kḡ − K̄g) as 4 Im(K̄g) = w(1,0) (the same for conjugate bars), in the form of
    the frozen `Level2`. Its first equation K' = g − 2K̄Q is the definition of g once K is differentiable.
12. **`Multipoles`** writes the coefficient as −12i(K̄²c₃ − `sextupole`), because `c.txt` stores K̄²c₃*; "after the
    lower ones are substituted" is read as "given the level below".
13. **The witness 13** says "every n", which includes n = 0, 1 (weaker than level 2). The English text said n ≥ 2;
    I changed that sentence after the Lean was written (867e2c5) and added the proof status there. Nothing else in
    the text changed after 393be4a.
14. **Positively oriented parallel frame** is the frozen `IsBishopFrameOn` (it contains e₂ = T × e₁).

## 4. Why each statement should be true, and its delicate step

1. **`GenuineRows`.** M145's Theorem (H′), accepted by its referee as exact. The check of §5 finds the rows zero
   on five Killing fields and nonzero on profiles for which level n − 1 holds, the pure coefficient vanishes and
   level n fails. *Delicate:* the "if" direction. It needs the non-genuine rows (H12, H21, H30; H04, H13, H31, H40)
   from the genuine ones, M145's relations (16), which are identities in a differential ring over formal series.
   For functions one needs that evaluation along the arc is a differential homomorphism, which uses (L2) and the
   rows of the lower levels on the whole interval (their s-derivatives enter).
2. **`Hierarchy`.** M145's Theorem (H). Its "if" follows from 1; its "only if" is what `Bridge` and `QZero` use.
   *Delicate:* the tube computation itself: the fibre coefficients of F, G, H, W of a curl-free and divergence-free
   field through degree 4 in terms of K and the multipoles, the elimination c_j ↦ c_j* and its s-derivatives (it
   divides by K̄², and before cancellation needs Q-derivatives of order 7), and the identification with 15000 stored
   terms. This is certificate 15 of the plan, not yet through a Lean checker.
3. **`LevelTwo`.** Fibre degree ≤ 1 only: F₀₁ = K, G₀₁ = K' + 2K̄Q = g (both confirmed in §5), H₀₁ = g' + 2ḡQ,
   W = 4 Im(K̄g) on the arc, H = 0 on the arc, and h_G(1,0) = h(1,0) L_G(1,0) from (D). *Delicate:* regularity. The
   hypotheses give σ and the frame only pointwise derivatives; σ, the frame, K and g must be shown C^∞ by the ODEs
   they satisfy before any Taylor expansion along the fibre can be differentiated in s.
4. **`ProfileRelation`.** The Lie derivative of dF ∧ dG ∧ B♭ along B: B(W) = h_G W, and B(W) = G w_F + h w_G.
   It uses both curl B = 0 (B♭ closed, B(B♭) = dF) and div B = 0. *Delicate:* (D) is first an identity on the image
   of (F, G), so one needs that (F, G) is open near the arc (from W ≠ 0), and that h, w are differentiable at the
   points near (1, 0), which "C^∞ at (1, 0)" gives only on a neighbourhood that depends on the order.
5. **`QuadrupoleIsC2`.** The second derivative of χ along the fibre is DB, and DB is symmetric. Confirmed in §5.
   *Delicate:* nothing mathematical; the second `iteratedFDeriv` of a composition with an affine map.
6. **`Multipoles`.** M126 Lemmas 4.1, 4.2, accepted. §5 confirms the two formulas with their factors −12i and −24i
   on profiles for which S₁, S₂ are not zero, so the constants and the normalization c_n = 2χ₀ₙ are tested, not only
   the case 0 = 0. *Delicate:* the octupole: it needs Laplace's equation in the tube at fibre degree 2 and the
   substitution of c₃ = c₃* with its first two s-derivatives, so level 3 on an interval, not at a point.
7. **`ChartIdentities`.** X88 §1, accepted. §5 confirms all seven components of P' = D(P) and the four rows at
   random exact jets. *Delicate:* the jets Q^(3)..Q^(6) are eliminated by the s-derivatives of C3 and W11 (pivots
   16cd/t and 32cd, nonzero because K K̄ Q Q̄ ≠ 0); the resulting identities have about 10⁴ terms each and need the
   Lean checkers (certificate 4 of the plan).
8. **`QZeroJets`.** X73's theorem for real data, accepted. I checked by hand that the stored C3 at Q = 0, divided
   by K K̄, is X73's first equation (4 − ω_F)E + [(9 − ω_F)h_F − h_FF]k − 2h_F ω_G r = 0. *Delicate:* the step "a
   polynomial that vanishes on infinitely many points of an irreducible conic vanishes on it", with the reducible
   case, and then five coefficient extractions from C3, W11, H03. Real data enters once, to exclude g = 0, ḡ ≠ 0.
9. **`Level2OfLevels`, `BridgeOfHierarchy`, `QZeroOfHierarchy`.** A pair gives a vacuum arc; the profile gives
   (D) by 4 and every level (R ≡ S ≡ 0 on the open set of the profile, proved here as `isLevel_of_isProfile`);
   level 2 gives (L2) and K ≠ 0 (from 4 Im(K̄g) = w(1,0) ≠ 0); 2 gives the rows; 7 or 8 concludes. *Delicate:* the
   same regularity as in 3 (K, g, Q C^∞ on the interval), the passage from conjugates to independent barred
   functions in 7 (`iteratedDeriv` commutes with conjugation), the empty interval (4 needs a < b; then the
   conclusion is empty), and in `Level2` the equality `fieldW B (σ s) = w(1, 0)`, which needs F = 1 and G = 0 on the
   arc.

## 5. Checks made

- **Build and check.** Every file of this lane builds under 2 GB (peak 1.4 GB). `lean/check.sh` passes at 2 GB
  (`LEAN_NUM_THREADS=1 SW_CORES=12-15 SW_MEM_GB=2 swarm/sw lean M175 lean/check.sh`); see §8 on memory.
- **Data against the sources.** The generator compares every stored list with a second evaluation of the source
  text at two integer points (sympy for the `.txt` files); `QS/Tests/JetRows.lean` makes Lean do the same on the
  stored lists (32 `#guard`s). A planted error (one value changed by 1) is rejected.
- **Conventions against the PDE** (`swarm/sw run M175 swarm/M175/check/convention_check.py`, 30 s, exact rational
  arithmetic for three axisymmetric fields, 60 digits for two helical fields; 62 checks per field, all pass). From
  the Taylor series of χ alone, as the Lean definitions say: F, G, H, W, the profile, the constants, the arc, the
  frame, K, Q and its derivatives to order 6, g, `axisJets`, and the fibre coefficients by the formula of
  `taylorCoeff`. Then:
  - (L2) holds, the levels through 5 hold, and the 13 rows vanish at `axisJets`; `w0` has the value w(1, 0);
  - χ₀₁ = χ₁₁ = 0, `multipole 2` = Q, K̄²c₃ = `sextupole`, c₄ = `octupole`; F₀₁ = K and G₀₁ = g;
  - with the profile changed so that the lower level still holds (w + ε₁(F − 1) + ε₂G; w + a quadratic):
    S₀₁ = −12i(K̄²c₃ − `sextupole`) and S₀₂ = −24iK̄²(c₄ − `octupole`) hold with both sides nonzero;
  - with the profile changed so that level n − 1 holds, the pure coefficient is zero and level n fails
    (h + (F − 1)^n; w + a polynomial of degree n − 2 whose pure coefficient vanishes), the genuine rows of level n
    are not all zero. In these tests the rows are the fibre coefficients themselves: H03 = R₀₃, W11 = S₁₁,
    H22 = R₂₂, W12 = S₁₂, W21 = S₂₁, and C3 = K K̄ R₁₁.
  - Nine negative controls (frame orientation, Q conjugated, sign of W, ω_F and ω_G exchanged, g = K', Q^(j) without
    j!, K and K̄ exchanged, ζ and ζ̄ exchanged, c_n = χ₀ₙ) each fail on at least one field.
  What this does not test: the lower level of a changed profile is by an argument written in the script, not
  recomputed; no field that is not quasisymmetric is used.
- **`ChartIdentities` at random exact jets** (`swarm/sw run M175 swarm/M175/check/chart_check.py`, 12 s). At four
  random points (Gaussian rationals, barred symbols independent), with the jets Q^(2)..Q^(6) solved from C3 = 0,
  W11 = 0 and their s-derivatives: P' = D(P) in all seven components against the frozen `TStar4.lean`, and the
  frozen rows against the stored ones with the units of reading 7. Three negative controls fail.
- **Lean tests** (`QS/Tests/Levels.lean`): the layout of `jetVal`; `taylorCoeff` in degrees 0, 1; `multipole … 1`.

## 6. Witnesses

- **`QS.GenuineRows_witness_levels`: proved** (`QS/Proofs/GenuineRows_witness_levels.lean`, no `sorry`). The unit
  circle as an arc of B₁ = ∇(φ + z log R), the frame (inward normal, vertical vector), K = 1, and the profile that
  M171 proved to exist (`exists_profile_B1`). On the open set of a profile the residuals vanish, so every fibre
  coefficient is zero.
- **`QS.GenuineRows_witness`: proved from `QS.ProfileRelation`**, which is not proved
  (`GenuineRows_witness_of_profileRelation` in `QS/Proofs/GenuineRows_witness.lean`; the check reports
  "sorry: QS.ProfileRelation" for it). The only missing piece is (D) for the profile of the example, which the
  inverse function theorem gives without a formula. So the hypotheses of `GenuineRows` are known to be satisfiable
  together only modulo statement 4.
- No witness shows a field for which a level fails; the tests of §5 with a changed profile play that role outside
  Lean.

## 7. What is not stated, and why

- **c₅* and the P_n.** `Multipoles` stops at n = 4. The polynomial c₅* (1148 terms by M145) and the parts P₃, P₄,
  P₅ are in no source file; M145's checker computes them internally. Level 5 in 1 and 2 does not need them, because
  of reading 2.
- **"Level n adds n − 2 real conditions"** (the last clause of [9229f3d5]) and M145's relations (16) between the
  rows. They are the content of the proof of 1, not of its statement.
- **M145's corollary** on D-invariant sets (the non-genuine rows in Frac(Λ/I)): it belongs with the rows on the
  chart, not with the fields.
- **The four rows H13, H22, H31, H40 on the chart** (R₄..R₇ of M146): the frozen (T*_4) has four rows.
- **M146's `rows_jet.txt`** (the eight rows in chart coordinates with the jets r_j, s_j) is not among the data,
  though `definitions.md` #11 lists it as a source. No statement needs it: `ChartIdentities` relates the stored rows
  to the frozen ones directly. It is an intermediate of certificate 4, for the proof lane of H3.
- **Finite regularity** (M156's C⁶ flow box, and its counts of derivatives): reading 4.

## 8. Junk values, memory, rules

- **Junk values.** `taylorCoeff` and `partialFG` are `iteratedFDeriv`, zero where the function is not
  differentiable. In every statement the functions are C^∞ where they are differentiated: `B` on the open `N`,
  `h`, `w` at (1, 0) = (F, G)(σ(s)), so `residualH`, `residualW` composed with the tube are C^∞ at y = 0.
  `iteratedDeriv j Q` and `deriv K` (in `axisG`) are true derivatives once σ and the frame are smooth (the delicate
  step of 3). `K⁻¹` is the inverse because K ≠ 0 is assumed (1, 2, 6, 7) or follows (8); `LevelTwo` uses no row.
  `logProfile w` is `log(w/w(1,0))`, positive argument near (1, 0). The denominators are positive literals. In
  `jetVal`, an index `n + 20` reads `Q (n/2)` or `Q̄ (n/2)` by parity; the rows use indices ≤ 33.
- **Memory.** 2 GB was enough for every file and check of this lane. It was not enough for `lean/check.sh` in a
  fresh worktree: its full build includes `QS/Proofs/CertA1.lean` (M169), which was killed at 2 GB here (built
  alone, one thread, 17:47). The orchestrator then copied the main checkout's built modules into the worktree, and
  the check passed at 2 GB (17:51 and again at the end).
- **Rules.** (a) `lake build` with several targets on four cores starts several Lean processes, each mapping about
  1.3 GB of imports, and is killed at 2 GB; `LEAN_NUM_THREADS=1` makes it build one module at a time. `lean/README.md`
  says "one Lean process at a time" but not this. (b) In a `module` file, `#guard` on data needs `meta import` of
  the data file next to `import`. (c) `lean/README.md` describes `QS/Tests/` as "`#eval` tests of the data";
  `QS/Tests/Levels.lean` holds `example`s about definitions instead.
