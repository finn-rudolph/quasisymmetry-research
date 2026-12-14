# M216 result: 09 `QS.ZeroHessianMoments.proof`

**GAP: none.** I found no mathematical issue. Every open lemma below is a true consequence of the
accepted theorem. I checked each against the witness (k = 1, τ = 0, E = 1/4, m = 1, quartic
ε(4, −2, 4/3, −1, 1), α = 4ε, β = −4ε).

## Per statement

**09 `QS.ZeroHessianMoments.proof`: proved except named sorry lemmas.** `check.sh` passes.
The proof depends on exactly four named `sorry` lemmas, all physics steps of X156 in
`ZeroMomentPhysics.lean`. Everything else is proved, including:
- the assembly;
- the periodic primitive `m` and the shear closure `∫ 2y/w = 0`;
- the transverse frame `frame_core`;
- the brackets `[B, V] = 0` and `[B, W] = −2B + (2y/w)V` on Γ;
- `Vλ = 0` on Γ and the constancy of `E`, `λ`, `γ`, `α`, `β`;
- both means;
- the transported quartic `exists_quartic`, including all the jet calculus.

The named open lemmas, what each needs, and where it is used:

1. `QS.ZeroMoment.trace_core`: X156 (3) on the core, `4E' = Vλ` along `η`.
   - **Needs:** the second-order frame (X156 (2): `Nk`, `Lk`, `kq` modulo O₂) and the
     Cartesian expansion of `Δ(Tf)`. That means third derivatives of `B` on Γ, the
     equilibrium differentiated once more, and `Δξ = O₁` (from `B F = O₃`).
   - **Used in:** `binormal_current`, which turns the constant `c = Vλ|Γ` into an energy of
     slope `c/4`, so periodicity forces `c = 0`. That proof then gives `exists_energy`
     (common E).
2. `QS.ZeroMoment.transport_second_order`: `T(Vλ) = O₂`, stated as
   `fderiv (fun z => d(Vλ)(z)(B z)) x = 0` for `x ∈ Γ`. Its value on Γ, `B(Vλ) = 0`, is proved
   (`binormal_transport`); only the first transverse derivative is open.
   - **Needs:** X156 lines 103–106, `T(Vλ) = [T, V]λ + V(Tλ)` with `[T, V] = O₂` (from (2))
     and `Tλ = O₃` (06's cubic estimate gives `|Bλ| ≤ C·dist³`).
   - **Used in:** `first_transport` and `second_transport` (`ZeroMomentCurrents`, now proved).
     They give `exists_first_current` (α constant) and `exists_second_current` (β constant).
3. `QS.ZeroMoment.first_moment`: X156 (8), first row.
   - **Needs:** X156 (4), (6), (7), i.e. `V` applied to (3) before restriction, `VE = −2S'`,
     and the quartic forcing `VΔξ` through `HasQuartic`.
   - **Used in:** the `first` field of `IsPeriodicMomentSolution` in `physicalMoments`.
4. `QS.ZeroMoment.second_moment`: X156 (8), second row.
   - **Needs:** the `Z` version of the same: `ZE = WE − mVE` with (6), and (7).
   - **Used in:** the `second` field.

## How the transports are proved (`ZeroMomentCurrents`)

For `g = Vλ`, the commutator identity gives `B(Xg) = X(Bg) + dg([B, X])`. On Γ:
- `d(Bg) = 0` by lemma 2;
- `[B, V] = 0` (`bracket_binormal`) from `frame_core`, `V = kL` and the Frenet equations;
- `[B, W] = −2B + (2y/w)V` (`bracket_normal`) for `W = N/k`, and `Bg = 0`.
Hence `T(V(Vλ)) = 0` and `T(W(Vλ)) = (2y/w) V(Vλ)`.

## How the quartic is proved (`ZeroMomentQuartic`, `ZeroMomentJets`, `ZeroMomentJetTransport`)

- **Conserved quantities.** Take `ξ` from 06's linear return with
  `ξ(0) = u e₁ + v e₂`, where `e₁ = N₀/k₀ − k₀m₀L₀` and `e₂ = k₀L₀`. Then
  `a = ⟨ξ, N⟩` and `b = ⟨ξ, L⟩` satisfy `a' = −xa` and `b' = −2ya + xb`
  (`variational_frame`, from `frame_core`). So `u = ka` and `v = b/k + mu` are conserved
  and `ξ(l) ≡ a₁N + b₁L` modulo `B`.
- **Transport of the diagonal 4-jet** (`hasDerivAt_iteratedFDeriv_four_variational`, proved):
  `t ↦ D⁴Ψ(η t)(ξ t)⁴` is constant along solutions of the variational equation. Mathlib lacks
  symmetry of higher derivatives of C^∞ maps and an exact Leibniz formula, so the proof works
  with directional-derivative operators `dirDeriv v F = dF(·)v` and their words. These
  commute on open sets by second-order symmetry. `D⁴Ψ(v⁴)` equals the word `∂_v⁴Ψ`. The
  identity `dΨ(B) = 0` is differentiated four times with the one-linear-factor Leibniz rule
  `dirDeriv_lin`. Every term with at least two derivatives on `B` pairs with a jet of order at
  most 3 of `Ψ`, which vanishes at `η t`.
- **The tangent component is dropped** by `iteratedFDeriv_four_add_field` (proved):
  - slot 0 vanishes because `D³Ψ ≡ 0` along the core, so it is stationary along `B`;
  - slot 3 vanishes by the bilinear Leibniz bound applied to `dΨ(B − B x)`, where every
    term has a vanishing factor;
  - slots 1 and 2 follow from the `(0 1)` and `(1 2)` swaps.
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
  - `ZeroMomentJets` and `ZeroMomentJetTransport` are general spatial jet tools. They
    give directional-derivative words, their commutation, the one-linear-factor Leibniz
    rule, and `D⁴Ψ(v⁴) = ∂_v⁴Ψ`. They avoid the missing Mathlib symmetry of higher
    derivatives of C^∞ maps.
- Lemmas 1–4 all need the second-order transverse jet of `B` on Γ (X156 (2)), which
  nothing in 01–08 supplies. That is the main remaining formalization cost.
