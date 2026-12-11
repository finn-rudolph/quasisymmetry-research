module

public import QS.Lib.ConstantCurvatureGerm
public import QS.Lib.ConstantCurvatureLowerRows
public import QS.Proofs.TConstCurvOfLeaves
import QS.Lib.PositionField
import QS.Proofs.PlaceCurve
import QS.Proofs.PlaceInduced
import QS.Proofs.Places

/-! Realize the raw fixed-curvature section and all four tests at a place of the
prime curve. Multiplying the normalized jets by Q or Q-bar gives the two opposite
Bishop connection terms. -/

@[expose] public section
namespace QS.TStar.FixedCurvature.Pole
open LaurentSeries HahnSeries ChartRows Cert LaurentBoundary
noncomputable section
local instance : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective

def profiles (k : Constants ℂ) : ℕ → ℂ
  | 0 => k.hF | 1 => k.hFF | 2 => k.hFFF | 3 => k.hFFFF | 4 => k.omF | 5 => k.omG
  | 6 => k.lFF | 7 => k.lFG | 8 => k.lGG | 9 => k.mFFF | 10 => k.mFFG | 11 => k.mFGG
  | 12 => k.mGGG | _ => 0

private theorem ringJet_succ (k : Constants ℂ) (bar : Bool) (j : ℕ) :
    ringJet k bar (j+1) = D k (ringJet k bar j) + coord (if bar then .v else .u)*ringJet k bar j := by
  cases j with
  | zero => simp [ringJet]
  | succ j => rfl

private theorem eval_map_raw (ψ : ChartRing →+* Series) (v : ℕ → ChartRing) (P : CPoly) :
    ψ (eval v P) = eval (ψ ∘ v) P := by
  have hm (m : ℕ) : ψ (mono v m) = mono (ψ ∘ v) m := by simp [mono]
  simp [eval,map_list_sum,List.map_map,Function.comp_def,hm]

