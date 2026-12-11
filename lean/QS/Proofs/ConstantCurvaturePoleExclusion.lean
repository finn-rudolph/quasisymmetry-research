module

public import QS.Lib.ConstantCurvatureBoundaryJets
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! The six possible relative orders, with the small quadrupole allowed a zero
boundary coefficient at weight -1. -/
public section
namespace QS.TStar.FixedCurvature.Pole.Boundary
open ChartCalc LaurentBoundary HahnSeries
noncomputable section
variable {g : Germ} {left : Bool} (b : Boundary g left)

private theorem mid_cone (h₁ : b.n < b.m) (h₂ : b.m < -b.n) : Test.middle.cone.Contains b.n b.m :=
  ⟨b.m-b.n,-b.n-b.m,2,by omega,by omega,by decide,by dsimp [Test.cone]; ring,by dsimp [Test.cone]; ring⟩

private theorem upper_cone (h₁ : 2*b.n < b.m) (h₂ : b.m < b.n) : Test.upper.cone.Contains b.n b.m :=
  ⟨b.m-2*b.n,b.n-b.m,1,by omega,by omega,by decide,by dsimp [Test.cone]; ring,by dsimp [Test.cone]; ring⟩

private theorem huge_cone (hm : b.m < 2*b.n) : Test.huge.cone.Contains b.n b.m :=
  ⟨-b.n,2*b.n-b.m,1,neg_pos.mpr b.neg,by omega,by decide,by dsimp [Test.cone]; ring,by dsimp [Test.cone]; ring⟩

private theorem ray_cone (q : ℤ) (hm : b.m = q*b.n) :
    (⟨⟨1,q⟩,⟨1,q⟩⟩ : Cone).Contains b.n b.m :=
  ⟨-b.n,-b.n,2,neg_pos.mpr b.neg,neg_pos.mpr b.neg,by decide,by dsimp; ring,by dsimp; rw [hm]; ring⟩

private theorem slope_eq (q : ℤ) (hm : b.m = q*b.n) : b.p = q := by
  have hn : (b.n : ℚ) ≠ 0 := by exact_mod_cast b.neg.ne
  simp [p,hm,hn]

private theorem open_face (h : g.Solves) (s : Test) (hc : s.cone.Contains b.n b.m)
    (hp : s.partialJets = false) (hsl : s.slope = .var 0) (ha : s.amp = .var 17)
    (ck : ∀ t : Test, t.check left = true) : (s.expected left).value b.args = 0 := by
  apply b.expectation h s hc (by simp [hp]) _ _ (ck s)
  · simp [hsl,args,Expr.value]
  · simp [ha,args,Expr.value]

private theorem middle_impossible (h : g.Solves) (hn : b.n < b.m) (hm : b.m < -b.n)
    (hA : b.A ≠ 0) (ck : ∀ t : Test, t.check left = true) : False := by
  have hz := b.open_face h .middle (b.mid_cone hn hm) rfl rfl rfl ck
  have hnq : (b.n:ℚ) < 0 := by exact_mod_cast b.neg
  have h₁ : b.p < 1 := (div_lt_iff_of_neg hnq).mpr (by simpa using (show (b.n:ℚ) < b.m by exact_mod_cast hn))
  have h₂ : -1 < b.p := (lt_div_iff_of_neg hnq).mpr (by simpa using (show (b.m:ℚ) < -b.n by exact_mod_cast hm))
  have hp₁ : (b.p : ℂ)-1 ≠ 0 := by exact_mod_cast (show b.p-1 ≠ 0 by linarith)
  have hp₂ : 2*(b.p : ℂ)+3 ≠ 0 := by exact_mod_cast (show 2*b.p+3 ≠ 0 by linarith)
  simpa [Test.expected,Test.amp,Test.slope,Expr.value,sub,args,hA,hp₁,hp₂,h.dt,← sub_eq_add_neg] using hz

private theorem upper_impossible (h : g.Solves) (hm : 2*b.n < b.m) (hn : b.m < b.n)
    (hA : b.A ≠ 0) (ck : ∀ t : Test, t.check left = true) : False := by
  have hz := b.open_face h .upper (b.upper_cone hm hn) rfl rfl rfl ck
  have hnq : (b.n:ℚ) < 0 := by exact_mod_cast b.neg
  have hp : 1 < b.p := (lt_div_iff_of_neg hnq).mpr (by simpa using (show (b.m:ℚ)<b.n by exact_mod_cast hn))
  have hp₁ : (b.p : ℂ)-1 ≠ 0 := by exact_mod_cast (show b.p-1 ≠ 0 by linarith)
  have hp₂ : 4*(b.p : ℂ)+1 ≠ 0 := by exact_mod_cast (show 4*b.p+1 ≠ 0 by linarith)
  simpa [Test.expected,Test.amp,Test.slope,Expr.value,sub,args,hA,hp₁,hp₂,h.dt,← sub_eq_add_neg] using hz

