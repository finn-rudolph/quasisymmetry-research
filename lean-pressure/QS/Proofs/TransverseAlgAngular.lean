module

public import QS.Proofs.TransverseAlgProjective
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Companion 13. The conic can be tested after the dimension bound.
On the bounded part, the angular direction is either variable or at
one of two fixed points. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField Polynomial

noncomputable section

variable {F : Type*} [Field F] [CharZero F] [Algebra ℝ F]

namespace Fast

open QS.MixedArc QS.RankMixed.MixedArc

variable {z : Jet F} {J : F} {v : QS.MixedArc.Place F}

/-- No conic exclusion is needed to apply the exchange argument. -/
theorem limits (h : Flow z) (hj : J^2 = -1)
    (list : ∀ v, Generic z J v → Listed z J v)
    (other : ∀ v, Generic z J v → ¬ Other z v)
    (iso : ∀ v, Generic z J v → Dominant z v → ∀ j, (j = J ∨ j = -J) →
      (chart z z.p).iso v j → v.Small (z.X/z.p) 0) :
    AtInfinity z J := by
  intro o ho hu pole
  have hi : IntermediateField.adjoin ℝ ({J} : Set F) ≤ z.base J :=
    IntermediateField.adjoin.mono _ _ _ (by simp)
  let v := constantsPlace h.euler (h.euler.deriv_eq_zero_of_sq_eq_neg_one hj)
    o ho (fun c hc => hu c (hi hc))
  have q : Generic z J v := ⟨hu,pole⟩
  obtain ⟨p,a⟩ := (list v q).resolve_left (other v q)
  rcases a with a|⟨j,s,b⟩
  · exact ⟨p.ne,p.inverse,a.1,a.2.1⟩
  have f := p.isotropic q s b (iso v q p j s b)
  exact ⟨p.ne,p.inverse,f.2.2.1,f.2.2.2.1⟩

/-- The Euler operator preserves the order filtration on the relative
algebraic closure. No such assertion is needed on the ambient field. -/
def Preserves (z : Jet F) (J : F) (v : QS.MixedArc.Place F) : Prop :=
  ∀ a ∈ closure (pairBase J z.K z.G), ∀ n, v.Bound a n → v.Bound (v.D a) n

theorem preserve (h : Flow z) (hk : z.D z.K ≠ 0) (hj : J^2 = -1)
    (hg : Transcendental (z.base J) z.G) (q : Generic z J v) (dv : v.D = z.euler)
    (p : Dominant z v) (c : (chart z z.p).conic v) : Preserves z J v := by
  have di := h.euler.deriv_eq_zero_of_sq_eq_neg_one hj
  have t : Transcendental (IntermediateField.adjoin ℝ ({J} : Set F)) z.K :=
    h.der.transcendental_of_deriv_ne_zero (fun _ e =>
      h.der.eq_zero_of_mem_adjoin (fun x hx => by
        rw [Set.mem_singleton_iff.mp hx,h.der.deriv_eq_zero_of_sq_eq_neg_one hj]) e) hk
  have pair : PairPlace v J z.K z.G := by
    refine ⟨by rw [dv,di],t,?_,?_,hg.ne_zero,q.pole⟩
    · rw [Tilt.base_eq]; exact hg
    rw [Tilt.base_eq]; exact q.unit
  have k : v.Bound (v.D z.K) 0 := by
    rw [dv,h.eulerK hk]
    have mk : z.K ∈ z.base J := IntermediateField.subset_adjoin ℝ _ (by simp)
    simpa only [add_zero] using (v.num 2).bound.mul (Evaluation.bounded v _ q.unit mk)
  have x : v.Exact (1-z.X/z.p) 0 := v.one.sub c.1
  have a : v.Small (z.D z.G/(2*z.G*z.p)) 0 := c.2.1
  let r := 2*(z.D z.G/(2*z.G*z.p))/(1-z.X/z.p)
  have hr : v.Bound r 0 := by
    simpa only [add_zero,sub_zero] using ((v.num 2).bound.mul a.bound).div x
  have d : v.D z.G = r*z.G := by
    have pn := p.ne
    have gn := hg.ne_zero
    rw [dv,Jet.euler]
    unfold r
    rw [show 1-z.X/z.p = (z.p-z.X)/z.p by rw [sub_div,div_self pn]]
    have kn : z.p-z.X ≠ 0 := fun f => hk (by rw [h.dK,f,mul_zero])
    field_simp
  intro b mb n bn
  simpa only [add_zero] using pair.rate (in_closure.mp mb) d k hr bn

