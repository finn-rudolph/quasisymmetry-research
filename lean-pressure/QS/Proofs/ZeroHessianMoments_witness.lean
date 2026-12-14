module

public import QS.Statements.ZeroHessianMoments_witness
import QS.Proofs.ZeroMomentExampleFilling
import QS.Proofs.ZeroMomentExampleMoments
import QS.Proofs.ZeroMomentExampleMeridian
import QS.Proofs.FillingExampleCalculus
import QS.Proofs.RotationExampleAction

/-! Lane M224. The signed witnesses of 09 (`statements/ZeroHessianMoments.md`, Witnesses).

The label `v` of X154 (87) at `k = 2` and the small solid with its leaf charts are the two open
lemmas `exists_meridianLabel` (`QS.Proofs.ZeroMomentExampleMeridian`, the Grad–Shafranov
problem in meridian coordinates; it gives `exists_signedLabel`) and `exists_signedSolid`
(`QS.Proofs.ZeroMomentExampleLabel`).
Everything else is proved: the equilibrium, filling, core data and rank-zero signature
(`ZeroMomentExampleFilling`), the axis orbit (`ZeroMomentExampleCircle`) and the moment data at
shear one (`ZeroMomentExampleMoments`). -/

open QS.ZeroMomentExample in
public theorem QS.ZeroHessianMoments_witness.proof : QS.ZeroHessianMoments_witness := by
  intro p₀ ε hε
  obtain ⟨W₀, v, h⟩ := exists_signedLabel
  obtain ⟨W, b, hW, hg, hch⟩ := exists_signedSolid h
  refine ⟨W, b, v, hg.pos, fun x hx => h.q_pos x (hW hx), h.smooth.mono hW,
    h.isAngularFilling hW hg hε p₀ (hch ε hε), h.hasCoreData hW hg hε p₀ (hch ε hε),
    h.hasPrimitiveSignature hε, isClosedCurve_ηc, range_ηc, fun l => ?_,
    h.hasPhysicalMoments ε⟩
  show deriv ηc l = QS.FillingExample.rankOneField (prim ε v) (ηc l)
  rw [h.field_on_Γ ε (ηc_mem_Γ l), deriv_ηc, QS.RotationExample.cross_north_apply]
  simp [ηc]
