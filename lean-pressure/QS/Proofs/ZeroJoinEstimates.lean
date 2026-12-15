module

public import QS.Defs.AngularAction
public import QS.Defs.RotationJets
public import QS.Proofs.ZeroJoinSlab

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The analytic mode estimates of
X155/continuation §§3–4, stated on X155's slabs, and left open. The zero mode (§1) is proved in
`ZeroJoinMean` (exact zero-mean identity) and `ZeroJoinCompare` (orbit comparison).

General inputs of the two open lemmas are proved separately and not yet imported here:
`ZeroJoinInterpolate` (estimate (1) in one variable), `ZeroJoinDifference` (node lemma of §4),
`ZeroJoinReturn` (period conditions of §3), `ZeroJoinCurve` (a point with `k ≠ 0`, §3),
`ZeroJoinDecay` (Fourier decay), `ZeroJoinStrain` (exact strain equations, from 03, and the
error of any reference), `ZeroJoinAverage` and `ZeroJoinReference` (`ψ` smooth, close to `Ψ` to
first order) and `ZeroJoinFrame` (modes in an equivariant frame; `R`, `∇ψ` equivariant).

Notation: `S = S_{t₀}` is the joining leaf, `R = R_{o,e}`, `v = K - R`, `c` the value of `Ψ` on
`S`, `ψ = orbitMean o e Ψ`, and `D_ε = joinSlab S o e Ψ c r τ ε = {x ∈ cthickening r S :
0 ≤ τ(ψ(x) - c) ≤ ε}` for a side `τ = ±1`. `M` is any componentwise bound of `v` on `D_ε`, so
X155's `F_ε = sup_{D_ε} |v|` is at most `√3 M`. The mode `azimuthalMode o e v x i n` is the
`i`-th Cartesian component of the `n`-th Fourier coefficient in the rotating frame at `x`; in
the rotation-invariant frame `(T, N, R)` of X155 §2 it is a bounded combination of the modes of
`a, d, u` (and `a = y - L u`).

Each lemma is stated unconditionally. If `F_ε = 0` for some `ε`, every mode vanishes on the
smaller slabs. Otherwise `F_ε > 0` for every `ε` (the slabs increase), which is X155's standing
assumption "F_ε > 0 for arbitrarily small ε". Each lemma holds for every small collar radius
`r`: for `ε` small the slabs of two radii coincide, since `D_ε` shrinks to `S` as `ε → 0`
(`ψ - Ψ` is flat on `S` and `dΨ ≠ 0` there because `a(t₀) ≠ 0`). -/

public section

namespace QS

open Set Metric

