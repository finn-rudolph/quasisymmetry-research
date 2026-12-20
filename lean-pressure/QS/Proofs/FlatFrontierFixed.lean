module

public import QS.Statements.IsodynamicJoinGeometry
public import QS.Statements.IsodynamicJoinShear
public import QS.Statements.FlatFrontierEstimates
public import QS.Proofs.FlatFrontierSum
public import QS.Proofs.ZeroJoinMeridianModes
public import Mathlib.Data.Fin.VecNotation
public import QS.Proofs.FlatFrontierFixedRegular
import QS.Proofs.FlatFrontierFixedIntegrate
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! Lane M321, B4.5 **E2b** (M280 proofs/B4.5 §2 and B4.5_E2b): each fixed nonzero mode of the
departure is `O(τ^M F_τ^{3/2})` on the slab `D_τ`, for every `M`.

**Objects.** The frame and coefficients of the reference field are those of `Meridian`
(ZeroJoinMeridian) with flux `ψ̄ = d.mean` and pairing profile `A` (`merid`). The fields of one
mode, as functions on `E3` (M280 B4.5_E2b §0, X186 rotation.md §1):
* `ampField d 0 = y`, `1 = d`, `2 = e = P d`, `3 = P e`, `4 = σ_a` (the five of `Y₀`);
* `uField d = u`, so that `v = a T + d N_⊥ + u R` and `a = y - L u`.
`chartMode d g n (ψ, m, φ)` is the `n`-th azimuthal mode of `g` at the chart point
`χ(ψ, m, φ)`. The transverse derivative `X` is `∂_ψ` at fixed `(m, φ)` (`Valid.flow`).

The source's `σ = σ_a ∘ G` is replaced by `σ_a` itself: by G.4, `σ_a ∘ G - σ_a ∈ 𝔔`, so the two
differ, with their `X`-derivatives, by `O(F_ξ^{2-γ})` on the slab `D_ξ`, which is the size of `E_ξ`.
The claim (25) holds for one exactly when it holds for the other, with another constant.

**Route** (M280 B4.5_expansions §7, "E2b, the final integration"):
1. (25) at every level (`body`, open: cases (i)–(iii) of B4.5_E2b §§1–4, from R, S, O.4, C, J1,
   J2);
2. the amplitudes are flat at the join and differentiable in `ψ` (`amp_flat`, `amp_diff`, open);
3. the final integration (`FlatFixed.flat_integration`, proved) gives `Y₀(ξ) ≤ D ξ^{M₁}` with
   `D = C F_τ^{3/2}`, then (25) gives `|u| ≤ C ξ^{M₁ - 1} F_τ^{3/2}`;
4. the Cartesian modes are bounded combinations of the `y, d, u` modes
   (`Meridian.Regular.mode_bound`, ZeroJoinMeridianModes, on the regular collar of
   `FlatFrontierFixedRegular`).

`fixedModes_of` is steps 3 and 4, proved. -/

@[expose] public section

namespace QS.FlatFixed

open Set

noncomputable section

/-- The derivative of a scalar field `g` along a vector field `W`. -/
def along (W : E3 → E3) (g : E3 → ℝ) (x : E3) : ℝ := fderiv ℝ g x (W x)

/-- The five fields of `Y₀` (M280 B4.5_E2b §0): `y`, `d`, `e = P d`, `P e`, and the source
`σ_a = Z log |B|²` (`translationSigma`). -/
def ampField (d : FlatCollar) : Fin 5 → E3 → ℝ :=
  ![(merid d).y d.departure, (merid d).d d.departure,
    along (merid d).P ((merid d).d d.departure),
    along (merid d).P (along (merid d).P ((merid d).d d.departure)),
    translationSigma d.B d.Z]

/-- The component `u` of the departure on `R`. -/
def uField (d : FlatCollar) : E3 → ℝ := (merid d).u d.departure

/-- The `n`-th azimuthal mode of `g` at the chart point `χ(ψ, m, φ)`. -/
def chartMode (d : FlatCollar) (g : E3 → ℝ) (n : ℤ) (q : ℝ × ℝ × ℝ) : ℂ :=
  (merid d).mode g (d.χ q) n

