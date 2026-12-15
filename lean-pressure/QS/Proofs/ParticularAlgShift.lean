module

public import QS.Proofs.ParticularAlgScaled
import Mathlib.Tactic.Ring

/-! Scaled arclength differentiation and the linearized Riccati equation. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open HahnSeries LaurentSeries Pressure TrivSqZeroExt

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {K : IntermediateField ℂ F}
  {d : PressureData} {s : ℝ} {w : Frame d s F} {n : ℕ} {r : ℤ}
  {f : Germ} {a : DualNumber F}

def pair (x y : F) : DualNumber F := ⟨x,y⟩

omit [Field F] [Algebra ℂ F] in
theorem fst_pair (x y : F) : (pair x y).fst = x := rfl
omit [Field F] [Algebra ℂ F] in
theorem snd_pair (x y : F) : (pair x y).snd = y := rfl

def factor (L : Derivation ℂ F F) (r : ℤ) (n : ℕ) (a : DualNumber F) : DualNumber F :=
  pair ((n:F) * a.fst) (-shift L (r-n) a.snd)

def jetD (L : Derivation ℂ F F) (r : ℤ) (v : F) (n : ℕ) (a : DualNumber F) : DualNumber F :=
  pair 1 v * factor L r n a

omit [Algebra ℂ F] in
theorem mon_coeff (i j : ℤ) (g : F⸨X⸩) : (mon F j * g).coeff i = g.coeff (i-j) := by
  conv_lhs => rw [← sub_add_cancel i j]
  rw [mon, coeff_single_mul_add, one_mul]

theorem Tangent.euler {g : F⸨X⸩} {L : Derivation ℂ F F}
    (hl : ∀ a ∈ K, L a = 0) (h : Tangent K r (mon F n * g) a) :
    Tangent K r (mon F n * -delta L g) (factor L r n a) := by
  have he (i : ℤ) : (mon F n * -delta L g).coeff i = -shift L (i-n) ((mon F n * g).coeff i) := by
    rw [mon_coeff, mon_coeff, coeff_neg, coeff_delta, shift]
  refine ⟨h.pos, ?_, ?_, ?_, ?_⟩
  · intro i hi
    rw [he, h.reg i hi]
    simp [shift]
  · intro i hi
    rw [he, shift, hl _ (h.known _ hi), add_zero]
    exact neg_mem (mul_mem (intCast_mem _ _) (h.known _ hi))
  · rw [he, shift, hl _ (h.known _ h.pos), h.base, factor, fst_pair, zero_sub, Int.cast_neg,
      Int.cast_natCast, neg_mul, add_zero, neg_neg]
  · rw [he, factor, snd_pair, shift, shift]
    have hh := hl _ h.linear
    rw [map_sub, sub_eq_zero] at hh
    rw [hh]
    convert neg_mem (mul_mem (intCast_mem K (r-(n:ℤ))) h.linear) using 1
    ring

structure Earlier (w : Frame d s F) (K : IntermediateField ℂ F) (r : ℤ) : Prop where
  pos : 0 < r
  horizontal : ∀ a ∈ K, w.L a = 0
  known : ∀ i, i < r → Slots K w.X w.V w.U i

namespace Earlier

variable (h : Earlier w K r)
include h

theorem speed : Tangent K r w.V ⟨1,w.V.coeff r⟩ :=
  ⟨h.pos, w.regular.2.1, fun i hi => (h.known i hi).2.1, w.center.2.1, by simp⟩

theorem x : Scaled w K r 1 (taylorAt d.x s) ⟨0,w.X.coeff r⟩ := by
  refine ⟨.x, ?_⟩
  rw [w.x, ← mul_assoc, mon, mon, single_mul_single, Nat.cast_one, add_neg_cancel, one_mul,
    single_zero_one, one_mul]
  exact ⟨h.pos, w.regular.1, fun i hi => (h.known i hi).1, w.center.1, by simp⟩

