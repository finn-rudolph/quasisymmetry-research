module

public import QS.Proofs.MomentFieldState
public import QS.Lib.MomentFieldLocal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# X156 §4 at one place: the cases (lane M212)

At an order `ord` of `K` trivial on `ℝ(i)` with the power rule `IsPowerRule ord D L u θ σ` on a
field `L` containing the state (`PoleData`), `θ = σ·ord_τ(∫ω)` measures the time differential
`ω` (`θ > 0`: `ω` regular, `θ = 0`: simple pole, `θ < 0`: higher pole) and `a = ord w`.
`IsMixedArcState.ordGe_S_of_powerRule`: `S` has no pole. Proved cases:

* `pole_large`: `a < min(0, -2θ, 2θ, 4θ)` (X156: `w ~ W t^{-j}`, `j > 2`; the pole of `w` at a
  simple pole of `ω`; part of the higher-pole case): `y² ~ -w/4`, `S ~ -wy/4`, `m` bounded, and
  `S'' = Φ` has order `3a/2 - 2θ < a ≤ ord Φ`;
* `pole_small`: `θ > 0`, `-2θ ≤ a ≤ 0` (X156: `w → W ≠ 0` and `j ≤ 2`): `m` is bounded, and a pole
  of `S` gives `ord S'' < -2θ ≤ ord Φ`;
* `pole_direct`: `θ ≤ 0 ≤ a`: `x, y` and their derivatives are bounded.

Open: `pole_zero_w` (`θ > 0 < a`, X156 "`w ~ W t^j`, `j > 2`") and `pole_higher`
(`θ < 0`, `4θ ≤ a < 0`, X156 (16)–(17)).
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K]

/-- The data at one place for X156 §4. -/
structure PoleData (D : K → K) (I : K) (ord : K → ℚ) (L : IntermediateField ℝ K) (u : K)
    (θ σ : ℚ) (w x y m : K) : Prop where
  ho : IsOrder ord
  hk : ∀ c ∈ IntermediateField.adjoin ℝ ({I} : Set K), c ≠ 0 → ord c = 0
  pr : IsPowerRule ord D L u θ σ
  wL : w ∈ L
  xL : x ∈ L
  yL : y ∈ L
  mL : m ∈ L

variable {D : K → K} {I : K} {E g lam Cc α β p₀ p₁ p₂ p₃ : ℝ} {w x y m h : K}
  {ord : K → ℚ} {L : IntermediateField ℝ K} {u : K} {θ σ : ℚ}

namespace PoleData

variable (hd : PoleData D I ord L u θ σ w x y m)
include hd

theorem ordGe_const {c : K} (hc : c ∈ IntermediateField.adjoin ℝ ({I} : Set K)) :
    OrdGe ord c 0 := by
  by_cases h0 : c = 0
  · exact Or.inl h0
  · exact Or.inr (hd.hk c hc h0).ge

theorem ordGe_real (c : ℝ) : OrdGe ord (algebraMap ℝ K c) 0 :=
  hd.ordGe_const (IntermediateField.algebraMap_mem _ c)

theorem ord_two [CharZero K] : ord (2 : K) = 0 := hd.hk 2 (ofNat_mem _ 2) (by norm_num)

theorem ordGe_of_sq {z : K} (hz : z ≠ 0) {q : ℚ} (h : OrdGe ord (z ^ 2) q) :
    OrdGe ord z (q / 2) := by
  rcases h with h | h
  · exact absurd ((pow_eq_zero_iff two_ne_zero).mp h) hz
  · rw [hd.ho.pow hz] at h
    push_cast at h
    exact Or.inr (by linarith)

end PoleData

variable [CharZero K]

