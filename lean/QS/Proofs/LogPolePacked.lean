module

public import QS.Proofs.LogPoleExpressions
import Mathlib.Tactic

/-! Read the two homogenizing degrees directly from the frozen base-24 codes.
The length guard verifies the fuel bound before the packed comparison is used. -/

@[expose] public section
namespace QS.TStar.LogPole.Symbolic
open ChartWords

def packedDegree : ℕ → ℕ → ℤ × ℤ
  | 0, _ => (0,0)
  | n+1, m =>
    bif Nat.beq m 0 then (0,0) else
      let k := m-1
      let i : Fin 24 := ⟨k%24,Nat.mod_lt _ (by decide)⟩
      let d := packedDegree n (k/24)
      (tWeight i + d.1,wWeight i + d.2)

theorem packed_degree (n m : ℕ) (h : m < 24^n) :
    packedDegree n m = (weight tWeight (factors m),weight wWeight (factors m)) := by
  induction n generalizing m with
  | zero =>
    have := Nat.lt_one_iff.mp h
    simp [this,packedDegree,factors,weight]
  | succ n ih =>
    cases m with
    | zero => simp [packedDegree,factors,weight]
    | succ m =>
      have hm : m/24 < 24^n := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by rw [← pow_succ]; omega)
      simp [packedDegree,Cert.factors_succ,ih _ hm,weight]

def selectPacked (i j : ℕ) (m : ℕ) : Bool :=
  let d := packedDegree 32 m
  (i : ℤ) - d.1 < 2 || (j : ℤ) ≤ d.2

def validPacked (i j : ℕ) (m : ℕ) : Bool :=
  let d := packedDegree 32 m
  m < 24^32 && d.1 ≤ i && d.2 ≤ j

def smallTable (i j : ℕ) (T : TermTable) : TermTable where
  scale := T.scale
  chunks := T.chunks.map fun l => l.filter fun m => selectPacked i j m.2

def validTable (i j : ℕ) (T : TermTable) := T.chunks.all fun l => l.all fun m => validPacked i j m.2

theorem small_spec (i j : ℕ) (T : TermTable) (v : validTable i j T) :
    words (smallTable i j T) = kept i j T ∧
    bounded (words T) tWeight i ∧ bounded (words T) wWeight j := by
  have H : ∀ l ∈ T.chunks, ∀ u ∈ l, u.2 < 24^32 ∧
      weight tWeight (factors u.2) ≤ i ∧ weight wWeight (factors u.2) ≤ j := by
    intro l hl u hu
    have e := List.all_eq_true.mp (List.all_eq_true.mp v l hl) u hu
    simp only [validPacked,Bool.and_eq_true,decide_eq_true_eq] at e
    rw [packed_degree _ _ e.1.1] at e
    exact ⟨e.1.1,e.1.2,e.2⟩
  constructor
  · simp only [smallTable,words,kept,List.flatMap_map,List.filter_flatMap]
    apply List.flatMap_congr
    intro l hl
    have Hl := H l hl
    clear hl
    induction l with
    | nil => rfl
    | cons u l ih =>
      have hh := Hl u List.mem_cons_self
      have ek : keep i j (T.scale*u.1,factors u.2) = selectPacked i j u.2 := by
        simp only [keep,offset,selectPacked,packed_degree _ _ hh.1]
        apply Bool.eq_iff_iff.mpr
        simp [Bool.or_eq_true]
      have htail := ih (fun v hv => Hl v (.tail _ hv))
      cases e : selectPacked i j u.2 <;> simp_all
  · constructor <;> apply List.all_eq_true.mpr <;> intro u hu <;>
      obtain ⟨l,hl,hu⟩ := List.mem_flatMap.mp hu <;>
      obtain ⟨v,hv,rfl⟩ := List.mem_map.mp hu
    · exact decide_eq_true (H l hl v hv).2.1
    · exact decide_eq_true (H l hl v hv).2.2

end QS.TStar.LogPole.Symbolic
