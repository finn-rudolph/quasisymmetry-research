module

public import QS.Proofs.AlgFastRowsTests

/-! The first residual test uses only the first jet. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Rows.Code.Low

open ActiveClock Packed

noncomputable section

def bCode := times (const (-4096*360*32)) (times (v 0) (v 2))

theorem check_one : check (pick 1 nr) bCode = true := by decide +kernel

variable {F : Type} [Field F] [Algebra ℂ F] {p : PressureData} {s : ℝ}
  {w : Frame p s F}

theorem first (h : Tests w) : w.V.coeff 1 = 0 := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have he := check_eq (point w) check_one
  have ho : (pick 1 nr).ok = true ∧ bCode.ok = true := by
    have hc := check_one
    simp only [check,Bool.and_eq_true] at hc
    exact hc.1
  have hb : Gives (point w) bCode (((-4096*360*32:ℤ):F) * (point w 0 * point w 2)) :=
    (num _ _).mul ((var _ _).mul (var _ _))
  rw [h.one ho.1,hb ho.2,(vals w).one,one_mul] at he
  change (0:F) = _ * w.V.coeff 1 at he
  exact (mul_eq_zero.mp he.symm).resolve_left (by norm_num)

end

end QS.ParticularAlg.Fast.Rows.Code.Low
