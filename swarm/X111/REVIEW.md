# Proof review of X111: the surface case up to `QS.NoSurface` (R20, K4a)

Proof referee, 10 Dec 2026, about 16:50 to 17:25. Worktree `~/Code/mhd_wt/X111`, branch X111, commit `77bd809`, clean
before the review (only `swarm/X111/review/` and this file added). Cores 0-3, `SW_MEM_GB=4`.

## 1. The check

`SW_MEM_GB=4 swarm/sw lean X111 lean/check.sh`: **PASS**, exit 0. Log: [review/check.txt](review/check.txt).

- Register and hashes: 190 rows, 190 frozen, all hashes match. The lane changed no file in `QS/Defs/`,
  `QS/Statements/` or `QS/Data/`. It added 12 files under `QS/Lib/` and 9 under `QS/Proofs/`, filled the 9 proof
  files, and made one private lemma of `QS/Lib/LaurentDerivative.lean` public (renamed `laurentDerivative_ofPowerSeries`).
- Forbidden constructs: 0 hits. `QS/Proofs/StationaryChartFaces.lean` uses `decide +kernel`, which is allowed.
- Build: exit 0. Of the 52 declarations with `sorry`, five are this lane's: the named lemmas below. All the others
  are whole proofs of frozen statements that belong to other lanes.
- Axioms: 5424 declarations checked. Only `propext`, `Quot.sound` and `Classical.choice` occur, plus `sorryAx` where
  the status table says so.
- Merge: X109 (the place lemma) is now merged into `swarm`. X111 and `swarm` share no changed file since the base
  `f364051`. The one shared declaration name, `derivative_coeff`, is `private` in X111's file, so the merge should not
  clash. The merged tree still has to be checked.

## 2. Status table (the nine statements)

These are the rows on the X111 branch. "After merge" assumes X109's proofs of `PlaceInduced`, `PlaceShift` and
`PlaceGraded`, which its referee accepted (`swarm/X109/REVIEW.md`).

| Statement | `sorry` it depends on (X111 branch) | After the X109 merge |
|---|---|---|
| `PlaceLeaf` | none: **proved** | proved |
| `PlaceShiftTX` | `PlaceGraded`, `PlaceShift` | proved |
| `NoSurfaceOfLeaves` | `PlaceInduced`, `PlaceShift` | proved |
| `NoTransversalTX` | `GermCellII`, `PlaceGraded`, `PlaceShift`, `typeII_canonical_chart`, `typeII_canonical_row_coefficients` | `GermCellII` + the two type-(ii) lemmas |
| `GermTypeIIFirst` | `typeII_canonical_chart`, `typeII_canonical_row_coefficients` | same |
| `NoLogPoleTX` | `PlaceGraded`, `PlaceShift`, `scaledLogPole_rows` | `scaledLogPole_rows` |
| `OneSlopeSurface` | `PlaceInduced`, `stationarySlope_chart_rows` | `stationarySlope_chart_rows` |
| `NoSurfaceAlgCentre` | `PlaceInduced`, `algebraicCentre_positionPole`, `stationarySlope_chart_rows` | the two local lemmas |
| `NoSurface` | `ConstCurvAlgebraic`, `ConstCurvNoPole`, `TConstCurvOfLeaves` (through `TConstCurv`), `GermCellII`, `RegularBoundedCentre`, `RegularSlope`, `RegularSubwall`, `RegularWallMoving`, `PlaceGraded`, `PlaceInduced`, `PlaceShift`, and the five local lemmas | the same less the three `Place*` |

Frozen inputs from other lanes that remain open after the merge:
- `GermCellII`: open research (M176-a).
- `TConstCurv`'s three inputs: K2 statements.
- The four `Regular*` leaves: a later lane.

The lane's claims in `result.md` and `check.txt` match this table.

One further input is not yet visible in the table. When `algebraicCentre_positionPole` is proved, it will need
`EightRowsAreFour` (M163 Theorem A, frozen, `sorry`). The reason is that the varying-ratio elimination uses `H41`, one
of R4..R7 (`swarm/M176/K4_sheet.md` §§2.7, 3).

## 3. The five `sorry` lemmas

For each lemma, as PROOF_REFEREE asks: is the statement exact, is it plausibly true, is it smaller than its target,
and can its user supply every hypothesis? In all five, every hypothesis is supplied by the single consumer in the same
file. I checked each call site.

### 3.1 `stationarySlope_chart_rows` (`QS/Proofs/OneSlopeSurface.lean`): **sound, exact, true; passes**

