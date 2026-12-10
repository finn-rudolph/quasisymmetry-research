# X103 review: proof referee of track H2 (`ChartIdentities`, `BridgeOfHierarchy`, `Hierarchy`)

Referee of the proof lane X103 (brief `swarm/X103/BRIEF.md`), following `rules/lean/PROOF_REFEREE.md`. Lane branch
X103, last commit f8b7738. The last commit that changes Lean is d563e3d. Files of this review: `swarm/X103/review/`.

**Verdict.** `ChartIdentities` and `BridgeOfHierarchy` are proved, and the check passed. `Hierarchy` (and through it
`Bridge`, `QZero` and `N`) rests on exactly two named `sorry` lemmas, `QS.Hierarchy.ResidualSeries.cubic_rows` and
`QS.Hierarchy.ResidualSeries.quartic_rows`. Both are exact, plausibly true, and smaller than what they stand in for.
**Both ACCEPTED as named gaps.**

## 1. The check

Not run locally. `QS.Proofs.ChartRowH04Division` needs about 10.5 GB to build, more than this machine has. The full
`lean/check.sh` ran on the cluster at d563e3d982b1c7c9339c9b3cb399ef3a8b668041: job 32558584, log
`rounds/R20/cluster_out/X103_full_check2/full_check2_32558584.txt` (branch swarm). The log confirms the commit
("X103 commit d563e3d… (expected d563e3d)"). Summary:

| Step | Result |
|---|---|
| 1. register and hashes | 210 rows, 189 frozen; 448 project files |
| 2. forbidden constructs | 0 hits |
| 3. build | exit 0; 66 declarations use `sorry`, including `QS/Proofs/HierarchyCoefficients.lean:57` and `:93` (the two lemmas) |
| 4. axioms | 6614 declarations checked; only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in `QS/Proofs/` |
| result | **PASS**, `exit check.sh 0`; 5 min 10 s, peak RSS 4.2 GB |

**Lean unchanged since the checked commit.** `git diff --stat d563e3d f8b7738 -- lean/` is empty. The four commits
after d563e3d change only `swarm/X103/{INBOX,NOTES,check,result}`, and the worktree is clean
(`review/frozen_deps.txt`).

**Cached chart artifacts.** The run's peak of 4.2 GB is below the 10.4 GB that `ChartRowH04Division` needs from
source. So the check replayed that module's artifacts from the earlier job in the same cluster checkout. The
from-source evidence is job 32551911 at acff89e (`rounds/R20/cluster_out/X103_whole_checks2/`). Both
`ChartJetStepR6` (37 s, 5.9 GB) and `ChartRowH04Division` (75 s, 10.4 GB) built there with exit 0, and the job checked
that neither target file contains `sorry`. I checked that none of the 36 modules in the import closure of those two
targets changed between acff89e and d563e3d (`review/frozen_deps.txt`). Lake's trace hashes therefore make the replay
sound. The merge check from a fresh tree needs about 10.5 GB.

## 2. Status table (rows that bear on this lane; the full table is in the log)

```
QS.ChartIdentities.proof     frozen   proved
QS.BridgeOfHierarchy.proof   frozen   proved
QS.Hierarchy.proof           frozen   sorry: QS.Hierarchy.ResidualSeries.cubic_rows, QS.Hierarchy.ResidualSeries.quartic_rows
QS.Bridge.proof              frozen   sorry: QS.Hierarchy.ResidualSeries.cubic_rows, QS.Hierarchy.ResidualSeries.quartic_rows
QS.QZero.proof               frozen   sorry: QS.Hierarchy.ResidualSeries.cubic_rows, QS.Hierarchy.ResidualSeries.quartic_rows, QS.QZeroJets, QS.QZeroOfHierarchy
QS.N.proof                   frozen   sorry: QS.ConstCurvAlgebraic, QS.ConstCurvNoPole, QS.CurveNoPoleI, QS.CurveNoPoleII, QS.CurveNoPoleIII, QS.CurvePoleCells, QS.Hierarchy.ResidualSeries.cubic_rows, QS.Hierarchy.ResidualSeries.quartic_rows, QS.QZeroJets, QS.QZeroOfHierarchy, QS.TConstCurvOfLeaves, QS.TCore, QS.TCurveOfLeaves, QS.TopInputs
```

