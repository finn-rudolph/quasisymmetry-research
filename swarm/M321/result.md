# M321 · result: B4.5 E2b, `QS.FlatFrontierProof.flat_fixedModes`

**No GAP.** E2b is proved except for one new named lemma, `QS.FlatFixed.body`. It is (25) of
M280 B4.5_E2b §0, stated for one mode. It is a new open lemma, and a fresh reviewer should check
that it says what (25) says (`statement` below).

## Per statement

**`QS.FlatFrontierProof.flat_fixedModes`** (FlatFrontier.lean, E2b): **proved except for the
named lemma `QS.FlatFixed.body`**. The proof is `FlatFixed.fixedModes hJ1 hJ2 hC d hv hjet`. Its
statement has not changed. Only the hypothesis names lost their underscores, and the docstring
was updated.

* `QS.FlatFixed.body` (FlatFrontierFixed.lean:65), **open**. It says that for `n ≠ 0` and
  `γ ∈ (0, 1/2)` there are `C > 0` and `ε'` such that at every level `ξ ∈ (0, ε']` the following
  holds. If the `n`-modes of the five amplitudes `y, d, e = Pd, Pe, σ_a` at the level are all at
  most `A` (the role of `Y₀(ξ)`), then the `n`-modes of `u` and the `ψ`-derivatives of the five
  are at most `C ξ⁻¹ (A + F_ξ^{2-γ})`. It is open because its proof needs four things:
  - cases (i)–(iii) of B4.5_E2b §§1–4;
  - the rows R ((4), (5) with (15), (6) with (16)) in the fixed-mode class. These have no Lean
    statement yet;
  - S.2–S.5, S.7 and O.3 (X321, shared at 83cad28) and O.4;
  - the jet identities of §4 Step 3.

  The fixed-mode rows were the largest missing piece. Splitting `body` into cases over X321's
  components would only have restated (25) on classes of levels, so I did not split it.

Everything else in E2b is proved. Every declaration below uses only `propext`,
`Classical.choice` and `Quot.sound`:

