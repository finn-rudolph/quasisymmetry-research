# M242 result: quartic forcing in both zero-rank moment equations (companion 09, part (a))

**GAP: none.** Part (a) of [M230's list](../M230/result.md#reusable-field-identities-for-the-two-moment-equations)
is proved in Lean with no open lemma, for both directions `V` and `Z = W - mV`, for any `m` with
`HasQuartic` (the general change of frame), any oriented orthonormal trace frame, any `A₀ > 0`,
and all five quartic coefficients arbitrary, including all zero. The result is X156 (7) exactly,
with its factor 24. It is also substituted into M230's trace identity, so `first_moment` and
`second_moment` now follow from part (b) alone (`first_moment_of_traceRest`,
`second_moment_of_traceRest`). The two consumers and every existing module are unchanged.

`swarm/sw lean-pressure M242 check.sh` (cores 8-11, 4096 MB scope) **passes**, exit 0, on commit
`6459431`, the last Lean commit:
- Hashes: 174 rows, 136 frozen, 657 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0; 59 declarations use `sorry`, none of them new.
- Axioms: 11663 declarations checked.

The status of 09 and 11 is unchanged: `QS.ZeroHessianMoments.proof` and
`QS.ZeroHessianCircle.proof` still depend on `QS.ZeroMoment.first_moment` and
`QS.ZeroMoment.second_moment`. This lane adds no open lemma.

New modules, all under `lean-pressure/QS/Proofs/`:
- `MomentForcingAlgebra.lean`: symmetric 4-forms, polarization, frame invariance.
- `MomentForcingJet.lean`: third-order Leibniz with a flat factor, symmetry of `D⁴`.
- `MomentForcing.lean`: the physics of part (a).
- `MomentForcingTrace.lean`: the substitution into the trace identity.

## Per statement

No frozen statement was assigned for a full proof. The open lemmas `QS.ZeroMoment.first_moment`
and `QS.ZeroMoment.second_moment` (`QS/Proofs/ZeroMomentPhysics.lean`) are unchanged and still
`sorry`; this lane supplies their quartic forcing and reduces each to one identity of part (b).

New public theorems, all in namespace `QS.MomentForcing`, all with axioms `propext`,
`Classical.choice`, `Quot.sound` only (`#print axioms`):

| Theorem (module) | Statement at `x = η l` (`ζ = ⟨D_B B, B⟩`, `w = k²`, `V = kL`, `W = N/k`, `Z = W - mV`) |
|---|---|
| `quartic_forcing_V` (`MomentForcing`) | `d/dV (Σ_u D²ζ(u, u)) = -8 w (3c₄/A₀ + 2(3d₄/A₀) m + (3e₄/A₀)(m² + w⁻²))` |
| `quartic_forcing_Z` (`MomentForcing`) | `d/dZ (Σ_u D²ζ(u, u)) = -8 w (3b₄/A₀ + 2(3c₄/A₀) m + (3d₄/A₀)(m² + w⁻²))` |
| `fderiv_traceRest_V` (`MomentForcingTrace`) | `dR(V) = -8 w (p₁ + 2p₂m + p₃(m² + w⁻²)) + V(Vλ)` |
| `fderiv_traceRest_Z` (`MomentForcingTrace`) | `dR(Z) = -8 w (p₀ + 2p₁m + p₂(m² + w⁻²)) + Z(Vλ)` |
| `first_moment_of_traceRest` | `dR(V) = -8 S''(l)` implies the conclusion of `first_moment` at `l` |
| `second_moment_of_traceRest` | `dR(Z) = -8 𝒯'(l)` implies the conclusion of `second_moment` at `l` |

Here `Σ_u` runs over any oriented orthonormal frame `(t, n, t × n)` (hypotheses `‖t‖ = 1`,
`‖n‖ = 1`, `⟨t, n⟩ = 0`), `(p₀, p₁, p₂, p₃) = 3/A₀ (b₄, c₄, d₄, e₄)`, and

`R = traceRest B t n = d(tr (DB)²)(B) + d(Σ_u |DB u|²)(B) + 2 Σ_u ⟨DB DB u, DB u⟩`,

the right side of M230's `laplacian_accel_field` without its last term `⟨β, ΔB⟩`. The exact
Lean forms are, with `ζ := fun y => inner ℝ (fieldAccel B y) (B y)`:

```lean
theorem quartic_forcing_V (H : Setting U Γ B p s I Φ K Ψ A a A₀ Ψ₀ σ)
    (hη : IsAxisParam Γ B η P) (hQ : Moments.HasQuartic Ψ η m a₄ b₄ c₄ d₄ e₄) (l : ℝ)
    (ht : ‖t‖ = 1) (hn : ‖n‖ = 1) (htn : inner ℝ t n = 0) :
    fderiv ℝ (fun z => fderiv ℝ (fderiv ℝ ζ) z t t + fderiv ℝ (fderiv ℝ ζ) z n n +
        fderiv ℝ (fderiv ℝ ζ) z (cross t n) (cross t n)) (η l) (Moments.V B (η l)) =
      -8 * (wf η l * (3 / A₀ * c₄ + 2 * (3 / A₀ * d₄) * m l +
        3 / A₀ * e₄ * (m l ^ 2 + (wf η l)⁻¹ ^ 2)))
-- quartic_forcing_Z: direction `Moments.W η l - m l • Moments.V B (η l)`, coefficients b₄ c₄ d₄
theorem first_moment_of_traceRest (H) (hη) (hQ) (l) (ht hn htn)
    (hb : fderiv ℝ (traceRest B t n) (η l) (Moments.V B (η l)) =
      -8 * deriv (deriv (Moments.S E (xf η) (yf η lam))) l) :
    <the conclusion of QS.ZeroMoment.first_moment at l>
theorem second_moment_of_traceRest (H) (hη) (hQ) (l) (ht hn htn)
    (hb : fderiv ℝ (traceRest B t n) (η l) (Moments.W η l - m l • Moments.V B (η l)) =
      -8 * deriv (Moments.T E (2 * E ^ 2 - lam ^ 2 * E / 2) lam (lam - γ / 2) (wf η) (xf η)
        (yf η lam) m) l) :
    <the conclusion of QS.ZeroMoment.second_moment at l>
```

## The substitution into the trace identity

M230's `laplacian_accel_field` holds at every `z ∈ U` for a fixed frame `(t, n, t × n)`:

`Σ_u D²ζ(z)(u, u) = R(z) + ⟨β(z), ΔB(z)⟩`, with `β = D_B B` and `ΔB = laplacianFrame B t n`.

`traceRest_eq` restates it as `R = Σ_u D²ζ(u, u) - ⟨β, ΔB⟩` on `U`. Differentiate at `η l` along
`v` (`fderiv_traceRest`):
- the left side gives `quartic_forcing_V` (`v = V`) or `quartic_forcing_Z` (`v = Z`);
- the last term gives `-d(Vλ)(v) - 3k⟨N, v⟩Vλ` (M230, `fderiv_inner_accel_laplacianFrame_param`);
- `Vλ = 0` on `Γ` (M216, `binormal_current`, proved since M230).

So `dR(v) = (quartic forcing along v) + d(Vλ)(v)`. Compared with the two open rows,

- `first_moment`: `S'' = w(p₁ + 2p₂m + p₃(m² + w⁻²)) - V(Vλ)/8` ⟺ `dR(V) = -8 S''`;
- `second_moment`: `𝒯' = w(p₀ + 2p₁m + p₂(m² + w⁻²)) - Z(Vλ)/8` ⟺ `dR(Z) = -8 𝒯'`.

**What M243 (part (b)) has to prove, exactly:** for the frame of its choice at `η l`,
`fderiv ℝ (traceRest B t n) (η l) (Moments.V B (η l)) = -8 * deriv (deriv (Moments.S E (xf η) (yf η lam))) l`
and the analogous `Z` identity with `-8 * deriv (Moments.T …) l`, under the hypotheses of
`first_moment` / `second_moment`. Then, with `part_b_V` standing for M243's lemma and any fixed
frame vectors `t, n` (for instance `deriv η l`, `Frenet.normal η l`),

```lean
first_moment H hη hlam hE hm hQ l :=
  first_moment_of_traceRest H hη hQ l ht hn htn (part_b_V H hη hlam hE hm l ...)
```

and the same for `second_moment` with `second_moment_of_traceRest`. Note that `t, n` are
constant vectors: `R` is differentiated as a function of `z` with the frame held fixed, exactly as
in `laplacian_accel_field`.

On the core `R = 4E' = Vλ = 0` (M230's assembly). So these two identities are X156's
`4(VE)' = -8S''` and `4(ZE)' = -8𝒯'`, written as transverse derivatives of `R`. They involve no
quartic. M230's description of (b) applies unchanged: the transverse `D²B` on the core (X156 (2))
and the third-order symmetry one order higher.

## The proof of part (a)

Notation: `D = D⁴Ψ(x)` at `x = η l ∈ Γ`, `A = ⟨B, K⟩`, `F = |B|²`.

1. **`ζA = dΨ(Y)` on `U`, `Y = ½ ∇F × B`** (`accel_mul_pairing`). 06's proof gives
   `A·BF = dF(B × ∇Ψ)` on `U` (`PrimitiveRank.pairing_mul_strength_deriv`, from
   `AB - FK = B × ∇Ψ` and `dF(K) = 0`). With `ζ = BF/2` and the triple product
   `⟨∇F, B × ∇Ψ⟩ = ⟨∇Ψ, ∇F × B⟩` this is the identity.
2. **`Y = -V` on `Γ`** (`forcingField_core`): `∇F = 2 D_T T` and `T = B` there.
3. **Third derivatives** (`fderiv_three_accel_field`): `A₀ D³ζ(x)(a, b, c) = -D(a, b, c, V)`.
   Both sides of step 1 are bilinear in a factor flat to second order at `x`:
   - `ζ`, by 06's cubic bound on `BF` (M230's `flat_accel_field`, `fderiv_fderiv_accel_field`);
   - `dΨ`, by rank zero (M216's `jets_vanish`).

   Mathlib's Leibniz bound for the third derivative of a bilinear expression then kills every
   term with fewer than three derivatives on the flat factor (`iteratedFDeriv_three_bilin_flat`).
   So `D³(ζA)(x) = A₀ D³ζ(x)` and `D³(dΨ(Y))(x)(a, b, c) = D(a, b, c, Y x)`.
4. **`D` is symmetric** (`isSymmFour_fderiv`). The swaps `0 1` and `1 2` are M216's; the swap
   `2 3` is new, from the symmetry of `D²Ψ` near `x` (`fderiv_fderiv_slice`). **`D` vanishes with
   `B` in any slot** (`fderiv_four_field`, from M216's `iteratedFDeriv_four_last`).
5. **Polarization** (`quartic_diag`, `IsSymmFour.coeffs`). `HasQuartic` with `a₁ = u/k`,
   `b₁ = k(v - mu)` gives `D(uZ + vV)⁴ = 24 Q(u, v)` for all real `u, v`, since
   `a₁N + b₁L = uZ + vV`. Symmetry gives
   `D(uZ + vV)⁴ = Σ_j C(4, j) u^{4-j} v^j D(Z^{4-j}V^j)` (`diag_expand`). Evaluating at
   `(1, 0), (0, 1), (1, 1), (1, -1), (1, 2)` gives `D(Z^{4-j}V^j) = 24 (a₄, b₄, c₄, d₄, e₄)_j`.
   This is an equivalence, so zero coefficients are allowed.
6. **The trace** (`fderiv_frameTrace_accel`, `sum_frame_four`, `IsSymmFour.frame_sum`).
   - The derivative of `z ↦ Σ_u D²ζ(z)(u, u)` along `v` is `Σ_u D³ζ(x)(v, u, u)`
     (`fderiv_frame_trace`).
   - Step 3 turns it into `-(Σ_u D(v, u, u, V))/A₀`.
   - `Σ_u G(u, u)` is frame-independent for any real bilinear `G` (`sum_frame_bilin_real`), so
     evaluate in `(T, N, L)`. The `T` term vanishes by step 4. With `N = k(Z + mV)` and `L = V/k`:
     `Σ = w (D(v, Z, Z, V) + 2m D(v, Z, V, V) + m² D(v, V, V, V)) + w⁻¹ D(v, V, V, V)`.
   - For `v = V` this is `24 w (c₄ + 2d₄m + e₄(m² + w⁻²))`; for `v = Z` it is
     `24 w (b₄ + 2c₄m + d₄(m² + w⁻²))` (`forcing_V`, `forcing_Z`).

## Where the route departs from the source

- X156 (7) computes `VΔξ, ZΔξ` from `ξ₃ = -∂_vQ/A₀` and a normal Laplacian
  `w(∂_uu + 2m∂_uv + (m² + w⁻²)∂_vv)`. Here the same numbers come from the exact identity
  `ζA = dΨ(½ ∇F × B)` on `U` and third-order Leibniz at the core. No Taylor expansion of `ξ`
  and no coordinates `(u, v)` off the core are used. The normal Laplacian appears only as the
  frame sum in `(T, N, L)` with `N = k(Z + mV)`, `L = V/k`.
- The left side is M230's `Σ_u D²ζ(u, u)`, `ζ = BF/2`, not `Δξ`, `ξ = BF/(2F^{3/2})`. The two
  agree at this order on the core, since `ζ` is flat to second order and `F = 1` there.
- The symmetry of the fourth derivative is proved directly (three adjacent swaps), not via
  words of directional derivatives.

## Hypotheses actually used

- `quartic_forcing_V/Z` use only `Setting`, `IsAxisParam` and `HasQuartic` at the one parameter
  `l`. They do not use `m' = 2y/w`, the energy `E`, the constancy of `λ`, `γ`, or the trace
  identity.
- From `Setting` they use:
  - `IsEquilibrium`;
  - the action primitive and generator smoothness;
  - `dF(K) = 0` and `A·BF = dF(B × ∇Ψ)`;
  - `A = A₀` and `|B| = 1` on `Γ`;
  - 06's cubic bound on `BF` and rank zero (jets of `Ψ` of orders 1–3);
  - `A₀ ≠ 0`, `k ≠ 0`.
- `fderiv_traceRest_V/Z` additionally use M230's `laplacian_accel_field` and
  `fderiv_inner_accel_laplacianFrame_param`, and M216's `binormal_current` (`Vλ = 0` on `Γ`).

## Proposed changes to frozen statements

None.

## What I noticed

- **Exact identity.** `⟨D_B B, B⟩⟨B, K⟩ = dΨ(½ ∇F × B)` holds on all of `U`
  (`accel_mul_pairing`), not only to leading order. Hence `D³ζ = -D⁴Ψ(·, ·, ·, V)/A₀` on `Γ`.
  Not formalized: the same identity should give the first nonzero jet of `BF` from that of `Ψ`
  at any higher flatness order.
- **General tools** (reusable, no physics):
  - `iteratedFDeriv_three_bilin_flat`: third-order Leibniz at a point where one factor is flat
    to second order; works for any bilinear map;
  - `isSymmFour_fderiv`: full symmetry of the fourth derivative of a smooth function on an
    open set, via three adjacent swaps; Mathlib has only second order;
  - `IsSymmFour.coeffs`: polarization of a binary quartic from its diagonal;
  - `sum_frame_bilin_real`: frame invariance of the trace of a real bilinear form.
- **Pitfall.** Writing the type `E3 →L[ℝ] E3 →L[ℝ] E3 →L[ℝ] E3 →L[ℝ] ℝ` fails typeclass
  synthesis (`TopologicalSpace` of the triple map space) unless `set_option
  maxSynthPendingDepth 3`. It is used once, with a comment, in `MomentForcingAlgebra`. Types
  inferred from `fderiv` need nothing.
- **Witness check (by hand).** With the witness data `w = m = A₀ = 1` and quartic
  `ε(4, -2, 4/3, -1, 1)`, the forcings are `3ε(4/3 - 2 + 2) = 4ε` and `3ε(-2 + 8/3 - 2) = -4ε`, equal to
  `α = 4ε`, `β = -4ε`, so `S'' = 𝒯' = 0` on the circle, as it must.
