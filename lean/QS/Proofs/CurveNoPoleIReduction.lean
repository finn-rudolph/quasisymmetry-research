module

public import QS.Proofs.CurveNoPoleINormalize
public import QS.Proofs.CurveNoPoleIPlace
public import QS.Statements.CurveNoPoleI

public section
namespace QS.CurveNoPoleIProof
open TStar HahnSeries LaurentSeries

/-- It suffices to exclude the four normalized ramified Laurent ends. All
valuation and residue hypotheses here come from the frozen alternatives. -/
theorem of_ramified
    (exclude : ∀ s k φ B n, Ramified s k φ B n → False) : CurveNoPoleI := by
  intro k hk I hI hJ hst hm htr ν hν
  dsimp only
  intro ht hx hcase
  obtain ⟨ψ,V,hg,ho⟩ := exists_germ k I hJ hst hm htr ν hν ht
  change 0 ≤ ν (toFF I (xMean k)) at hx
  have hx' := (ho (xMean k)) ▸ hx
  have close (s : PoleShape)
      (hl : RegularLead (ψ (ell k)) (s.ratio*(ψ (xMean k)).coeff 0))
      (hw : if s.wall then 2 • (ψ (coord .c - coord .d)).orderTop + (ψ (coord .t)).orderTop = 0
            else 0 ≤ (ψ (coord .c - coord .d)).orderTop) : False := by
    obtain ⟨k',φ,B,n,hr⟩ := normalize s k ψ V hg hk hx' hl hw
    exact exclude s k' φ B n hr
  have one (h : 0 < ν (toFF I (ell k - xMean k))) :
      RegularLead (ψ (ell k)) ((ψ (xMean k)).coeff 0) := by
    have hl := ratio_lead (x := ψ (xMean k)) (l := ψ (ell k)) (a := 1) (b := 1) one_ne_zero hx' (by
      rw [map_one,one_mul,one_mul,← map_sub,ho]
      exact h)
    simpa only [div_one,one_mul] using hl
  have two (h : 0 < ν (toFF I (ell k - 2*xMean k))) :
      RegularLead (ψ (ell k)) (2*(ψ (xMean k)).coeff 0) := by
    have hl := ratio_lead (x := ψ (xMean k)) (l := ψ (ell k)) (a := 1) (b := 2) one_ne_zero hx' (by
      rw [map_one,map_ofNat,one_mul,← show ψ (2*xMean k) = 2*ψ (xMean k) by rw [map_mul,map_ofNat],
        ← map_sub,ho]
      exact h)
    simpa only [div_one] using hl
  rcases hcase with ⟨he,hw⟩ | ⟨he,hw⟩
  · have hwb : 0 ≤ (ψ (coord .c - coord .d)).orderTop := (ho _) ▸ hw
    rcases he with h | h
    · exact close .boundedOne (by simpa only [PoleShape.ratio,one_mul] using one h) hwb
    · exact close .boundedTwo (two h) hwb
  · have hww : 2 • (ψ (coord .c - coord .d)).orderTop + (ψ (coord .t)).orderTop = 0 := by
      rw [ho,ho]; exact hw
    rcases he with h | h
    · exact close .wallTwo (two h) hww
    · apply close .wallFourThirds _ hww
      apply ratio_lead (a := 3) (b := 4) (by norm_num) hx'
      rw [map_ofNat,map_ofNat,← show ψ (3*ell k) = 3*ψ (ell k) by rw [map_mul,map_ofNat],
        ← show ψ (4*xMean k) = 4*ψ (xMean k) by rw [map_mul,map_ofNat],← map_sub,ho]
      exact h

end QS.CurveNoPoleIProof