theorem exists_pole_germ (k : Constants ℂ) (I : Ideal ChartRing) [hI : I.IsPrime]
    (hj : J k ≤ I) (hs : IsDStable k I) (hm : Moving k I) (ht : ConstMod I (coord .t))
    (dim : trdegMod I = 1) (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hv : IsPlace ν)
    (hpole : ν (toFF I (xMean k)) < 0) :
    ∃ g : Germ, g.dl = k.dl ∧ g.Solves ∧ g.x.orderTop < 0 := by
  let F := FunctionField I
  obtain ⟨δ,hδ,_⟩ := PlaceInduced.proof k I hI hs F
  obtain ⟨p,hp⟩ := hv.normalized
  obtain ⟨⟨φ,_,hC,_,ho,_,hD⟩,_⟩ := PlaceCurve.proof k I hI hs hm dim F δ hδ ν hv p hp
  let ψ := φ.comp (toFF I)
  have sc (b : ℂ) : ψ (algebraMap ℂ ChartRing b) = C b := by
    change φ (toFF I _) = _
    rw [toFF_complex,hC]
  have act (f : ChartRing) : scaledDerivative (φ (δ p)) (ψ f) = ψ (D k f) := by
    exact (hD (toFF I f)).symm.trans (congrArg φ (hδ f))
  obtain ⟨tau,hτ⟩ := ht
  have tc : ψ (coord .t) = C tau := by
    have he := congrArg φ ((toFF_eq_zero_iff_mem I _).mpr hτ)
    change φ (toFF I _) = _
    rw [← hC tau]
    simpa only [map_sub,toFF_complex,map_zero,sub_eq_zero] using he
  let g : Germ := ⟨tau,k.dl,profiles k,φ (δ p),ψ (xMean k),ψ (coord .c),ψ (coord .d)⟩
  have time (f : ChartRing) : g.time (ψ f) = ψ (D k f) := act f
  have sum : g.c+g.d = g.x := by
    change φ (toFF I (coord .c)) + φ (toFF I (coord .d)) = φ (toFF I (xMean k))
    rw [← φ.map_add,fixed_curvature_sum k I hs ⟨tau,hτ⟩]
  have hτn : tau ≠ 0 := by
    have hn := (isUnit_coord_t.map ψ).ne_zero
    rw [tc] at hn
    intro hz
    exact hn (hz ▸ map_zero _)
  have hti : ψ (proj (xi 0)) = (C tau)⁻¹ := by
    exact eq_inv_of_mul_eq_one_right (by rw [← tc,← map_mul,coord_t_mul_inv,map_one])
  have ha : ψ (coord .a) = g.a := by
    change _ = ψ (xMean k) - C k.dl * C tau / 2
    rw [xMean,map_add,map_mul,sc,tc,map_div₀,map_ofNat]
    ring
  have hsigma : ψ (sigma k) = g.sig := by
    simp only [sigma,map_add,map_mul,map_sub,map_ofNat,sc,tc,Germ.sig]; rfl
  have hnC (b : ℂ) : g.time (C b) = 0 := by rw [Germ.time_apply,Germ.derivative_const,mul_zero]
  have prod (f z : Series) : g.time (f*z) = f*g.time z + z*g.time f := by
    simp only [Germ.time_apply,laurentDerivative_mul]; ring
  have dxa : g.time g.x = g.time (ψ (coord .a)) := by
    change g.time (ψ (xMean k)) = _
    rw [xMean,map_add,map_mul,sc,tc,map_add,prod,hnC,hnC,mul_zero,mul_zero,add_zero,add_zero]
  have flow : g.time g.x = g.dx := by
    rw [dxa,time,D_coord_a,map_sub,map_sub,map_pow,map_mul,map_mul,map_mul,map_ofNat,sc,sc,ha,tc]
    rfl
  have dj (bar : Bool) : g.time (g.jet bar 0) =
      g.jet bar 0 * (ψ (coord (if bar then .v else .u)) + (if bar then -g.sig else g.sig)) := by
    have h1 : g.time g.c = g.c * (ψ (coord .u)+g.sig) := by
      change g.time (ψ _) = _
      rw [time,D_coord_c,map_mul,map_add,hsigma]
    have h2 : g.time g.d = g.d * (ψ (coord .v)-g.sig) := by
      change g.time (ψ _) = _
      rw [time,D_coord_d,map_mul,map_sub,hsigma]
    cases bar <;>
      simp only [Germ.jet,Bool.false_eq_true,if_false,if_true,prod,
        ← map_inv₀ C,hnC,mul_zero,add_zero,h1,h2] <;> ring
  have jets (bar : Bool) (j : ℕ) : g.jet bar j = g.jet bar 0 * ψ (ringJet k bar j) := by
    induction j with
    | zero => simp [ringJet]
    | succ j ih =>
      change (if bar then g.time (g.jet bar j) + g.sig * g.jet bar j
        else g.time (g.jet bar j) - g.sig * g.jet bar j) = _
      rw [ringJet_succ,map_add,map_mul,ih,prod,dj,time]
      cases bar <;> simp only [Bool.false_eq_true,if_false,if_true] <;> ring
  have letters : ψ ∘ rawLetter k = g.raw := by
    funext i
    change ψ (rawLetter k i) = _
    match i with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 => simp [rawLetter,Germ.raw,sc,tc,hti,ha,g]
    | n+7 =>
      by_cases hn : n < 13
      · interval_cases n <;> simp [rawLetter,Germ.raw,chartVal,profiles,sc,g]
      · simp only [rawLetter,Germ.raw,if_neg hn]
        split <;> rename_i h
        · simp only [h,bne_self_eq_false,jets false _,Germ.jet,Bool.false_eq_true,if_false,
            map_mul,tc]
          rfl
        · simp only [bne_iff_ne.mpr h,jets true _,Germ.jet,if_true,map_mul,hti]
          ring
  have rows (r : Row) : eval g.raw (table r) = 0 := by
    rw [← letters,← eval_map_raw]
    apply (congrArg φ _).trans (map_zero φ)
    apply (toFF_eq_zero_iff_mem I _).mpr
    cases r with
    | c3 => exact lower_raw_mem k I false
    | w11 => exact lower_raw_mem k I true
    | w12 => exact mixed_raw_mem k I hs hj 1
    | w21 => exact mixed_raw_mem k I hs hj 2
  exact ⟨g,rfl,⟨hτn,(isUnit_coord_c.map ψ).ne_zero,(isUnit_coord_d.map ψ).ne_zero,
    sum,flow,rows⟩,(ho _).trans_lt hpole⟩

end
end QS.TStar.FixedCurvature.Pole
