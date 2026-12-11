module

public import QS.Proofs.CurveNoPoleIIIChart
public import QS.Statements.CurveNoPoleIII
import QS.Proofs.PlaceCurve
import QS.Proofs.PlaceInduced
import QS.Proofs.SurfaceCoordinates
import QS.Lib.MovingDerivation
import QS.Lib.CertChart
import QS.Lib.LaurentSubstitution
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic

/-! Straighten t at a normalized curve place. The new parameter q satisfies
t = q^(2n), and q^n times each of x, ℓ and c-d is integral. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof

open TStar HahnSeries LaurentSeries LaurentSubstitution

noncomputable section

def coordinates (k : Constants ℂ) : Fin 3 → ChartRing :=
  ![xMean k, ell k, coord .c - coord .d]

structure RamifiedChart (k : Constants ℂ) where
  n : ℕ
  hn : 0 < n
  φ : ChartRing →ₐ[ℂ] L
  V : L
  germ : IsGerm k φ V
  t_eq : φ (coord .t) = (p^n)^2
  A : Fin 3 → PowerSeries ℂ
  scaled : ∀ i, ofPowerSeries ℤ ℂ (A i) = p^n * φ (coordinates k i)
  unitX : (A 0).constantCoeff ≠ 0

private theorem powOrder (f : L) {j : ℤ} (hf : f.orderTop = (j : WithTop ℤ)) (m : ℕ) :
    (f^m).orderTop = (((m : ℤ)*j : ℤ) : WithTop ℤ) := by
  induction m with
  | zero => simp
  | succ m ih => rw [pow_succ,orderTop_mul,ih,hf,← WithTop.coe_add,Nat.cast_succ,add_mul,one_mul]

