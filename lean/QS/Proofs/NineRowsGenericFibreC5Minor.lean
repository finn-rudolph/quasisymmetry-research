module

public import QS.Proofs.NineRowsGenericFibreC5
public import QS.Lib.NineRowsGenericFibreDet
import QS.Lib.CertBranchRankLower
public import QS.Lib.CertBranchRankIdeal
import QS.Lib.CertElimUniversal
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Tactic.FinCases

/-! A five-column boundary minor. Along with the twenty multiples of h
this gives the complementary upper bound of ten for the quotient modulo h.
Its determinant is a nonzero rational multiple of (tcd)^48. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.BranchRank Cert.BranchRank.Examples
noncomputable section

def hJet : Jet := ⟨[(65536,[(1,0)])],1⟩

def modHCert (b : SlopeCentre) : Certificate :=
  {branchCert b 1 with order := 4,generators := branchJets b ++ [hJet]}

theorem modHCert_eq (b : SlopeCentre) : modHCert b = branchCert b 1 := by cases b <;> rfl

def offHGen (b : SlopeCentre) : Fin 5 → ℕ := ![0,0,0,1,match b with | .u => 2 | .v => 5]
def offHShift : Fin 5 → ℕ := ![0,1,256,0,0]
def offHCode : Fin 5 → ℕ := ![3,4,259,514,769]

def offHRow (b : SlopeCentre) (j : Fin 5) : Row (modHCert b) :=
  (⟨offHGen b j,by cases b <;> fin_cases j <;> decide⟩,
   ⟨offHShift j,List.mem_toFinset.mpr (by change offHShift j ∈ columns 4; fin_cases j <;> decide)⟩)

def offHCol (j : Fin 5) : Col 4 := ⟨offHCode j,List.mem_toFinset.mpr (by fin_cases j <;> decide)⟩

def offHPoly (b : SlopeCentre) (i j : Fin 5) := entry (modHCert b) (offHRow b i) (offHCol j)
def offHDet (b : SlopeCentre) := detProgram ordinaryOps 5 (fun i j => some (sortedPoly (offHPoly b i j)))

def boundaryProduct : CPoly := [(1,48*(1+256+65536))]

set_option maxRecDepth 10000 in
-- The determinant has 120 signed products of parameter polynomials.
set_option maxHeartbeats 1000000 in
private theorem offHCheck (b : SlopeCentre) : proportional (offHDet b) boundaryProduct = true := by
  cases b <;> decide +kernel

theorem boundary_minor_nonzero {K : Type} [Field K] [CharZero K] (b : SlopeCentre) (x : ℕ → K)
    (ht : x 0 ≠ 0) (hc : x 1 ≠ 0) (hd : x 2 ≠ 0) :
    ((matrixAt (modHCert b) x).submatrix (offHRow b) offHCol).det ≠ 0 := by
  let M := (matrixAt (modHCert b) x).submatrix (offHRow b) offHCol
  have hr : polyRep x (offHDet b) M.det := by
    apply detProgram_rep (ordinaryRep x) 5 (p := fun i j => some (sortedPoly (offHPoly b i j))) (m := M)
    intro i j r h
    cases Option.some.inj h
    exact ⟨Nat.zero_lt_one,sortedPoly_value x _⟩
  obtain ⟨hn,he⟩ := proportional_value x hr (offHCheck b)
  have hv : Cert.eval x boundaryProduct ≠ 0 := by
    rw [boundaryProduct,eval_cons,eval_nil,add_zero,Int.cast_one,one_mul,mono_fin _ (by decide : 48*(1+256+65536)<256^3),Fin.prod_univ_three]
    exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ ht) (pow_ne_zero _ hc)) (pow_ne_zero _ hd)
  exact he ▸ mul_ne_zero ((map_ne_zero (algebraMap ℚ K)).mpr hn) hv

private def addH (j : Col 3) : Col 4 := ⟨j.val+65536, List.mem_toFinset.mpr (by
  obtain ⟨h,s,a,hh,he⟩ := mem_columns.mp (List.mem_toFinset.mp j.property)
  exact mem_columns.mpr ⟨h+1,s,a,by omega,by omega⟩)⟩

private def hRow (b : SlopeCentre) (j : Col 3) : Row (modHCert b) :=
  (⟨(branchJets b).length,by simp [modHCert]⟩,⟨j.val,List.mem_toFinset.mpr (by
    obtain ⟨h,s,a,hh,he⟩ := mem_columns.mp (List.mem_toFinset.mp j.property)
    exact mem_columns.mpr ⟨h,s,a,show a+s+h≤4 by omega,he⟩)⟩)

private theorem h_coeff (i j : ℕ) (hi : localDegree i ≤ 3) :
    ((productRow 4 i hJet).lookup j).getD [] = if j = i+65536 then [(1,0)] else [] := by
  have he : localDegree 65536 = 1 := by decide
  have hp : productRow 4 i hJet = [(i+65536,[(1,0)])] := by
    simp [productRow,hJet,he,show 1+localDegree i ≤ 4 by omega,Nat.add_comm 65536]
  rw [hp]
  by_cases hx : j = i+65536
  · subst j; simp
  · have hb : (j == i+65536) = false := beq_eq_false_iff_ne.mpr hx
    simp [List.lookup_cons,hx,hb]

private theorem h_entry_of (c : Certificate) (i : Row c) (j : Col c.order) (s t : ℕ)
    (ho : c.order = 4) (hgen : c.generators[i.1] = hJet)
    (hu : i.2.val = s) (hv : j.val = t) (hd : localDegree s ≤ 3) :
    entry c i j = if t = s+65536 then [(1,0)] else [] := by
  simp only [entry,hgen,hu,hv,ho]
  exact h_coeff s t hd

private theorem h_entry (b : SlopeCentre) (i : Col 3) (j : Col 4) :
    entry (modHCert b) (hRow b i) j = if j.val = i.val+65536 then [(1,0)] else [] := by
  let k := (hRow b i).1
  have hk : (modHCert b).generators[k] = hJet :=
    List.getElem_concat_length (l := branchJets b) (a := hJet) rfl k.isLt
  have hd := (col_bounds (e := 3) (by decide) (List.mem_toFinset.mp i.property)).2
  exact h_entry_of (modHCert b) (hRow b i) j i.val j.val rfl hk (by unfold hRow; exact Eq.refl i.val) rfl hd

theorem branch_mod_h_upper {K : Type} [Field K] [CharZero K] (b : SlopeCentre) (x : ℕ → K)
    (ht : x 0 ≠ 0) (hc : x 1 ≠ 0) (hd : x 2 ≠ 0) :
    Module.finrank K (JetRing K 4 ⧸ jetIdeal x 4 (modHCert b).generators) ≤ 10 := by
  classical
  let c := modHCert b
  let rows : Fin 5 ⊕ Col 3 → Row c := Sum.elim (offHRow b) (hRow b)
  let cols : Fin 5 ⊕ Col 3 → Col 4 := Sum.elim offHCol addH
  let M := matrixAt c x
  let B := M.submatrix (offHRow b) offHCol
  let E := M.submatrix (offHRow b) addH
  have heq : M.submatrix rows cols = Matrix.fromBlocks B E 0 1 := by
    ext (i|i) (j|j)
    · rfl
    · rfl
    · change Cert.eval x (entry (modHCert b) (hRow b i) (offHCol j)) = 0
      rw [h_entry]
      have hz : (offHCol j).val < 65536 := by fin_cases j <;> decide
      simp [show (offHCol j).val ≠ i.val + 65536 by omega,eval_nil]
    · change Cert.eval x (entry (modHCert b) (hRow b i) (addH j)) = (1 : Matrix (Col 3) (Col 3) K) i j
      rw [h_entry]
      by_cases hh : i = j
      · subst j; simp [addH,eval_cons,eval_nil,mono_zero]
      · have hij : j.val ≠ i.val := fun he => hh (Subtype.ext he.symm)
        simp [addH,hij,Matrix.one_apply_ne hh,eval_nil]
  have hdet : (M.submatrix rows cols).det ≠ 0 := by
    rw [heq,Matrix.det_fromBlocks_zero₂₁,Matrix.det_one,mul_one]
    exact boundary_minor_nonzero b x ht hc hd
  have hle := Matrix.rank_submatrix_le M rows cols
  rw [Matrix.rank_of_det_ne_zero hdet,Fintype.card_sum,Fintype.card_fin,card_columns (by decide : 3<256)] at hle
  have hcheck := branch_checks b 1
  rw [← modHCert_eq] at hcheck
  have hhead := (show (head c = true ∧ minor c = true) ∧ _ from by simpa only [check,Bool.and_eq_true] using hcheck).1.1
  have hdim := jet_quotient_dimension K (by decide : 4<256) (jetIdeal x 4 c.generators)
  have hr := ideal_rank c x (by decide : 4<256) (head_info hhead).valid
  change Module.finrank K (jetIdeal x 4 c.generators) = M.rank at hr
  rw [hr] at hdim
  change Module.finrank K (JetRing K 4 ⧸ jetIdeal x 4 c.generators) ≤ 10
  change _ + M.rank = 35 at hdim
  change 25 ≤ M.rank at hle
  omega

end
end QS.NineRowsGenericFibreProof