private theorem huge_impossible (h : g.Solves) (hm : b.m < 2*b.n)
    (hA : b.A ≠ 0) (hδ : g.dl ≠ 0) (ck : ∀ t : Test, t.check left = true) : False := by
  have hz := b.open_face h .huge (b.huge_cone hm) rfl rfl rfl ck
  have hnq : (b.n:ℚ) < 0 := by exact_mod_cast b.neg
  have hp : 2 < b.p := (lt_div_iff_of_neg hnq).mpr (by exact_mod_cast hm)
  have hp₁ : (b.p : ℂ) ≠ 0 := by exact_mod_cast (show b.p ≠ 0 by linarith)
  have hp₂ : 3*(b.p : ℂ)-1 ≠ 0 := by exact_mod_cast (show 3*b.p-1 ≠ 0 by linarith)
  simpa [Test.expected,Test.amp,Test.slope,Expr.value,sub,T,Pole.dl,args,hA,hp₁,hp₂,h.dt,hδ,
    ← sub_eq_add_neg] using hz

private theorem double_impossible (h : g.Solves) (hm : b.m = 2*b.n)
    (hA : b.A ≠ 0) (ck : ∀ t : Test, t.check left = true) : False := by
  have hc := b.ray_cone 2 hm
  have hp : (b.p:ℂ) = 2 := by exact_mod_cast b.slope_eq 2 hm
  have H (s : Test) (hs : s = .doubleC ∨ s = .doubleW) : (s.expected left).value b.args = 0 := by
    rcases hs with rfl | rfl
    · apply b.expectation h .doubleC hc (by simp [Test.partialJets]) _ _ (ck _) <;>
        simp [Test.slope,Test.amp,Expr.value,hp,args]
    · apply b.expectation h .doubleW hc (by simp [Test.partialJets]) _ _ (ck _) <;>
        simp [Test.slope,Test.amp,Expr.value,hp,args]
  let L := (orientation left).value b.args * b.A * g.tau * g.dl
  have e₁ : 80*L^2+57*L+9 = 0 := by
    simpa [Test.expected,Test.amp,Expr.value,T,Pole.dl,args,hA,h.dt,L] using H .doubleC (.inl rfl)
  have e₂ : 160*L^2+176*L+49 = 0 := by
    have he : (orientation left).value b.args ≠ 0 := by cases left <;> norm_num [orientation,Expr.value]
    simpa [Test.expected,Test.amp,Expr.value,T,Pole.dl,args,hA,h.dt,L,he,Complex.I_ne_zero] using H .doubleW (.inr rfl)
  have hL : L = -1/2 := by linear_combination (e₂-2*e₁)/62
  rw [hL] at e₁
  norm_num at e₁

private theorem diagonal_impossible (h : g.Solves) (hm : b.m = b.n) (hA : b.A ≠ 0) (hB : b.A ≠ 1)
    (ck : ∀ t : Test, t.check left = true) : False := by
  have hc := b.ray_cone 1 (by simpa using hm)
  have hp : (b.p:ℂ) = 1 := by exact_mod_cast b.slope_eq 1 (by simpa using hm)
  have e := b.expectation h .diagW hc (fun _ => hm)
    (by simp [Test.slope,Expr.value,hp]) (by simp [Test.amp,Expr.value,args]) (ck _)
  have he : (orientation left).value b.args ≠ 0 := by cases left <;> norm_num [orientation,Expr.value]
  have ha : 2*b.A-1=0 := by
    simpa [Test.expected,Test.amp,Expr.value,args,sub,hA,sub_ne_zero.mpr hB,he,Complex.I_ne_zero,← sub_eq_add_neg] using e
  have hhalf : b.A = 1/2 := by linear_combination ha/2
  have f := b.expectation h .diagHalf hc (fun _ => hm) (by simp [Test.slope,Expr.value,hp])
    (by simp [Test.amp,Expr.value,hhalf]) (ck _)
  simpa [Test.expected,Expr.value,T,args,h.dt,Complex.I_ne_zero] using f

