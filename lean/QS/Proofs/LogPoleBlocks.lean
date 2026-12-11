module

public import QS.Proofs.LogPolePacked
public import QS.Data.LogPoleWords
import Mathlib.Tactic

/-! Certify that every retained list comes from its indicated frozen block,
and that these blocks cover precisely the original table. -/

@[expose] public section
namespace QS.TStar.LogPole.Symbolic
open ChartWords WordsData ChartCalc

def blockCheck (i j : ℕ) (g : Block) : Bool :=
  g.1.all (fun l => l.all fun m => validPacked i j m.2) &&
  (g.1.flatMap (fun l => l.filter fun m => selectPacked i j m.2) == g.2)

def shortRow (T : TermTable) (groups : List Block) :=
  words {scale := T.scale, chunks := groups.map Prod.snd}

theorem blocks_spec {i j : ℕ} (T : TermTable) (groups : List Block)
    (cover : groups.flatMap Prod.fst = T.chunks)
    (checks : ∀ g ∈ groups, blockCheck i j g = true) :
    shortRow T groups = kept i j T ∧
    bounded (words T) tWeight i ∧ bounded (words T) wWeight j := by
  have hg (g : Block) (hm : g ∈ groups) := Bool.and_eq_true_iff.mp (checks g hm)
  have htab : validTable i j T := by
    apply List.all_eq_true.mpr
    intro l hl
    rw [← cover] at hl
    obtain ⟨g,h,h'⟩ := List.mem_flatMap.mp hl
    exact List.all_eq_true.mp (hg g h).1 _ h'
  obtain ⟨h,b,c⟩ := small_spec i j T htab
  refine ⟨?_,b,c⟩
  rw [← h]
  simp only [shortRow,smallTable,words,List.flatMap_map,← cover,List.flatMap_assoc]
  apply List.flatMap_congr
  intro g h
  rw [← beq_iff_eq.mp (hg g h).2]
  simp [List.map_flatMap]

theorem verified {i j r : ℕ} (T : TermTable) (groups : List Block) (f : Expr)
    (cov : groups.flatMap Prod.fst = T.chunks) (valid : ∀ g ∈ groups, blockCheck i j g = true)
    (check : Truncate.zero (rowDrop 2 r)
      (sub (scaledExpr i j (shortRow T groups)) ((t.pow 2).mul f))) :
    bounded (words T) tWeight i ∧ bounded (words T) wWeight j ∧ rowCheck i j r T f := by
  obtain ⟨he,ht,hw⟩ := blocks_spec T groups cov valid
  exact ⟨ht,hw,by simpa only [rowCheck,← he] using check⟩

end QS.TStar.LogPole.Symbolic
