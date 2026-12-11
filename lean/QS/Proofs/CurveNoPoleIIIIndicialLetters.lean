module

public import QS.Proofs.CurveNoPoleIIIIndicial
public import QS.Lib.CertTwistedLetters
import QS.Proofs.Places
import Mathlib.Tactic

/-! Interpret each regular expression as the indicated chart letter multiplied
by its normalizing power of p. -/

public section
namespace QS.CurveNoPoleIIIProof.RegularExpr
open TStar TStar.TypeIIJets HahnSeries LaurentSeries Cert.Place
noncomputable section
variable {k : Constants ℂ} (g : RamifiedChart k)

abbrev embed (u : RegularExpr) := ofPowerSeries ℤ ℂ (u.series g)

private theorem rat_embed (r : ℚ) : embed g (rat r) = (r : L) := by
  change ofPowerSeries ℤ ℂ (PowerSeries.C (r : ℂ)) = _
  rw [ofPowerSeries_C,map_ratCast]

private theorem embed_add (u v : RegularExpr) : embed g (u.add v) = embed g u+embed g v := map_add _ _ _
private theorem embed_mul (u v : RegularExpr) : embed g (u.mul v) = embed g u*embed g v := map_mul _ _ _
private theorem embed_sub (u v : RegularExpr) : embed g (u.sub v) = embed g u-embed g v := by
  rw [sub,embed_add,embed_mul,rat_embed]; norm_num; ring
private theorem embed_half (u : RegularExpr) : embed g u.half = embed g u/2 := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  rw [half,embed_mul,rat_embed]; push_cast; ring
private theorem embed_pow (u : RegularExpr) (j : ℕ) : embed g (u.pow j) = (embed g u)^j := by
  unfold embed; rw [series_pow,map_pow]
private theorem embed_param : embed g parameter = p^g.n := by simp [embed,series,p]
private theorem embed_prof (i : Fin 14) : embed g (profile i) = C (profiles k i) := ofPowerSeries_C _
private theorem embed_input (i : Fin 3) : embed g (input i) = (p^g.n)*g.φ (coordinates k i) := g.scaled i

@[expose] def Represents (u : RegularExpr) (w : ℤ) (f : ChartRing) : Prop :=
  embed g u = (p^g.n)^w*g.φ f

private theorem diff_rep (m : ℕ) (u : RegularExpr) (f : ChartRing) (hu : Represents g u m f) :
    Represents g (diff m u) (↑m+1) (D k f) := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let P := p^g.n
  have hg : embed g speed = g.V*derivative ℂ P := by
    rw [g.speed,speed,embed_mul,rat_embed]
    change ((-1/2 : ℚ) : L)*ofPowerSeries ℤ ℂ (g.A 1) = _
    push_cast; ring
  rw [Represents,diff,embed_mul,hg,embed_sub,embed_mul,rat_embed,g.germ.2.1,← mul_assoc]
  change _ = P^((m : ℤ)+1)*g.V*derivative ℂ (g.φ f)
  rw [show P^((m : ℤ)+1)*g.V*derivative ℂ (g.φ f) = _ from parameter_derivative g.n g.hn g.V (m : ℤ) (g.φ f)]
  change g.V*derivative ℂ P*(_ - _ * _) = g.V*derivative ℂ P*(_ - _ * _)
  congr 1
  change ofPowerSeries ℤ ℂ (eulerN g.n (series g u)) - _ * embed g u = _
  simp only [eulerN,map_mul,ofPowerSeries_C,ofPowerSeries_X,← derivative_ofPowerSeries]
  change C (g.n : ℂ)⁻¹ * (p*derivative ℂ (embed g u)) - _ * embed g u = _
  rw [show embed g u = P^(m : ℤ)*g.φ f from hu]
  push_cast
  rfl

private theorem coordinates_rep :
    Represents g c 1 (coord .c) ∧ Represents g b 1 (coord .d) ∧
    Represents g a 1 (coord .a) ∧ Represents g sigma 1 (TStar.sigma k) := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let P := p^g.n
  have E : g.φ (xMean k) - g.φ (ell k)/2 = g.φ (coord .c)+g.φ (coord .d) := by
    rw [xMean,ell_eq,map_add,map_add,map_mul,map_mul,map_mul,map_ofNat,map_sub,map_sub,
      g.φ.commutes,g.φ.commutes,constValue,constValue,map_div₀,map_ofNat]
    ring
  have hx : g.φ (xMean k) = g.φ (coord .a) + (C k.dl/2)*g.φ (coord .t) := by
    rw [xMean,map_add,map_mul,g.φ.commutes,constValue,map_div₀,map_ofNat]
  have h0 : embed g (input 0) = P*g.φ (xMean k) := g.scaled 0
  have h1 : embed g (input 1) = P*g.φ (ell k) := g.scaled 1
  have h2 : embed g (input 2) = P*(g.φ (coord .c)-g.φ (coord .d)) := by
    rw [← map_sub]; exact g.scaled 2
  have hδ : embed g (profile 0) = C k.dl := embed_prof g 0
  simp only [Represents,c,b,a,sigma,embed_half,embed_sub,embed_add,embed_mul,embed_pow,
    embed_param,rat_embed,h0,h1,h2,hδ,zpow_one]
  refine ⟨?_,?_,?_,?_⟩
  · linear_combination P*E/2
  · linear_combination P*E/2
  · rw [hx,g.t_eq]; dsimp [P]; ring
  · rw [TStar.sigma,map_add,map_mul,map_mul,map_ofNat,map_sub,g.φ.commutes,constValue,g.t_eq]
    push_cast; dsimp [P]; ring

