module

public import QS.Proofs.AlgStarNEval
public import QS.Proofs.AlgStarNIdentity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The N row of the p chart in companions 13 and 20.
The signed lift of C₄₃ uses 360 and the common section polynomial
uses 480. The exact ratio is 3/4 at every centre. In 20 this is an
identity of series before applying the logarithmic equation, which
leaves the resonant coefficient at index ten free. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries

open ActiveClock Packed Cert
open NRow (euler jet)

noncomputable section

variable {K : Type} [Field K]

namespace Normalization

private theorem target_support :
    nForm.poly.all (fun a => Nat.blt a.2 (256^8)) = true := by decide +kernel

theorem target_gives (p : Input K) (j w : PowerSeries K) (f : ℕ → PowerSeries K) :
    Gives (point p j w f) target p.residual := by
  intro ho
  change eval (point p j w f) nForm.poly = nForm.val
    (args p.x p.t p.a p.b p.s p.y (PowerSeries.C p.d) (PowerSeries.C p.h))
  rw [← PressurePlace.Formula.eval_poly _ (e := nForm) ho]
  suffices ∀ P : CPoly, P.all (fun a => Nat.blt a.2 (256^8)) = true →
      eval (point p j w f) P = eval
        (args p.x p.t p.a p.b p.s p.y (PowerSeries.C p.d) (PowerSeries.C p.h)) P from
    this _ target_support
  intro P hP
  unfold eval
  congr 1
  apply List.map_congr_left
  intro b hb
  have hm : b.2 < 256^8 := Nat.blt_eq.mp (List.all_eq_true.mp hP _ hb)
  rw [RowLift.mono_eq_prod_lt _ hm,RowLift.mono_eq_prod_lt _ hm]
  congr 1

variable {A : Type} [CommRing A] {z : ℕ → A}

private theorem sign_holds (h : z 8 ^ 2 = -1) : signRule.Holds z := by
  simp only [Rule.Holds,signRule,Int.cast_one,List.map_cons,List.map_nil,List.prod_cons,
    List.prod_nil,mul_one,one_mul,← pow_two,h]
  simpa using num z (-1)

private theorem denom_holds (h : 192*z 9 = 1) : denomRule.Holds z := by
  simp only [Rule.Holds,denomRule,Int.cast_ofNat,List.map_cons,List.map_nil,List.prod_cons,
    List.prod_nil,mul_one,h]
  simpa using num z 1

private theorem pack_eq (z : ℕ → A) (q : Symbols.Form) {a : A} (h : q.value z = a) :
    Gives z (pack q) a := fun ho => (q.sound z ho).trans h

private theorem d_holds (h : z 6 = 2-4*z 25+2*z 27-z 37) : dRule.Holds z := by
  apply pack_eq
  simp only [dRule,Symbols.Form.value,Symbols.Form.scale,Int.cast_ofNat,Int.cast_one,
    List.map_cons,List.map_nil,List.prod_cons,List.prod_nil,h]
  ring

private theorem h_holds (h : 16*z 7 = 48*z 11*z 32 + 13*z 6^2 +
    72*z 6*(z 25-z 27) - 53*z 6 + 288*(z 25-z 27)^2 - 144*(z 25-z 27) -
    144*z 26^2 - 144*z 28 + 144*z 30 + 58) : hRule.Holds z := by
  apply pack_eq
  simp only [hRule,Symbols.Form.value,Symbols.Form.scale,Symbols.Form.sq,Int.cast_ofNat,
    List.map_cons,List.map_nil,List.prod_cons,List.prod_nil,mul_one,h]
  ring

/-- Kernel comparison in AlgStarNIdentity, interpreted on the actual
series. Multiply by 192⁷ to clear the seven weights of half jets.
Only a scalar will need cancellation. -/
theorem weighted (p : Input K) (j w : PowerSeries K) (f : ℕ → PowerSeries K)
    (hj : j^2 = -1) (hw : 192*w = 1) (hf : p.Flow)
    (hd : PowerSeries.C p.d = 2-4*f 25+2*f 27-f 37)
    (hh : 16*PowerSeries.C p.h = 48*f 3*f 32 + 13*PowerSeries.C p.d^2 +
      72*PowerSeries.C p.d*(f 25-f 27) - 53*PowerSeries.C p.d + 288*(f 25-f 27)^2 -
      144*(f 25-f 27) - 144*f 26^2 - 144*f 28 + 144*f 30 + 58) :
    4*192^7*NRow.formula 0 0 p.y p.x p.t j (96*w) f
        (jet euler p.L (p.a-p.b)) (jet euler p.L (p.a+p.b)) =
      3*192^7*p.residual := by
  let z := point p j w f
  have hr : ∀ r ∈ List.replicate 7 denomRule ++ [signRule,signRule,signRule,dRule,dRule],
      Rule.Holds r z := by
    intro r hr
    simp only [List.mem_append,List.mem_replicate,List.mem_cons,List.mem_nil_iff,or_false] at hr
    rcases hr with ⟨_,rfl⟩|rfl|rfl|rfl|rfl|rfl
    · exact denom_holds hw
    · exact sign_holds hj
    · exact sign_holds hj
    · exact sign_holds hj
    · exact d_holds hd
    · exact d_holds hd
  have le := ((num z (4*192^7)).mul (source_gives hf hw)).rewriteAll hr
  have ri := ((num z (3*192^7)).mul (target_gives p j w f)).rewriteBy (h_holds (z := z) hh)
  have he := le.checked ri direct
  simp only [Int.cast_mul,Int.cast_pow,Int.cast_ofNat] at he
  exact he

