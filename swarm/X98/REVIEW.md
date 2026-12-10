# Review of X98: formal germs, the formal leaf, and the K4 surface statements

Referee (Opus), 9 Dec 2026, 19:48-20:05, worktree `~/Code/mhd_wt/X98` at b80fb97, cores 0-3, 4 GB. Tiers (the user,
9 Dec): **careful** for `QS.TStar.IsGerm` and `QS.PlaceLeaf` with their witnesses
(`rules/lean/STATEMENT_REFEREE_CAREFUL.md`), **light** for every other row `draft X98`
(`rules/lean/STATEMENT_REFEREE_LIGHT.md`). Blind step first: `review/back_translation.md` (19:50), written from the
blind packet `review/blind/` and Mathlib only, before I opened `BRIEF.md`, `result.md`, `lean/statements/PlaceLeaf.md`
or the sources. Then read: `BRIEF.md`, `NOTES.md`, `INBOX.md`, `result.md`, `lean/statements/PlaceLeaf.md`, M176
`b400eeac_place.md` (all), `K4_sheet.md` (all), M176 `REVIEW.md` (all), M174 `result.md` §9 and `REVIEW.md` §3,
NPN §5 (P3)-(P5), the frozen `TCore`, `TConstCurv`, `TCurveOfLeaves`, `PlaceInduced`, `PlaceShift`, `Places.lean`.
My files: `review/` (listed in §7).

## 0. Verdicts

| Statement | Tier | Verdict |
|---|---|---|
| `QS.TStar.IsGerm` (`QS/Defs/IsGerm.lean`) | careful | **FAITHFUL** |
| `QS.PlaceLeaf` | careful | **FAITHFUL** (and true as stated: §1.3) |
| `QS.IsGerm_witness` (proved) | careful | **FAITHFUL**; a real test of `IsGerm` and of G2's hypotheses |
| `QS.PlaceLeaf_witness` (proved) | careful | **FAITHFUL**; a real test of `PlaceLeaf`'s hypotheses (s = -1) |
| `QS.GermCellII` (G1) | light | FAITHFUL |
| `QS.GermTypeIIFirst` (G2) | light | FAITHFUL |
| `QS.PlaceShiftTX` (2.1) | light | FAITHFUL |
| `QS.NoTransversalTX` (2.3) | light | FAITHFUL |
| `QS.RegularSlope` (2.4) | light | FAITHFUL |
| `QS.RegularBoundedCentre` (2.5) | light | FAITHFUL |
| `QS.RegularSubwall` (2.5) | light | FAITHFUL |
| `QS.RegularWallMoving` (2.6) | light | FAITHFUL |
| `QS.NoSurfaceAlgCentre` (2.7) | light | FAITHFUL |
| `QS.OneSlopeSurface` (2.8) | light | FAITHFUL |
| `QS.NoLogPoleTX` (2.9) | light | FAITHFUL |
| `QS.NoSurface` (2.10, (P3)) | light | FAITHFUL; fits `QS.TCore` (§3) |
| `QS.NoSurfaceOfLeaves` | light | FAITHFUL; true given its inputs (§3) |
| `QS/Data/GermOrbit.lean` | light | generator rerun: sha256 identical |
| `QS/Lib/LaurentDerivative.lean` | (helper) | only a helper of the two witnesses; three public declarations, all proved (§4) |

No edit is needed. §5 lists four optional docstring edits (graph ids). `lean/check.sh` PASS; 4 GB was enough for
everything (§6).

## 1. Careful tier

### 1.1 Blind reading (summary of `review/back_translation.md`)

- **IsGerm k ψ V** (K a field with `Algebra ℂ K`, ψ : ChartRing →ₐ[ℂ] K((T)), V ∈ K((T))): ψ kills `J k`, ψ∘D = V·d/dT∘ψ
  on the whole chart ring, V ≠ 0, ord ψ(t) > 0. A formal Laurent trajectory of D on the T* variety, rescaled time,
  entering t = 0. `LaurentSeries.derivative K` is `hasseDeriv K 1`, coefficient n ↦ (n+1)f_{n+1}: the true
  termwise derivative (Mathlib `LaurentSeries.lean` l. 116-182). t, c, d are units of the chart ring, so ψ(t) ≠ 0
  and `orderTop` is finite: no junk. Given the intertwining, "ψ kills J" is "ψ kills the four rows".
