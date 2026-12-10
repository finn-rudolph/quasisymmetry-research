module

public import QS.Defs.CertBranchJetAlgebra
public import QS.Lib.CertWeightedCodes
public import Mathlib.Data.Finsupp.Weight
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases

public section
namespace QS.Cert.BranchRank

/-- Codes indexing the actual columns of the checked matrix. -/
abbrev Col (e : ℕ) := ↥(columns e).toFinset

@[expose] def encode (a : Fin 3 →₀ ℕ) := a 0 + 256 * a 1 + 65536 * a 2

theorem degree_three (a : Fin 3 →₀ ℕ) : a.degree = a 0 + a 1 + a 2 := by
  rw [Finsupp.degree_eq_sum, Fin.sum_univ_three, add_assoc]

theorem degree_decode (m : ℕ) : (Place.codeExps 3 m).degree = localDegree m := by
  rw [degree_three]; rfl

theorem encode_decode {m : ℕ} (hm : m < 256^3) : encode (Place.codeExps 3 m) = m := by
  change digit m 0 + 256 * digit m 1 + 65536 * digit m 2 = m
  norm_num [digit] at hm ⊢
  omega

private theorem unpack {a s h : ℕ} (ha : a < 256) (hs : s < 256) (hh : h < 256) :
    let m := a + 256*s + 65536*h
    digit m 0 = a ∧ digit m 1 = s ∧ digit m 2 = h := by
  dsimp
  norm_num [digit]
  omega

theorem decode_encode {a : Fin 3 →₀ ℕ} (ha : a.degree < 256) :
    Place.codeExps 3 (encode a) = a := by
  rw [degree_three] at ha
  obtain ⟨h0,h1,h2⟩ := unpack (a := a 0) (s := a 1) (h := a 2) (by omega) (by omega) (by omega)
  ext i
  fin_cases i <;> assumption

theorem mem_columns {e m : ℕ} : m ∈ columns e ↔
    ∃ h s a : ℕ, a + s + h ≤ e ∧ a + 256*s + 65536*h = m := by
  simp only [columns, List.mem_flatMap, List.mem_range, List.mem_map]
  constructor
  · rintro ⟨h,hh,s,hs,a,ha,he⟩
    exact ⟨h,s,a,by omega,he⟩
  · rintro ⟨h,s,a,hle,he⟩
    exact ⟨h,by omega,s,by omega,a,by omega,he⟩

theorem col_bounds {e m : ℕ} (he : e < 256) (hm : m ∈ columns e) :
    m < 256^3 ∧ localDegree m ≤ e := by
  obtain ⟨h,s,a,hle,rfl⟩ := mem_columns.mp hm
  obtain ⟨h0,h1,h2⟩ := unpack (a := a) (s := s) (h := h) (by omega) (by omega) (by omega)
  exact ⟨by norm_num; omega, by simpa [localDegree,h0,h1,h2] using hle⟩

theorem encode_mem {e : ℕ} {a : Fin 3 →₀ ℕ} (h : a.degree ≤ e) : encode a ∈ columns e :=
  mem_columns.mpr ⟨a 2,a 1,a 0,degree_three a ▸ h,rfl⟩

@[expose] noncomputable def colExp {e : ℕ} (j : Col e) : Fin 3 →₀ ℕ := Place.codeExps 3 j.val

theorem col_degree {e : ℕ} (he : e < 256) (j : Col e) : (colExp j).degree ≤ e :=
  (degree_decode j.val).trans_le (col_bounds he (List.mem_toFinset.mp j.property)).2

theorem colExp_injective {e : ℕ} (he : e < 256) : Function.Injective (colExp (e := e)) := by
  intro i j h
  apply Subtype.ext
  exact Place.codeExps_inj (col_bounds he (List.mem_toFinset.mp i.property)).1
    (col_bounds he (List.mem_toFinset.mp j.property)).1 h

theorem colExp_surj {e : ℕ} (he : e < 256) {a : Fin 3 →₀ ℕ} (ha : a.degree ≤ e) :
    ∃ j : Col e, colExp j = a :=
  ⟨⟨encode a, List.mem_toFinset.mpr (encode_mem ha)⟩,decode_encode (ha.trans_lt he)⟩

private abbrev Triples (e : ℕ) := (h : Fin (e+1)) × (s : Fin (e-h.val+1)) × Fin (e-h.val-s.val+1)

private def pack {e : ℕ} (t : Triples e) : Col e :=
  ⟨t.2.2.val + 256*t.2.1.val + 65536*t.1.val, List.mem_toFinset.mpr <| mem_columns.mpr
    ⟨t.1.val,t.2.1.val,t.2.2.val,by have := t.1.isLt; have := t.2.1.isLt; have := t.2.2.isLt; omega,rfl⟩⟩

private theorem pack_bijective {e : ℕ} (he : e < 256) : Function.Bijective (pack (e := e)) := by
  constructor
  · rintro ⟨h,s,a⟩ ⟨h',s',a'⟩ hh
    have bounds {h : Fin (e+1)} {s : Fin (e-h.val+1)} {a : Fin (e-h.val-s.val+1)} :
        let m := a.val + 256*s.val + 65536*h.val
        digit m 0 = a.val ∧ digit m 1 = s.val ∧ digit m 2 = h.val :=
      unpack (by omega) (by omega) (by omega)
    have hi := bounds (a := a)
    have hj := bounds (a := a')
    have eqn := congrArg Subtype.val hh
    change a.val + 256*s.val + 65536*h.val = a'.val + 256*s'.val + 65536*h'.val at eqn
    dsimp only at hi hj
    rw [eqn] at hi
    obtain rfl : h = h' := Fin.ext (hi.2.2.symm.trans hj.2.2)
    obtain rfl : s = s' := Fin.ext (hi.2.1.symm.trans hj.2.1)
    obtain rfl : a = a' := Fin.ext (hi.1.symm.trans hj.1)
    rfl
  · intro j
    obtain ⟨h,s,a,hle,hm⟩ := mem_columns.mp (List.mem_toFinset.mp j.property)
    exact ⟨⟨⟨h,by omega⟩,⟨s,by dsimp; omega⟩,⟨a,by dsimp; omega⟩⟩,Subtype.ext hm⟩

private theorem sum_choose (e k : ℕ) :
    ∑ i : Fin (e+1), (e-i.val+k).choose k = (e+k+1).choose (k+1) := by
  induction e with
  | zero => simp
  | succ e ih =>
    rw [Fin.sum_univ_succ]
    simp only [Fin.val_zero, Nat.sub_zero, Fin.val_succ, Nat.succ_sub_succ_eq_sub, ih,
      Nat.succ_add, Nat.choose_succ_succ (e+k+1) k]

theorem card_columns {e : ℕ} (he : e < 256) : Fintype.card (Col e) = (e+3).choose 3 := by
  classical
  rw [← Fintype.card_congr (Equiv.ofBijective _ (pack_bijective he))]
  simp only [Triples, Fintype.card_sigma, Fintype.card_fin]
  calc
    _ = ∑ h : Fin (e+1), (e-h.val+2).choose 2 := by
      apply Finset.sum_congr rfl
      intro h _
      simpa using sum_choose (e-h.val) 1
    _ = _ := sum_choose e 2

end QS.Cert.BranchRank
