# X321 · B4.5 high azimuthal modes

**Solved.** Lean proves `QS.FlatFrontierProof.flat_highModes` with M310's exact
hypotheses and conclusion in [FlatFrontier.lean](../../lean-pressure/QS/Proofs/FlatFrontier.lean).
The proof uses J1, J2 and C as hypotheses and introduces no named obligations.
No new GAP found. No proposed changes to frozen statements. The complete
B4.5 theorem `QS.FlatFrontier.proof` also passes the axiom check.

## What was checked

The file names below omit the common `lean-pressure/QS/Proofs/FlatFrontier` prefix.

| Statement | Status and entry point |
| --- | --- |
| G | Proved in `Level`, `FlatFrontierLevel.exists_levelMap`. |
| S.1–2 | Proved in `Components`, `FlatFrontierComponents.components`. |
| S.3–4 | Proved in `Directions` and `Components`, `support`, `phase_mode`, `phase_source`, including `exists_complement` and `exists_angleLift`. |
| S.5–7 | Proved in `Components`, `uniform`, `weighted_sigma` and `H_on_active`. |
| R | Proved for both systems. `Primitive` gives `FrontierRows.primitive_rows`, `RowInput` gives `FrontierRows.exists_model`, and `FullInput` gives `FrontierOrbit.exists_full`. |
| O.1–3 | Proved in `Observations`, `FlatFrontierObservations.reduced`, `eliminated` and `transfer`. |
| E2a | Proved in the form needed for high modes, `SourceGain`, `FrontierSeq.sources_gain`, then mixed derivatives in `ErrGain`. |
| E1a–c | Proved together for the required conclusion by `FrontierOrbit.rotation`, `FrontierSeq.high_sum` and `FlatFrontierProof.high`. The construction takes κ = 0. |

I used the drafts of G and S from M320, the product chart of M319, M310's
row identities, the fixed-mode framework of M321, and X322's
strain identities and join geometry. Shared statements were available at
`83cad28` and shared modules through `741c754` are already in the swarm branch
via X322. The full X321 proof closes the remaining shared row input and the
high-mode lemma.

## Differences from the source and points for review

I used [M280's B4.5](../M280/proofs/B4.5.md), the
[expansions](../M280/proofs/B4.5_expansions.md), [E1b](../M280/proofs/B4.5_E1b.md)
and [M288's rows](../M288/rows_identities.md).

* **G.** Project the zero-azimuth section to a nearby flux level at fixed
  marked angles, then apply the true circle action.
  The joint family is locally invertible. Compactness gives a single smaller slab.
  One Gronwall estimate for the orbit discrepancy, followed by C interpolation,
  gives the derivative estimates. The first jets at the join and the compact
  tube argument give injectivity and a nonsingular derivative. See `Param`, `Orbit`,
  `Displace`, `Near`, `Diffeo` and `Level`.
* **S.** Transverse jets of log strength detect the active set. Local rational
  phase lines on the punctured sides extend across an active level by a single
  nonconstant jet. The two shear identities use bounded functions on lifted
  lines, covering resonant pitches as well. Periodicity of the angle derivatives
  and interpolation of a common pushforward error give uniform estimates even
  on arbitrarily short components. S.4 uses integration by parts. S.7 uses the
  derivative of the strength mismatch and the exact marked phase.
  The S.5 bounds and the pitch jet identity themselves do not require J2.
* **R.** The ring `FrontierRows.Strip.C` consists of restrictions of smooth
  periodic functions to a closed strip. Both derivations are well defined at
  the ends by uniqueness of the derivatives there. In `Harmonic` the Fourier
  coefficients over physical base points give the correct derivatives on the
  entire strip. `StrainRows` and `Physical` give (4) with global quadratic
  errors, including the cost of pulling back the two sources. M310's A1–3
  apply in this ring. I kept A4–5 factored, then used K8 and the L identities
  for R.6. I exposed the definitions in `Rows` by making the required ring
  import public and exported three estimate helpers from `EstimatesRules`.
  No generated certificates were needed.
* **R and O.** Normalize the unknowns first. With λ² = i n, the coefficients
  extend smoothly in t = 1/λ and p = (r,1)/√(1+r²). The exact transport of the
  three scaled source coordinates is in `VTransport`. For the reduced system
  drop H W on matching components by S.7. For E1 retain this column and absorb
  the sources after E2a. A single recurrence gives rows 0–6 and 0–5 respectively.
  The slow coefficient vanishes at the join already by the zeroth jet and G
  (`Strip.H_zero`). The reduced model only asks for J1 when proving the pivot.
  The elimination keeps the errors and the factor t p₂ in the lower term.
* **E2a.** If every superlinear gain fails, the argument in
  `FrontierSeq.improves_of_test` produces modes on shrinking slabs, with
  |n| → ∞ and amplitudes at least Fᵇ eventually for each b > 1. Slabs
  with F = 0 are handled first. For a large σ mode the frequency and slope
  weight have subpower cost by C and S.6. Use two fixed off-turn meridian
  points with different normalized G values, given by strict variation in
  squared radius (`Separation`).
  At each point use the eliminated equation with the phase removed and one
  transverse derivative divided by μ = i n √(1+r²). This tests the four
  coordinates through X³σ/μ³. After removing the two scalar factors squared,
  the limiting determinant is
  `(G₁ − G₀ + j²)² + 4 j² G₀`, positive for every real phase shift j
  (`PairDet`, `PairLimit`). The factors each contain a sixth power of the
  normalized phase coefficient. At alignment J2 gives a simple zero, so the
  determinant still has a nonzero finite jet. Dividing by the observed
  amplitude and using all derivatives of the errors would force every jet
  to vanish. For h apply the same argument to S.4 divided by μ once σ gains.
  This proof avoids choosing reflected arcs and works also at limiting
  vertical directions. Interpolating after the value estimates suffices.
  No particular numerical exponent from the paper is asserted. In particular
  the interpolation slip already noted in [M280's review](../M280/REVIEW.md)
  at expansions §6 Step 10 does not enter.
* **E1.** Only one meridian at the observed level is needed. Take a common
  maximum B of the scaled fast vector U and slow scalar W. J1 and the
  two-coordinate determinant give the inverse estimate off short arcs of
  length O(1/Λ) near the simple zeros of the first fast coefficient,
  Λ = √|n|. The slow column admits a bounded preimage after its leading
  small factor is removed. Local propagation across those arcs gives small U
  compared with B, then slow transport gives a lower bound for |W| everywhere.
  In the differentiated observations use the wedge
  `W XU − U XW` to cancel the XW term. Propagate
  `Y = XU − (XW/W) U` over the same short arcs to get O(Λ B).
  At a critical point of the periodic function `Im(XW/W) + n XS`,
  with S the phase at alignment, shear would force the residual in the
  quotient equation to have order Λ². Its upper bound is O(Λ). See `GoodArcs`, `Quotient`, `ShearLimit` and `Rotation`.
  This replaces the transverse propagation (7) and the two cases of E1c.
  `Rate` mixes the resulting power gain with a C estimate of twice the
  requested frequency weight. The cutoff and gain are independent of that weight.

## Final checks

Lean revision **`bfe5600`** contains X321 through `d5d7cc8` and `origin/swarm`
at `22391ed` with M323's completed J2. The incremental build passed, 7819
jobs including cache hits. No tests in `QS/Tests` mention these targets.
The axiom module also checks the exact requested signature and its application
to the three proved premises. [Axiom queries and output](axioms.txt) reproduce
with the same wrapper.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X321 lake build \
  QS.Proofs.FlatFrontierLevel QS.Proofs.FlatFrontierComponents \
  QS.Proofs.FlatFrontierObservations QS.Proofs.FlatFrontierPrimitive \
  QS.Proofs.FlatFrontierHigh QS.Proofs.FlatFrontier \
  QS.Proofs.IsodynamicContinuation QS.Proofs.IsodynamicContinuation_of_witness
cp swarm/X321/axioms.txt lean-pressure/scratch/X321Audit.lean
SW_MEM_GB=4 swarm/sw lean-pressure X321 lake lean scratch/X321Audit.lean
```

All 51 `#print axioms` queries succeeded. **48 have just the three standard
axioms** `propext`, `Classical.choice`, `Quot.sound`. These include the requested
theorem, its application to J1, J2 and C, the shared rows, the fixed modes,
`QS.FlatFrontierProof.flatFrontier_of` and **`QS.FlatFrontier.proof`**.
The only inherited unfinished proof in this build is
`QS.FiniteOrderFrontier.proof` (B4.4, outside X321), still a named
`sorry` at this revision. It accounts for `sorryAx` there and in
`QS.IsodynamicContinuation.proof` and `QS.IsodynamicContinuation_of_witness.proof`.
No open lemma remains in B4.5.

No frozen file or generated data changed. Internal Lean checks only.
The pressure guide reserves the combined `check.sh` for the orchestrator.
The two-point E2a and the quotient argument for E1 are the main departures
worth independent review. I committed the lane files with git before
`swarm/sw sync X321` because the sandbox blocks its redundant index lock.