- **PlaceLeaf**: for every field F : Type over ℂ, ℂ-derivation δ, ℤ-valued additive valuation ν trivial on ℂ^×,
  shift s with `IsTransversal ν δ s` and p with ν p = 1, there is a ring map Ψ : F → κ_ν((T)) that is injective,
  sends c ∈ ℂ to the constant res(c), p to T, preserves order on all of F, has constant coefficient res(g) on O_ν,
  ord Ψ(δp) = s + 1, and Ψ(δf) = Ψ(δp)·Ψ(f)′. `valRing ν` = {ν ≥ 0} (the order dual in `toValuation` checked in
  `Valuation/Basic.lean` l. 1116, `ValuationSubring.lean` l. 434). No junk: ν(δp) = 1 + s is finite.
- Witnesses: at k = 0, a Laurent solution with V = 1 meeting five order conditions; on ℂ((T)), ord is trivial on
  ℂ^×, ν(T) = 1, d/dT is transversal at -1.

### 1.2 Compare: Lean, sources, English text

Sources: M176 `b400eeac_place.md` §4 "Definition (germ)" and §3 Lemma L (i)-(iii); `K4_sheet.md` §2.2 and §2.3
("Germ"); M176 `REVIEW.md` §2 item 2; M174 `result.md` §9. English text: `lean/statements/PlaceLeaf.md`.

| # | Difference | Class | Flagged by the lane |
|---|---|---|---|
| G-1 | "K ⊇ ℂ" is `[Algebra ℂ K]` (a field map from ℂ is injective) | harmless | yes (item 4) |
| G-2 | V ∈ K((τ))^× is `V ≠ 0` | harmless (a field) | yes (item 4) |
| G-3 | M174 §9 speaks of a kernel of transcendence degree 2; the definition (M176 §4, sheet) has no dimension condition, nor does the Lean | harmless: M176 §4 is the source; G1, G2 are meant for all germs | yes (item 4) |
| G-4 | M174 §9 "`Moving` becomes V ≠ 0 with ψ not constant": the Lean has V ≠ 0 and ord ψ(t) > 0, which makes ψ(t) nonconstant | harmless | no (not needed) |
| L-1 | Lemma L assumes a place (`IsPlace`: also divisorial) of F′ ⊇ ℂ(S) finite; the Lean assumes only ν trivial on ℂ^×, `IsTransversal`, ν p = 1, F any field in `Type` | harmless: more general, still true (§1.3); REVIEW §2 item 2 asked for exactly this hypothesis | yes (item 3) |
| L-2 | "transversal with exact shift k" (M152 Lemma 0: ∂̄ = 0 at the exact shift, φ ≠ 0) is the frozen `IsTransversal` | harmless: equivalent (units: coefficient at order k is ∂̄ḡ = 0, so ν(Dg) > k; ν f = n ≠ 0: coefficient nφf₀ ≠ 0) | no (frozen M174 definition) |
| L-3 | "Ψ extends **uniquely**": the Lean states existence only | harmless: the clauses determine Ψ (coefficient j of Ψ(g) is res(θ^j g)/j!, θ = δ/δp) and no user needs uniqueness | yes (item 2, marked (C)) |
| L-4 | Lemma L (ii) "the coefficient of τ^{ν(f)} in Ψ(f) is lc(f)" is not stated | harmless: it follows from Ψ(p) = T, multiplicativity and the constant-coefficient clause applied to p^{-ν f}f | no |
| L-5 | "ℂ-algebra homomorphism, Ψ(c) = c" is "Ψ(c) = constant series res(c)" | harmless: `ResField ν` has no ℂ-algebra instance; the English text says how ℂ sits in κ | yes (item 3) |
| L-6 | Injectivity and ord V = s + 1 are stated though implied | harmless redundancy | yes (item 3, for V) |
| E-1 | English text vs Lean, both objects | none found: every clause of `PlaceLeaf.md` "The germ" and "The formal leaf" is a clause of the Lean, with the same quantifiers; the two source quotes are verbatim from M176 §4 and §3 (iii) | — |

No error, no open ambiguity in the careful pair.

### 1.3 Truth, satisfiability, triviality