/-- The nonconstant case in P really has transcendental t over the
constant field, even at the initial place. -/
def Variable (z : Jet F) (J : F) (v : QS.MixedArc.Place F) : Prop :=
  ∀ c ∈ IntermediateField.adjoin ℝ ({J} : Set F), ¬ v.Small (z.T/z.p-c) 0

theorem constant_angle (h : Flow z) (hk : z.D z.K ≠ 0) (hj : J^2 = -1)
    (hg : z.G ≠ 0) (hs : z.orbit ≤ closure (pairBase J z.K z.G))
    (dv : v.D = z.euler) (p : Dominant z v) (c : (chart z z.p).conic v)
    (rate : Preserves z J v) (ne : ¬v.Small (1+(z.T/z.p)^2) 0) (e : ¬Variable z J v) :
    v.Small (z.T/z.p-1) 0 ∨ v.Small (z.T/z.p+1) 0 := by
  let d := chart z z.p
  have dt : v.Bound d.t 0 := p.bound.2.2.1
  have tr : v.Small (v.D d.t) 0 := by
    unfold Variable at e
    push Not at e
    obtain ⟨u,mu,r⟩ := e
    have du := h.euler.eq_zero_of_mem_adjoin (fun x hx => by
      rw [Set.mem_singleton_iff.mp hx,h.euler.deriv_eq_zero_of_sq_eq_neg_one hj]) mu
    have m : IntermediateField.adjoin ℝ ({J} : Set F) ≤ unitBase J z.K :=
      IntermediateField.adjoin.mono _ _ _ (by simp)
    have t : d.t ∈ z.orbit := div_mem
      (IntermediateField.subset_adjoin ℝ _ (by simp [Jet.states]))
      (IntermediateField.subset_adjoin ℝ _ (by simp [Jet.states]))
    obtain ⟨n,hn,rn⟩ := r.strong
    have f := rate (d.t-u) (sub_mem (hs t) (le_closure _ (unit_sub (m mu)))) n rn
    rw [v.hd.sub,show v.D u = 0 by rw [dv,du],sub_zero] at f
    exact f.small hn
  have eq : d.b*(1+d.t^2) = (1-d.x)*v.D d.t := by
    have pn := p.ne
    have kn : z.p-z.X ≠ 0 := fun f => hk (by rw [h.dK,f,mul_zero])
    change ((z.p*z.D z.T-z.T*z.D z.p)/z.G/z.p)*(1+(z.T/z.p)^2) =
      (1-z.X/z.p)*v.D (z.T/z.p)
    rw [dv,Jet.euler,h.der.div pn]
    field_simp
    simp only [Jet.G]
  have b : v.Small d.b 0 := by
    have a : v.Small (d.b*(1+d.t^2)) 0 := by
      rw [eq]
      simpa using (v.one.bound.sub p.bound.1).mulS tr
    have f := small_factor p.bound.2.2.2.2.1
      (v.one.bound.add (show v.Bound (d.t^2) 0 by simpa using dt.pow 2)) a
    exact f.resolve_right ne
  have f : v.Small ((d.b+2*d.t)^2-2*(d.u^2+d.t^2)) 0 := c.2.2.2
  rw [show d.u = 1 from div_self p.ne,one_pow] at f
  have s : v.Small ((d.t-1)*(d.t+1)) 0 := by
    have x : v.Small (d.b*(d.b+4*d.t)) 0 := by
      simpa using b.mul (b.bound.add (show v.Bound (4*d.t) 0 by
        simpa using (v.num 4).bound.mul dt))
    have g := f.sub x
    rw [show (d.b+2*d.t)^2-2*(1+d.t^2)-d.b*(d.b+4*d.t) = 2*((d.t-1)*(d.t+1)) by ring] at g
    simpa using g.cancel (v.num 2)
  exact small_factor (dt.sub v.one.bound) (dt.add v.one.bound) s

end Fast

end

end QS.RankTransverse.V
