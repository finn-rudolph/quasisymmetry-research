module

public import QS.Lib.CertMinorSelection
public import QS.Lib.CertMinorWord

public section
namespace QS.Cert.Packed
open ModArith

/-- Contribution of a selected sparse entry, before adding the salt. -/
@[expose] noncomputable def contribution (p N : ℕ) (om : List ℕ) (e : ℕ × ℤ) : ℕ :=
  if e.1 ∈ om then 0 else modZ p e.2 * radix^(N - (e.1 - before om e.1))

private theorem addSlot_eq (p slot : ℕ) (v : ℤ) (t : Option ℕ) :
    addSlot p slotW slot v t = t.map (fun z => modZ p v * radix^slot + z) := by
  cases t with
  | none => rfl
  | some t =>
    change some ((modZ p v <<< (slot*72))+t) = _
    rw [Nat.shiftLeft_eq, Nat.mul_comm slot 72, pow_mul]; rfl

private theorem pack_cons (p N nc salt fuel cnt lo : ℕ) (e : ℕ × ℤ) (es : List (ℕ × ℤ)) (om : List ℕ) :
    packOmit p slotW N nc salt (fuel+1) (e::es) om cnt lo =
    if lo ≤ e.1 ∧ e.1 < nc then
      match om with
      | [] => addSlot p slotW (N-(e.1-cnt)) e.2 (packOmit p slotW N nc salt fuel es [] cnt (e.1+1))
      | o::os => if o < e.1 then packOmit p slotW N nc salt fuel (e::es) os (cnt+1) lo
                 else if o = e.1 then packOmit p slotW N nc salt fuel es (o::os) cnt (e.1+1)
                 else addSlot p slotW (N-(e.1-cnt)) e.2 (packOmit p slotW N nc salt fuel es (o::os) cnt (e.1+1))
    else none := by
  cases om <;> simp [packOmit, Nat.ble_eq, Nat.blt_eq, Nat.beq_eq]

private theorem addSlot_some {p N : ℕ} {v : ℤ} {t : Option ℕ} {z : ℕ} (h : addSlot p slotW N v t = some z) :
    ∃ b, t = some b ∧ z = modZ p v * radix^N + b := by
  rw [addSlot_eq] at h
  cases t <;> simp_all

theorem packOmit_spec (p N nc salt fuel : ℕ) (es : List (ℕ × ℤ)) (om : List ℕ) (cnt lo z : ℕ)
    (h : packOmit p slotW N nc salt fuel es om cnt lo = some z) :
    es.Pairwise (fun e f => e.1 < f.1) ∧ (∀ e ∈ es, lo ≤ e.1 ∧ e.1 < nc) ∧
    ∀ past : List ℕ, past.length = cnt → om.Pairwise (· < ·) →
      (∀ o ∈ past, ∀ e ∈ es, o < e.1) → z = (es.map (contribution p N (past ++ om))).sum + salt := by
  induction fuel generalizing es om cnt lo z with
  | zero => contradiction
  | succ k ih =>
    cases es with
    | nil =>
      change some salt = some z at h
      obtain rfl := Option.some.inj h
      simp
    | cons e es =>
      rw [pack_cons] at h
      split at h
      next hg =>
        have extend {z' : ℕ} (ht : packOmit p slotW N nc salt k es om cnt (e.1+1) = some z')
            (hw : ∀ past : List ℕ, past.length = cnt → om.Pairwise (· < ·) →
              (∀ o ∈ past, ∀ f ∈ e::es, o < f.1) → z = contribution p N (past++om) e + z') :
            (e::es).Pairwise (fun e f => e.1 < f.1) ∧ (∀ f ∈ e::es, lo ≤ f.1 ∧ f.1 < nc) ∧
            ∀ past : List ℕ, past.length = cnt → om.Pairwise (· < ·) →
              (∀ o ∈ past, ∀ f ∈ e::es, o < f.1) → z = ((e::es).map (contribution p N (past++om))).sum+salt := by
          have ⟨hs,hb,hw'⟩ := ih _ _ _ _ _ ht
          refine ⟨List.pairwise_cons.mpr ⟨fun f hf => (hb f hf).1,hs⟩, ?_, ?_⟩
          · intro f hf
            rcases List.mem_cons.mp hf with rfl | hf
            · exact hg
            · have := hb f hf; omega
          · intro past hp ho hpe
            rw [hw past hp ho hpe, hw' past hp ho (fun o h f hf => hpe o h f (List.mem_cons_of_mem _ hf))]
            simp [Nat.add_assoc]
        have emit (hv : addSlot p slotW (N-(e.1-cnt)) e.2 (packOmit p slotW N nc salt k es om cnt (e.1+1)) = some z)
            (hom : om.Pairwise (· < ·) → ∀ o ∈ om, e.1 < o) :
            (e::es).Pairwise (fun e f => e.1 < f.1) ∧ (∀ f ∈ e::es, lo ≤ f.1 ∧ f.1 < nc) ∧
            ∀ past : List ℕ, past.length = cnt → om.Pairwise (· < ·) →
              (∀ o ∈ past, ∀ f ∈ e::es, o < f.1) → z = ((e::es).map (contribution p N (past++om))).sum+salt := by
          obtain ⟨z',ht,hw⟩ := addSlot_some hv
          apply extend ht
          intro past hp ho hpe
          have hpa := fun o (ho : o ∈ past) => hpe o ho e (by simp)
          have hn : e.1 ∉ past++om := by
            intro he; rcases List.mem_append.mp he with he | he
            · exact (Nat.lt_irrefl _) (hpa _ he)
            · exact (Nat.lt_irrefl _) (hom ho _ he)
          have hcount : before (past++om) e.1 = cnt := by
            unfold before
            rw [List.filter_append, List.filter_eq_self.mpr (fun a ha => by simpa using hpa a ha),
              List.filter_eq_nil_iff.mpr (fun a ha => by simpa using (hom ho a ha).le)]
            simpa using hp
          simpa [contribution, hn, hcount] using hw
        cases om with
        | nil => exact emit h (by simp)
        | cons o os =>
          by_cases ho : o < e.1
          · simp only [ho, ↓reduceIte] at h
            have ⟨hs,hb,hw⟩ := ih _ _ _ _ _ h
            refine ⟨hs,hb,fun past hp hom hpe => ?_⟩
            have hnew : ∀ a ∈ past++[o], ∀ f ∈ e::es, a < f.1 := by
              intro a ha f hf
              rcases List.mem_append.mp ha with ha | ha
              · exact hpe a ha f hf
              · obtain rfl : a = o := by simpa using ha
                rcases List.mem_cons.mp hf with rfl | hf
                · exact ho
                · exact ho.trans ((List.pairwise_cons.mp hs).1 f hf)
            simpa [List.append_assoc] using hw (past++[o]) (by simp [hp]) (List.pairwise_cons.mp hom).2 hnew
          · by_cases he : o = e.1
            · simp [he] at h
              apply extend (by simpa [he] using h)
              intro past _ _ _; simp [contribution, he]
            · apply emit (by simpa [ho,he] using h)
              intro hom a ha
              have heo : e.1 < o := by omega
              rcases List.mem_cons.mp ha with rfl | ha
              · exact heo
              · exact heo.trans ((List.pairwise_cons.mp hom).1 a ha)
      next => contradiction

end QS.Cert.Packed