- **PlaceLeaf is true as stated** (blind proof, which is Lemma L's): θ := δ/δ(p) has θ(p) = 1; transversality gives
  ν(θg) ≥ 0 on units and ν(θf) = ν f − 1 when ν f ∉ {0, ⊤}, so θ(O_ν) ⊆ O_ν. The Taylor map
  Φ(g) = Σ res(θ^j g)/j! τ^j (κ_ν ⊇ ℚ since ℂ → κ_ν is a field map) is a ring map O_ν → κ_ν[[τ]] with Φ(p) = τ,
  Φ(c) = res(c), constant term res(g), Φ∘θ = d/dτ∘Φ, and ord Φ(g) = ν(g) (θ lowers ν by exactly one at each of the
  first ν(g) steps). Extend to F = Frac O_ν. No divisoriality, finiteness or completion is used, so the generality of
  L-1 costs nothing.
- **Hypotheses met:** `PlaceLeaf_witness` (proved). **Not trivial:** Ψ must be built.
- **IsGerm satisfiable:** `IsGerm_witness` (proved), K = ℂ, V = 1. **Not trivial:** four real constraints.

### 1.4 Witnesses

- `IsGerm_witness`: ψ = the zero-constant orbit (t, c, d, a, u, v, η) = (−τ²/4, 1/(2τ), 1/(2τ), 0, −1/τ, −1/τ, 0) (M174
  REVIEW §3; M176 REVIEW's positive control). The proof checks, in the kernel, on the **frozen** tables of `TStar4`:
  each field component is the monomial e·q·τ^{e−1} (so ψ∘D = d/dτ∘ψ on all of the chart ring, by induction on
  polynomials), and each row block is homogeneous with the block sums of `GermOrbit.lean`, which add to 0; then
  `J_le_iff_rows` gives J ⊆ ker ψ. The data file only holds expected values that the proof recomputes. The five order
  conditions are **literally the five hypotheses of `GermTypeIIFirst`** (checked against its file), with
  `IsAlgClosed ℂ`; at k = 0 G2's conclusion reads 2·0² = 0, consistent. It lies off the guard of G1 (δh_F = 0), so it
  is not a witness for G1, as the lane says.
- `PlaceLeaf_witness`: ℂ((τ)), `HahnSeries.addVal`, δ = d/dτ (built as `laurentDerivation ℂ`): trivial on ℂ^×,
  ν(τ) = 1, `IsTransversal` at s = −1. It tests the hypotheses only (as a witness should), at one shift.
- Both proofs: standard axioms only (`review/axioms.txt`). `IsGerm_witness` rebuilt from source: 132 s, 1.54 GB peak,
  exit 0 (`review/isgerm_witness_rebuild*.txt`). Generator rerun: identical file, sha256 `12fd9126…166c4`
  (`review/regen_germ_orbit.txt`; output redirected into `review/`, then removed).

## 2. Light tier

Each Lean statement read beside `K4_sheet.md` §2 with M176 REVIEW §2 (hypotheses, conclusion, quantifier order,
domains, real/complex, junk). CC = `I.IsPrime`, `J k ≤ I`, `IsDStable k I`, `Moving k I`, F′ finite over
`FunctionField I` with the scalar tower, δ with `IsInduced`, ν with `IsPlace`. GTX = `trdegMod I = 2`,
`0 < val t`, `ResidueIndep ν ![x]`.

| Statement | Sheet | Guard (Lean = sheet/brief) | Check |
|---|---|---|---|
| G1 `GermCellII` | 2.3 G1 | δh_F ≠ 0 (brief's decision; sheet δ ≠ 0) | hypotheses ord x ≥ 0, ord ℓ < 0; conclusions 2 ord ℓ + ord t = 0, ord(tℓ²+1) > 0, ord z ≥ 0 with z = `spin` = 2(c−d)+δt/2 (= M176's z = 2(c−d) − βt) ✓ |
| G2 `GermTypeIIFirst` | 2.3 G2 | none ✓ | five order hypotheses, conclusion 2(coeff₀ ψ(x))² = h_F in K ✓. Lemmas A and I hold at all constants (A: spectrum constant-free; I: identity over ℚ[unknowns, constants]) |
| `PlaceShiftTX` | 2.1 | none ✓ | ∃ s : ℤ, s = min(val ℓ, val Dx), exact shift, transversal if val ℓ < val Dx, else graded data with ∂̄X ≠ 0 for every uniformizer. `IsGraded` fixes ∂̄ on residues, so ∃ vs. "the" agree (lane item 7) ✓. Finiteness: GTX makes t, x algebraically independent, and `Moving` then excludes ℓ = Dx = 0 |
| `NoTransversalTX` | 2.3 | δh_F ≠ 0 ✓ | CC, GTX, val ℓ < 0, val ℓ < val Dx → False ✓ |
| `RegularSlope` | 2.4 | δ ≠ 0 ✓ | CC, 0 < val t, `IsDRegular` → val x ≥ 0 ∧ val(tz) ≥ 0 ∧ (ResidueIndep → val t + 2 val z ≥ 0) ✓ |
| `RegularBoundedCentre` | 2.5 | δ ≠ 0 ✓ | c, d bounded → ∃ b ∈ ℂ, val(x − b) > 0 ✓ |
| `RegularSubwall` | 2.5 | δ ≠ 0 ✓ | val z < 0, val(tz²) > 0 → False ✓ (0 < w < 1) |
| `RegularWallMoving` | 2.6 | δh_F ≠ 0 ✓ | val t + 2 val z = 0 → False ✓ |
| `NoSurfaceAlgCentre` | 2.7 | δh_F ≠ 0 ✓ | trdeg 2, t not constant, ∃ P ≠ 0 with P(t, x) ∈ I → False ✓ |
| `OneSlopeSurface` | 2.8 | δ ≠ 0 ✓ | a or a + δt constant mod I → trdeg ≤ 1; no `Moving`, as the sheet. True without `Moving` too: with a ≡ a₀, level two gives ct ∈ ℂ (b ≡ b₀: dt ∈ ℂ), and a stationary component is then a function of t |
| `NoLogPoleTX` | 2.9 | δ ≠ 0 ✓ | CC, GTX, val Dx < 0, val Dx ≤ val ℓ → False ✓ |
| `NoSurface` | 2.10 | δh_F ≠ 0 ✓ | CC (no place) → `trdegMod I ≠ 2` ✓ = NPN (P3) in ideal form |
| `NoSurfaceOfLeaves` | 2.10 tree | — | `TConstCurv → NoSurfaceAlgCentre → PlaceShiftTX → RegularSlope → RegularBoundedCentre → RegularSubwall → RegularWallMoving → NoTransversalTX → NoLogPoleTX → NoSurface` ✓ |

Junk values: every strict "< 0" and every equation with an integer forces a finite valuation; "≥ 0" and "> 0" keep
their meaning at ⊤ (a function in I is bounded, of positive order); `2 •` is addition in ℤ ∪ {⊤}; t, c, d are units.
`trdegMod I` is a cardinal, compared with 1, 2 correctly. Nothing found. The lane's readings (result.md §2, items
1-12) are all correct readings of the sheet with the review's corrections; items 1 and 2 (marked (C)) change nothing
(1 is the brief's decision, 2 is L-3).

## 3. The composition and the top node

**NoSurface fits `QS.TCore`.** Same binders, same guard, same CC; conclusion `≠ 2` against `< 2`. So `TCore → NoSurface`
trivially, and NoSurface is the dimension-2 part a K5 composition of `TCore` needs. Its truth is (P3) [0e11e0c0];
since the frozen `TCore` implies it, it is no riskier than `TCore`.

**NoSurfaceOfLeaves is true given its inputs** (I traced the case split; a proof lane must supply the steps in
italics). Fix k with δh_F ≠ 0, I as in CC, trdeg 2.
1. `ConstMod I t` contradicts `Moving` by `TConstCurv` (guard δ ≠ 0 ✓).
2. ∃ P ≠ 0 with P(t, x) ∈ I: `NoSurfaceAlgCentre` (guard ✓, trdeg 2, ¬ConstMod t ✓).
3. Else t, x are algebraically independent in F = `FunctionField I`, F/ℂ(t, x) is finite. *Take F′ = F (the instance
   hypotheses hold: `review/control.lean`), δ from the frozen `PlaceInduced`, and ν a normalized extension of the
   t-adic valuation of ℂ(t, x) (Chevalley; Mathlib has `LocalSubring.exists_le_valuationSubring`,
   `Mathlib/RingTheory/Valuation/LocalSubring.lean` l. 111; discreteness and the residue degree for a finite extension
   are still to be done). It is `IsPlace` (residue field finite over ℂ(X), so r = 1) and satisfies GTX.*
4. `PlaceShiftTX` gives s = min(val ℓ, val Dx).
   - s ≥ 0: `HasShift ν δ 0`, hence `IsDRegular` (frozen `PlaceShift`). `RegularSlope`: val x ≥ 0 and
     val t + 2 val z ≥ 0. If val z ≥ 0: c − d = (z − δt/2)/2 and c + d = x − ℓ/2 are bounded (val ℓ ≥ s ≥ 0), so c, d
     are; `RegularBoundedCentre` gives val(x − b) > 0, against `ResidueIndep` with P = X − b
     (`toExt` of a scalar is the scalar: `review/control.lean`). If val z < 0 and val t + 2 val z > 0:
     `RegularSubwall`. If val t + 2 val z = 0: `RegularWallMoving` (guard δh_F ✓).
   - s < 0: val ℓ < val Dx gives val ℓ = s < 0, `NoTransversalTX` (guard ✓); otherwise val Dx = s < 0 and
     val Dx ≤ val ℓ, `NoLogPoleTX`.

Every input's hypotheses are supplied; the guards of the inputs are δ ≠ 0 or δh_F ≠ 0, both implied. As for every
exclusion on (N)'s route, the full hypotheses are expected to be unsatisfiable at δh_F ≠ 0 (that is (T*)); the frozen
`TParts_witness_moving` shows that all of CC except `J k ≤ I` can be met inside the guard, so the rows carry the
content, not a degenerate hypothesis.

**The case proofs' hypotheses** (inputs that enter through proofs, not through `NoSurfaceOfLeaves`):
- `NoTransversalTX` from `PlaceShiftTX` (transversal at s = val ℓ), `PlaceLeaf` (F′ : Type ✓, ν trivial on ℂ and a
  uniformizer from `IsPlace` ✓), then ψ = (κ → K)∘Ψ∘`toExt`, K = `AlgebraicClosure (ResField ν)`: `IsGerm` holds
  (J ⊆ I is killed; `IsInduced` gives the intertwining with V = Ψ(δp) ≠ 0; ord ψ(t) = val t > 0) **once K carries the
  ℂ-algebra structure c ↦ ι(res c)**, which no instance provides (`review/control.lean`, commented example). G1
  (guard ✓, ord x = 0, ord ℓ < 0) gives bounded spin, hence G2's bounded c − d (c − d = (z − δt/2)/2); G2 gives
  2X² = h_F in K, so in κ, against `ResidueIndep` with P = 2X² − h_F. ✓
- `NoSurfaceAlgCentre` uses `OneSlopeSurface` (guard δ ≠ 0 ✓, conclusion trdeg ≤ 1 against 2 ✓).

## 4. `QS/Lib/LaurentDerivative.lean`

Public: `laurentDerivative_mul` (derivative(fg) = f·g′ + g·f′, the product rule), `laurentDerivation K`
(`Derivation K (LaurentSeries K) (LaurentSeries K)` with `toFun = LaurentSeries.derivative K`, an exposed `def`), and
`laurentDerivation_apply` (rfl). All proved, standard axioms only (`review/axioms.txt`); used only by the two witness
proofs (grep). It states nothing about this project and has no `sorry`, so no other lane can cite an unreviewed claim
through it; a citation would rest on a kernel-checked, correctly stated product rule. Proof lanes of `PlaceLeaf` and
`NoTransversalTX` will likely want it.

## 5. Exact edits (optional, docstrings only)

README asks the docstring for the graph id. Four files lack one; none changes a statement.
- **E1** `QS/Defs/IsGerm.lean`: `/-- M176, \`b400eeac_place.md\` §4. A formal germ` →
  `/-- M176, \`b400eeac_place.md\` §4 (the place form of [b400eeac]). A formal germ`.
- **E2** `QS/Statements/PlaceLeaf.lean`: `/-- \`swarm/M176/b400eeac_place.md\` §3, Lemma L, and` →
  `/-- \`swarm/M176/b400eeac_place.md\` §3, Lemma L (clause L of [b3997828] as proposed in M176 REVIEW §3), and`.
- **E3** `QS/Statements/PlaceShiftTX.lean`: `/-- \`swarm/M176/K4_sheet.md\` §2.1, Lemma T (` →
  `/-- \`swarm/M176/K4_sheet.md\` §2.1, Lemma T ([b3997828] as proposed in M176 REVIEW §3; `.
- **E4** `QS/Statements/GermTypeIIFirst.lean`: `(\`swarm/M176/K4_sheet.md\` §2.3, G2).` →
  `(\`swarm/M176/K4_sheet.md\` §2.3, G2; [58f63063] (ii)).`

The M176 REVIEW §3 entries are not yet in the graph (`swarm/sw facts show b3997828`, `b400eeac`, `58f63063` have no
M176 item), so E2-E4 may wait for them.

## 6. The check

- `swarm/sw lean X98 lean/check.sh` at b80fb97 (`review/check.txt`): **PASS**, exit 0, 25 s; 151 rows, 133 frozen,
  every hash matches; 0 forbidden constructs; build exit 0; axioms standard. Status: `IsGerm_witness.proof` and
  `PlaceLeaf_witness.proof` **proved**; the 15 other X98 proofs are their named `sorry`, as the brief asks. Peak RSS
  4.16 GB as `/usr/bin/time` reports it (the run was not stopped by the 4 GB cap; the figure likely counts mapped
  `.olean` files, as the lane noted).
- Fresh rebuild of `QS/Proofs/IsGerm_witness.lean`: 132 s, 1.54 GB, exit 0.
- Only additions: the lane added files and register rows, changed no existing line (`git diff 2dc4c14 b80fb97`).
- **Memory: 4 GB was enough for every check.**

## 7. Ambiguities for the user

1. `PlaceLeaf` without `IsPlace` and without uniqueness (L-1, L-3): keep (true in this generality, easier to use).
2. G1, G2 are universe-polymorphic in K (`Type*`), the place statements use `Type`: harmless; keep.
3. The ℂ-algebra structure on `AlgebraicClosure (ResField ν)` that `NoTransversalTX`'s proof needs: README forbids
   "local or scoped instances"; `check.py` (l. 199-200) flags `local instance`, `scoped instance` and `instance`
   outside `QS/Defs/`, not `letI`. Readings: (a) `letI` inside a proof is allowed; (b) pass it with `@`/named
   arguments. Recommend (a), said explicitly in the README, before the proof lane starts.
4. Optional: a composition `PlaceShiftTX → PlaceLeaf → GermCellII → GermTypeIIFirst → NoTransversalTX` (and
   `OneSlopeSurface → … → NoSurfaceAlgCentre`) would make the case proofs' inputs explicit, as `NoSurfaceOfLeaves`
   does for (P3). The brief did not ask for it; recommend only if the proof lanes are split.

## 8. Bearing on other lanes and the graph

- **K5** (`TCore` from its parts): `NoSurface` is ready as an input (same binders as `TCore`).
- **Proof lanes:** `PlaceLeaf` is the Taylor-map construction (§1.3), no completion; the frozen `PlaceCurve` follows
  from it (M176 REVIEW §1 item 2). `NoSurfaceOfLeaves` needs a generic place (Chevalley, Mathlib
  `LocalSubring.exists_le_valuationSubring`) plus discreteness of the extension to a finite extension. Ambiguity 3
  must be settled for `NoTransversalTX`.
- **Graph:** `IsGerm_witness` is a kernel-checked proof that the zero-constant orbit solves the field exactly and
  kills J (all four rows and all their D-iterates): exact, Lean-checked evidence for the orbit of M174 REVIEW §3 /
  M176 REVIEW §1 item 4, if it is recorded. The M176 REVIEW §3 entries are still to be merged (E2-E4).
- Nothing here touches X99 or M177 that I can see.

## Files (`swarm/X98/review/`)

`back_translation.md` (blind, 19:50); `blind/` (packet); `check.txt`, `check_time.txt`; `isgerm_witness_rebuild.txt`,
`isgerm_witness_rebuild_time.txt`; `axioms.lean`, `axioms.txt`; `control.lean`, `control.txt` (instances of
F′ = `FunctionField I`, `toExt` of scalars, universe of G1/G2); `regen_germ_orbit.py`, `regen_germ_orbit.txt`.

## Addendum, 9 Dec 2026 20:02 (the applied edits, commit c4ec94f)

**FAITHFUL.** `git diff b80fb97 c4ec94f -- lean/` changes exactly four files, docstring lines only: E1
(`IsGerm.lean`) and E4 (`GermTypeIIFirst.lean`) are my text verbatim; E2 (`PlaceLeaf.lean`) and E3
(`PlaceShiftTX.lean`) are my text verbatim with one line break inserted (before "and `swarm/M176/REVIEW.md`" and
before "`swarm/M176/b400eeac_place.md` §2)."). No Lean code, register row or other file under `lean/` changed; every
edited line is at most 120 characters; the committed `REVIEW.md` and `review/` are identical to mine.