**What it says.** On a stationary chart (`StationaryCoordinates`: slope = A, t·pos = C ≠ 0, vel = 2A − 4·pos), there
are:
- p, q ∈ ℂ[T, T′][X] vanishing at some z under T ↦ t, T′ ↦ Dt, with deg p ≤ 2;
- a ring map σ : ℂ[T, T′] → ℂ with σ(p) = a(X−12)(X−8) and σ(q) = b(X−4)(X²+2X−64), where a, b ≠ 0.

**Intended witnesses.** The lane does not name them. They are:
- z = v t / C (side a) or u t / C (side b);
- p = the differentiated field row W_full = Σₓ ∂E/∂x · Dₓ − D_η after η ↦ E, where E solves D(vel) + 4 D(pos) = 0 for η.
  This is a member of I: from vel + 4·pos − 2A ∈ I, D-stability and the chain rule;
- q = R0 with η ↦ E;
- the clearing: substitute a, c, d, u, v in terms of t, Dt, z, where d (or c) comes from D_t = t(2c + 2d − 2a − δt),
  and clear denominators;
- σ = evaluation at T = 0, T′ = 4C. This is the diagonal c = d at top weight; t has weight −1 and Dt weight 0.

**Independent check** ([review/stationary_sigma.py](review/stationary_sigma.py), output
[stationary_sigma.txt](review/stationary_sigma.txt)). My own code; it does not use the lane's method.
- It decodes the frozen `TStar4.lean` tables itself.
- It builds E, W_full and R_full exactly as above, with the full chain rule in the chart.
- It substitutes at T′ = 4C and expands 1/d (or 1/c) as an exact series in T with precision tracking.
- It reads off the lowest T-coefficient, i.e. σ of the cleared polynomial.
- It runs three random draws of the fourteen constants, A and C, on both sides.

Results:
- Lowest orders are T⁻³ (W) and T⁻⁴ (R0).
- σ(W) = ∓2C³(X−12)(X−8) (side a / side b) and σ(R0) = 16C⁶(X−4)(X²+2X−64). This is the lane's face result
  rescaled by v = CX/T.
- The free-velocity degree of W_full is 2, so deg p ≤ 2 holds.
- The two eliminated rows are small: E has 32 terms, W_full 85 and R_full 353 chart monomials at numeric constants.

The resultant ∓2³·(16)²·g(12)·g(8)·C⁴ = ∓109051904 C⁴ also checks by hand, with g = (X−4)(X²+2X−64), g(12) = 832 and
g(8) = 64.

**Smaller than its target?** Yes. Everything around it is proved in Lean:
- the stationary coordinates;
- the constant-t case;
- the dimension bound from "a, Dt algebraic over ℂ(t)";
- the resultant specialization (`exists_relation_of_coprime_specialization`).

What remains is a finite computation. In logical strength the existential is no weaker than "t and Dt are dependent"
(p = P·(X−12)(X−8) would satisfy it). That is the usual situation for a last step whose reductions are reversible. It is
not a restatement.

**Optional.** Pin z and σ in the statement as above, so that it names its certificate.

**Work.** A symbolic identity plus a small stored certificate; no new argument. It needs:
- a generator for p, q, with coefficients in the 14 constants, A, C and C⁻¹;
- the membership W_full ∈ I by the chain rule from D-stability. M169's `checkDeriv`/`checkSum` or direct reasoning;
  the tables are small;
- the substitution bridge;
- σ of the top-weight form, e.g. through X99's kind-11 checker. `CertWeightedSound` is proved.

`PlaceInduced` is not needed here or in `stationaryCoordinates_of_const`: `ConstMod I f` together with D-stability gives
`D f ∈ I` directly. This is moot once X109 is merged.

### 3.2 `algebraicCentre_positionPole` (`QS/Proofs/NoSurfaceAlgCentre.lean`): **exact, plausibly true, smaller; passes, but large**

**Hypotheses.** All are those of X84 `algebraic_centre.md` after its first paragraph:
- a place ν with ν(s⁻¹) > 0;
- t residue-transcendental;
- ν trivial on everything algebraic over ℂ(t), so L = ℂ(t, x) lies in the residue field;
- y = fs + g with f, g algebraic over ℂ(t), f ≠ ±1;
- the residue of y/s is f.

f and g are unique, since s is transcendental over ℂ(t). So f is the source's x_t/β.