/-- `x = w'/(2w)` has order `-θ` if `w` is not a unit, and `≥ σ - θ` if it is. -/
theorem IsMixedArcState.pole_x (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h)
    (hx : x ≠ 0) (hd : PoleData D I ord L u θ σ w x y m) :
    OrdGe ord x (-θ) ∧ (ord w = 0 → OrdGe ord x (-θ + σ)) ∧ (ord w ≠ 0 → ord x = -θ) := by
  have ho := hd.ho
  have h20 : (2 : K) ≠ 0 := by norm_num
  have h2w : 2 * w ≠ 0 := mul_ne_zero h20 hs.w_ne
  have hDw0 : D w ≠ 0 := by
    rw [hs.sys.w_deriv]
    exact mul_ne_zero h2w hx
  have hDwo : ord (D w) = ord w + ord x := by
    rw [hs.sys.w_deriv, ho.mul _ _ h2w hx, ho.mul _ _ h20 hs.w_ne, hd.ord_two]
    ring
  by_cases ha : ord w = 0
  · rcases hd.pr.ordGe_deriv_unit hd.wL hs.w_ne ha with h0 | h1
    · exact absurd h0 hDw0
    have hxo : -θ + σ ≤ ord x := by linarith
    exact ⟨Or.inr (by linarith [hd.pr.sigma_pos]), fun _ => Or.inr hxo, fun h' => absurd ha h'⟩
  · have := (hd.pr.ord_deriv ho hd.hk hd.wL hs.w_ne ha).2
    have hxo : ord x = -θ := by linarith
    exact ⟨OrdGe.of_eq hxo, fun h' => absurd h' ha, fun _ => hxo⟩

/-- `m` is bounded as soon as `m' = 2y/w` has order `> -θ`. -/
theorem IsMixedArcState.pole_m (hd : PoleData D I ord L u θ σ w x y m) {q : ℚ} (hq : -θ < q)
    (hDm : OrdGe ord (D m) q) : OrdGe ord m 0 := by
  by_cases hm0 : m = 0
  · exact Or.inl hm0
  by_cases hmo : ord m = 0
  · exact Or.inr hmo.ge
  obtain ⟨hD0, hDo⟩ := hd.pr.ord_deriv hd.ho hd.hk hd.mL hm0 hmo
  rcases hDm with h0 | h1
  · exact absurd h0 hD0
  exact Or.inr (by linarith)

/-- With `m` bounded and `w` not vanishing, `Φ` has order `≥ ord w`. -/
theorem IsMixedArcState.pole_phi (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h)
    (hd : PoleData D I ord L u θ σ w x y m) (ha : ord w ≤ 0) (hm : OrdGe ord m 0) :
    OrdGe ord (D (D (fS D E x y))) (ord w) := by
  have ho := hd.ho
  rw [hs.sys.first]
  have hwi : OrdGe ord w⁻¹ 0 := Or.inr (by rw [ho.inv hs.w_ne]; linarith)
  have h2 : OrdGe ord (2 : K) 0 := OrdGe.of_eq hd.ord_two
  have t2 : OrdGe ord (2 * algebraMap ℝ K p₂ * m) 0 :=
    (ho.ge_mul (ho.ge_mul h2 (hd.ordGe_real p₂)) hm).mono (by norm_num)
  have t3 : OrdGe ord (m ^ 2 + w⁻¹ ^ 2) 0 :=
    ho.ge_add ((ho.ge_pow hm 2).mono (by norm_num)) ((ho.ge_pow hwi 2).mono (by norm_num))
  have t4 : OrdGe ord (algebraMap ℝ K p₃ * (m ^ 2 + w⁻¹ ^ 2)) 0 :=
    (ho.ge_mul (hd.ordGe_real p₃) t3).mono (by norm_num)
  have hin := ho.ge_add (ho.ge_add (hd.ordGe_real p₁) t2) t4
  exact ho.ge_sub ((ho.ge_mul (OrdGe.of_eq rfl) hin).mono (by simp))
    ((hd.ordGe_real α).mono ha)

/-- `S ∈ L`. -/
theorem IsMixedArcState.pole_S_mem (hd : PoleData D I ord L u θ σ w x y m) :
    fS D E x y ∈ L := by
  unfold fS
  exact add_mem (sub_mem (mul_mem hd.xL (hd.pr.closed _ hd.yL))
    (mul_mem hd.yL (hd.pr.closed _ hd.xL)))
    (mul_mem (add_mem (L.algebraMap_mem E) (add_mem (pow_mem hd.xL 2) (pow_mem hd.yL 2))) hd.yL)

