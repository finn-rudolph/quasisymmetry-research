module

public import QS.Lib.CertBranchRankInput
public import QS.Lib.CertBranchRankMinor
public import QS.Lib.CertBranchRankIdeal
import QS.Lib.CertDetLoop
import QS.Lib.CertModTools
import Mathlib.Algebra.Field.ZMod

public section
namespace QS.Cert.BranchRank
open ModArith
noncomputable section

@[expose] def polynomialMatrix (c : Certificate) : Matrix (Row c) (Col c.order) (ParamRing c.point.length) :=
  Matrix.of fun i j => termsPoly c.point.length digit (entry c i j)

theorem matrixAt_eq_map {K : Type} [Field K] (c : Certificate) (hh : HeadInfo c) (x : ℕ → K) :
    matrixAt c x = (polynomialMatrix c).map (paramEval _ x) := by
  ext i j
  exact (paramEval_poly x (entry_scope c hh i j)).symm

theorem rank_le_generic {K : Type} [Field K] (c : Certificate) (hh : HeadInfo c) (x : ℕ → K) :
    (matrixAt c x).rank ≤ (matrixAt c (genericPoint c.point.length)).rank := by
  rw [matrixAt_eq_map c hh x, matrixAt_eq_map c hh (genericPoint _)]
  exact rank_specializes _ _ _ (generic_injective _)

private def rowChoice (c : Certificate) (hh : HeadInfo c) (i : Fin c.rank) : Row c :=
  let t := c.rows[i.val]'(hh.rows_len.symm ▸ i.isLt)
  let ht := hh.rows_ok t (List.getElem_mem _)
  (⟨t.1,ht.1⟩,⟨t.2,List.mem_toFinset.mpr ht.2⟩)

private def colChoice (c : Certificate) (hh : HeadInfo c) (j : Fin c.rank) : Col c.order :=
  let k := c.pivots[j.val]'(hh.rank_len ▸ j.isLt)
  ⟨k,List.mem_toFinset.mpr (hh.pivot_mem k (List.getElem_mem _))⟩

private def residues (c : Certificate) : List (List ℕ) :=
  c.rows.map fun t =>
    let f := c.generators[t.1]?.getD ⟨[],1⟩
    let row := productRow c.order t.2 f
    c.pivots.map fun j => modZ c.prime (evalAt c.point ((row.lookup j).getD []))

private def residueMap (c : Certificate) : ParamRing c.point.length →+* ZMod c.prime :=
  paramEval c.point.length (fun k => (c.point.getD k 0 : ZMod c.prime))

private theorem residue_matrix (c : Certificate) (hh : HeadInfo c) (hp : 0 < c.prime) :
    denseMat c.prime c.rank (residues c) =
      ((polynomialMatrix c).map (residueMap c)).submatrix (rowChoice c hh) (colChoice c hh) := by
  ext i j
  have hi : i.val < c.rows.length := hh.rows_len.symm ▸ i.isLt
  have hj : j.val < c.pivots.length := hh.rank_len ▸ j.isLt
  have hrow := hh.rows_ok c.rows[i.val] (List.getElem_mem hi)
  change _ = paramEval c.point.length (fun k => (c.point.getD k 0 : ZMod c.prime))
    (termsPoly c.point.length digit (entry c (rowChoice c hh i) (colChoice c hh j)))
  rw [paramEval_point]
  simp [denseMat,residues,List.getD,hi,hj,hrow.1,cast_modZ hp,entry,rowChoice,colChoice]

theorem generic_rank_ge (c : Certificate) (hh : HeadInfo c) (hm : minor c = true) :
    c.rank ≤ (matrixAt c (genericPoint c.point.length)).rank := by
  change (isPrimeTD c.prime && match detLoop c.prime c.rank 1 1 (residues c) with
    | none => false | some (_,num) => num % c.prime != 0) = true at hm
  obtain ⟨hp,hr⟩ := Bool.and_eq_true_iff.mp hm
  have hprime := prime_of_isPrimeTD hp
  let _ : Fact c.prime.Prime := ⟨hprime⟩
  cases hres : detLoop c.prime c.rank 1 1 (residues c) with
  | none => simp [hres] at hr
  | some z =>
    obtain ⟨F,V⟩ := z
    simp only [hres,bne_iff_ne] at hr
    have hv : (V : ZMod c.prime) ≠ 0 := fun h => hr (by simpa [ZMod.val_natCast] using congrArg ZMod.val h)
    let D := denseMat c.prime c.rank (residues c)
    have hdet : D.det ≠ 0 := by
      have hloop := detLoop_sound hprime.pos c.rank 1 1 (residues c)
        (by simp [residues,hh.rows_len]) (by
          intro row hrow
          obtain ⟨t,_,rfl⟩ := List.mem_map.mp hrow
          exact ⟨by simp [← hh.rank_len],fun v hv => by
            obtain ⟨j,_,rfl⟩ := List.mem_map.mp hv
            exact modZ_lt hprime.pos _⟩) D.det (by simp [D]) hres
      intro hz
      exact hv (by simpa [hz] using hloop.symm)
    rw [matrixAt_eq_map c hh]
    apply le_trans _ (rank_specializes (K := ZMod c.prime) (L := Generic c.point.length)
      (polynomialMatrix c) (residueMap c) _ (generic_injective _))
    have hsub := Matrix.rank_submatrix_le ((polynomialMatrix c).map (residueMap c)) (rowChoice c hh) (colChoice c hh)
    rw [← residue_matrix c hh hprime.pos] at hsub
    change D.rank ≤ _ at hsub
    simpa only [Matrix.rank_of_det_ne_zero hdet, Fintype.card_fin] using hsub

end
end QS.Cert.BranchRank
