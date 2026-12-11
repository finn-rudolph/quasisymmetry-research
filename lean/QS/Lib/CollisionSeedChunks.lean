module

public import QS.Lib.CollisionPackedSeed

/-! Check the word decoding of each original table chunk and then add the checked
integer lists. This keeps the kernel's word-decoding cache bounded. -/

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open Cert Cert.Place

abbrev ChunkBands := List (CPoly × CPoly)

noncomputable def checkChunk (V S : ℤ) (l : List (List (ℤ × ℕ))) (ds : ChunkBands) (i : ℕ) : Bool :=
  match l[i]?,ds[i]? with
  | some w,some b => decide (collectSum (bandTerm V S 0) w=some b.1) &&
      decide (collectSum (bandTerm V S 1) w=some b.2)
  | none,none => true
  | _,_ => false

noncomputable def checkedBlock (V S : ℤ) (T : TermTable) (ds : ChunkBands) (b : ℕ) : Bool :=
  (List.range 8).all fun j => checkChunk V S T.chunks ds (8*b+j)

noncomputable def joined (T : TermTable) (ps : List CPoly) : Sym :=
  quickOps.mul (quickOps.rat T.scale) (some (⟨reducePairs collisionPairs (sumAll ps),1⟩ : BoundaryPoly))

private theorem collected (V S : ℤ) (l : List (List (ℤ × ℕ))) (ds : ChunkBands) (hlen : l.length=ds.length)
    (h : ∀ i,i<l.length → checkChunk V S l ds i=true) :
    Branch.collect (collectSum (bandTerm V S 0)) l=some (ds.map Prod.fst) ∧
      Branch.collect (collectSum (bandTerm V S 1)) l=some (ds.map Prod.snd) := by
  induction l generalizing ds with
  | nil =>
    have hd : ds=[] := List.length_eq_zero_iff.mp hlen.symm
    subst ds; exact ⟨rfl,rfl⟩
  | cons a l ih =>
    cases ds with
    | nil => simp at hlen
    | cons d ds =>
      have hh := h 0 (by simp)
      change (decide (collectSum (bandTerm V S 0) a=some d.1) &&
        decide (collectSum (bandTerm V S 1) a=some d.2)) = true at hh
      obtain ⟨ht,hl⟩ := Bool.and_eq_true_iff.mp hh
      obtain ⟨h1,h2⟩ := ih ds (by simpa using hlen) (fun j hj => h (j+1) (by simpa using hj))
      simp [Branch.collect,of_decide_eq_true ht,of_decide_eq_true hl,h1,h2]

theorem models_lower_chunks (b : Fin 4) (f : Form) (ds : ChunkBands) (hf : coverage f=true)
    (hs : (rowTable b).chunks.length=ds.length)
    (hc : ∀ i : Fin (((rowTable b).chunks.length+7)/8), checkedBlock
      (seedBound 0 b.castSucc.castSucc.castSucc.castSucc) (seedBound 1 b.castSucc.castSucc.castSucc.castSucc)
      (rowTable b) ds i.val=true)
    (hj : pairTest (joined (rowTable b) (ds.map Prod.fst),joined (rowTable b) (ds.map Prod.snd))
      f.bands.coeffs=true) : Models (RowProgram.lower b) f := by
  apply models_lower b f hf
  let T := rowTable b
  let V := seedBound 0 b.castSucc.castSucc.castSucc.castSucc
  let S := seedBound 1 b.castSucc.castSucc.castSucc.castSucc
  have ha (j : ℕ) (h : j<T.chunks.length) : checkChunk V S T.chunks ds j=true := by
    have hg := hc ⟨j/8,by change j/8 < (T.chunks.length+7)/8; omega⟩
    have he := List.all_eq_true.mp hg (j%8) (List.mem_range.mpr (Nat.mod_lt _ (by decide)))
    simpa [show 8*(j/8)+j%8=j from by omega] using he
  obtain ⟨h1,h2⟩ := collected V S T.chunks ds hs ha
  change pairTest (packedTable T V S 0,packedTable T V S 1) _=true
  have h₀ : packedTable T V S 0=joined T (ds.map Prod.fst) := by
    simp [packedTable,collectSum,h1,joined]
  have h₁ : packedTable T V S 1=joined T (ds.map Prod.snd) := by
    simp [packedTable,collectSum,h2,joined]
  rw [h₀,h₁]; exact hj

end QS.TStar.Grading.CollisionHorner