theorem straighten (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] L) (V : L) (hg : IsGerm k ψ V)
    (hx : 2 • (ψ (xMean k)).orderTop + (ψ (coord .t)).orderTop = 0)
    (hl : 0 ≤ 2 • (ψ (ell k)).orderTop + (ψ (coord .t)).orderTop)
    (hw : 0 ≤ 2 • (ψ (coord .c-coord .d)).orderTop + (ψ (coord .t)).orderTop) :
    Nonempty (RamifiedChart k) := by
  let t := ψ (coord .t)
  let x := ψ (xMean k)
  have tn : t ≠ 0 := (Cert.isUnit_coord_t.map ψ).ne_zero
  have to' := (order_eq_orderTop_of_ne_zero tn).symm
  have xn : x ≠ 0 := by
    intro h
    change 2 • x.orderTop + t.orderTop = 0 at hx
    simp [h,two_nsmul] at hx
  have xo := (order_eq_orderTop_of_ne_zero xn).symm
  change 2 • x.orderTop + t.orderTop = 0 at hx
  have sum : x.order+x.order+t.order = 0 := by
    exact WithTop.coe_injective (by simpa only [two_nsmul,xo,to',WithTop.coe_add,WithTop.coe_zero] using hx)
  have tp := WithTop.coe_pos.mp (to' ▸ hg.2.2.2 : 0 < ((t.order : ℤ) : WithTop ℤ))
  let n := (-x.order).toNat
  have hnZ : (n : ℤ) = -x.order := Int.toNat_of_nonneg (by omega)
  have hn : 0 < n := by omega
  have tord : t.orderTop = (((2*n : ℕ) : ℤ) : WithTop ℤ) := by
    rw [to']; congr 1; omega
  obtain ⟨c,hc⟩ := IsAlgClosed.exists_pow_nat_eq t.leadingCoeff (show 0 < 2*n by omega)
  have cn : c ≠ 0 := fun h => leadingCoeff_ne_zero.mpr tn (by simp [← hc,h,hn.ne'])
  obtain ⟨q,hq0,hq1,hqt⟩ := parameter_root t (2*n) (by omega) tord c hc
  let Q := ofPowerSeries ℤ ℂ q
  have qc : Q.coeff 1 = c := (ofPowerSeries_apply_coeff q 1).trans hq1
  have qo : Q.orderTop = ((1 : ℤ) : WithTop ℤ) := by
    refine le_antisymm (orderTop_le_of_coeff_ne_zero (qc ▸ cn)) (le_orderTop_iff_forall.mpr ?_)
    intro i hi
    rcases show i < 0 ∨ i = 0 by have := WithTop.coe_lt_coe.mp hi; omega with hi | rfl
    · exact coeff_ofPowerSeries_of_neg q hi
    · exact (ofPowerSeries_apply_coeff q 0).trans ((PowerSeries.coeff_zero_eq_constantCoeff_apply _).trans hq0)
  have no := powOrder Q qo n
  rw [mul_one] at no
  let scaled := fun i => Q^n * ψ (coordinates k i)
  have xord : (scaled 0).orderTop = 0 := by
    change (Q^n*x).orderTop = 0
    rw [orderTop_mul,no,xo,← WithTop.coe_add,hnZ,neg_add_cancel,WithTop.coe_zero]
  have lower (u : L) (hu : 0 ≤ 2 • u.orderTop + t.orderTop) : 0 ≤ (Q^n*u).orderTop := by
    by_cases h : u = 0
    · simp [h]
    have ho := (order_eq_orderTop_of_ne_zero h).symm
    rw [two_nsmul,ho,to',← WithTop.coe_add,← WithTop.coe_add] at hu
    rw [orderTop_mul,no,ho,← WithTop.coe_add]
    apply WithTop.coe_nonneg.mpr
    have := WithTop.coe_nonneg.mp hu
    omega
  have hs (i : Fin 3) : 0 ≤ (scaled i).orderTop := by
    fin_cases i
    · exact xord.ge
    · exact lower _ hl
    · exact lower _ hw
  obtain ⟨U,v,hv,hQ,hC,hreg,hder⟩ := at_parameter q hq0 (hq1 ▸ cn)
  let φ : ChartRing →ₐ[ℂ] L := {
    __ := U.comp ψ.toRingHom
    commutes' := fun r => by change U (ψ (algebraMap ℂ ChartRing r)) = _; rw [ψ.commutes,constValue,hC] }
  let B := U V / v
  have t_eq : φ (coord .t) = (p^n)^2 := by
    change U t = _
    rw [← hqt,map_pow,hQ,← pow_mul,Nat.mul_comm]
    rfl
  have g : IsGerm k φ B := by
    refine ⟨fun f hf => by change U (ψ f) = _; rw [hg.1 f hf,map_zero],?_,
      div_ne_zero ((map_ne_zero U).mpr hg.2.2.1) hv,?_⟩
    · intro f
      change U (ψ (D k f)) = B * derivative ℂ (U (ψ f))
      rw [hg.2.1,map_mul,hder]
      dsimp [B]
      field_simp
    · rw [t_eq,← pow_mul,powOrder p (orderTop_single (a := (1 : ℤ)) (one_ne_zero : (1 : ℂ) ≠ 0))]
      apply WithTop.coe_pos.mpr
      omega
  have reg (i : Fin 3) := hreg _ _ (regularLead_of_order _ (hs i))
  choose A hA hcoeff using reg
  refine ⟨⟨n,hn,φ,B,g,t_eq,A,?_,?_⟩⟩
  · intro i
    rw [hA i]
    change U (Q^n*ψ (coordinates k i)) = _
    rw [map_mul,map_pow,show U Q = p from hQ]
    rfl
  · rw [hcoeff 0]
    exact coeff_orderTop_ne xord

/-- Realize the specified place, with order agreement on every chart function. -/
theorem place_germ (k : Constants ℂ) (I : Ideal ChartRing) (hI : I.IsPrime)
    (hJ : J k ≤ I) (hs : IsDStable k I) (hm : Moving k I) (hd : trdegMod I = 1)
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν) (ht : 0 < ν (toFF I (coord .t))) :
    ∃ (ψ : ChartRing →ₐ[ℂ] L) (V : L), IsGerm k ψ V ∧ ∀ f, (ψ f).orderTop = ν (toFF I f) := by
  obtain ⟨δ,hδ,-⟩ := PlaceInduced.proof k I hI hs (FunctionField I)
  obtain ⟨u,hu⟩ := hν.normalized
  obtain ⟨⟨U,inj,hC,-,ord,-,hdiff⟩,-⟩ := PlaceCurve.proof k I hI hs hm hd (FunctionField I) δ hδ ν hν u hu
  let ψ : ChartRing →ₐ[ℂ] L := {
    __ := U.comp (toFF I)
    commutes' := fun c => by
      change U (toExt I (FunctionField I) (algebraMap ℂ ChartRing c)) = _
      rw [toExt_const,hC,constValue] }
  refine ⟨ψ,U (δ u),⟨?_,?_,?_,(ord _).symm ▸ ht⟩,fun f => ord (toFF I f)⟩
  · intro f hf
    change U (toExt I (FunctionField I) f) = _
    rw [(toExt_eq_zero_iff I _ f).mpr (hJ hf),map_zero]
  · intro f
    exact (congrArg U (hδ f)).symm.trans (hdiff _)
  · intro he
    obtain ⟨y,hy⟩ := hm.exists_induced_ne_zero hδ
    exact hy (inj (by rw [map_zero,hdiff,he,zero_mul]))

end
end QS.CurveNoPoleIIIProof