The two lemmas are the only gap below `Hierarchy`. I ran my own `#print axioms` check
(`review/axioms_check.lean`, output `review/axioms_check.txt`; built at 4 GB, no chart module in the closure).
`ResidualSeries.Satisfies`, `exists_residual_series`, `physicalTaylorAxis`, `ProfileSeries.physical_normalized` and
`level_three_iff` use only the three standard axioms. `sorryAx` enters only through `cubic_rows` and `quartic_rows`,
and from them `cubic_residual_half`, `quartic_residual_half` and `Hierarchy.proof`. These are the only `sorry`s in
the lane's files.

## 3. The two `sorry` lemmas (`lean/QS/Proofs/HierarchyCoefficients.lean`)

```lean
theorem ResidualSeries.cubic_rows {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) {s : ℝ} (hs : s ∈ I) :
    A.W 1 1 s = jetValue JetRows.W11 JetRows.W11_den (x s) ∧
    A.H 0 3 s = jetValue JetRows.H03 JetRows.H03_den (x s) ∧
    A.H 1 2 s = jetValue JetRows.H12 JetRows.H12_den (x s) := sorry

theorem ResidualSeries.quartic_rows {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 4) {s : ℝ} (hs : s ∈ I) :
    A.W 1 2 s = jetValue JetRows.W12 JetRows.W12_den (x s) ∧
    A.H 0 4 s = jetValue JetRows.H04 JetRows.H04_den (x s) ∧
    A.H 1 3 s = jetValue JetRows.H13 JetRows.H13_den (x s) ∧
    A.H 2 2 s = jetValue JetRows.H22 JetRows.H22_den (x s) := sorry
```

**What they stand in for.** `Hierarchy` at the steps 3 → 4 and 4 → 5 needs M145 (13): given the lower level and
the new pure W coefficient on the interval, the residual coefficients equal the rows. The lemmas supply one
direction of (13) for seven coefficients: W11, H03, H12 and W12, H04, H13, H22. Everything else is proved. That
includes the realization of the physical field by Taylor arrays (`exists_residual_series`), the profile composition,
the five conjugate rows (`HierarchyRowConjugation`), both directions of the two iff's, and all of level 3.

**`Satisfies x I n`** (`HierarchyResidualSeries.lean`) describes the arrays at a level-n step. `I` is open. On `I`,
the arrays satisfy the eight Bishop-coordinate equations: gradient (three), Laplace, norm, transport of F and G, and
volume. These are M145 (6), (7) in first-order form, with `.ds` read as `deriv` and products and transverse
derivatives to fibre degree 4. The letters `x` evolve by M145 (11): `rate` gives every polynomial in the letters the
derivative of `D`, with `Q_j' = Q_{j+1}` and the constants constant. The hypotheses also give K, K̄ ≠ 0 and the
axis values of the potential, scale, curvature, F and G (`potential 0 2 = Q/2`, `F 0 1 = K`, `G 0 1 = g`), the
profile data normalized to the letters (`h(1,0) = 0`, w₀ = 2i(Kḡ − K̄g), (D) at every order), level n (`lower_H`,
`lower_W`), and the pure coefficient `W 0 (n-1) = 0` on `I`.

**Exact.**
- `exists_residual_series` proves `A.H i j s = fibreCoeff (residualH B h) σ e₁ e₂ s i j` and the same for W, with
  `x = axisJets B σ e₁ e₂ (profileConstants h w)`. Then `jetValue p den (x s)` is literally `rowAt p den B σ e₁ e₂ h w s`
  (`QS/Defs/Levels.lean`). So each conjunct is, for the physical field, exactly an equality that the proved assembly
  in `Hierarchy.proof` consumes.