end

/-- **(25)** of M280 B4.5_E2b §0, for one mode `n ≠ 0`: for `γ ∈ (0, 1/2)` there are `C` and
`ε'` such that at every level `ξ ∈ (0, ε']`, if all five amplitudes `y, d, e, Pe, σ` of the level
are bounded by `A` (the role of `Y₀(ξ)`), then `u` and the transverse derivatives
`Xy, Xd, Xe, X(Pe), Xσ` are bounded by `C ξ⁻¹ (A + F_ξ^{2-γ})` (the role of
`C_n ξ⁻¹ (Y₀(ξ) + E_ξ)`). -/
def BodyEstimate (d : FlatCollar) (n : ℤ) : Prop :=
  ∀ γ ∈ Ioo (0 : ℝ) (1 / 2), ∃ C : ℝ, 0 < C ∧ ∃ ε' ∈ Ioc 0 d.ε, ∀ ξ ∈ Ioc 0 ε', ∀ A : ℝ,
    (∀ m φ : ℝ, ∀ k : Fin 5, ‖chartMode d (ampField d k) n (ξ, m, φ)‖ ≤ A) →
    ∀ m φ : ℝ,
      ‖chartMode d (uField d) n (ξ, m, φ)‖ ≤ C * ξ⁻¹ * (A + d.F ξ ^ (2 - γ)) ∧
      ∀ k : Fin 5, ‖deriv (fun r => chartMode d (ampField d k) n (r, m, φ)) ξ‖ ≤
        C * ξ⁻¹ * (A + d.F ξ ^ (2 - γ))

/-- The amplitudes and `u` are flat at the join, uniformly on the meridian. -/
def AmpFlat (d : FlatCollar) (n : ℤ) : Prop :=
  ∀ M : ℕ, ∃ K : ℝ, ∃ ε' ∈ Ioc 0 d.ε, ∀ ξ ∈ Icc 0 ε', ∀ m φ : ℝ,
    ‖chartMode d (uField d) n (ξ, m, φ)‖ ≤ K * ξ ^ M ∧
    ∀ k : Fin 5, ‖chartMode d (ampField d k) n (ξ, m, φ)‖ ≤ K * ξ ^ M

/-- The amplitudes are differentiable in `ψ` on the unknown side of the collar. -/
def AmpDiff (d : FlatCollar) (n : ℤ) : Prop :=
  ∃ ε' ∈ Ioc 0 d.ε, ∀ k : Fin 5, ∀ m φ : ℝ, ∀ ξ ∈ Ioc 0 ε',
    DifferentiableAt ℝ (fun r => chartMode d (ampField d k) n (r, m, φ)) ξ