/-- The hypotheses of 34 at one joining leaf `t₀` (the subinterval `D` is not needed). -/
structure ZeroJoinSetting (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (o e : E3) (t₀ : ℝ) :
    Prop where
  band : IsRegularBand V B p s I
  leaves : HasAngularLeaves V B s I
  action : IsRegularAngularAction V B s I Φ K Ψ A a
  unit : ‖e‖ = 1
  mem : t₀ ∈ I
  pairing_zero : A t₀ = 0
  flat : MatchesRotationToAllOrders (leaf V s t₀) K o e

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {o e : E3} {t₀ : ℝ}

/-- **Each fixed nonzero mode, X155/continuation §3, REVIEW §2. OPEN.**
For each fixed `n ≠ 0` the `n`-th mode is `o(F_ε)` uniformly on `D_ε`.

Source proof: the reference `B_*` built from `ψ` and `A(ψ)` (§1), the strain and transport
identities (3) with quadratic errors `O(F^{2-τ})` (inputs: 03's `𝓛_K B♭ = -h dΨ`, `Bh = 0`,
`commute`, `solenoidal`, `pairing`, `primitive`), the meridional system (5)–(8) for the six
modes `(y, d, u, e, h, A s₀)`, integration along `X` from the join, a normalized limit on a
maximizing meridian, the period conditions (9) and `hU = 0`, and a point with `k ≠ 0` on the
closed meridian. Needs: (1) for every fixed order, (3), the meridional frame of the joining
torus of revolution (§1: `K = R` on `S`, `S` avoids the axis), `a(t₀) ≠ 0`.
Proved inputs: `ZeroJoinSetting.strain_eq`, `divergence_departure`, `defect_transport` and
`abs_defect_mul_le` (exact (3) with `B` in place of `B_*`, from 03), `abs_iteratedDeriv_le_rpow`
(one-variable (1)), `norm_exp_mul_I_sub_one_mul_le` (the phase-shift bound
`|A| sup|h| ≤ C_n F^{2-τ}` and the integral of (8) over a meridian), `exists_curvature_ne_zero`
(the point with `k ≠ 0`). Open: the frame, the replacement `B → B_*` in (3), (5)–(8) and the
normalized limit. -/
theorem zeroJoin_fixed_mode (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {c : ℝ}
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) → ∀ n : ℤ, n ≠ 0 →
      ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
        (∀ y ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          |(K - rotationField o e) y i| ≤ M) →
        ∀ x ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          ‖azimuthalMode o e (K - rotationField o e) x i n‖ ≤ η * M := sorry

/-- **High modes, X155/continuation §4 (11), determinant, geometry, REVIEW §§3–5. OPEN.**
Beyond a fixed `n₀`, the modes are `o(F_ε) |n|^{-2}` uniformly in `n` and on `D_ε`.

Source proof: the angular polynomial `𝒟(D) = Σ_{j ≤ 21} a_j D^j` with `𝒟(D)(y, d, u) = ℰ`
(10), whose top coefficient `a_21` has a nonzero finite-order derivative at every point of the
joining meridian (geometry §4, using magnetic-time analyticity 31 along the join and M191's
first-factor identity); a finite cover gives `J₀`; the displacement `d_* = F^δ`,
`δ = 1/(4(J₀+1))`, and the `j`-th forward difference give `|p_n| ≥ c₁ d_*^{J₀}` at one of
`j + 1` nodes; two angular derivatives give `|f_n| ≤ C|n|^{-2}(F^{2-τ-δJ₀} + F^{1-τ+δ})`.
Both exponents exceed one and `F_ε → 0`, which gives the form below. Needs: (1), (3), (10)
and the finite order of `a_21` on the join (M191 certifies its first factor, M197 the degree and
top coefficient of the determinant (16) at one jet). The finite order uses nonconstant strength
on `S` (geometry §3, "`C₀ ≠ 0` ... contrary to varying strength"), i.e. `h.leaves` at `t₀`. Proved inputs: `exists_node_le_abs` and
`norm_le_of_node` (the node and (11) from its inputs), `abs_iteratedDeriv_le_rpow` (one-variable
(1)), `norm_fourierCoeffOn_le_div_pow` (decay from angular derivatives). Open: (10) in coordinates, the finite
order on the join, and the transfer from meridional coordinates to the modes. -/
theorem zeroJoin_high_modes (h : ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀) {c : ℝ}
    (hc : ∀ x ∈ leaf V s t₀, Ψ x = c) :
    ∃ r₀ > 0, ∀ r ∈ Ioc 0 r₀, ∀ τ : ℝ, (τ = 1 ∨ τ = -1) → ∃ n₀ : ℕ,
      ∀ η > 0, ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ M : ℝ,
        (∀ y ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i,
          |(K - rotationField o e) y i| ≤ M) →
        ∀ x ∈ joinSlab (leaf V s t₀) o e Ψ c r τ ε, ∀ i, ∀ n : ℤ, n ≠ 0 → (n₀ : ℤ) ≤ |n| →
          ‖azimuthalMode o e (K - rotationField o e) x i n‖ ≤ η * M / (n : ℝ) ^ 2 := sorry

end QS
