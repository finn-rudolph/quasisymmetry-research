Last updated 2026-12-09 by S5 (Claude Opus 5.5)

# The definition layer

Every definition the statements of `nodes.md` need beyond the frozen ones, grouped into files under `lean/QS/Defs/`
(data under `QS/Data/`). **Each file has exactly one owner lane** (lane names from `plan.md`); no other lane writes a
definition that belongs to it, and a lane that finds a definition missing from its own files asks the owner
(INBOX) instead of writing it. File names are proposals; the first brief fixes them.

## Frozen (exist; never edited)

| file | holds | used by |
|---|---|---|
| `Space` | `E3`, `cross`, `partialDeriv`, `curl`, `divergence` | everything analytic |
| `Curves` | `IsClosedCurve`, `tangentLine`, `normalPlane` | `QS.N`, frames |
| `Pairs` | `IsPair k γ N B u` (B C^k, u C^1), `beta`, `IsEllipticAt` | `QS.N`, every top-layer statement |
| `TStarChart` | `Coord`, `Poly`, `ChartRing` = ℂ[t±,c±,d±,a,u,v,η], `proj`, `coord`, `chartDerivation` | the core |
| `TStarTerms` | `Constants K` (the 14: `dl hF … mGGG`), `symbols`, `TermTable` (base-24 factor lists), `eval` | core, data |
| `TStarSystem` | `field k`, `D k`, `row k j` (j < 4), `J k` (all `D^n R_j`) | the core |
| `Data/TStar4` | D_t … D_e, R0_Xi, R1_W12, R2_W21, R3_H04 (381 KB, from `lean/gen/tstar4.py`) | the core |

## New files

