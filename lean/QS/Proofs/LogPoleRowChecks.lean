module

public import QS.Proofs.LogPoleBlocks

public section
namespace QS.TStar.LogPole.Symbolic
open ChartWords WordsData

theorem row0_verified :
    bounded (words Data.R0_Xi) tWeight 4 ∧ bounded (words Data.R0_Xi) wWeight 6 ∧
    rowCheck 4 6 4 Data.R0_Xi Q := by
  apply verified _ row0 _ rfl
  · simp only [row0,List.mem_cons,List.not_mem_nil,or_false,forall_eq_or_imp,forall_eq]
    repeat' apply And.intro
    all_goals decide +kernel
  · decide +kernel

theorem row1_verified :
    bounded (words Data.R1_W12) tWeight 6 ∧ bounded (words Data.R1_W12) wWeight 7 ∧
    rowCheck 6 7 2 Data.R1_W12 Q₁ := by
  apply verified _ row1 _ rfl
  · simp only [row1,List.mem_cons,List.not_mem_nil,or_false,forall_eq_or_imp,forall_eq]
    repeat' apply And.intro
    all_goals decide +kernel
  · decide +kernel

theorem row3_verified :
    bounded (words Data.R3_H04) tWeight 5 ∧ bounded (words Data.R3_H04) wWeight 8 ∧
    rowCheck 5 8 2 Data.R3_H04 Q₃ := by
  apply verified _ row3 _ rfl
  · simp only [row3,List.mem_cons,List.not_mem_nil,or_false,forall_eq_or_imp,forall_eq]
    repeat' apply And.intro
    all_goals decide +kernel
  · decide +kernel

end QS.TStar.LogPole.Symbolic