- The equalities are the right form, without units. `fibreCoeff f … a b` is the coefficient of ζ^a ζ̄^b
  (`QS/Defs/Tube.lean`). M145 (13) and §6 define `L4_Hab = [Z^a Z̄^b] R_3`, `L5_Hab = [Z^a Z̄^b] R_4`,
  `L4_W11 = [ZZ̄] S_2` and `L5_W12 = [ZZ̄²] S_3`, as monomial coefficients with no factorials and no unit. Only C3
  carries a unit (C3 = KK̄[ZZ̄]R₂), and the lane's level-3 proof uses that unit. The index pairs (1,1), (0,3), (1,2),
  (1,2), (0,4), (1,3), (2,2) match the files' row names and the assembly (`Fin` index i ↦ (i, n−i)).
- Signs and normalizations are fixed by proved facts in the same encoding: q₂ = (QZ̄² + Q̄Z²)/2, F₁ = KZ̄ + K̄Z,
  G₁ = gZ̄ + ḡZ, a = 1 − (KZ̄ + K̄Z)/2, K' = g − 2K̄Q, g' = h_F K − 2ḡQ, and w₀ = 2i(Kḡ − K̄g)
  (`physicalTaylorAxis`, `physical_normalized`, `LevelTwo`). These are M145 §2, §6 and M175 REVIEW §2. The quadratic
  analogue (C3 against the frozen table, `Quadratic.check_mixed` and `check_pure`) is kernel-checked in this
  encoding. This confirms the conventions against a frozen table.
- `Satisfies 3` is level 3 plus `S_{02} = 0` on I, and `Satisfies 4` is level 4 plus `S_{03} = 0`. These are exactly
  the hypotheses of the two steps, and no conclusion appears among them.

**Plausibly true.** The statement is about arbitrary arrays, not only physical ones. So I checked that the formal
system determines everything that the M145 §4 proof of (13) uses:
- *Degree bound.* R_4 needs the equations at these degrees: transport of G at 4, transport of F at 4, norm at 4,
  gradient at 4 (q₅ in X₄, Y₄), Laplace at 3 (the mixed part of q₅, M145 (8)) and gradient-s at 4 (T₄). S_3 needs
  volume at 3. All of these are within the `valid` bound. The only degree-5 coefficients that occur are G₅ and F₅,
  through ∂ₓ, ∂ᵧ at degree 4, and both are multiplied by X₀₀ = Y₀₀ = 0. That follows from the gradient equations at
  degree 0 with `potential 0 1 = potential 1 0 = 0`, as in Lemma B (10).
- *Multipoles.* The pure coefficient of S_{n−2} is −2in(n−1)K̄²(c_n − c_n*) (Lemma M (12)), with K̄ ≠ 0. So
  `lower_W` (S₁ = 0, and S₂ = 0 at n = 4) and `pure` fix c₃, c₄ and c₅ as polynomials in the letters at every
  t ∈ I.
- *Derivatives.* Every coefficient whose `deriv` enters is, on the open set I, a polynomial in the letters after
  these substitutions. Its derivative at s is therefore fixed by `rate`, through `EventuallyEq.deriv_eq`. This is
  M145's "c_n' = Dc_n*, since the identity holds on the whole arc and (11) makes the evaluation differential". The
  `deriv` junk value never enters.
- *Profile.* h(F,G) to degree 4 needs h-partials of order at most 4. By (3) with `h 0 0 = 0`, these use h_F, …,
  h_FFFF and L to order 3 only. These are exactly the letters 7–19 that `Normalized` ties to the profile data, and
  w(F,G) to degree 3 needs L to order 3.
- *Rows.* The frozen tables were generated from `swarm/X73/brief/res_L45.json`, sha256 70534653…, as recorded in the
  `JetRowsL34.lean` header and the register. That is the file M145's checker compares with the rows it derives from
  the PDE. My replay (`review/m145_hierarchy_check_replay.txt`, exit 0, ALL CHECKS PASS) reads the same sha256. In it,
  (13) agrees symbolically for all thirteen rows, including the seven here. (17) shows that W12, W21 and H22 are
  free of the quintupole, while H04 and H13 need X5 and its derivative. Both are available, because `pure`
  (S₀₃ = 0) holds on the open I.

