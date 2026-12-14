# M216 result: 09 `QS.ZeroHessianMoments.proof`

**GAP: none.** I found no mathematical issue. Every open lemma below is a true consequence of the
accepted theorem. I checked each against the witness (k = 1, τ = 0, E = 1/4, m = 1, quartic
ε(4, −2, 4/3, −1, 1), α = 4ε, β = −4ε).

## Per statement

**09 `QS.ZeroHessianMoments.proof`: proved except named sorry lemmas.** `check.sh` passes.
The proof depends on exactly six named `sorry` lemmas: five physics steps of X156 in
`ZeroMomentPhysics.lean` and one calculus lemma in `ZeroMomentJets.lean`. Everything else is
proved, including:
- the assembly;
- the periodic primitive `m` and the shear closure `∫ 2y/w = 0`;
- the transverse frame `frame_core`;
- `Vλ = 0` on Γ and the constancy of `E`, `λ`, `γ`, `α`, `β`;
- both means;
- the transported quartic, up to the one jet lemma.

The named open lemmas, what each needs, and where it is used:

1. `QS.ZeroMoment.trace_core`: X156 (3) on the core, `4E' = Vλ` along `η`.
   - **Needs:** the second-order frame (X156 (2): `Nk`, `Lk`, `kq` modulo O₂) and the
     Cartesian expansion of `Δ(Tf)`. That means third derivatives of `B` on Γ, the
     equilibrium differentiated once more, and `Δξ = O₁` (from `B F = O₃`).
   - **Used in:** `binormal_current`, which turns the constant `c = Vλ|Γ` into an energy of
     slope `c/4`, so periodicity forces `c = 0`. That proof then gives `exists_energy`
     (common E).
2. `QS.ZeroMoment.first_transport`: `T(V(Vλ)) = 0` on Γ.
   - **Needs:** `[T, V] = O₂` (its first transverse derivative vanishes on Γ, again from (2))
     and `T(Vλ) = O₂`.
   - **Used in:** `exists_first_current` (α constant).
3. `QS.ZeroMoment.second_transport`: `T(W(Vλ)) = (2y/w) V(Vλ)` along `η`, i.e.
   `T(Z(Vλ)) = 0`.
   - **Needs:** `[T, Z] = −T` on Γ and `T(Vλ) = O₂`; same second-order input as 2.
   - **Used in:** `exists_second_current` (β constant).
4. `QS.ZeroMoment.first_moment`: X156 (8), first row.
   - **Needs:** X156 (4), (6), (7), i.e. `V` applied to (3) before restriction, `VE = −2S'`,
     and the quartic forcing `VΔξ` through `HasQuartic`.
   - **Used in:** the `first` field of `IsPeriodicMomentSolution` in `physicalMoments`.
5. `QS.ZeroMoment.second_moment`: X156 (8), second row.
   - **Needs:** the `Z` version of the same: `ZE = WE − mVE` with (6), and (7).
   - **Used in:** the `second` field.
6. `QS.ZeroMoment.hasDerivAt_iteratedFDeriv_four_variational` (`ZeroMomentJets`): pure
   calculus, no physics. The statement: if `Ψ`, `B` are smooth on an open `W`,
   `dΨ(B) = 0` on `W`, the jets of `Ψ` of orders 1 to 3 vanish at `η t`, `η' = B ∘ η` and
   `ξ' = DB(η)ξ`, then `t ↦ D⁴Ψ(η t)(ξ t)^4` has derivative 0.
   - **Needs:** `D⁵Ψ(B, ξ⁴) + 4 D⁴Ψ(DBξ, ξ³) = 0`. This is the one term of the order-4
     Leibniz expansion of `dΨ(B) = 0` that survives; Mathlib's Leibniz *bound* does not
     reach it. It also needs the full symmetry of `D⁴Ψ` and `D⁵Ψ`. Mathlib has neither an
     exact Leibniz formula for iterated derivatives of a bilinear pairing nor symmetry of
     higher iterated derivatives of C^∞ maps (only of analytic ones, and second-order
     `isSymmSndFDerivAt`).
   - **Used in:** `exists_quartic`, to transport the diagonal 4-jet along a solution of the
     variational equation.