/-- A pole of `S` of order `s` gives `S''` of exact order `s - 2θ` (if `s ≠ θ`). -/
theorem IsMixedArcState.pole_S2 (hd : PoleData D I ord L u θ σ w x y m) (hS : fS D E x y ≠ 0)
    (hs1 : ord (fS D E x y) ≠ 0) (hs2 : ord (fS D E x y) - θ ≠ 0) :
    D (D (fS D E x y)) ≠ 0 ∧ ord (D (D (fS D E x y))) = ord (fS D E x y) - 2 * θ := by
  have hSL := IsMixedArcState.pole_S_mem (E := E) hd
  obtain ⟨hD0, hDo⟩ := hd.pr.ord_deriv hd.ho hd.hk hSL hS hs1
  obtain ⟨hDD0, hDDo⟩ := hd.pr.ord_deriv hd.ho hd.hk (hd.pr.closed _ hSL) hD0 (by rw [hDo]; exact hs2)
  exact ⟨hDD0, by rw [hDDo, hDo]; ring⟩

/-- X156 §4, a pole of `w` large against `θ` (`w ~ W t^{-j}` with `j > 2` where `ω` is regular,
any pole of `w` at a simple pole of `ω`, `j > 4` at a higher pole): `y² ~ -w/4`,
`S ~ -wy/4`, `m` is bounded, and `S'' = Φ` has order `3a/2 - 2θ < a ≤ ord Φ`. -/
theorem IsMixedArcState.pole_large (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h)
    (hx : x ≠ 0) (hy : y ≠ 0) (hd : PoleData D I ord L u θ σ w x y m) (ha0 : ord w < 0)
    (ha1 : ord w < -2 * θ) (ha2 : ord w < 2 * θ) (ha3 : ord w < 4 * θ) : False := by
  have ho := hd.ho
  have h20 : (2 : K) ≠ 0 := by norm_num
  have hxo : ord x = -θ := (hs.pole_x hx hd).2.2 ha0.ne
  have hc40 : algebraMap ℝ K 4⁻¹ ≠ 0 := by simp
  have hc4 : ord (algebraMap ℝ K 4⁻¹) = 0 := hd.hk _ (IntermediateField.algebraMap_mem _ _) hc40
  -- `y² ~ -w/4`
  have hy2 : y ^ 2 = -(w * algebraMap ℝ K 4⁻¹) + (algebraMap ℝ K E - x ^ 2) := by
    linear_combination hs.sys.energy
  have hwc : w * algebraMap ℝ K 4⁻¹ ≠ 0 := mul_ne_zero hs.w_ne hc40
  have hwco : ord (-(w * algebraMap ℝ K 4⁻¹)) = ord w := by
    rw [ho.neg hwc, ho.mul _ _ hs.w_ne hc40, hc4, add_zero]
  have hrest : OrdGe ord (algebraMap ℝ K E - x ^ 2) (min 0 (-2 * θ)) :=
    ho.ge_sub ((hd.ordGe_real E).mono (min_le_left _ _))
      ((ho.ge_pow (OrdGe.of_eq hxo) 2).mono (by push_cast; linarith [min_le_right (0 : ℚ) (-2 * θ)]))
  have hy2o := (ho.add_exact (neg_ne_zero.mpr hwc) hwco hrest (lt_min ha0 ha1)).2
  rw [← hy2, ho.pow hy] at hy2o
  push_cast at hy2o
  have hyo : ord y = ord w / 2 := by linarith
  -- `S ~ -wy/4`
  have hSe : fS D E x y = -(w * algebraMap ℝ K 4⁻¹ * y) +
      (x * D y - y * D x + 2 * algebraMap ℝ K E * y) := by
    unfold fS
    linear_combination y * hs.sys.energy
  have hlead : w * algebraMap ℝ K 4⁻¹ * y ≠ 0 := mul_ne_zero hwc hy
  have hleado : ord (-(w * algebraMap ℝ K 4⁻¹ * y)) = 3 * ord w / 2 := by
    rw [ho.neg hlead, ho.mul _ _ hwc hy, ho.mul _ _ hs.w_ne hc40, hc4, hyo]
    ring
  have hDy := hd.pr.ord_deriv ho hd.hk hd.yL hy (by rw [hyo]; intro h0; linarith)
  have hDx : OrdGe ord (D x) (-θ - θ) :=
    hd.pr.ordGe_deriv ho hd.hk hs.deriv.zero hd.xL (OrdGe.of_eq hxo)
  have hrest2 : OrdGe ord (x * D y - y * D x + 2 * algebraMap ℝ K E * y)
      (min (ord w / 2 - 2 * θ) (ord w / 2)) := by
    refine ho.ge_add (ho.ge_sub ((ho.ge_mul (OrdGe.of_eq hxo) (OrdGe.of_eq hDy.2)).mono ?_)
      ((ho.ge_mul (OrdGe.of_eq hyo) hDx).mono ?_))
      ((ho.ge_mul (ho.ge_mul (OrdGe.of_eq hd.ord_two) (hd.ordGe_real E)) (OrdGe.of_eq hyo)).mono ?_)
    · rw [hyo]
      linarith [min_le_left (ord w / 2 - 2 * θ) (ord w / 2)]
    · linarith [min_le_left (ord w / 2 - 2 * θ) (ord w / 2)]
    · linarith [min_le_right (ord w / 2 - 2 * θ) (ord w / 2)]
  obtain ⟨hS0, hSo⟩ := ho.add_exact (neg_ne_zero.mpr hlead) hleado hrest2
    (lt_min (by linarith) (by linarith))
  rw [← hSe] at hS0 hSo
  -- `m` is bounded
  have hDmo : ord (D m) = -ord w / 2 := by
    rw [hs.sys.m_deriv, ho.mul _ _ (mul_ne_zero h20 hy) (inv_ne_zero hs.w_ne), ho.mul _ _ h20 hy,
      hd.ord_two, hyo, ho.inv hs.w_ne]
    ring
  have hm := IsMixedArcState.pole_m hd (q := -ord w / 2) (by linarith) (OrdGe.of_eq hDmo)
  have hΦ := hs.pole_phi hd ha0.le hm
  obtain ⟨hD0, hDo⟩ := IsMixedArcState.pole_S2 hd hS0 (by rw [hSo]; intro h0; linarith)
    (by rw [hSo]; intro h0; linarith)
  exact hΦ.false_of_exact hD0 hDo (by rw [hSo]; linarith)

