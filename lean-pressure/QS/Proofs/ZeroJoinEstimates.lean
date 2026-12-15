module

public import QS.Defs.AngularAction
public import QS.Defs.RotationJets
public import QS.Proofs.ZeroJoinSlab

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The analytic mode estimates of
X155/continuation §§3–4 use this setting in ZeroJoinFixed and ZeroJoinHigh. The mean uses
`ZeroJoinMean` (exact zero-mean identity) and `ZeroJoinCompare` (orbit comparison).

General inputs to the two estimates are proved separately.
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

end QS