| piece | file | what |
|---|---|---|
| `FlatFixed.flat_integration` | FlatFrontierFixedIntegrate | §7 final integration: Gronwall-type absorption with the `ξ⁻¹` weight. It is stated for normed-space-valued families and needs a priori flatness to order `M ≥ 2C` |
| `FlatFixed.fixedMode_of` | FlatFrontierFixed | §7 assembly: `γ = 1/4`, `M₁ = M + 1 + ⌈2C⌉`, C.1 for `F_t^{7/4} ≤ C F_τ^{3/2} t^M`, integration, then (25) for `u` |
| `FlatFixedRegular.regular`, `mode_link` | FlatFrontierFixedRegular | the Meridian frame of `ψ̄ = d.mean`, `A` is regular on a collar near the join, and the Cartesian modes of the departure are bounded by `L` times the `y, d, u` modes on a thinner slab |
| `FlatFixedFlat.amp_bound`, `amp_flat` | FlatFrontierFixedFlat | the six fields `y, d, e, Pe, σ_a, u` are in class 𝔏 (from C via M307's rules, on a thinner collar), so their modes are `O(ξ^M)` for every `M` |
| `FlatFixedFlat.amp_diff` | FlatFrontierFixedFlat | the amplitudes are differentiable in `ψ` for `ξ ∈ (0, ε']`, uniformly in the azimuthal shift (closure rule 4 on the set of translates) |
| `FlatFixedCases.*` | FlatFrontierFixedCases | elementary steps of cases (ii)/(iii), for whoever proves `body`, not used yet: `norm_one_sub_exp_ge` (`|1 − e^{ix}| ≥ (2/π)|x|`), `two_point` (E2b.1), `integrating_factor` (§4 Step 1), `flat_taylor` (§4 Step 3), `absorb` (§3 Step 4) |

**Inherited obligations** (not M321's): J2 through `IsodynamicJoinShear.proof`, which is a stub
on this branch (M306's proof with three named lemmas is on origin/swarm). Also
`FlatFrontierCollar.lean:75` (M319's `exists_productChart`), `FlatFrontier.lean:92`
(`flat_highModes`, X321's) and `FiniteOrderFrontier.lean:5` (stub). C
(`FlatFrontierEstimates`) is used through its hypothesis `hC`.

## Departures from the source

1. **`σ_a` in place of `σ = σ_a ∘ G`** in (25) and in `Y₀`. By G.4, `σ_a ∘ G − σ_a ∈ 𝔔`, so they
   differ, with their `X`-derivatives, by `O(F_ξ^{2−γ})` on `D_ξ`. That is the size of `E_ξ`, so
   (25) holds for one exactly when it holds for the other, with another constant. This keeps G
   out of E2b.
2. **A priori flatness and differentiability.** §7 assumes them. Here they are proved through 𝔏.
   This needs `e = Pd` and `Pe` in 𝔏, and therefore a regular frame near the join (`∇ψ̄ ≠ 0` and
   `A` smooth at interior values of `Ψ(V)`). `Valid` gives `∇ψ̄ ≠ 0` only on `χ(box)`, so the
   bounds are taken on a thinner collar `|ψ| < ε₁`, and they are transferred with
   `bound_congr'`.
3. **Link to Cartesian modes** via `Meridian.Regular.mode_bound` (ZeroJoinMeridianModes) on that
   collar (`mode_link`). It holds on a slab `D_{τ₀}`, which is enough because `FixedModes` lets
   `τₙ` depend on `n` and `M`.
4. (25) is stated with "every amplitude `≤ A`" instead of `Y₀ = sup Σ`. The two are equivalent
   up to the factor 5.

## Proposed changes to frozen statements

None.

## Noticed

* E2b needs only one `γ`; the proof takes `γ = 1/4`. M310 noted that Σ uses only `M = 0` of
  `FixedModes`.
* X321's `d.frame : Meridian := ⟨d.o, d.e, d.mean, d.A⟩` is the same object as M321's
  `FlatFixed.merid d`, and `d.sigmaA = translationSigma d.B d.Z`. When both are merged, one of
  the two can be dropped.
* M307's bound lemmas (`bound_coeff_on` etc.) need coefficients smooth on the strip. Coefficients
  built from the Meridian frame are smooth only on the regular collar, so local variants were
  needed (`coeff_sig`, `coeff_pull`, `bound_congr'`, `bound_lin`, `bound_along`). They can be
  reused by whoever proves the rows R.
* `flat_integration` and the `FlatFixedCases` lemmas do not depend on the collar.
* Small linter warnings remain: unused section variables in `strip_lt` and `bound_mul`
  (FlatFrontierFixedFlat). They are harmless.

## Checks (revision 7435b60, all cached builds through `swarm/sw lean-pressure M321`)

* `lake build QS.Proofs.FlatFrontier QS.Proofs.IsodynamicContinuation
  QS.Proofs.IsodynamicContinuation_of_witness QS.Proofs.FlatFrontierFixedCases`: success (7329
  jobs). The `sorry` warnings are FlatFrontierFixed:65 (`body`, new) plus the inherited ones
  above: FlatFrontierCollar:75, IsodynamicJoinShear:5, FiniteOrderFrontier:5 and
  FlatFrontier:92.
* `check.forbidden` (lean-pressure/check.py) on the six touched files is clean.
* `#print axioms` (lean-pressure/scratch/M321.lean, not committed): standard three for every
  proved piece in the table. `sorryAx` appears for `body`, `fixedModes`, `flat_fixedModes` and
  `QS.FlatFrontier.proof`, through `body` and the inherited obligations.
* Not merged: origin/swarm (J2) and X321 (83cad28). E2b does not use their statements, since
  `body` is open.
