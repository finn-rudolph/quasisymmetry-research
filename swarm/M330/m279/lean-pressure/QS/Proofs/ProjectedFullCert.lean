module

public import QS.Data.ProjectedFullCert
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.NormNum

/-! M279 prototype. The last full-speed elimination of X313 (certificates.md, families full-0 and
full-1): the four lowered inputs `F, D, J, L` in `R, v, u` have no common real zero. The integer
identity `∑ hⱼ fⱼ = d` is checked in `QS.Data.ProjectedFullCert` by `decide +kernel`. -/

public section

namespace QS.Projected.FullCert

open QS.Cert

private theorem eval_const (x : ℕ → ℝ) (c : ℤ) : eval x [(c, 0)] = c := by
  simp [eval, mono]

/-- Branch `V = 0`: no real `R, v, u` make all four inputs vanish. -/
theorem no_zero0 (x : ℕ → ℝ) (hF : eval x in0F = 0) (hD : eval x in0D = 0)
    (hJ : eval x in0J = 0) (hL : eval x in0L = 0) : False := by
  have h := checkSum_sound x sum0 check0
  simp only [sum0, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hF, hD, hJ, hL,
    mul_zero, eval_const, zero_add] at h
  norm_num at h

/-- Branch `V = n(1 - 2AI²)/4`. -/
theorem no_zero1 (x : ℕ → ℝ) (hF : eval x in1F = 0) (hD : eval x in1D = 0)
    (hJ : eval x in1J = 0) (hL : eval x in1L = 0) : False := by
  have h := checkSum_sound x sum1 check1
  simp only [sum1, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hF, hD, hJ, hL,
    mul_zero, eval_const, zero_add] at h
  norm_num at h

end QS.Projected.FullCert
