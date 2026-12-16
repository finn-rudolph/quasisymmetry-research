module

public import QS.Lib.IndependentClockExpansionEnd
public import Mathlib.RingTheory.PowerSeries.Order
import Mathlib.Tactic.Linarith

/-! Exact orders in the output chart. It suffices to compare powers
of an element and of the normalized parameter inside the valuation
ring. This also applies after the tilt substitution. -/

@[expose] public section

namespace QS.ClockExclusion

open ActiveClock MomentField PowerSeries

noncomputable section

namespace Expansion

variable {K : Type} [Field K] {o : K → ℚ}

theorem order_rigid (v : IsOrder o) (w : Disk v → ℚ)
    (hn : ∀ a, 0 ≤ w a)
    (hm : ∀ a b, a ≠ 0 → b ≠ 0 → w (a*b) = w a + w b)
    (z : Disk v) (hz : (z:K) ≠ 0) (ho : o z = 1)
    (x : Disk v) (hx : (x:K) ≠ 0) :
    w x = o x * w z := by
  have hw (a : Disk v) (ha : (a:K) ≠ 0) (n : ℕ) : w (a^n) = n*w a := by
    have ha' : a ≠ 0 := fun h => ha (congrArg Subtype.val h)
    induction n with
    | zero =>
      have h := hm 1 1 one_ne_zero one_ne_zero
      rw [mul_one] at h
      rw [pow_zero,Nat.cast_zero,zero_mul]
      linarith
    | succ n ih =>
      rw [pow_succ,hm _ _ (pow_ne_zero _ ha') ha',ih,Nat.cast_succ,add_mul,one_mul]
  have hle (a b : Disk v) (ha : (a:K) ≠ 0) (hb : (b:K) ≠ 0)
      (h : o a ≤ o b) : w a ≤ w b := by
    let d : Disk v := ⟨(b:K)/a,v.mem_valuationSubring.mpr
      (.inr (by rw [v.div hb ha]; exact sub_nonneg.mpr h))⟩
    have hd : d ≠ 0 := fun e => div_ne_zero hb ha (congrArg Subtype.val e)
    rw [← show d*a = b from Subtype.ext (div_mul_cancel₀ _ ha),
      hm _ _ hd (fun e => ha (congrArg Subtype.val e))]
    exact le_add_of_nonneg_left (hn _)
  let m := (o x).den
  let l := (o x).num.toNat
  have hm' : (m:ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (o x).den_ne_zero
  have he : (m:ℚ)*o x = l := by
    have h : (m:ℚ)*o x = (o x).num := by
      rw [mul_comm]
      exact ((div_eq_iff hm').mp (Rat.num_div_den (o x))).symm
    have hp : (0:ℚ) ≤ (o x).num := h ▸
      mul_nonneg (Nat.cast_nonneg _) ((v.mem_valuationSubring.mp x.2).resolve_left hx)
    have hq : (0:ℤ) ≤ (o x).num := by exact_mod_cast hp
    rw [h,← Int.cast_natCast (R := ℚ) l,Int.toNat_of_nonneg hq]
  have he' : o ((x^m : Disk v):K) = o ((z^l : Disk v):K) := by
    change o ((x:K)^m) = o ((z:K)^l)
    rw [v.pow hx,v.pow hz,ho,mul_one,he]
  have heq := le_antisymm (hle (x^m) (z^l) (pow_ne_zero m hx) (pow_ne_zero l hz) he'.le)
    (hle (z^l) (x^m) (pow_ne_zero l hz) (pow_ne_zero m hx) he'.ge)
  rw [hw _ hx,hw _ hz] at heq
  apply mul_left_cancel₀ hm'
  rw [← mul_assoc,he,heq]

end Expansion

namespace Site.Fibre.Watch

variable {u : Site} {f : u.Fibre} {p : f.Watch} {M : Type} [Field M] (a : p.Pair M)

theorem Pair.clock_order (x : u.Res) (hx : x ≠ 0) :
    ((a.ψ x).order:ℚ) = p.o x*a.b := by
  let w := fun y : Disk p.ho => ((a.ψ y).order : ℚ)
  have hn (y : Disk p.ho) : 0 ≤ w y := by
    obtain ⟨z,hz⟩ := Special.of_bound p.ho (p.ho.mem_valuationSubring.mp y.2)
    obtain ⟨r,hr,_⟩ := a.regular _ _ hz
    unfold w
    rw [hr]
    suffices h : 0 ≤ (HahnSeries.ofPowerSeries ℤ M r).order by exact_mod_cast h
    by_contra! h
    have hc : HahnSeries.ofPowerSeries ℤ M r = 0 := by
      apply HahnSeries.coeff_order_eq_zero.mp
      rw [PowerSeries.coeff_coe,ite_eq_left h]
    rw [hc,HahnSeries.order_zero] at h
    exact (lt_irrefl _ h)
  have hm (y z : Disk p.ho) (hy : y ≠ 0) (hz : z ≠ 0) : w (y*z) = w y+w z := by
    change ((a.ψ ((y:u.Res)*z)).order:ℚ) = _
    rw [map_mul,HahnSeries.order_mul
      ((map_ne_zero_iff a.ψ a.ψ.injective).mpr fun h => hy (Subtype.ext h))
      ((map_ne_zero_iff a.ψ a.ψ.injective).mpr fun h => hz (Subtype.ext h)),Int.cast_add]
  let t : Disk p.ho :=
    ⟨f.t,p.ho.mem_valuationSubring.mpr (.inr (by rw [p.law.time]; exact zero_le_one))⟩
  have ht : w t = a.b := by
    change ((a.ψ f.t).order:ℚ) = _
    rw [a.clock,HahnSeries.order_single one_ne_zero,Int.cast_natCast]
  have hw (y : u.Res) (hy : y ≠ 0) (ho : 0 ≤ p.o y) :
      ((a.ψ y).order:ℚ) = p.o y*a.b := by
    rw [← ht]
    exact Expansion.order_rigid p.ho w hn hm t f.t_ne p.law.time
      ⟨y,p.ho.mem_valuationSubring.mpr (.inr ho)⟩ hy
  rcases le_total 0 (p.o x) with h|h
  · exact hw _ hx h
  have hi := hw _ (inv_ne_zero hx) (by rw [p.ho.inv hx]; exact neg_nonneg.mpr h)
  rw [p.ho.inv hx] at hi
  have h₀ := HahnSeries.order_mul ((map_ne_zero_iff a.ψ a.ψ.injective).mpr hx)
    ((map_ne_zero_iff a.ψ a.ψ.injective).mpr (inv_ne_zero hx))
  rw [← map_mul,mul_inv_cancel₀ hx,map_one,HahnSeries.order_one] at h₀
  have hc := congrArg (Int.cast (R := ℚ)) h₀
  rw [Int.cast_zero,Int.cast_add,hi,neg_mul] at hc
  linarith

variable {a} (c : Chart a)

theorem Chart.curvature_order (x : u.Loc) (hx : x ≠ 0) :
    ((c.φ x).order.toNat:ℚ) = u.o (u.germ x)*a.e := by
  let w := fun y : u.Loc => ((c.φ y).order.toNat:ℚ)
  have hn (y : u.Loc) : 0 ≤ w y := Nat.cast_nonneg _
  have hm (y z : u.Loc) (hy : y ≠ 0) (hz : z ≠ 0) : w (y*z) = w y+w z := by
    unfold w
    rw [map_mul,order_mul,ENat.toNat_add
      (order_eq_top.not.mpr ((map_ne_zero_iff c.φ c.injective).mpr hy))
      (order_eq_top.not.mpr ((map_ne_zero_iff c.φ c.injective).mpr hz)),Nat.cast_add]
  have ht : w (Fibre.param u) = a.e := by
    have h : (c.φ f.tick).order = 0 := by
      apply order_zero_of_isUnit
      exact isUnit_iff_exists_inv.mpr ⟨c.φ f.back,by rw [← map_mul,f.tick_back,map_one]⟩
    unfold w
    rw [c.param,← c.tick,order_mul,h,zero_add,order_X_pow,ENat.toNat_natCast]
  rw [← ht]
  exact Expansion.order_rigid u.restricted w hn hm (Fibre.param u)
    (fun e => inv_ne_zero u.kn (congrArg Subtype.val e))
    (by change u.o (u.k⁻¹) = _; rw [u.ho.inv u.kn,u.ok,neg_neg]) x
    (fun e => hx (Subtype.ext e))

end Site.Fibre.Watch
end
end QS.ClockExclusion
