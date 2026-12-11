module

public import QS.Statements.CurveNoPoleIII
import QS.Proofs.CurveNoPoleIIIMinor
import QS.Proofs.CurveNoPoleIIIFiniteGerm
import QS.Proofs.CurveNoPoleIIICheckR0
import QS.Proofs.CurveNoPoleIIICheckR1W12
import QS.Proofs.CurveNoPoleIIICheckR2W21
import QS.Proofs.CurveNoPoleIIICheckR3H04
import QS.Proofs.CurveNoPoleIIICheckR4H13
import QS.Proofs.CurveNoPoleIIICheckR5H22
import QS.Proofs.CurveNoPoleIIICheckR6H31
import QS.Proofs.CurveNoPoleIIICheckR7H40
import QS.Proofs.CurveNoPoleIIICheckC3
import QS.Proofs.CurveNoPoleIIICheckCv
import QS.Proofs.CurveNoPoleIIICheckW11
import QS.Proofs.CurveNoPoleIIICheckDa
import Mathlib.Tactic

namespace QS.CurveNoPoleIIIProof
open TStar Cert.Data.M155Alt3FirstExponentClosing0

private theorem checks (r : Row) : r.compare = true := by
  cases r
  · exact compare_r0xi
  · exact compare_r1w12
  · exact compare_r2w21
  · exact compare_r3h04
  · exact compare_r4h13
  · exact compare_r5h22
  · exact compare_r6h31
  · exact compare_r7h40
  · exact compare_c3
  · exact compare_cv
  · exact compare_w11
  · exact compare_da

private theorem integral_support {k : Constants ℂ} (g : RamifiedChart k) (hk : k.dl*k.hF ≠ 0) :
    ∀ d, ¬g.n ∣ d → ∀ i, PowerSeries.coeff d (g.A i) = 0 := by
  intro d
  induction d using Nat.strong_induction_on with
  | ind d ih =>
    intro hd i
    by_contra hnonzero
    have sparse (i : Fin 3) : PowerSeries.SparseBelow g.n d (g.A i) := fun j hj hjn => ih j hj hjn i
    have hz := FirstRow.minor_eq_zero g hk hd sparse ⟨i,hnonzero⟩
    obtain ⟨-,h₀,h₁⟩ := leading g hk d
    let q : ℚ := d / (g.n : ℚ)
    have hn : (g.n : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr g.hn.ne'
    have hq : 0 < q := div_pos (Nat.cast_pos.mpr (Nat.pos_of_ne_zero (fun h => hd (h ▸ dvd_zero _))))
      (Nat.cast_pos.mpr g.hn)
    have hx : RegularExpr.env g d 24 ≠ 0 := (show RegularExpr.env g d 24 = (g.A 0).constantCoeff from
      (RegularExpr.env_head g d 0).trans (PowerSeries.coeff_zero_eq_constantCoeff_apply _)) ▸ g.unitX
    have hq5 := exponent_eq_five q hq _ (by rw [RegularExpr.env_rho]; simp [q]) hx h₀ h₁ hz
    have he : (d : ℚ) = 5*g.n := (div_eq_iff hn).mp hq5
    exact hd ⟨5,by rw [Nat.mul_comm]; exact_mod_cast he⟩

end QS.CurveNoPoleIIIProof

public theorem QS.CurveNoPoleIII.proof : QS.CurveNoPoleIII := by
  intro k hk I hI hJ hs hm hd ν hν
  dsimp only
  intro ht hx hl hw
  obtain ⟨ψ,V,hg,ord⟩ := CurveNoPoleIIIProof.place_germ k I hI hJ hs hm hd ν hν ht
  obtain ⟨g⟩ := CurveNoPoleIIIProof.straighten k ψ V hg
    (by simpa only [ord] using hx) (by simpa only [ord] using hl) (by simpa only [ord] using hw)
  obtain ⟨g'⟩ := g.descend (fun i d hn => CurveNoPoleIIIProof.integral_support g hk d hn i)
  exact CurveNoPoleIIIProof.integral_false hk g' CurveNoPoleIIIProof.checks