The residue field has transcendence degree 1 and contains the transcendental t̄. It is therefore algebraic over L, and
its δ-constants are ℂ, as the source's integration step needs.

**Truth.** True per [0e11e0c0] (proved, ACCEPTED; M164's conic elimination ACCEPTED, three engines).

**Smaller than its target?** Yes. Hand lemma A0, the place over s = ∞, the decomposition and the exclusion of f = ±1
are proved. But it still carries essentially all of `algebraic_centre.md`.

**Work.** Large. The largest of the five:
- the speed bound Ds = O(s²): a new valuation argument on C3's D²q term;
- the leading field from C3 and W11 (`position_infinity.py`);
- constant ratio (`position_constant`);
- varying ratio: M164 `G_cert`, resultants of a-degree 46 and 34, and `EightRowsAreFour` for H41;
- the integration t = C T₀, x = k + βC(j − 2/j) on the residue field: a new argument;
- the first transverse layer (`position_transverse`, determinants at j = 1);
- throughout, the raw-row/chart-row dictionary shared with K2.

**Recommendation.** Split it into named sub-lemmas before a lane takes it.

### 3.3 `scaledLogPole_rows` (`QS/Proofs/NoLogPoleTX.lean`): **exact, plausibly true, smaller; passes**

**Hypotheses.**
- ν(t) > 0 and ν(x) ≥ 0;
- w = 1/(t(c−d)) with ν(w) > 0;
- ν f ≤ ν(w δf) for all f. For a ℤ-valued valuation this is equivalent to "E = wD preserves the valuation ring and
  its maximal ideal".

These are exactly the conditions X84 `slope_projection.md` says its local exclusion uses ("These three conditions with
bounded x are all the local exclusion uses"; "uniform over profiles and residue dimensions"). Dropping `ResidueIndep`,
`trdegMod = 2`, `Module.Finite`, `IsDStable` and `Moving` matches that claim. The consumer supplies everything through
the proved `regular_scaled_log_pole`.

**Truth.** True per [0e11e0c0] (i) (ACCEPTED).

**Smaller than its target?** Yes. The shift identification (`PlaceShiftTX`) and the rescaling are proved.

**Work.** Large, single-source:
- the dictionary: H30 = (4/3)R0, W30 from R1 and R2, H40 = 16R3, C3 and W11 as field identities;
- the (I, K) layer support certificate and the three residue forms (`spin_certificate`);
- the trace-difference layers at λ < 2 and λ = 2;
- the λ > 2 weighted rescaling with EH30 and E²H30. The source divides by t^{μ·weight} on a tame extension. In Lean that
  needs either a ramified extension of ν and δ, or a root-free weighted-order argument, which would be new.

### 3.4 `typeII_canonical_chart` (`QS/Proofs/GermTypeIIFirst.lean`): **exact, plausibly true, smaller; passes, but heavy**

**Statement.** This is M176 Lemma A, steps 2-4 (ACCEPTED, exact, M176 REVIEW).

**Hypotheses.** They are produced by the proved `typeII_arclength` and `typeII_initial_balance`, and they imply Lemma A's:
ord t = 2n, ord ℓ = −n and t ℓ² → −1. That last limit follows from lc(s)·lc(ℓ) = −2 and 4 lc(t) = −lc(s)².

**Conclusion.** It is the canonical chart, written as a new germ φ over the same K:
- φ(t) = −p²/4;
- W ∈ 1 + pK[[p]];
- x and c − d bounded;
- the same constant term of x.

**Truth.** True per Lemma A.

**Smaller than its target?** Yes.

**Work.** Large, mostly new Lean infrastructure:
- the chart Kovalevskaya spectrum (a constant-free 7×7 characteristic polynomial from the frozen field: a symbolic
  identity);
- the exponent bookkeeping in K((τ₁)) with s = τ₁ⁿ;
- n-th roots in 1 + τK[[τ]];
- the change of uniformizer τ → p, i.e. substitution and reversion of Laurent series, which is not in Mathlib in usable
  form.

The lane's alternative, to build only the finite arclength jets that the W12 coefficients need from the integer
spectrum, would make this and §3.5 smaller. It means restating both lemmas, which is allowed because they are local.

### 3.5 `typeII_canonical_row_coefficients` (same file): **exact, true; passes**

**Statement.** This is M176 Lemma I (ACCEPTED, exact):
- [p⁻⁴]R1 = −60 v₁;
- at v₁ = 0: 2[p⁰](Dv − D_v) − [p⁻³]R1/12 + [p⁰](Da − D_a) = 2x₀² − h_F.

On a germ the two residuals vanish, which gives the two stated conclusions. The germ hypotheses force Lemma I's
parametrization:
- c + d = W/p + x, from D_t = t(2(c+d) − 2x) and φ(t) = −p²/4;
- u = Dc/c − σ and v = Dd/d + σ, from D_c and D_d;
- η = Du − (D_u without η), because D_u is monic in η.

**Independent check** ([review/typeII_lemmaI.py](review/typeII_lemmaI.py), output
[typeII_lemmaI.txt](review/typeII_lemmaI.txt)). My own exact Laurent engine with precision tracking, on the frozen R1
table (2902 terms). Both identities hold at four random rational points with random constants.

**Smaller than its target?** Yes. Since `IsGerm` includes φ(J) = 0, the lemma is equivalent to "W₁ = 0 and
2X² = h_F on canonical germs". That is G2 on canonical germs, and its content is exactly the Lemma I computation.

**Work.** Moderate. A kind-10 series certificate for two Laurent coefficients of R1. X99's `CertCurveCoeffSound` is
proved, but over `LaurentSeries ℂ`, while this lemma is over an arbitrary K ⊇ ℂ (the germ lives over
`AlgebraicClosure (ResField ν)`). A K-version of that soundness theorem is needed; it is probably mechanical.

## 4. Departures from the source (result.md)

1. **The generic place.** The lane takes the prime over (t) in the integral closure of ℂ(x)[t] in F, a Dedekind domain,
   and gets a discrete valuation with a uniformizer and residue transcendence degree 1. The source used Chevalley
   extension, and X98 §8 suggested `exists_le_valuationSubring` plus discreteness.
   - **Sound**, and a better fit for Lean. `exists_generic_parameter_place` is proved with no `sorry`. It establishes
     every clause of `IsPlace` (trivial on ℂ, normalized, divisorial) together with `0 < ν t` and `ResidueIndep ν ![x]`.
   - The place lives on F′ = F itself, which the frozen statements allow.
   - The same lemma gives the prime over s = ∞ in `NoSurfaceAlgCentre`, with ν trivial on the relative algebraic
     closure of ℂ(t), so L lies in the residue field as the source requires.
2. **The stationary-slope faces** (replacing X73 `one_slope.md`'s first half). The source works in Frenet variables:
   it eliminates n = Dℓ, specializes k = 1, ℓ = 3 and gets resultant 1357824. The lane works in the frozen chart: it
   eliminates the free velocity, specializes on the diagonal c = d and gets resultant ±109051904 C⁴.
   - **Sound as a replacement.** It uses the same rows (level two, C3 as the definition of η, W11, R0 = 6H03) and the
     same logic: two relations on the stationary prime and a nonzero specialized resultant. The specialization logic
     is proved in Lean.
   - It also avoids the source's dilation normalization δ/U = 1 and the Frenet/chart dictionary, neither of which the
     Lean objects provide.
   - The numbers are confirmed by my independent T-expansion check (§3.1). With the lane's sympy faces and its
     kernel-checked `StationaryChartFaces` (support, degree bounds and root values), the face computation is now
     checked by two engines. Both are internal to the project.
   - The bridge from the chart to the polynomials is exactly the open `stationarySlope_chart_rows`.

Two further departures need no separate grading, because the kernel checks the proved results against the frozen
statements:
- the Taylor recursion of `PlaceLeaf`, which is proved;
- the hand lemma A0 (`differentialField_of_t_a`, `trdeg_le_one_of_algebraic_t_speed`), which is proved.

## 5. GAPs and proposed changes to frozen statements

The lane reports no GAP and proposes no change to a frozen statement. I found none: every frozen statement it proves
or uses is used as frozen.

## 6. Notes

- The lane stopped at its context limit. Its `NOTES.md` status line and `result.md` are accurate.
- Order of remaining work, cheapest first:
  1. `stationarySlope_chart_rows`: closes `OneSlopeSurface` after the merge.
  2. `typeII_canonical_row_coefficients`.
  3. `typeII_canonical_chart`, or the finite-jet restatement.
  4. `scaledLogPole_rows`.
  5. `algebraicCentre_positionPole`, to be split first.

## Evidence line

`PlaceLeaf` is the only statement proved outright at this commit. After the merge with X109, `PlaceShiftTX` and
`NoSurfaceOfLeaves` should also show as proved; record them from the check of the merged commit, not from this line.

Lean: QS.PlaceLeaf, commit 77bd809, check passed