/-- X156 §4 where `ω` is regular and `w → W ≠ 0` or `w ~ Wt^{-j}`, `j ≤ 2`: `m` is bounded,
`ord Φ ≥ a ≥ -2θ`, and a pole of `S` would give `ord S'' < -2θ`. -/
theorem IsMixedArcState.pole_small (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h)
    (hx : x ≠ 0) (hy : y ≠ 0) (hd : PoleData D I ord L u θ σ w x y m) (hθ : 0 < θ)
    (ha1 : -2 * θ ≤ ord w) (ha0 : ord w ≤ 0) : OrdGe ord (fS D E x y) 0 := by
  have ho := hd.ho
  have h20 : (2 : K) ≠ 0 := by norm_num
  obtain ⟨hxb, hxb0, -⟩ := hs.pole_x hx hd
  have hc4 : OrdGe ord (algebraMap ℝ K 4⁻¹) 0 := hd.ordGe_real _
  have hy2 : y ^ 2 = algebraMap ℝ K E - w * algebraMap ℝ K 4⁻¹ - x ^ 2 := by
    linear_combination hs.sys.energy
  have hm : OrdGe ord m 0 := by
    rcases eq_or_lt_of_le ha0 with ha | ha
    · have hxs := hxb0 ha
      have hsig := hd.pr.sigma_pos
      have hyb : OrdGe ord (y ^ 2) (min 0 (2 * (-θ + σ))) := by
        rw [hy2]
        exact ho.ge_sub (ho.ge_sub ((hd.ordGe_real E).mono (min_le_left _ _))
          ((ho.ge_mul (OrdGe.of_eq ha) hc4).mono (by linarith [min_le_left (0 : ℚ) (2 * (-θ + σ))])))
          ((ho.ge_pow hxs 2).mono (by push_cast; exact min_le_right _ _))
      have hyb' := hd.ordGe_of_sq hy hyb
      have hwi : OrdGe ord w⁻¹ 0 := Or.inr (by rw [ho.inv hs.w_ne, ha]; simp)
      refine IsMixedArcState.pole_m hd (q := min 0 (2 * (-θ + σ)) / 2) ?_ ?_
      · rcases min_cases (0 : ℚ) (2 * (-θ + σ)) with ⟨h1, -⟩ | ⟨h1, -⟩ <;> rw [h1] <;> linarith
      · rw [hs.sys.m_deriv]
        exact (ho.ge_mul (ho.ge_mul (OrdGe.of_eq hd.ord_two) hyb') hwi).mono (by simp)
    · have hyb : OrdGe ord (y ^ 2) (-2 * θ) := by
        rw [hy2]
        exact ho.ge_sub (ho.ge_sub ((hd.ordGe_real E).mono (by linarith))
          ((ho.ge_mul (OrdGe.of_eq rfl) hc4).mono (by linarith)))
          ((ho.ge_pow hxb 2).mono (by push_cast; linarith))
      have hyb' := hd.ordGe_of_sq hy hyb
      refine IsMixedArcState.pole_m hd (q := -2 * θ / 2 - ord w) (by linarith) ?_
      rw [hs.sys.m_deriv]
      exact (ho.ge_mul (ho.ge_mul (OrdGe.of_eq hd.ord_two) hyb')
        (OrdGe.of_eq (ho.inv hs.w_ne))).mono (by linarith)
  have hΦ := hs.pole_phi hd ha0 hm
  by_contra hS
  have hS0 : fS D E x y ≠ 0 := fun h0 => hS (Or.inl h0)
  have hSo : ord (fS D E x y) < 0 := by
    by_contra h'
    exact hS (Or.inr (not_lt.mp h'))
  obtain ⟨hD0, hDo⟩ := IsMixedArcState.pole_S2 hd hS0 hSo.ne (by intro h0; linarith)
  exact hΦ.false_of_exact hD0 hDo (by linarith)

/-- X156 §4 at a pole of `ω` (or a simple pole) where `w` is bounded: `x, y` and their
derivatives are bounded. -/
theorem IsMixedArcState.pole_direct (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h)
    (hx : x ≠ 0) (hy : y ≠ 0) (hd : PoleData D I ord L u θ σ w x y m) (hθ : θ ≤ 0)
    (ha : 0 ≤ ord w) : OrdGe ord (fS D E x y) 0 := by
  have ho := hd.ho
  have hx0 : OrdGe ord x 0 := (hs.pole_x hx hd).1.mono (by linarith)
  have hy2 : y ^ 2 = algebraMap ℝ K E - w * algebraMap ℝ K 4⁻¹ - x ^ 2 := by
    linear_combination hs.sys.energy
  have hyb : OrdGe ord (y ^ 2) 0 := by
    rw [hy2]
    exact ho.ge_sub (ho.ge_sub (hd.ordGe_real E)
      ((ho.ge_mul (OrdGe.of_eq rfl) (hd.ordGe_real _)).mono (by linarith)))
      ((ho.ge_pow hx0 2).mono (by simp))
  have hy0 : OrdGe ord y 0 := (hd.ordGe_of_sq hy hyb).mono (by simp)
  have hDx : OrdGe ord (D x) 0 :=
    (hd.pr.ordGe_deriv ho hd.hk hs.deriv.zero hd.xL hx0).mono (by linarith)
  have hDy : OrdGe ord (D y) 0 :=
    (hd.pr.ordGe_deriv ho hd.hk hs.deriv.zero hd.yL hy0).mono (by linarith)
  have hr0 : OrdGe ord (algebraMap ℝ K E + (x ^ 2 + y ^ 2)) 0 :=
    ho.ge_add (hd.ordGe_real E) (ho.ge_add ((ho.ge_pow hx0 2).mono (by simp))
      ((ho.ge_pow hy0 2).mono (by simp)))
  unfold fS
  exact ho.ge_add (ho.ge_sub ((ho.ge_mul hx0 hDy).mono (by simp))
    ((ho.ge_mul hy0 hDx).mono (by simp))) ((ho.ge_mul hr0 hy0).mono (by simp))

/-- X156 §4 where `ω` is regular and `w` vanishes, `w ~ W t^j`, `j > 0` (third bullet of
"Holomorphic points of the time differential"): `x ~ j/(2t)`, `y ~ εix`, `m ~ -εiν`; for
`j ≤ 2` the bounds on `Φ`, and for `j > 2` the chain `h ~ εi(j-1)/t`, `S ~ εiE(j-1)/t`,
`G ~ E(j-1)²/t²`, `T ~ Ej(j-1)ν/t²` against the second row.

Open. In orders (`u ~ (Dτ/τ)/σ`): `ord(y - εix) = θ` since `(y - εix)(y + εix) = r ~ E`,
`ord(m + εiν) ≥ 2θ - a`, `Φ ≥ min(0, 2θ - a)`; for `a > 2θ`: `h ~ εi(a - θ)u`,
`S ~ Eεi(a - θ)u`, `G ~ E(a - θ)²u²`, `T ~ Ea(a - θ)u²ν`, so `ord T' = -a - 3θ < 2θ - a`, the
bound from the second row. Needs leading coefficients (`ε = ±1`), beyond `IsPowerRule`'s
orders: the power rule's `D f ~ (ord f) u f` gives them. -/
theorem IsMixedArcState.pole_zero_w
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hd : PoleData D I ord L u θ σ w x y m) (hθ : 0 < θ)
    (ha : 0 < ord w) : OrdGe ord (fS D E x y) 0 := sorry

/-- X156 §4 at a higher pole of `ω` where `w` has a pole of order `-a ≤ -4θ` (`j ≤ 4` in X156's
`v`-units; larger `j` is `pole_large`): (16) `Ξ/w ~ -3j/(8v)`, `m` bounded, `j > 2`, and (17)
forces `j = 10/9`.

Open. Needs X156 (3) (the cubic Taylor identity for `Ξ`) and the leading coefficients in (16),
(17). -/
theorem IsMixedArcState.pole_higher
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hd : PoleData D I ord L u θ σ w x y m) (hθ : θ < 0)
    (ha3 : 4 * θ ≤ ord w) (ha : ord w < 0) : OrdGe ord (fS D E x y) 0 := sorry

/-- X156 §4 at one place: `S` has no pole. -/
theorem IsMixedArcState.ordGe_S_of_powerRule
    (hs : IsMixedArcState D E g lam Cc α β p₀ p₁ p₂ p₃ w x y m h) (hC : IsComplexConstants D I)
    (hE : 0 < E) (hx : x ≠ 0) (hy : y ≠ 0) (hr : x ^ 2 + y ^ 2 ≠ 0)
    (hp : ¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)) (hd : PoleData D I ord L u θ σ w x y m) :
    OrdGe ord (fS D E x y) 0 := by
  rcases lt_or_ge 0 θ with hθ | hθ
  · rcases lt_or_ge 0 (ord w) with ha | ha
    · exact hs.pole_zero_w hC hE hx hy hr hp hd hθ ha
    · rcases lt_or_ge (ord w) (-2 * θ) with ha1 | ha1
      · exact (hs.pole_large hx hy hd (by linarith) ha1 (by linarith) (by linarith)).elim
      · exact hs.pole_small hx hy hd hθ ha1 ha
  · rcases le_or_gt 0 (ord w) with ha | ha
    · exact hs.pole_direct hx hy hd hθ ha
    · rcases lt_or_ge (ord w) (4 * θ) with ha3 | ha3
      · exact (hs.pole_large hx hy hd ha (by linarith) (by linarith) ha3).elim
      · exact hs.pole_higher hC hE hx hy hr hp hd (by linarith) ha3 ha

end QS.PeriodicMoment