private theorem twist_rep (side : Bool) (j : ℕ) :
    Represents g (twist side j) (↑j+1) (if side then twistC k j else twistD k j) := by
  let P := p^g.n
  have Pn : P ≠ 0 := pow_ne_zero _ p_ne_zero
  obtain ⟨hc,hb,-,hs⟩ := coordinates_rep g
  induction j with
  | zero => cases side <;> first | exact hc | exact hb
  | succ j ih =>
    have der := diff_rep g (j+1) (twist side j) _ (by simpa only [Nat.cast_add,Nat.cast_one] using ih)
    change embed g sigma = P^(1 : ℤ)*g.φ (TStar.sigma k) at hs
    rw [zpow_one] at hs
    cases side <;> simp only [Bool.false_eq_true,↓reduceIte,Represents] at ih der ⊢
    · rw [twist,ite_eq_right (by decide : ¬false = true),embed_add,embed_mul,hs,ih,der,twistD,map_add,map_mul]
      simp only [P,Nat.cast_succ,zpow_add₀ (pow_ne_zero g.n p_ne_zero),zpow_one]
      ring
    · rw [twist,ite_eq_left rfl,embed_sub,embed_mul,hs,ih,der,twistC,map_sub,map_mul]
      simp only [P,Nat.cast_succ,zpow_add₀ (pow_ne_zero g.n p_ne_zero),zpow_one]
      ring

-- Reducing the 38 concrete letter indices also unfolds the six nested twist recurrences.
set_option maxHeartbeats 1600000 in
theorem letter_rep (j : ℕ) (hj : j < 38) (hu : j < 4 ∨ 10 ≤ j) :
    Represents g (letter j) (weight j) (clearingLetters k true j) := by
  let P := p^g.n
  have Pn : P ≠ 0 := pow_ne_zero _ p_ne_zero
  obtain ⟨hc,hb,ha,-⟩ := coordinates_rep g
  rcases hu with h|h
  · interval_cases j
    · change embed g (rat 1) = P^(-2 : ℤ)*g.φ (coord .t)
      rw [rat_embed,g.t_eq]; change (↑(1 : ℚ) : L) = P^(-2 : ℤ)*P^2; norm_num [Pn]
    · exact hc
    · exact hb
    · exact ha
  by_cases hp : j < 24
  · have h' (i : Fin 14) : Represents g (profile i) 0 (algebraMap ℂ ChartRing (profiles k i)) := by
      rw [Represents,zpow_zero,one_mul,g.φ.commutes,constValue,embed_prof]
    interval_cases j <;> apply h'
  by_cases ht : j = 24
  · subst j
    change embed g ((rat (-1)).mul (input 1)) = P^(-1 : ℤ)*g.φ (D k (coord .t))
    rw [embed_mul,rat_embed,embed_input]
    change _ * (P*g.φ (ell k)) = _
    have he : g.φ (D k (coord .t)) = -(P^2*g.φ (ell k)) := by
      rw [← g.t_eq,← map_mul,← map_neg]
      apply congrArg g.φ
      rw [ell]; linear_combination -(D k (coord .t))*coord_t_mul_curv
    rw [he,zpow_neg_one]; norm_num; field_simp
  by_cases ha' : j = 25
  · subst j; exact diff_rep g 1 a _ ha
  have htw (i : ℕ) : let side := i%2==0
      Represents g (twist side (i/2+1)) (↑(i/2+1 : ℕ)+1)
        (if side then twistC k (i/2+1) else twistD k (i/2+1)) := twist_rep g _ _
  have hj26 : 26 ≤ j := by omega
  interval_cases j
  · exact htw 0
  · exact htw 1
  · exact htw 2
  · exact htw 3
  · exact htw 4
  · exact htw 5
  · exact htw 6
  · exact htw 7
  · exact htw 8
  · exact htw 9
  · exact htw 10
  · exact htw 11

end
end QS.CurveNoPoleIIIProof.RegularExpr
