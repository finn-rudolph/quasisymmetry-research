module

public import QS.Proofs.CoreZeroElimModule
import Mathlib.Tactic.Ring

/-! Eliminate three lower harmonic coefficients and clear the two final rows. The feedback determinant equals one wherever the shear vanishes. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {l : C} {χ u v y r t : F}

/-- Equations (52) at degrees 15 and 16, and (53) at index 15.
The amplitude itself is the free v slot at degree 16. The tests are
normalized by the same 16! at every degree. -/
structure First (b : Background) (l : C) (χ u v y : F) : Prop where
  first : Span b (fixed l*v) u
  next : Extend b (Span b u) (fixed l*y) v
  last : Extend b (Extend b (Span b (fixed l*χ)) v) u y

/-- The remaining two scalar equations. The two principal multipliers
are units. All other columns at degree ≤ 16 are still present. -/
structure Last (b : Background) (l : C) (χ u v y r t : F) (a h : C) : Prop where
  principal : Regular b a
  diag : Regular b h
  a_unit : UnitAt b a
  h_unit : UnitAt b h
  seventh : Extend b (Extend b (Span b u) v) y (fixed l*r - fixed a*χ)
  sixth : Extend b (Extend b (Extend b (Span b χ) u) v) y (fixed l*t - fixed h*r)

theorem First.solve (e : First b l χ u v y) (s : Regular b l) (z : Vanishes b l) :
    Span b (fixed l*χ) u ∧ Span b (fixed l*χ) v ∧ Span b (fixed l*χ) y := by
  let P := Span b (fixed l*χ)
  have p : Closed b P := (base b).extend _
  have q := p.extend v
  have u' : Extend b P v u := q.use (fun h => q.low h) (q.mul (p.generator _) s) e.first
  obtain ⟨c,hc,kc⟩ := q.use (fun h => h) u' e.last
  obtain ⟨a,ha,ka⟩ := e.first
  obtain ⟨d,hd,j,hj,k⟩ := e.next
  have i : P v := by
    have m := p.add (p.add (p.low k) (p.mul (p.low ka) hj)) (p.mul (p.mul kc s) hd)
    apply p.feedback (((hj.mul ha).add (hd.mul hc)).mul s) (fun x hx => by
      rw [Pi.mul_apply,z x hx,mul_zero])
    rw [show fixed ((j*a+d*c)*l) = (fixed j*fixed a+fixed d*fixed c)*fixed l from rfl]
    convert m using 1
    ring
  have f := p.use (fun h => p.low h) (p.mul i s) e.first
  exact ⟨f,i,p.use (fun h => p.use (fun h => h) i h) f e.last⟩

/-- Cleared equations on the two order-seventeen slots. -/
structure Links (b : Background) (l : C) (χ r t : F) (a h d : C) : Prop where
  u : Regular b a
  v : Regular b h
  lower : Regular b d
  first : UnitAt b a
  second : UnitAt b h
  u_row : Cong b (fixed l*r) (fixed a*χ)
  v_row : Cong b (fixed l*t) (fixed h*r+fixed d*χ)

theorem Last.solve {a h : C} (e : Last b l χ u v y r t a h) (s : Regular b l)
    (z : Vanishes b l) (i : First b l χ u v y) :
    ∃ a' d, Links b l χ r t a' h d := by
  obtain ⟨p,q,w⟩ := i.solve s z
  have A := (base b).extend (fixed l*χ)
  have B := (base b).extend χ
  have top {f} (k : Extend b (Extend b (Span b u) v) y f) : Span b (fixed l*χ) f :=
    A.use (fun g => A.use (fun g => A.use (fun g => A.low g) p g) q g) w k
  have sub {f} (k : Span b (fixed l*χ) f) : Span b χ f :=
    B.use (fun g => B.low g) (B.mul ((base b).generator _) s) k
  obtain ⟨c,hc,m⟩ := top e.seventh
  obtain ⟨d,hd,n⟩ := B.use (fun g => B.use (fun g =>
    B.use (fun g => g) (sub p) g) (sub q) g) (sub w) e.sixth
  refine ⟨_,_,e.principal.add (hc.mul s),e.diag,hd,?_,e.h_unit,?_,?_⟩
  · intro x hx
    simpa only [Pi.add_apply,Pi.mul_apply,z x hx,mul_zero,add_zero] using e.a_unit x hx
  · unfold Cong
    rw [show fixed (a+c*l) = fixed a + fixed c*fixed l from rfl,add_mul,mul_assoc (fixed c),
      ← sub_sub]
    exact m
  · unfold Cong
    rw [← sub_sub]
    exact n

end
end QS.CoreZero.Elim
