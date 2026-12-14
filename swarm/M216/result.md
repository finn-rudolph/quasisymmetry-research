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
- the brackets `[B, V] = [T, V] = 0` and `[B, W] = −2B + (2y/w)V` on Γ, `Tλ = O₃`, and
  `T(Vλ) = O₂` given `[T, V] = O₂`;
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
2. `QS.ZeroMoment.bracket_second_order`: `[T, V] = O₂`, stated as
   `fderiv (fun z => DV(z)·T(z) − DT(z)·V(z)) x = 0` for `x ∈ Γ` (`T = B/|B|`, `V = T × D_T T`).
   The bracket's value on Γ is proved (`bracket_tangent`); only its first derivative is open.
   - **Needs:** X156 line 75, "the frame gives `[T, V] = O₂`". I checked that this needs
     less than the second-order frame (2). Put `f = log|B|`, `ξ = Tf`, `κ = D_T T` and
     `ρ = κ − ∇f`. Then in U there is an exact identity
     `[T, V] = T × ∇ξ + ξ (T × ∇f) + T × ∇_T ρ − DT(T × ρ)`.
     It follows from:
     - `DV·T = T × ∇_T κ`;
     - Hessian symmetry `∇²f(T, u) = uξ − ⟨∇f, DT u⟩`;
     - `div T = −ξ` (from `div B = 0`) and `⟨T, DT u⟩ = 0`;
     - the 2D identity `⟨g, AJe⟩ − ⟨e, AJg⟩ = −tr(A)⟨Jg, e⟩` on `T^⊥`, where `J = T × ·`.

     Force balance gives `ρ = ∇p/|B|² − ξT`. 06 gives `|BF|, ‖∇p‖ ≤ C·dist³`, so `ξ` and
     `ρ` are O₃ by `fderiv_fderiv_zero_of_cubic` (vector form for `∇p`). Every term of the
     identity is then O₂. Formalizing it needs three more tools: the cross-product rule for
     fields, Hessian symmetry of a gradient field, and the vector cubic lemma. I estimate
     about 400 lines; it did not fit in the time.
   - **Used in:** `transport_second_order` (`T(Vλ) = O₂`, now proved in
     `ZeroMomentSecondOrder`). That gives `first_transport` and `second_transport`
     (`ZeroMomentCurrents`), hence `exists_first_current` (α constant) and
     `exists_second_current` (β constant).
3. `QS.ZeroMoment.first_moment`: X156 (8), first row.
   - **Needs:** X156 (4), (6), (7), i.e. `V` applied to (3) before restriction, `VE = −2S'`,
     and the quartic forcing `VΔξ` through `HasQuartic`.
   - **Used in:** the `first` field of `IsPeriodicMomentSolution` in `physicalMoments`.
4. `QS.ZeroMoment.second_moment`: X156 (8), second row.
   - **Needs:** the `Z` version of the same: `ZE = WE − mVE` with (6), and (7).
   - **Used in:** the `second` field.

## How the transports are proved (`ZeroMomentSecondOrder`, `ZeroMomentCurrents`)

- **`T(Vλ) = O₂`** (`transport_second_order`). By the commutator identity,
  `T(Vλ) = V(Tλ) + dλ([T, V])` in U. On Γ:
  - `Tλ = O₃`. 06 bounds `|Bλ| ≤ C·dist³`, so `|Tλ| ≤ 2C‖y − x‖³` near each core point. A smooth
    function with such a bound has zero first and second derivatives there
    (`fderiv_fderiv_zero_of_cubic`: L'Hôpital on `t ↦ f(x + th)`, then polarization).
  - `[T, V] = 0` (`bracket_tangent`, from `[B, V] = 0` and `d|B|(V) = ⟨D_T T, V⟩ = 0`), and
    its derivative vanishes by lemma 2.
  - Hence `d(T(Vλ)) = 0`. Since `B = |B|T` and `T(Vλ) = B(Vλ) = 0` on Γ, also `d(B(Vλ)) = 0`.
- **The transports.** For `g = Vλ`, `B(Xg) = X(Bg) + dg([B, X])`. On Γ:
  - `d(Bg) = 0`, as above;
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
- Lemmas 1, 3 and 4 need the second-order transverse jet of `B` on Γ (X156 (2)), which
  nothing in 01–08 supplies. That is the main remaining formalization cost. Lemma 2 needs only
  the first-order identities above and 06's cubic bounds.
- `fderiv_fderiv_zero_of_cubic` (`ZeroMomentSecondOrder`) is general: a smooth function with
  `|f y| ≤ C‖y − x‖³` near `x` has zero first and second derivatives at `x`.