/-- **(25)**, the body of E2b (M280 proofs/B4.5_E2b §§1–4: case (i) no source in the mode,
case (ii) large slopes with the three-point inverse of O.4 and the absorption, case (iii) the
finitely many bounded slopes with the two amplitudes and the two-point relation (29), using
J2's `q_B' ≠ 0` at alignment). Open: it needs the rows R in the reference frame, the components
and exact phase S, O.3, O.4 and the jet identities of §4 Step 3. -/
theorem body (_hJ1 : IsodynamicJoinGeometry) (_hJ2 : IsodynamicJoinShear)
    (_hC : FlatFrontierEstimates) (d : FlatCollar) (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) (n : ℤ) (_hn : n ≠ 0) :
    BodyEstimate d n := sorry

/-- The amplitudes are flat at the join (M280 B4.5_expansions §7: "`y*` finite because the fields
are flat at the join"). Open: `v` and its derivatives vanish on the join (B4.4a Step 6), so each
amplitude field vanishes to all orders there, and Taylor's formula in `ψ` with a bound uniform in
`(m, φ)` (one period of both angles is compact) gives `K ξ^M`. -/
theorem amp_flat (_hC : FlatFrontierEstimates) (d : FlatCollar) (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) (n : ℤ) : AmpFlat d n := sorry

/-- The amplitudes are differentiable in `ψ` (a Fourier coefficient of a smooth function of
`(ψ, φ)`; differentiation under the integral). Open: needs the smoothness of the five fields on
the regular collar. -/
theorem amp_diff (d : FlatCollar) (_hv : d.Valid) (n : ℤ) : AmpDiff d n := sorry

section Assembly

variable {d : FlatCollar}

private theorem F_nonneg (hv : d.Valid) {τ : ℝ} (hτ : τ ∈ Ioc 0 d.ε) : 0 ≤ d.F τ := by
  obtain ⟨y, -, hy⟩ := (hv.maximum τ hτ).1
  rw [← hy]; exact norm_nonneg _

private theorem F_mono (hv : d.Valid) {τ τ' : ℝ} (hτ : τ ∈ Ioc 0 d.ε) (hτ' : τ' ∈ Ioc 0 d.ε)
    (h : τ ≤ τ') : d.F τ ≤ d.F τ' := by
  obtain ⟨y, hy, hyF⟩ := (hv.maximum τ hτ).1
  rw [← hyF]
  refine (hv.maximum τ' hτ').2 ⟨y, ?_, rfl⟩
  obtain ⟨u, ⟨hu, -⟩, rfl⟩ := hy
  exact ⟨u, ⟨⟨hu.1, hu.2.trans h⟩, Set.mem_univ _⟩, rfl⟩

/-- `F_t^{7/4} ≤ C^{1/4} F_τ^{3/2} t^M` from `F_t ≤ C t^{4M}` and `F_t ≤ F_τ`. -/
private theorem error_le {Ft Fτ C t : ℝ} {M : ℕ} (hF : 0 ≤ Ft) (hC : 0 ≤ C) (ht : 0 ≤ t)
    (h1 : Ft ≤ C * t ^ (4 * M)) (h2 : Ft ≤ Fτ) :
    Ft ^ (2 - (1 / 4 : ℝ)) ≤ C ^ (1 / 4 : ℝ) * Fτ ^ ((3 : ℝ) / 2) * t ^ M := by
  have hsplit : Ft ^ (2 - (1 / 4 : ℝ)) = Ft ^ ((3 : ℝ) / 2) * Ft ^ (1 / 4 : ℝ) := by
    rw [← Real.rpow_add' hF (by norm_num)]; norm_num
  have ha : Ft ^ ((3 : ℝ) / 2) ≤ Fτ ^ ((3 : ℝ) / 2) :=
    Real.rpow_le_rpow hF h2 (by norm_num)
  have hb : Ft ^ (1 / 4 : ℝ) ≤ C ^ (1 / 4 : ℝ) * t ^ M := by
    have := Real.rpow_le_rpow hF h1 (by norm_num : (0 : ℝ) ≤ 1 / 4)
    refine this.trans (le_of_eq ?_)
    rw [Real.mul_rpow hC (pow_nonneg ht _)]
    congr 1
    rw [← Real.rpow_natCast, ← Real.rpow_mul ht]
    push_cast
    rw [show (4 * (M : ℝ)) * (1 / 4) = M by ring, Real.rpow_natCast]
  rw [hsplit]
  calc Ft ^ ((3 : ℝ) / 2) * Ft ^ (1 / 4 : ℝ)
      ≤ Fτ ^ ((3 : ℝ) / 2) * (C ^ (1 / 4 : ℝ) * t ^ M) :=
        mul_le_mul ha hb (Real.rpow_nonneg hF _) (Real.rpow_nonneg (hF.trans h2) _)
    _ = _ := by ring

/-- **E2b from (25)** (M280 B4.5_expansions §7). The final integration and the Cartesian
modes: (25), flatness and differentiability of the amplitudes, C.1, and the frame bound give the
bound `C τ^M F_τ^{3/2}` of `FixedModes` for one mode. -/
theorem fixedMode_of (hv : d.Valid)
    (hC1 : ∀ M : ℕ, ∃ C : ℝ, 0 < C ∧ ∀ τ ∈ Ioc 0 d.ε, d.F τ ≤ C * τ ^ M)
    (hlink : ∃ τ₀ ∈ Ioc 0 d.ε, ∃ L : ℝ, ∀ x ∈ d.slab τ₀, ∀ (i : Fin 3) (n : ℤ) (a : ℝ),
      ‖(merid d).mode ((merid d).y d.departure) x n‖ ≤ a →
      ‖(merid d).mode ((merid d).d d.departure) x n‖ ≤ a →
      ‖(merid d).mode ((merid d).u d.departure) x n‖ ≤ a →
        ‖azimuthalMode d.o d.e d.departure x i n‖ ≤ L * a)
    {n : ℤ} (hbody : BodyEstimate d n) (hflat : AmpFlat d n) (hdiff : AmpDiff d n) (M : ℕ) :
    ∃ C : ℝ, ∃ τₙ ∈ Ioc 0 d.ε, ∀ τ ∈ Ioc 0 τₙ, ∀ x ∈ d.slab τ,
      ∀ i : Fin 3, ‖azimuthalMode d.o d.e d.departure x i n‖ ≤
        C * τ ^ M * d.F τ ^ ((3 : ℝ) / 2) := by
  obtain ⟨Cb, hCb, εb, hεb, hB⟩ := hbody (1 / 4) ⟨by norm_num, by norm_num⟩
  set M₁ : ℕ := M + 1 + ⌈2 * Cb⌉₊ with hM₁
  obtain ⟨K, εf, hεf, hF⟩ := hflat M₁
  obtain ⟨εd, hεd, hD⟩ := hdiff
  obtain ⟨C₁, hC₁, hC1'⟩ := hC1 (4 * M₁)
  obtain ⟨τ₀, hτ₀, L, hL⟩ := hlink
  set D₀ : ℝ := C₁ ^ (1 / 4 : ℝ) with hD₀
  have hD₀0 : 0 ≤ D₀ := Real.rpow_nonneg hC₁.le _
  set τₙ : ℝ := min (min (min εb εf) (min εd τ₀)) 1 with hτₙ
  have hτₙ0 : 0 < τₙ :=
    lt_min (lt_min (lt_min hεb.1 hεf.1) (lt_min hεd.1 hτ₀.1)) one_pos
  have hτb : τₙ ≤ εb := (min_le_left _ _).trans ((min_le_left _ _).trans (min_le_left _ _))
  have hτf : τₙ ≤ εf := (min_le_left _ _).trans ((min_le_left _ _).trans (min_le_right _ _))
  have hτd : τₙ ≤ εd := (min_le_left _ _).trans ((min_le_right _ _).trans (min_le_left _ _))
  have hτ0 : τₙ ≤ τ₀ := (min_le_left _ _).trans ((min_le_right _ _).trans (min_le_right _ _))
  have hτ1 : τₙ ≤ 1 := min_le_right _ _
  have hτε : τₙ ≤ d.ε := hτ0.trans hτ₀.2
  refine ⟨|L| * D₀ * (1 + 2 * Cb), τₙ, ⟨hτₙ0, hτε⟩, ?_⟩
  intro τ hτ x hx i
  have hτε' : τ ∈ Ioc 0 d.ε := ⟨hτ.1, hτ.2.trans hτε⟩
  set D : ℝ := D₀ * d.F τ ^ ((3 : ℝ) / 2) with hDdef
  have hFτ : 0 ≤ d.F τ := F_nonneg hv hτε'
  have hD0 : 0 ≤ D := mul_nonneg hD₀0 (Real.rpow_nonneg hFτ _)
  -- the error term at a level `t ≤ τ`
  have herr : ∀ t ∈ Ioc 0 τ, d.F t ^ (2 - (1 / 4 : ℝ)) ≤ D * t ^ M₁ := by
    intro t ht
    have htε : t ∈ Ioc 0 d.ε := ⟨ht.1, ht.2.trans hτε'.2⟩
    have := error_le (M := M₁) (F_nonneg hv htε) hC₁.le ht.1.le (hC1' t htε)
      (F_mono hv htε hτε' ht.2)
    simpa only [hDdef, mul_assoc, mul_comm, mul_left_comm] using this
  -- the family of amplitudes
  let f : Fin 5 × ℝ × ℝ → ℝ → ℂ := fun j r => chartMode d (ampField d j.1) n (r, j.2.1, j.2.2)
  have hM1 : 1 ≤ M₁ := by omega
  have hCM : 2 * Cb ≤ M₁ := by
    have := Nat.le_ceil (2 * Cb)
    have h' : ((⌈2 * Cb⌉₊ : ℕ) : ℝ) ≤ M₁ := by exact_mod_cast (by omega : ⌈2 * Cb⌉₊ ≤ M₁)
    linarith
  have hfl : ∀ j, ∀ t ∈ Icc 0 τ, ‖f j t‖ ≤ K * t ^ M₁ := fun j t ht =>
    (hF t ⟨ht.1, ht.2.trans (hτ.2.trans hτf)⟩ j.2.1 j.2.2).2 j.1
  have hdf : ∀ j, ∀ t ∈ Ioc 0 τ, DifferentiableAt ℝ (f j) t := fun j t ht =>
    hD j.1 j.2.1 j.2.2 t ⟨ht.1, ht.2.trans (hτ.2.trans hτd)⟩
  have hbd : ∀ t ∈ Ioc 0 τ, ∀ A : ℝ, (∀ j, ‖f j t‖ ≤ A) →
      ∀ j, ‖deriv (f j) t‖ ≤ Cb * t⁻¹ * (A + D * t ^ M₁) := by
    intro t ht A hA j
    have htb : t ∈ Ioc 0 εb := ⟨ht.1, ht.2.trans (hτ.2.trans hτb)⟩
    have h := (hB t htb A (fun m φ k => hA (k, m, φ)) j.2.1 j.2.2).2 j.1
    refine h.trans ?_
    have hinv : 0 ≤ Cb * t⁻¹ := mul_nonneg hCb.le (inv_nonneg.2 ht.1.le)
    exact mul_le_mul_of_nonneg_left (by linarith [herr t ht]) hinv
  have hY := flat_integration hM1 hCM hCb.le hD0 hfl hdf hbd
  -- the bound on `u`
  have hu : ∀ t ∈ Icc 0 τ, ∀ m φ : ℝ,
      ‖chartMode d (uField d) n (t, m, φ)‖ ≤ 2 * Cb * D * t ^ (M₁ - 1) := by
    intro t ht m φ
    rcases ht.1.eq_or_lt with h0 | hpos
    · subst h0
      have := (hF 0 ⟨le_rfl, hεf.1.le⟩ m φ).1
      rw [zero_pow (by omega : M₁ ≠ 0), mul_zero] at this
      exact this.trans (by positivity)
    · have htI : t ∈ Ioc 0 τ := ⟨hpos, ht.2⟩
      have htb : t ∈ Ioc 0 εb := ⟨hpos, ht.2.trans (hτ.2.trans hτb)⟩
      have h := (hB t htb (D * t ^ M₁) (fun m' φ' k => hY (k, m', φ') t ht) m φ).1
      refine h.trans ?_
      have hpow : t⁻¹ * t ^ M₁ = t ^ (M₁ - 1) := by
        have : t ^ M₁ = t * t ^ (M₁ - 1) := by
          rw [← pow_succ']; congr 1; omega
        rw [this, ← mul_assoc, inv_mul_cancel₀ hpos.ne', one_mul]
      calc Cb * t⁻¹ * (D * t ^ M₁ + d.F t ^ (2 - 1 / 4 : ℝ))
          ≤ Cb * t⁻¹ * (D * t ^ M₁ + D * t ^ M₁) :=
            mul_le_mul_of_nonneg_left (by linarith [herr t htI])
              (mul_nonneg hCb.le (inv_nonneg.2 hpos.le))
        _ = 2 * Cb * D * (t⁻¹ * t ^ M₁) := by ring
        _ = 2 * Cb * D * t ^ (M₁ - 1) := by rw [hpow]
  -- the Cartesian mode at `x = χ(t, m, φ)`
  obtain ⟨⟨t, m, φ⟩, ⟨ht, -⟩, rfl⟩ := hx
  have ht1 : t ≤ 1 := ht.2.trans (hτ.2.trans hτ1)
  have hpowM : t ^ (M₁ - 1) ≤ τ ^ M := by
    calc t ^ (M₁ - 1) ≤ t ^ M := pow_le_pow_of_le_one ht.1 ht1 (by omega)
      _ ≤ τ ^ M := pow_le_pow_left₀ ht.1 ht.2 M
  have hpow1 : t ^ M₁ ≤ t ^ (M₁ - 1) := pow_le_pow_of_le_one ht.1 ht1 (by omega)
  set a : ℝ := D * (1 + 2 * Cb) * t ^ (M₁ - 1) with ha
  have hextra : 0 ≤ 2 * Cb * D * t ^ (M₁ - 1) :=
    mul_nonneg (mul_nonneg (mul_nonneg zero_le_two hCb.le) hD0) (pow_nonneg ht.1 _)
  have ha' : a = D * t ^ (M₁ - 1) + 2 * Cb * D * t ^ (M₁ - 1) := by rw [ha]; ring
  have hy : ‖(merid d).mode ((merid d).y d.departure) (d.χ (t, m, φ)) n‖ ≤ a := by
    have := hY (0, m, φ) t ht
    refine this.trans ?_
    have : D * t ^ M₁ ≤ D * t ^ (M₁ - 1) := mul_le_mul_of_nonneg_left hpow1 hD0
    rw [ha']; linarith
  have hd' : ‖(merid d).mode ((merid d).d d.departure) (d.χ (t, m, φ)) n‖ ≤ a := by
    have := hY (1, m, φ) t ht
    refine this.trans ?_
    have : D * t ^ M₁ ≤ D * t ^ (M₁ - 1) := mul_le_mul_of_nonneg_left hpow1 hD0
    rw [ha']; linarith
  have hu' : ‖(merid d).mode ((merid d).u d.departure) (d.χ (t, m, φ)) n‖ ≤ a := by
    have := hu t ht m φ
    refine this.trans ?_
    have : 0 ≤ D * t ^ (M₁ - 1) := mul_nonneg hD0 (pow_nonneg ht.1 _)
    rw [ha']; linarith
  have hx0 : d.χ (t, m, φ) ∈ d.slab τ₀ :=
    ⟨(t, m, φ), ⟨⟨ht.1, ht.2.trans (hτ.2.trans hτ0)⟩, Set.mem_univ _⟩, rfl⟩
  have hmain := hL _ hx0 i n a hy hd' hu'
  have ha0 : 0 ≤ a := by
    have : 0 ≤ D * t ^ (M₁ - 1) := mul_nonneg hD0 (pow_nonneg ht.1 _)
    rw [ha']; linarith
  calc ‖azimuthalMode d.o d.e d.departure (d.χ (t, m, φ)) i n‖ ≤ L * a := hmain
    _ ≤ |L| * a := mul_le_mul_of_nonneg_right (le_abs_self L) ha0
    _ = |L| * D₀ * (1 + 2 * Cb) * t ^ (M₁ - 1) * d.F τ ^ ((3 : ℝ) / 2) := by
        simp only [ha, hDdef]; ring
    _ ≤ |L| * D₀ * (1 + 2 * Cb) * τ ^ M * d.F τ ^ ((3 : ℝ) / 2) := by
        have : 0 ≤ |L| * D₀ * (1 + 2 * Cb) :=
          mul_nonneg (mul_nonneg (abs_nonneg L) hD₀0) (by linarith)
        gcongr

end Assembly

/-- **E2b** (M280 proofs/B4.5 §2), from (25) (`body`), the flat and differentiable amplitudes
(`amp_flat`, `amp_diff`), C.1 and the Cartesian frame bound (`FlatFrontierFixedRegular`). -/
theorem fixedModes (hJ1 : IsodynamicJoinGeometry) (hJ2 : IsodynamicJoinShear)
    (hC : FlatFrontierEstimates) (d : FlatCollar) (hv : d.Valid)
    (hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) : d.FixedModes := by
  intro n hn M
  obtain ⟨hC1, -⟩ := hC d hv hjet
  exact fixedMode_of hv hC1 (FlatFixedRegular.mode_link hv)
    (body hJ1 hJ2 hC d hv hjet n hn) (amp_flat hC d hv hjet n) (amp_diff d hv n) M

end QS.FlatFixed

end
