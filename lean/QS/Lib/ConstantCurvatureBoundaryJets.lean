module

public import QS.Lib.ConstantCurvatureBoundary

/-! Endpoint leading coefficients for the two covariant jet recurrences. -/
@[expose] public section
namespace QS.TStar.FixedCurvature.Pole.Boundary
open ChartCalc LaurentBoundary LaurentSeries HahnSeries
noncomputable section


variable {g : Germ} {left : Bool} (b : Boundary g left)

def base (bar : Bool) : ℤ := if small left bar then b.m else b.n

theorem jet_at (h : g.Solves) (s : Test) (bar : Bool)
    (hm : b.m = if s.low then -b.n else b.n)
    (hs : s.slope.value b.args = b.p) (ha : s.amp.value b.args = b.A) (j : ℕ) :
    At b.κ (g.jet bar j) (b.base bar + j*b.n) ((s.jetLead left bar j).value b.args) := by
  obtain ⟨hc,hd⟩ := b.positions h s hm
  have sig : At b.κ g.sig b.n ((s.twist left).value b.args) := by
    have hdt := (At.constant b.κ (g.dl*g.tau)).lower b.neg
    have h2 := (At.constant b.κ (2:ℂ)).mul (b.at_sub hc hd) b.unit
    rw [zero_add,map_ofNat] at h2
    have hh := hdt.add h2
    rw [map_mul] at hh
    have he : (s.twist left).value b.args =
        0+2*((if left then b.smallTop s else 1-b.smallTop s) -
          (if left then 1-b.smallTop s else b.smallTop s)) := by
      cases left <;> by_cases hl : s.low <;>
        simp [Test.twist,orientation,Expr.value,ha,smallTop,hl] <;> ring
    rw [he]
    exact hh
  induction j with
  | zero =>
    have q0 : At b.κ (if bar then g.d else g.c) (b.base bar)
        (if small left bar then b.A else 1-b.smallTop s) := by
      have hy := b.primary
      cases left <;> cases bar <;> first | exact hy | exact hc | exact hd
    have he : (s.jetLead left bar 0).value b.args =
        (if bar then g.tau⁻¹ else g.tau) *
          (if small left bar then b.A else 1-b.smallTop s) := by
      by_cases hsm : small left bar <;> cases bar <;> by_cases hl : s.low <;>
        simp [Test.jetLead,Expr.value,T,smallTop,hsm,hl,ha,args]
    rw [he,Nat.cast_zero,zero_mul,add_zero]
    cases bar
    · simpa only [Germ.jet,Bool.false_eq_true,if_false,zero_add] using (At.constant b.κ g.tau).mul q0 b.unit
    · simpa only [Germ.jet,if_true,zero_add,map_inv₀] using (At.constant b.κ g.tau⁻¹).mul q0 b.unit
  | succ j ih =>
    let i := b.base bar + j*b.n
    let v := (s.jetLead left bar j).value b.args
    have htw : At b.κ (g.sig * g.jet bar j) (i+b.n) ((s.twist left).value b.args * v) := by
      simpa only [add_comm b.n] using sig.mul ih b.unit
    have hv := b.time_at h s hm ih
    have he : (i : ℂ)/b.n = (if small left bar then (b.p:ℂ) else 1) + j := by
      have hn : (b.n : ℂ) ≠ 0 := by exact_mod_cast b.neg.ne
      dsimp [i,base,p]
      split <;> push_cast <;> field_simp <;> ring
    have hidx : b.base bar + (j+1 : ℕ)*b.n = i+b.n := by dsimp [i]; push_cast; ring
    rw [hidx]
    have hv' : At b.κ (g.time (g.jet bar j)) (i+b.n) (-(i:ℂ)/b.n*v) := hv
    cases bar
    · have hh := b.at_sub hv' htw
      have hc' : (s.jetLead left false (j+1)).value b.args =
          -(i:ℂ)/b.n*v - (s.twist left).value b.args*v := by
        rw [neg_div,he]
        by_cases hsm : small left false <;>
          simp [Test.jetLead,Expr.value,sub,hsm,hs,v] <;> ring
      rw [hc']
      exact hh
    · have hh := hv'.add htw
      have hc' : (s.jetLead left true (j+1)).value b.args =
          -(i:ℂ)/b.n*v + (s.twist left).value b.args*v := by
        rw [neg_div,he]
        by_cases hsm : small left true <;>
          simp [Test.jetLead,Expr.value,sub,hsm,hs,v] <;> ring
      rw [hc']
      exact hh

theorem all_letters (h : g.Solves) (s : Test)
    (hm : s.partialJets = true → b.m = if s.low then -b.n else b.n)
    (hs : s.slope.value b.args = b.p) (ha : s.amp.value b.args = b.A) (i : ℕ) :
    At b.κ (g.testVars s left i) ((s.weight left i).atIndex b.n b.m)
      ((s.leading left i).value b.args) := by
  by_cases h0 : i=0
  · subst i
    simpa [Germ.testVars,Germ.vars,Test.weight,Test.leading,Degree.atIndex,Expr.value] using b.mean
  by_cases hi : i < 17
  · have h24 : ¬24 ≤ i := by omega
    simp only [Germ.testVars,Test.weight,Test.leading,h0,hi,if_false,if_true, h24,decide_false,Bool.and_false,
      Bool.false_eq_true,Degree.atIndex,zero_mul,zero_add,Expr.value]
    simp [Germ.vars,args,h0,show i ≠ 17 by omega,hi]
    split_ifs <;> exact At.constant _ _
  by_cases hj : s.partialJets && 24 ≤ i
  · have ⟨hp,hi'⟩ := Bool.and_eq_true_iff.mp hj
    let j := (i-24)/2
    let bar := (i-24)%2 != 0
    have he := b.jet_at h s bar (hm hp) hs ha j
    simp only [Germ.testVars,Test.weight,Test.leading,h0,hi,hj,if_false,if_true]
    convert he using 1
    dsimp [Degree.atIndex,base,bar,j]
    split <;> simp [Degree.atIndex] <;> ring
  · simp only [Germ.testVars,Germ.vars,Test.weight,Test.leading,h0,hi,hj,
      if_false,show i≠1 by omega,show i≠2 by omega,show i≠3 by omega,Expr.value,hs,ha,
      Degree.atIndex,zero_mul,one_mul,zero_add]
    simpa [Expr.value,ha,hs] using b.iter_at (i-17)

theorem expectation (h : g.Solves) (s : Test) (hc : s.cone.Contains b.n b.m)
    (hm : s.partialJets = true → b.m = if s.low then -b.n else b.n)
    (hs : s.slope.value b.args = b.p) (ha : s.amp.value b.args = b.A)
    (checked : s.check left = true) : (s.expected left).value b.args = 0 := by
  let : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  apply s.zero_of_boundary left checked b.unit hc (g.testVars s left) b.args
    (by simpa [Germ.testVars,Germ.vars] using b.x_ne)
    (by simpa [Germ.testVars,Germ.vars] using ((map_ne_zero (C : ℂ →+* Series)).mpr h.dt))
    (by simpa [args] using h.dt) (g.test_zero h s left b.x_ne b.deriv_ne)
  exact b.all_letters h s hm hs ha

end
end QS.TStar.FixedCurvature.Pole.Boundary
