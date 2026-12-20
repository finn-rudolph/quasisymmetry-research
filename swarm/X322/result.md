# X322 · (25) for fixed nonzero modes

**Proved.** `QS.FlatFixed.body` in
[`FlatFrontierFixed.lean`](../../lean-pressure/QS/Proofs/FlatFrontierFixed.lean)
and consequently M321's `QS.FlatFixed.fixedModes` and the wrapper
`QS.FlatFrontierProof.flat_fixedModes`. All three have only `propext`,
`Classical.choice`, and `Quot.sound`. J1, J2 and C are hypotheses as in
the assignment. There is no named obligation left in this lane.

## Statement check

No GAP found. No proposed changes to the frozen statements.
I checked `BodyEstimate` against [M280 §0](../M280/proofs/B4.5_E2b.md)
before proving it. The five amplitudes are y, d, Pd, P²d and σₐ in the
reference frame. The bounds with one arbitrary majorant A are equivalent
to the sup of the sum in (25), up to a factor five on the input side
and six on the output side. At every chart azimuth the coefficient
and its X derivative differ from the base ones by the same unit factor,
independent of flux. Replacing σₐ by σₐ ∘ G costs a quadratic error in
both quantities by G.4 and C.4. The estimates use the slab ending at
the level ψ itself. `BodyEstimate` is unchanged.

## Route

The prefix of the module names below is `FlatFrontierFixed`. Write M for
∂ₘ, X for ∂ψ, a for scaleT, b for the slope norm, and K for
(A + F(ψ)^(2−δ))/ψ. I used the freedom to prove (25) directly, so the
intermediate improvements without a ψ loss in source cases (i) and
(ii) are not claimed.

1. `StrainRows`, `Projection`, `Normal`, `Tangent`, `Pressure`, `Feed`
   and `Derive` supply (4), the pressure equation and the fixed
   remainders. The estimate on active levels for the product H u
   includes arbitrary ordered chart derivatives by S.7. `Inactive`
   handles isolated inactive levels too.
2. `Pitch`, `Advance` and `Circuit` replace the bounded-slope case
   split. J2 applied at the aligned pitch implies
   ∫ X(a ω)(0,m) dm ≠ 0 over a circuit. This is the imaginary shear
   needed for both Pu and Ph. Their periodic integrating factors have
   a gap ≥ cₙ ψ from 1, even if they equal 1 on the join. Thus u,h
   are O(K) at every level. Commuting X and M in the tangential y
   equation gives Xσ = O(K) on active levels. The inactive source jet
   vanishes. Another periodic inversion gives Xu and, on active levels,
   Xh of order K/ψ. `System.finish` reduces the remaining transverse
   estimates to Mσ and M²σ. This avoids the pointwise Pu and constraint
   pivots, the finite slope enumeration and the three coefficient jet
   identities of §4 Step 3.
3. For b²ψ ≤ 1 the exact phase suffices. For b²ψ ≥ 1 use the allowance
   W = b²(K + b|σ|), covering K/ψ. Put c = −ℓ/a, t σ = M²σ.
   `Sharp` and `Constraint` commute M with X² on y. With
   `Differentiate` this bounds M²Z by O(W), Z = X²σ + c² M²σ.
   `Principal` then bounds t Z by O(W), using M²X²σ = X²(t σ)
   and the product rule. All phase identities used under X hold on
   open components. No uniform width is assumed. This is the fixed
   consequence needed from (5), (6), (15), (16) and O.1, obtained
   from the projected equations without constructing the expanded
   seven-row model.
4. `Profile` normalizes this observation by μ⁴. `Matrix` and
   `Recover` use X321's O.3 to transfer the three source coordinates
   to one base. At each limiting direction the resulting matrix is
   the O.4 sample matrix times a nonvanishing diagonal factor on
   the left. Uniform recovery gives b⁴|σ| ≤ C W. Since b tends
   uniformly to infinity on this range, absorb C b³|σ| and obtain
   b²|σ| ≤ C′K. See `QS.FlatFixed.weighted_sigma` in
   `Large`. `Level`, `Datum` and `Azimuth`
   close (25). The earlier approach at 5fa1827 used shared row six.
   The final proof does not depend on `FrontierRows.exists_model`.

## O.4 and reuse

All of [O.4](../M280/proofs/B4.5_O4.md) is available, including alignment
even though the fixed proof needs only the ends. The convention for the
direction is (r,1)/b. `Shell.slopeG_gap` works for any two points in
strictly increasing squared radius and the entire unit circle.
`Shell.signal_rate` is (22c). I derived reflection from the first
integral, simple turns and uniqueness for the second-order meridian
equation. The periodic primitive takes the same value at both turns by
reflection. `Shell.signal_arc`, `samples_det`, `Shell.aligned_rank` and
`Shell.end_rank` give the interior sample and determinant. The more
general `Shell.samples_rank` applies whenever `Shell.top` is nonzero.
`periodic_inverse` and `Est.transport` are also independent of the frame.

I merged the shared X321 modules through 741c754. X321 in turn used
the strain and shell modules from 5fa1827. The earlier filename
collision between M319 and X321 was resolved by retaining M319's
`FlatFrontierMeridian` and naming X321's module `FlatFrontierVelocity`.

## Checks

Checked the Lean tree at **1e9e566** after the X321 merge. The cached
build passed (7591 jobs including cache hits).

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=4 swarm/sw lean-pressure X322 lake build \
  QS.Proofs.FlatFrontierFixed QS.Proofs.FlatFrontier \
  QS.Proofs.IsodynamicContinuation QS.Proofs.IsodynamicContinuation_of_witness
```

I ran a scratch module with `lake lean` through the same wrapper,
importing the four targets, `QS.Proofs.FlatFrontierFixedAzimuth` and
the premise proof modules. All 42 `#print axioms` queries succeeded.
The three fixed targets and 19 selected fixed helpers have just the
standard axioms. The latter include `derive_system`, `Sharp.constrain`,
`Wave.principal`, `Shell.slopeG_gap`, both rank tests, `recovery` and
`weighted_sigma`. No new `sorry`.

### Inherited obligations at this revision

- `QS.FlatFrontierProof.flatFrontier_of` has `sorryAx` from
  `QS.FlatFrontierProof.flat_highModes`. The open shared
  `FrontierRows.exists_model` is replayed on import but does not reach
  the fixed proof.
- `QS.FlatFrontier.proof` also uses J2, where
  `QS.JoinShear.meridian_closure`, `profile_row_middle` and `shear_formula`
  are open. J1 and `FlatFrontierEstimates.proof` have no `sorryAx`.
- `QS.IsodynamicContinuation.proof` and
  `QS.IsodynamicContinuation_of_witness.proof` inherit the above and
  `QS.FiniteOrderFrontier.proof`. The other queried premise proofs,
  the conditional continuation proof and the continuation witness
  have just the standard axioms.

No new generated data, frozen edits, or large calculations. The
pressure guide leaves the combined `check.sh` to the orchestrator.
Internal Lean checks only. The direct proof of (25) is a new route
worth independent review.

All changes were committed in worktree X322. The sandboxed sync
command updates the timestamp but its redundant git add warns about
a read-only index lock. I committed the files with git first, then
ran `swarm/sw sync X322` on a clean tree.
