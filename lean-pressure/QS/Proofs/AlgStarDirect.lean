module

public import QS.Proofs.AlgStarCompute

/-! The direct check of X158 §3. In each convolution, first read n−i
as a natural number before asking for the corresponding coefficient.
This allows different summands to share a read of the same lower jet.
The operation is the identity on arbitrary jets. -/

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute

open Cert PressurePlace SeriesJet

noncomputable section

private def pick (a : Jet) : Jet := Nat.rec (a 0) fun i _ => a (i+1)

private theorem pick_eq (a : Jet) : pick a = a := by
  funext i
  cases i <;> rfl

private def conv (a b : Jet) : Jet := fun n =>
  SeriesJet.sum (fun i => (a i).mul (pick b (Nat.sub n i))) (Nat.succ n)

private theorem conv_eq : conv = SeriesJet.mul := by
  funext a b n
  simp only [conv,pick_eq,SeriesJet.mul]

private def applyForm (u : ℕ → Jet) : Formula → Jet
  | .c z => const z
  | .x i => u i
  | .add a b => add (applyForm u a) (applyForm u b)
  | .mul a b => conv (applyForm u a) (applyForm u b)

private theorem applyForm_eq (u : ℕ → Jet) : applyForm u = SeriesJet.subst u := by
  funext e
  induction e <;> simp only [applyForm,conv_eq,SeriesJet.subst, *]

/-- Collect the three equations coefficient by coefficient. -/
private theorem assemble (n : ℕ) (hf : all fields n = true)
    (hp : all pressure n = true) (ht : all transport n = true) : check n = true := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (all fields n && fields n) = true at hf
    change (all pressure n && pressure n) = true at hp
    change (all transport n && transport n) = true at ht
    change (check n && (fields n && pressure n && transport n)) = true
    rw [Bool.and_eq_true] at hf hp ht
    rw [ih hf.1 hp.1 ht.1,hf.2,hp.2,ht.2]
    rfl

-- Check the six components of the signed vector field through order 22.
set_option maxHeartbeats 200000000 in
private theorem field_eqs : all fields 23 = true := by
  unfold fields state expand extend solve
  simp only [← applyForm_eq]
  decide +kernel

-- The logarithmic law and the pressure pivot share the same R series.
set_option maxHeartbeats 200000000 in
private theorem pressure_eqs : (all pressure 23 && pole) = true := by
  unfold pole pressure modelW modelM state expand extend solve
  simp only [← applyForm_eq,← conv_eq]
  decide +kernel

-- Check the differentiated N equation through order 22, including its resonance.
set_option maxHeartbeats 200000000 in
private theorem transport_eqs : all transport 23 = true := by
  unfold transport modelN state expand extend solve
  simp only [← applyForm_eq,← conv_eq]
  decide +kernel

public theorem direct : (check 23 && pole) = true := by
  have hp := pressure_eqs
  rw [Bool.and_eq_true] at hp ⊢
  exact ⟨assemble 23 field_eqs hp.1 transport_eqs,hp.2⟩

end

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute
