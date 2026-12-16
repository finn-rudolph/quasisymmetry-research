# X218 · Statement 21, unrestricted N projection

**Proved** `QS.PressurePlace.Orbit.n_projection` in
[`ParticularPlaceN.lean`](../../lean-pressure/QS/Proofs/ParticularPlaceN.lean)
at `54ef5ce7cef741a07fb71e62bc44894fa1d85a91`. No open lemma in this
assignment, no mathematical gap and no proposed change to a frozen
statement. The witnesses and frozen modules are unchanged.

## From the unrestricted quartic equation to the projection

1. [`Quartic.c43_identity`](../../lean-pressure/QS/Proofs/PlaceProjectionQuartic.lean)
   evaluates the corrected raw row at any point in a regular interval
   satisfying the rate equations. Its value is exactly `360 * Pressure.C d 4 3 l`.
   It allows arbitrary profiles and transported modes. Starting with
   X200's cubic shape, we compute both cubic pressure columns, the Euler,
   longitudinal and Jacobian corrections, and the two quartic coefficients
   before choosing the free coefficient. The final combination is
   `72 ([uv³]Pv − 4 [v⁴]Pu)` by `five_C43`. This link to the recurrence
   is independent of the place argument.
2. [`Lift.lifted`](../../lean-pressure/QS/Lib/PlaceProjectionLift.lean)
   applies the X151 H multiplier identity `row_N_at` on `auxData d`.
   P4 kills Q₂ and its first four derivatives. Write `c = Rows.correction`,
   `m = Rows.q3Change + mult_M_1 c + mult_M_2 Dc` and let Aᵢ denote
   `mult_N_i`. The two pilot inputs C and M evaluate to −c and −m.
   Differentiating them gives all seven terms of `Lift.changes`,
   `(A₁₂ + A₂₆)c + (A₁₀ + A₂₇)Dc + A₁₅D²c + A₂₅m + A₂₄Dm`.
   Thus the pilot N plus these changes equals the pilot C₄₃ jet.
3. [`Lift.n_residual`](../../lean-pressure/QS/Proofs/PlaceProjectionResidual.lean)
   combines the two identities. With `rowN = jet_N_0 + nLeading.poly`,
   take `remainder = redP (nLeading.poly − changes − Change.row)`.
   Only the inverse pairs for k and n are reduced. For `d.RegularOn J`,
   `Pressure.P4 d J` and `l ∈ J`, we obtain

   ```lean
   inputValue (auxData d) rowN l - val (args d) l remainder = 360 * Pressure.C d 4 3 l
   ```

   This is the shared arclength theorem for X224. Import
   `QS.Proofs.PlaceProjectionResidual`. Slots 0–38 agree with
   `vars (auxData d)`, including B₀₃, j₂, j₄ and j₂/n² at 31–34.
   Slots 44–47 carry B₃₁, B₂₂, B₁₃ and B₀₄. By `Lift.rem_support`
   no slot 39–43 occurs in the remainder.
4. [`Lift.n_jet` and `Lift.projection`](../../lean-pressure/QS/Proofs/PlaceProjection.lean)
   transfer the equality at the specified center using X200's Taylor
   lemmas. The extra slots are constants. The transfer needs the curve,
   regularity, membership, `ParticularThrough J 3`, P4 and just C₄₃
   vanishing from the additional equations of P5.

[The degree checks](../../lean-pressure/QS/Lib/PlaceProjectionDegrees.lean)
apply simultaneously to this one remainder. Write q for net k exponent,
t for the count of spin factors Tᵢ, and d for the degree assigning x
weight 1, Pᵢ weight i+1 and Tᵢ weight i. The checked bounds are
`d+t ≤ 4`, `q ≤ 3`, `q+t ≤ 3` and `q+d+t ≤ 6`. For companion 20,
`Lift.fast_degree` also proves the bound 4 for
`fun i => if i = 4 then 0 else Face.weight 1 1 0 i`. This gives x and
undifferentiated spin weight zero. All these estimates precede any
specialization of the modes.

## Source and verification

The variation from X151 H is to keep the residual on the real interval
and perform the Taylor transfer last. We reuse the keyed comparisons
of M220 and the pilot entries of M205, M213 and M220. The
[generator](../../lean-pressure/gen/place_projection.py) stores differences
from pilot tables. Lean checks the full entries against the unrestricted
recurrence by kernel reduction. There are 2,292 correction terms across
the tables. A 120-term correction changes the 3,576-term raw jet to
3,685 terms after collection. The draft register row is in
`lean-pressure/STATEMENTS.md`.

Cached targeted builds passed. The comparison built at `ac32619`, the
N root at `54ef5ce`, and the parent and axiom checks used the same
Lean tree at `e1abe7f`. The build commands used one Lean thread and the
5 GB scheduling cap.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw lean-pressure X218 lake build QS.Lib.PlaceProjectionCompare
LEAN_NUM_THREADS=1 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw lean-pressure X218 lake build QS.Proofs.ParticularPlaceN
LEAN_NUM_THREADS=1 SW_MEM_GB=5 SW_TIMEOUT=3000 swarm/sw lean-pressure X218 lake build QS.Proofs.ParticularPlaces
swarm/sw run X218 lean-pressure/gen/place_projection.py
swarm/sw run X218 swarm/X218/compare.py
```

The generator reproduced the checked file byte for byte, SHA-256
`30daaac94a3186bda3505809034aab74d5529807a2a552defacd459dcd28f0b8`.
The [internal X151 replay](compare.py) matched C₄₃ and N with modes
absent, giving 105 remainder terms and maxima `(4, 2, 3, 6)` in the
order above.

The targeted `#print axioms` checks imported `QS.Proofs.ParticularPlaces`,
`QS.Proofs.ParticularPlaceLocal`, `QS.Proofs.ParticularPlaceN` and
`QS.Proofs.PlaceProjection`. In `QS.PressurePlace`, Lean reported
only `propext`, `Classical.choice` and `Quot.sound` for
`Quartic.c43_identity`, `Lift.lifted`, `Lift.n_residual`, `Lift.n_jet`,
`Lift.projection`, `Orbit.n_projection`, `Orbit.n_identity`,
`Orbit.speed_test` and `Orbit.finite`. It reported only `propext` for
`Lift.fast_degree`.

**Inherited work outside X218.** `QS.ParticularPlaces.proof` still reports
`sorryAx`. The 12 other named obligations in the statement 21 proof
files remain unchanged on this branch. They are `zero_slow`,
`zero_one_sided`, `fast_coeff`, `spin_fine`, `tilt_both`, `linear_coeff`,
`double_test`, `linear_test`, `spin_lift`, `spin_test`, `half_residual`
and `finite_mixture`. See [X200's report](../X200/result.md) for their
roles. X218 adds no obligations. The combined package audit remains
with integration.