end Normalization

variable [Algebra ℂ K]

/-- The actual weight-seven series, with the original factor 360.
The profile entries can come from either companion. -/
def nSource (p : Input K) (j : ℂ) (v : ℕ → ℂ) :=
  NRow.formula 0 0 p.y p.x p.t (algebraMap ℂ _ j) (algebraMap ℂ _ (2:ℂ)⁻¹)
    (fun n => algebraMap ℂ _ (v n))
    (jet euler p.L (p.a-p.b)) (jet euler p.L (p.a+p.b))

private theorem profile_h_cleared (v : ℕ → ℂ) :
    16*profileH v = 48*v 3*v 32 + 13*profileD v^2 +
      72*profileD v*(v 25-v 27) - 53*profileD v + 288*(v 25-v 27)^2 -
      144*(v 25-v 27) - 144*v 26^2 - 144*v 28 + 144*v 30 + 58 := by
  unfold profileH
  ring

/-- Exact normalization of X153's N on any signed section.
Neither the frequency relation nor a nonzero coordinate is needed. -/
theorem n_exact (p : Input K) (v : ℕ → ℂ) (j : ℂ) (hj : j^2 = -1)
    (hd : p.d = algebraMap ℂ K (profileD v)) (hh : p.h = algebraMap ℂ K (profileH v))
    (hf : p.Flow) :
    nSource p j v = PowerSeries.C (algebraMap ℂ K (3/4:ℂ)) * p.residual := by
  let ι := algebraMap ℂ (PowerSeries K)
  have he := Normalization.weighted p (ι j) (ι (192:ℂ)⁻¹) (fun n => ι (v n))
    (by rw [← map_pow,hj,map_neg,map_one])
    (by rw [← map_ofNat ι 192,← map_mul,mul_inv_cancel₀ (by norm_num),map_one]) hf
    (by
      rw [hd,← PowerSeries.algebraMap_apply]
      simp only [ι,profileD,Symbols.profile,Symbols.Form.value,Symbols.Form.scale,
        Int.cast_ofNat,map_sub,map_add,map_mul,map_ofNat])
    (by
      rw [hh,hd,← PowerSeries.algebraMap_apply,← PowerSeries.algebraMap_apply]
      simpa only [ι,map_mul,map_pow,map_sub,map_add,map_ofNat] using
        congrArg ι (profile_h_cleared v))
  have hw : 96*ι (192:ℂ)⁻¹ = ι (2:ℂ)⁻¹ := by
    rw [← map_ofNat ι 96,← map_mul]
    norm_num
  have hc : 4*ι (3/4:ℂ) = 3 := by
    rw [← map_ofNat ι 4,← map_mul,← map_ofNat ι 3]
    norm_num
  have hn : (4*192^7 : PowerSeries K) ≠ 0 := by
    rw [← map_ofNat ι 4,← map_ofNat ι 192,← map_pow,← map_mul]
    exact (map_ne_zero_iff ι ι.injective).mpr (by norm_num)
  rw [hw] at he
  apply mul_left_cancel₀ hn
  rw [← PowerSeries.algebraMap_apply]
  change 4*192^7*NRow.formula 0 0 p.y p.x p.t (ι j) (ι (2:ℂ)⁻¹) (fun n => ι (v n))
    (jet euler p.L (p.a-p.b)) (jet euler p.L (p.a+p.b)) = 4*192^7*(ι (3/4:ℂ)*p.residual)
  rw [he,← mul_assoc, mul_right_comm (4:PowerSeries K) _ (ι (3/4:ℂ)),hc]

/-- Interface for the corrected V row in 13. -/
theorem residual_identity (p : Input K) (v : ℕ → ℂ) (j : ℂ) (hj : j^2 = -1)
    (_hn : v 2*v 3 = 1) (hd : p.d = algebraMap ℂ K (profileD v))
    (hh : p.h = algebraMap ℂ K (profileH v)) (hf : p.Flow) :
    ∃ c : K, c ≠ 0 ∧ nSource p j v = PowerSeries.C c * p.residual :=
  ⟨_,(map_ne_zero_iff _ (algebraMap ℂ K).injective).mpr (by norm_num),n_exact p v j hj hd hh hf⟩

end

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries

namespace QS.ParticularAlg.Fast.Branch.Signed.Path

open StarSeries

variable {K : Type} [Field K] [Algebra ℂ K] {d : PressureData} {J : Set ℝ}
    {s : ℝ} {h : Chart d J s} {u : Signed (polar h)}
    {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular} (p : Path f χ (residual d s) K)

/-- The profile from the full lift agrees definitionally with the
pilot constants on all entries used in d and h (the largest is 37). -/
theorem n_normalization (hf : p.sectionInput.Flow) :
    p.nSeries = PowerSeries.C (algebraMap ℂ K (3/4:ℂ)) * p.sectionInput.residual :=
  n_exact p.sectionInput (NRow.profile d s) u.j u.sq rfl rfl hf

theorem n_reduced (hf : p.sectionInput.Flow) :
    ∃ c : K, c ≠ 0 ∧ p.nSeries = PowerSeries.C c * p.sectionInput.residual :=
  ⟨_,(map_ne_zero_iff _ (algebraMap ℂ K).injective).mpr (by norm_num),p.n_normalization hf⟩

end QS.ParticularAlg.Fast.Branch.Signed.Path
