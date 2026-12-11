module

public import QS.Proofs.CurveNoPoleIImages
public import QS.Proofs.CurveNoPoleIPolynomial
import QS.Proofs.CertTwistClearSound
import QS.Lib.CertTwistedSubstitution
import QS.Lib.CertPlaceResidue
import QS.Proofs.M155ClearingR0XiAccept
import QS.Proofs.M155ClearingR1W12Accept
import QS.Proofs.M155ClearingR2W21Accept
import QS.Proofs.M155ClearingR3H04Accept
import QS.Proofs.M155ClearingR4H13Accept
import QS.Proofs.M155ClearingR5H22Accept
import QS.Proofs.M155ClearingR6H31Accept
import QS.Proofs.M155ClearingR7H40Accept
import QS.Proofs.M155ClearingC3Accept
import QS.Proofs.M155ClearingCvAccept
import QS.Proofs.M155ClearingW11Accept
import QS.Proofs.M155ClearingDaAccept

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert Cert.Place TStar HahnSeries LaurentSeries
noncomputable section

theorem clearings_spec : ∀ c ∈ clearings, checkClearing c = true ∧ c.arity = 38 := by
  simp only [clearings,List.forall_mem_cons]
  exact ⟨⟨M155ClearingR0XiAccept.proof,rfl⟩,
    ⟨M155ClearingR1W12Accept.proof,rfl⟩,
    ⟨M155ClearingR2W21Accept.proof,rfl⟩,
    ⟨M155ClearingR3H04Accept.proof,rfl⟩,
    ⟨M155ClearingR4H13Accept.proof,rfl⟩,
    ⟨M155ClearingR5H22Accept.proof,rfl⟩,
    ⟨M155ClearingR6H31Accept.proof,rfl⟩,
    ⟨M155ClearingR7H40Accept.proof,rfl⟩,
    ⟨M155ClearingC3Accept.proof,rfl⟩,
    ⟨M155ClearingCvAccept.proof,rfl⟩,
    ⟨M155ClearingW11Accept.proof,rfl⟩,
    ⟨M155ClearingDaAccept.proof,rfl⟩,by simp⟩

private theorem bounds {c : Clearing} (hc : checkClearing c = true) :
    (∀ t ∈ c.result.num, t.2 < 256^c.arity) ∧
    (∀ t ∈ c.result.num, ∀ i : ℕ, 4 ≤ i → i < 10 → digit t.2 i = 0) := by
  simp only [checkClearing,Id.run] at hc
  split at hc
  · contradiction
  rename_i ha
  simp only [Bool.not_eq_true',Bool.not_eq_false,Bool.and_eq_true,decide_eq_true_eq] at ha
  have hv := ha.1.1.2
  simp only [Poly.valid,Bool.and_eq_true] at hv
  split at hc
  · contradiction
  rename_i hb
  simp only [Bool.not_eq_true',Bool.not_eq_false,List.all_eq_true,beq_iff_eq] at hb
  refine ⟨fun t ht => (termsFit_spec hv.2 t ht).2.1, ?_⟩
  intro t ht i hlo hhi
  apply hb t ht i
  interval_cases i <;> decide

private theorem map_qeval {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (p : Place.Poly) : f (p.qeval x) = p.qeval (f ∘ x) := by
  have hh : f.comp (algebraMap ℚ A) = algebraMap ℚ B := Subsingleton.elim _ _
  simp only [Place.Poly.qeval,map_mul,← RingHom.comp_apply,hh]
  unfold Cert.eval
  simp [map_list_sum,Function.comp_def,List.map_map,mono,map_prod]

/-- A chart germ satisfying the true-jet source equations realizes every finite
coefficient certificate of its chart. The omitted inverse letters have zero digits. -/
theorem Canonical.finiteSolution {ch k ψ V} (h : Canonical ch k ψ V)
    (hs : ∀ c ∈ clearings, ψ (c.source.qeval (clearingLetters k false)) = 0) :
    FiniteSolution ch (seriesPoint ch k ψ V) := by
  refine ⟨h.windows,h.speed_expr,?_,h.guards⟩
  intro c hc
  obtain ⟨ha,hn⟩ := clearings_spec c hc
  obtain ⟨hm,hi⟩ := bounds ha
  let y := ψ.toRingHom ∘ clearingLetters k true
  unfold curveValue
  rw [chartPolynomial_value _ _ _ _ _ y c.result
    (fun t ht => by simpa only [ch.images_length,← hn] using hm t ht)
    (fun t ht i hil hd => h.image_eq i hil (by by_contra! H; exact hd (hi t ht i H.1 H.2)))]
  let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  rw [← qeval_eq_value,← map_qeval]
  have he := CertTwistClearSound.proof c ha k
  change c.result.qeval (clearingLetters k true) = _ * c.source.qeval (clearingLetters k false) at he
  change ψ (c.result.qeval (clearingLetters k true)) = 0
  rw [he,map_mul,hs c hc,mul_zero]

end
end QS.CurveNoPoleIProof