private theorem small_impossible (h : g.Solves) (hm : b.m = -b.n)
    (ck : ∀ t : Test, t.check left = true) : False := by
  have hc := b.ray_cone (-1) (by simpa using hm)
  have hp : (b.p:ℂ) = -1 := by exact_mod_cast b.slope_eq (-1) (by simpa using hm)
  have H (s : Test) (hs : s = .lowW ∨ s = .lowShort ∨ s = .lowLong) : (s.expected left).value b.args = 0 := by
    rcases hs with rfl | rfl | rfl
    · apply b.expectation h .lowW hc (fun _ => hm) _ _ (ck _) <;>
        simp [Test.slope,Test.amp,Expr.value,hp,args]
    · apply b.expectation h .lowShort hc (fun _ => hm) _ _ (ck _) <;>
        simp [Test.slope,Test.amp,Expr.value,hp,args]
    · apply b.expectation h .lowLong hc (fun _ => hm) _ _ (ck _) <;>
        simp [Test.slope,Test.amp,Expr.value,hp,args]
  let B := (orientation left).value b.args * g.tau * g.dl * g.profile 5
  have he : (orientation left).value b.args ≠ 0 := by cases left <;> norm_num [orientation,Expr.value]
  have e₁ : 256*b.A*g.tau - 20*B-5 = 0 := by
    simpa [Test.expected,Test.amp,Expr.value,T,Pole.dl,args,sub,B,he,h.dt,Complex.I_ne_zero,← sub_eq_add_neg]
      using H .lowW (.inl rfl)
  have e₂ : 40*b.A*g.tau + 4*B+5 = 0 := by
    have e := H .lowShort (.inr (.inl rfl))
    cases left <;> simpa [Test.expected,Test.amp,orientation,Expr.value,T,Pole.dl,args,times,B,
      h.dt,Complex.I_ne_zero] using e
  have e₃ : 20120*b.A*g.tau - 556*B-55 = 0 := by
    have e := H .lowLong (.inr (.inr rfl))
    cases left <;> simpa [Test.expected,Test.amp,orientation,Expr.value,T,Pole.dl,args,times,B,sub,
      h.dt,Complex.I_ne_zero,← sub_eq_add_neg] using e
  have bad : (-9240:ℂ)=0 := by linear_combination -1070*e₁-2709*e₂+19*e₃
  norm_num at bad

private theorem exclude (h : g.Solves) (hd : g.dl ≠ 0)
    (hm : b.m ≤ -b.n) (hA : b.m < -b.n → b.A ≠ 0) (h₁ : b.m = b.n → b.A ≠ 1)
    (ck : ∀ t : Test, t.check left = true) : False := by
  have hn := b.neg
  rcases hm.lt_or_eq with hs | he
  · have ha := hA hs
    rcases lt_trichotomy b.m b.n with hl | he | hh
    · rcases lt_trichotomy b.m (2*b.n) with h₁ | h₂ | h₃
      · exact b.huge_impossible h h₁ ha hd ck
      · exact b.double_impossible h h₂ ha ck
      · exact b.upper_impossible h h₃ hl ha ck
    · exact b.diagonal_impossible h he ha (h₁ he) ck
    · exact b.middle_impossible h hh hs ha ck
  · exact b.small_impossible h he ck

theorem no_pole (g : Germ) (h : g.Solves) (hd : g.dl ≠ 0)
    (ck : ∀ (s : Test) (l : Bool), s.check l = true) : ¬ g.x.orderTop < 0 := by
  intro hx
  have hx0 : g.x ≠ 0 := by rintro he; simp [he] at hx
  let n := g.x.order
  have hx' : g.x.orderTop = n := (order_eq_orderTop_of_ne_zero hx0).symm
  have hn : n < 0 := by rw [hx'] at hx; exact WithTop.coe_lt_coe.mp hx
  obtain ⟨κ,hκ,ht⟩ := pole_scale g.x hx' hn
  let left : Bool := decide (g.d.order ≤ g.c.order)
  let y := g.primary left
  let other := if left then g.d else g.c
  have ho : other.order ≤ y.order := by
    by_cases hle : g.d.order ≤ g.c.order
    · simpa [other,y,Germ.primary,left,hle] using hle
    · simpa [other,y,Germ.primary,left,hle] using (le_of_lt (lt_of_not_ge hle))
  have hy : y ≠ 0 := by dsimp [y,Germ.primary]; split <;> first | exact h.dc | exact h.dd
  have hother : other ≠ 0 := by dsimp [other]; split <;> first | exact h.dc | exact h.dd
  let m := min y.order (-n)
  have hym : (m : WithTop ℤ) ≤ y.orderTop :=
    (WithTop.coe_le_coe.mpr (min_le_left _ _)).trans (order_eq_orderTop_of_ne_zero hy).le
  let b : Boundary g left := ⟨κ,n,m,y.coeff m/κ^m,hκ,hn,ht,At.of_bound hκ hym⟩
  apply b.exclude h hd (min_le_right _ _) _ _ (fun s => ck s left)
  · intro hm
    have eq : m = y.order := by change m < -n at hm; dsimp [m] at *; omega
    change y.coeff m/κ^m ≠ 0
    rw [eq]
    exact div_ne_zero (coeff_orderTop_ne (order_eq_orderTop_of_ne_zero hy).symm) (zpow_ne_zero _ hκ)
  · intro hm hA
    have eq : m = y.order := by change m = n at hm; dsimp [m] at *; omega
    have hrest : At κ other n 0 := by
      have hp := b.positions h .diagW hm
      change At κ g.c n (if left then b.A else 1-b.A) ∧ At κ g.d n (if left then 1-b.A else b.A) at hp
      dsimp only [other]
      split <;> rename_i he
      · simpa [he,hA] using hp.2
      · simpa [he,hA] using hp.1
    have hgt := hrest.strict
    rw [← order_eq_orderTop_of_ne_zero hother] at hgt
    have hl := WithTop.coe_lt_coe.mp hgt
    change m = n at hm
    omega

end
end QS.TStar.FixedCurvature.Pole.Boundary