theorem p : Scaled w K r 1 (taylorAt d.pD s) ⟨1,w.X.coeff r+w.V.coeff r⟩ := by
  refine ⟨.p, ?_⟩
  rw [w.p, ← mul_assoc, mon, mon, single_mul_single, Nat.cast_one, add_neg_cancel, one_mul,
    single_zero_one, one_mul]
  have hx : Tangent K r w.X ⟨0,w.X.coeff r⟩ :=
    ⟨h.pos, w.regular.1, fun i hi => (h.known i hi).1, w.center.1, by simp⟩
  have he := hx.add h.speed
  change Tangent _ _ _ (pair 0 (w.X.coeff r) + pair 1 (w.V.coeff r)) at he
  rw [show (pair 0 (w.X.coeff r) + pair 1 (w.V.coeff r)) =
    pair 1 (w.X.coeff r+w.V.coeff r) by apply TrivSqZeroExt.ext <;> simp only [fst_add, snd_add, fst_pair, snd_pair, zero_add]] at he
  exact he

theorem T : Scaled w K r 1 (taylorAt d.Yc s) ⟨0,w.U.coeff r⟩ := by
  refine ⟨.T, ?_⟩
  rw [w.T, ← mul_assoc, mon, mon, single_mul_single, Nat.cast_one, add_neg_cancel, one_mul,
    single_zero_one, one_mul]
  exact ⟨h.pos, w.regular.2.2, fun i hi => (h.known i hi).2.2, w.center.2.2, by simp⟩

theorem k : Scaled w K r 1 (taylorAt d.k s) ⟨algebraMap ℂ F w.κ,0⟩ := by
  refine ⟨.k, ?_⟩
  rw [w.k, ← mul_assoc, mon, mon, single_mul_single, Nat.cast_one, add_neg_cancel, one_mul,
    single_zero_one, one_mul]
  exact .scalar h.pos _

theorem ik : Scaled w K r 0 (taylorAt d.k s)⁻¹ 0 := by
  refine ⟨.ik, ?_⟩
  rw [w.ik, mon, Nat.cast_zero, single_zero_one, one_mul]
  exact (Tangent.scalar h.pos _).raise (by decide : (0:ℤ) < 1)

theorem D (hf : Scaled w K r n f a) :
    Scaled w K r (n+1) (derivative ℂ f) (jetD w.L r (w.V.coeff r) n a) := by
  obtain ⟨ha,ht⟩ := hf
  have t := h.speed.mul (ht.euler h.horizontal)
  refine ⟨ha.deriv, ?_⟩
  have eq : mon F ((n+1:ℕ):ℤ) = mon F n * mon F 1 := by
    rw [mon, mon, mon, single_mul_single, Nat.cast_add, Nat.cast_one, one_mul]
  rw [eq, mul_assoc]
  change Tangent _ _ (mon F n * (mon F 1 * w.φ (dStep ⟨f,ha⟩))) _
  rw [w.D, neg_mul, ← mul_neg, mul_left_comm]
  exact t

theorem X_rate (hd : derivative ℂ (taylorAt d.x s) = (taylorAt d.x s)^2 +
      Tilt.W (taylorAt d.k s) (frequency d) (taylorAt d.Yc s)) :
    shift w.L (r-1) (w.X.coeff r) ∈ K := by
  have hn : Scaled w K r 0 (frequency d) ⟨algebraMap ℂ F (d.profiles.n:ℂ),0⟩ :=
    .scalar h.pos _
  have ht := Scaled.int (w := w) (K := K) h.pos 2
  rw [Int.cast_ofNat, Int.cast_ofNat] at ht
  have hw : Scaled w K r 2 (Tilt.W (taylorAt d.k s) (frequency d) (taylorAt d.Yc s)) 0 := by
    have a₁ := ((h.ik.pow 4).neg.mul (hn.pow 2)).raise (m := 2) (by decide)
    have a₂ := (((ht.mul (h.ik.pow 2)).mul hn).mul h.T).raise (m := 2) (by decide)
    have a₃ := (hn.pow 2).raise (m := 2) (by decide)
    have hz := (a₁.add a₂).add a₃
    rw [zero_add, zero_add] at hz
    exact hz
  have ha := ((h.D h.x).sub ((h.x.pow 2).add hw)).vanishes (sub_eq_zero.mpr hd)
  change (jetD w.L r (w.V.coeff r) 1 (pair 0 (w.X.coeff r)) -
    ((pair 0 (w.X.coeff r))^2 + 0)).snd ∈ K at ha
  simpa only [jetD, factor, fst_pair, snd_pair, snd_sub, snd_add, snd_zero, pow_two, DualNumber.snd_mul,
    one_mul, mul_zero, zero_mul, add_zero, sub_zero, neg_mem_iff,
    Nat.cast_one] using ha

end Earlier

end

end QS.ParticularAlg.Fast
