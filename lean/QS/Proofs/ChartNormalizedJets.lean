module

public import QS.Proofs.ChartJetPacked
public import QS.Proofs.ChartJetStepR2
public import QS.Proofs.ChartJetStepR3
public import QS.Proofs.ChartJetStepR4
public import QS.Proofs.ChartJetStepR5
public import QS.Proofs.ChartJetStepR6
public import QS.Proofs.ChartJetStepS2
public import QS.Proofs.ChartJetStepS3
public import QS.Proofs.ChartJetStepS4
public import QS.Proofs.ChartJetStepS5

public section

namespace QS.Cert.ChartJet

theorem packed_r1 (k : TStar.Constants ℂ) : Packed k r1 r1Den 0 (ChartRows.ringJet k false 1) := by
  change eval (chartVal k) [((1 : ℤ), (256 : ℕ)^(4 : ℕ))] = _
  simp only [eval_cons, eval_nil, Int.cast_one, one_mul, add_zero, mono_unit]
  simp only [r1Den, Nat.cast_one, pow_zero, one_mul]
  rfl

theorem packed_r2 (k : TStar.Constants ℂ) : Packed k r2 r2Den 1 (ChartRows.ringJet k false 2) := by
  exact packed_next k (j := 4) (d' := r2Den) (by decide +kernel) (by decide +kernel) step_r1 (by decide +kernel) (by decide +kernel) (packed_r1 k)

theorem packed_r3 (k : TStar.Constants ℂ) : Packed k r3 r3Den 2 (ChartRows.ringJet k false 3) := by
  exact packed_next k (j := 4) (d' := r3Den) (by decide +kernel) (by decide +kernel) step_r2 (by decide +kernel) (by decide +kernel) (packed_r2 k)

theorem packed_r4 (k : TStar.Constants ℂ) : Packed k r4 r4Den 3 (ChartRows.ringJet k false 4) := by
  exact packed_next k (j := 4) (d' := r4Den) (by decide +kernel) (by decide +kernel) step_r3 (by decide +kernel) (by decide +kernel) (packed_r3 k)

theorem packed_r5 (k : TStar.Constants ℂ) : Packed k r5 r5Den 4 (ChartRows.ringJet k false 5) := by
  exact packed_next k (j := 4) (d' := r5Den) (by decide +kernel) (by decide +kernel) step_r4 (by decide +kernel) (by decide +kernel) (packed_r4 k)

theorem packed_r6 (k : TStar.Constants ℂ) : Packed k r6 r6Den 5 (ChartRows.ringJet k false 6) := by
  exact packed_next k (j := 4) (d' := r6Den) (by decide +kernel) (by decide +kernel) step_r5 (by decide +kernel) (by decide +kernel) (packed_r5 k)

theorem packed_s1 (k : TStar.Constants ℂ) : Packed k s1 s1Den 0 (ChartRows.ringJet k true 1) := by
  change eval (chartVal k) [((1 : ℤ), (256 : ℕ)^(5 : ℕ))] = _
  simp only [eval_cons, eval_nil, Int.cast_one, one_mul, add_zero, mono_unit]
  simp only [s1Den, Nat.cast_one, pow_zero, one_mul]
  rfl

theorem packed_s2 (k : TStar.Constants ℂ) : Packed k s2 s2Den 1 (ChartRows.ringJet k true 2) := by
  exact packed_next k (j := 5) (d' := s2Den) (by decide +kernel) (by decide +kernel) step_s1 (by decide +kernel) (by decide +kernel) (packed_s1 k)

theorem packed_s3 (k : TStar.Constants ℂ) : Packed k s3 s3Den 2 (ChartRows.ringJet k true 3) := by
  exact packed_next k (j := 5) (d' := s3Den) (by decide +kernel) (by decide +kernel) step_s2 (by decide +kernel) (by decide +kernel) (packed_s2 k)

theorem packed_s4 (k : TStar.Constants ℂ) : Packed k s4 s4Den 3 (ChartRows.ringJet k true 4) := by
  exact packed_next k (j := 5) (d' := s4Den) (by decide +kernel) (by decide +kernel) step_s3 (by decide +kernel) (by decide +kernel) (packed_s3 k)

theorem packed_s5 (k : TStar.Constants ℂ) : Packed k s5 s5Den 4 (ChartRows.ringJet k true 5) := by
  exact packed_next k (j := 5) (d' := s5Den) (by decide +kernel) (by decide +kernel) step_s4 (by decide +kernel) (by decide +kernel) (packed_s4 k)

end QS.Cert.ChartJet