I see no hypothesis that the arrays could satisfy while the identity fails, and no reason to doubt the rows.

**Smaller than the target.** The lemmas contain no field, curve, frame, smoothness, profile function, iff or
conjugate row. Each is one direction of (13), for three (resp. four) coefficients of a formal system. They do not
restate `Hierarchy`. Their only hypothesis, `A.Satisfies x I n`, is supplied by `exists_residual_series`, which is
proved with the standard axioms. So its users can supply it.

**Verdicts.** `cubic_rows`: **ACCEPTED** (exact, plausibly true, smaller). `quartic_rows`: **ACCEPTED** (exact,
plausibly true, smaller).

**Two remarks for whoever proves them (no defect).**
1. W11 needs no c₄ (M145 (12): mixed parts of S₂ have no c₄), so it is the cheapest first target, as the lane says.
2. In `quartic_rows`, only H04 and H13 need c₅* (1148 terms). M145 §5 ("the smallest certified input", (16), Lemma
   H″) offers a route that avoids c₅*: W12 and H22 from (13), then H04 and H13 from (16). That route needs the
   transport identity (4) in Lean. Which route is cheaper is the next lane's choice.

## 4. GAPs

The lane declares none. result.md: "The source proof revealed no mathematical gap or counterexample." I found none.

## 5. Proposed changes to frozen statements (not mine to accept; for the user)

- result.md, §Hierarchy last paragraph, and §Chart: an optional change to `QS.ChartIdentities`, which the lane calls
  a "strengthening". It would keep smooth Q, Q̄, the equations for K', K̄', g', the determinant equality, the chart
  units, and C3 = W11 = 0 on the interval. It would drop the separate smoothness of K, K̄, g, ḡ, the ḡ evolution and
  the separate nonzero-determinant hypothesis, which the lane reports unused, and it would require the four raw rows
  only at the selected point. The lane notes that the frozen statement already suffices for the bridge, so nothing
  depends on this.

## 6. The lane's data, definitions and generators

New files: 20 under `lean/QS/Data/` (`ChartJet*`, `ChartRow*`) and `lean/QS/Defs/JetExpressions.lean`, with 21
`draft X103` rows in `lean/STATEMENTS.md`, and the generators `lean/gen/chart_jets.py` and `chart_row_cert.py`.

**No frozen statement depends on them.** The import closure of the 189 frozen files contains exactly those 189
modules and none of the 21 new ones (`review/frozen_deps.py`, output `review/frozen_deps.txt`). The new files are
imported only by `QS/Proofs/`, `QS/Lib/` and other new `QS/Data/` files. `JetExpressions` is imported by
`QS.Lib.JetPolynomial` and `QS.Proofs.HierarchySeries`. So they need no statement review. The kernel checks every
proof that uses them, and the generators' correctness does not bear on soundness.

Small observations, none blocking:
- `QS/Data/ChartRowRelations.lean` imports `QS.Lib.ChartRowDivision`, a file of theorems. A data file depending on
  `QS/Lib/` is an unusual direction, but harmless.
- `JetExpressions` holds only syntax types (`JetPoly`, `Formula`) and their arithmetic instances. It sits in
  `QS/Defs/` because instances are allowed only there. It was moved there after job 32556063 failed on instances in
  `QS/Lib/` and `QS/Proofs/`.
- All 21 files are under 2 MB. The largest is `ChartRowH04Cofactors1.lean` at 1.85 MB.
- Whether the 21 draft rows are frozen at merge is the orchestrator's call. Nothing frozen depends on them.

## Evidence line

Lean: QS.ChartIdentities, commit d563e3d, check passed
Lean: QS.BridgeOfHierarchy, commit d563e3d, check passed

(Cluster job 32558584; lean/ is identical at the lane's last commit f8b7738. `QS.Hierarchy`, and with it
`QS.Bridge`, is not proved: it rests on `QS.Hierarchy.ResidualSeries.cubic_rows` and `quartic_rows`, both ACCEPTED
as named gaps above.)
