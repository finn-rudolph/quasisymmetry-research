module

public import QS.Statements.CertBranchRankSound
import QS.Lib.CertBranchRankLower
import QS.Lib.CertBranchRankUpper

namespace QS
open Cert.BranchRank

public theorem CertBranchRankSound.proof : CertBranchRankSound := by
  intro c hc
  obtain ⟨⟨hh,hm⟩,hg⟩ := (show (head c = true ∧ minor c = true) ∧
    c.generators.all (generatorCheck c) = true by simpa only [check, Bool.and_eq_true] using hc)
  have h := head_info hh
  let x := genericPoint c.point.length
  have hr : (matrixAt c x).rank = c.rank := (generic_rank_le c h hg).antisymm (generic_rank_ge c h hm)
  have hJ := (ideal_rank c x h.order_lt h.valid).trans hr
  refine ⟨hJ, ?_, ?_⟩
  · rw [← hJ]
    exact jet_quotient_dimension _ h.order_lt _
  · intro K _ _ y
    have hb := (ideal_rank c y h.order_lt h.valid).le.trans ((rank_le_generic c h y).trans_eq hr)
    exact (jet_quotient_dimension K h.order_lt (jetIdeal y c.order c.generators)).symm.le.trans
      (Nat.add_le_add_left hb _)

end QS