| # | file | owner lane (day) | defines | depends on | Mathlib has | Mathlib lacks |
|---|---|---|---|---|---|---|
| 1 | `TStarPrimes` | T1 (today) | `IsDStable k I` (D I ⊆ I); `Moving k I` (∃ i, D (coord i) ∉ I: D ≠ 0 on Frac(O/I)); the transcendence degree of `FractionRing (ChartRing ⧸ I)` over ℂ for a prime I; `ConstMod I f` (∃ λ : ℂ, f − λ ∈ I: "f is constant on S") | `TStarSystem` | `Ideal.IsPrime`, `Ideal.radical`, `Ideal.minimalPrimes`, quotients, `FractionRing`, `Algebra.trdeg`, `Derivation` | the induced derivation on O/I and on its fraction field (not needed if statements use generators, as above) |
| 2 | `FieldFunctions` | T2 (today) | the derivative `B(f)` of a scalar function along a field; F = ‖B‖², G = B(F), H = B(G), W = (∇F × ∇G)·B | `Space` | `fderiv`, `gradient`, `inner`, `Matrix.det` | – |
| 3 | `Frames` | T2 | unit-speed (arclength) parametrization of an arc; `IsBishopFrame` (T = γ', (T, e₁, e₂) orthonormal, e₂ = T × e₁, e_j' = −⟨T', e_j⟩T); complex curvature K = ⟨T',e₁⟩ + i⟨T',e₂⟩; Frenet κ = ‖T'‖, normal, binormal, torsion τ where κ > 0 | `Space`, `Curves` | `deriv`, ODE existence and uniqueness (`IsPicardLindelof`, `ODE_solution_unique`) for the theorems | Bishop and Frenet frames; "closed, constant κ > 0 and τ ⇒ circle" (a theorem, M1) |
| 4 | `Profile` | T2 | `IsProfile B U h w`: on an open U, H = h(F, G) and W = w(F, G) with h, w C^∞ near (1, 0) and w ≠ 0 there; the normalized pair (B/b, b u), b = ‖B‖ on Γ; the 14 constants as a `Constants ℂ`: δ = −i w(1,0)/2, h_F … h_FFFF = ∂_F^j h(1,0), ω, ℓ, m = the derivatives of orders 1-3 of log(w/w(1,0)) at (1,0) | `FieldFunctions`, `TStarTerms` | partial derivatives through `fderiv`/`iteratedFDeriv` on ℝ², `Real.log` | – (junk: `log` of a negative number is log of its absolute value: harmless only with w ≠ 0, which the predicate must state) |
| 5 | `AxisData` | T2 | along an arc with a Bishop frame: the quadrupole Q (trace-free normal part of DB at γ(s), convention of M126 Lemma 4.1 / M156 §1: q₂ = ½(Q ζ̄² + Q̄ ζ²)); g = K' + 2K̄Q; the frame quotient P(s) = (1/(KK̄), QK̄/K, Q̄K/K̄, g/K, Q'/Q, Q̄'/Q̄, ½(Q''/Q − Q̄''/Q̄)) as `Coord → ℂ`; "φ is the point P(s) of U" for an algebra map φ : ChartRing →ₐ[ℂ] ℂ (quantified, since its existence needs tcd ≠ 0) | `Frames`, `FieldFunctions`, `TStarChart` | complex `deriv` | – (junk: divisions by K, Q; statements restrict to arcs with Q ≠ 0) |
| 6 | `CertPoly` (name: M169's `design.md`) | M169 (running since 12:21) | the stored polynomial: sorted (ℤ coefficient, packed ℕ monomial code) terms, one ℚ scale; the variable layout (7 chart variables with a Laurent offset for t, c, d; the 14 constants; auxiliary variables); validity and range predicates (M167 REVIEW Errors 1: every factor of a product range-checked); decoders into `MvPolynomial _ ℚ` and into `ChartRing` at constants k | `TStarChart`, `TStarTerms` | `MvPolynomial`, `Finsupp` | computable sparse polynomials with a reflection proof (M167: CompPoly is hundreds of times slower) |
| 7 | `CertCheck` (name: M169's) | M169 | the checker functions for kernel reduction (`List.rec`, core `Nat`/`Int`; M167's `core_rec2`): merge, product, shift, ∂_x, D from a stored field, `checkLin`; the step kinds the format carries (`certificates.md`) | `CertPoly` | – | – |
| 8 | `TStarRows8` + `Data/TStarRows8` | C2 (tomorrow) | R4_H13, R5_H22, R6_H31, R7_H40 (36 954 chart terms, about 0.9 MB) in the one data format M169 fixes (X91's `TermTable` if its checker decodes it), and `row8 k j` (j < 8); generator: `lean/gen/tstar4.py` extended | `TStarSystem` | – | – |
| 9 | `Places` | K2 (from tomorrow) | divisorial places of F = Frac(O/I) and of finite extensions (valuations trivial on ℂ, residue trdeg = dim S − 1), places over t = 0, D-regular places, the shift of D at a place, ramification index; k = 1/t, x = a + δt/2, ℓ = Dk/k, m, p of NPN §5 | `TStarPrimes` | `Valuation`, `AddValuation`, `ValuationRing`, `IsDiscreteValuationRing`, `LaurentSeries`, `LocalSubring.exists_valuationRing_of_isMax` | places of function fields as objects with expansions in a uniformizer; Puiseux series; Newton polygons |
| 10 | `TStarGradings` | K3 (from tomorrow) | the weights of NPN (R2), the velocity degree and velocity-leading field of (R5), the radial depth of 0d40f6e8; weighted leading forms; the positions subalgebra ℂ[t±,c±,d±] and dominance (I ∩ positions = 0); rows 0-8 (R_0, R_1, R_2 and their first two charged derivatives) | `TStarSystem`, `TStarPrimes` | `MvPolynomial.weightedDegree`, `IsWeightedHomogeneous`, `Algebra.adjoin` | – |
| 11 | `Tube`, `Levels` + `Data/JetRows` | H1, H2 (later) | the tube map Φ(s, y) = γ(s) + y₁e₁ + y₂e₂; fibre parts f_m (degree-m Taylor part in ζ, ζ̄ at y = 0); multipoles c_n; level n (R_m = 0, m ≤ n−1; S_m = 0, m ≤ n−2); the jet rows of levels 2-5 in K, K̄, g, ḡ, Q, Q̄ and their derivatives (sources: M126 `review/lanepolys/` 26 KB, X73 `res_L45.json` 940 KB, M146 `rows_jet.txt` 255 KB), stored in the format of files 6-7 | `Frames`, `Profile`, `AxisData`, `CertPoly` | `iteratedFDeriv`, Taylor's theorem, `isSymmSndFDerivAt` | tube coordinates and the Laplacian in them; the Poincaré lemma (Mathlib has d∘d = 0, not exactness); harmonic polynomials in ζ, ζ̄ |

No new file is needed for: (T*_4) (frozen), Weyl's lemma (`ContDiffOn`, `curl`, `divergence` suffice), the
composition statements, Theorem A's statement (needs file 8 only), the trichotomy (file 1).

## Dependencies between the files

    Space → Curves → Pairs                                  (frozen)
    Space → FieldFunctions → Profile ← TStarTerms
    Space, Curves → Frames → AxisData ← FieldFunctions, TStarChart
    TStarSystem → TStarPrimes → Places
    TStarSystem, TStarPrimes → TStarGradings
    TStarSystem → TStarRows8
    TStarChart, TStarTerms → CertPoly → CertCheck
    Frames, Profile, AxisData, CertPoly → Tube → Levels, Data/JetRows

## What must exist before which lane starts

| lane | needs, frozen or at least reviewed |
|---|---|
| T1, T2, M169 (today) | only the frozen files: the three run side by side and own disjoint files (1 / 2-5 / 6-7) |
| M1 statements (Theorem 1, field step, flow box, Riccati, constancy, endgame) | 2-5 (T2) |
| K1 (proof of the trichotomy) | 1 (T1) |
| C1 (the rest of the checker's soundness proof, if M169 leaves named lemmas) | 6-7 (M169) |
| C2 (Theorem A), K2, K3, every certificate lane | 6-7 and C1's proof; K2 also 1 and 9; K3 also 1 and 10; C2 also 8 |
| H (hierarchy) | 2-6; and H must use T2's Q, K, g and constants, proving their agreement with the multipoles of χ, never redefining them |

**Design points the owners must settle (flag in `result.md`):**
- T2: the convention for Q and the orientation of the Bishop frame must match M126 Lemma 4.1 and the data (so that
  c = Q̃ is the Frenet quadrupole and P lands where the frozen rows vanish); the profile is a germ at (1, 0): quantify
  over (U, h, w) and state that the constants do not depend on the choice (M156 Prop. 7(a)) as a lemma, not inside a
  definition.
- M169: one format for all data (the user's question): either X91's base-24 `TermTable` is decoded by the checker, or
  the frozen data get a proved re-encoding (M167-a's design point; frozen files are not edited, so a new data file
  plus an agreement theorem).
- T1: the trdeg of a quotient needs `IsDomain` from primality inside a `Prop`; the lane picks the form
  (`∀ I, ∀ _ : I.IsPrime, …`) and checks with witnesses that the statement is not vacuous.