## How the quartic is proved (`ZeroMomentQuartic`, `ZeroMomentJets`)

`exists_quartic` (previously open) is proved from 6 above.

- **Conserved quantities.** Take `ξ` from 06's linear return with
  `ξ(0) = u e₁ + v e₂`, where `e₁ = N₀/k₀ − k₀m₀L₀` and `e₂ = k₀L₀`. Then
  `a = ⟨ξ, N⟩` and `b = ⟨ξ, L⟩` satisfy `a' = −xa` and `b' = −2ya + xb`
  (`variational_frame`, from `frame_core`). So `u = ka` and `v = b/k + mu` are conserved
  and `ξ(l) ≡ a₁N + b₁L` modulo `B`.
- **The tangent component is dropped** by `iteratedFDeriv_four_add_field`, which is now
  **proved**, with no general symmetry needed:
  - slot 0 vanishes because `D³Ψ ≡ 0` along the core, so it is stationary along `B`;
  - slot 3 vanishes by the bilinear Leibniz bound applied to `dΨ(B − B x)`, where every
    term has a vanishing factor;
  - slots 1 and 2 follow from the `(0 1)` and `(1 2)` swaps, which use only
    second-derivative symmetry and the derivative of a pointwise symmetric identity.
- **The binary quartic.** At `η 0` it comes from multilinear expansion
  (`multilinear_four_quartic`, no symmetry needed). The coefficients are
  `c₄/24, c₃/96, c₂/144, c₁/96, c₀/24`. A vanishing quartic is allowed.
- **Jet hypotheses** come from the setting:
  - `dΨ(B) = ⟨B × K, B⟩ = 0`;
  - order 1 from `critical`;
  - order 2 from rank zero (`PrimitiveRank.hessian_zero_of_rank`);
  - order 3 from 06's `cubic`.

## Departures from the source route

- I use `F = |B|²` and `B` rather than `f = log|B|` and `T`; they agree at unit strength
  on Γ. `d(Bλ) = d(BF) = 0` on Γ comes from the cubic estimates of 06.
- `frame_core` (the N,L block of DB) is proved from three facts: Hessian symmetry of `F`
  for the NN and LN entries, `div B = 0` for LL, and `curl B · B = λ` for NL. X156 derives
  it from the acceleration formula instead.
- The common `E` across parametrizations comes from translating the parameter (ODE
  uniqueness), not from restating along each curve.
- The shear closure `∫ 2y/w = 0` comes from 06's identity return applied to `ξ(0) = N(0)`.
- `normalField B = DT·T / |DT·T|²` is the spatial `W = N/k`.
- `binormal_transport` (`B(Vλ) = 0`) and `normal_transport` (`B(Wλ) = 0`) are proved from
  `frame_core`, the commutator identity and `d(Bλ) = 0`. They are not open.
- The quartic transport uses 06's variational solutions rather than an extended `Z`.

## Proposed changes to frozen statements

None.

## Observations

- Nothing from 10 is used. The defect results are not needed.
- The vanishing quartic is preserved: `exists_quartic` allows all-zero coefficients.
- The following are reusable:
  - `Solution.first_mean` and `Solution.second_mean` (`ZeroMomentMeans`) hold for any
    `IsPeriodicMomentSolution`; useful for 10.
  - `ZeroMomentCurve`, `ZeroMomentFrenet` and `ZeroMomentFields` are general curve, Frenet
    and field tools.
  - `ZeroMomentJets` is a general spatial jet tool. Its slot-0 / slot-3 / swap method
    avoids the missing Mathlib symmetry. Proving lemma 6 would take a general symmetry
    lemma for `iteratedFDeriv` of C^∞ maps (adjacent swaps via the same pointwise
    derivative trick) and an exact Leibniz formula with one linear factor.
- Lemmas 1–5 all need the second-order transverse jet of `B` on Γ (X156 (2)), which
  nothing in 01–08 supplies. That is the main remaining formalization cost.
