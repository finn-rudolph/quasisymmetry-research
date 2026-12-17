module

public import QS.Lib.AlgLargeTiltEdge
public import QS.Proofs.AlgIsotropicArc

/-! Independent inputs for both applications. The two conditional
proofs do not import this file. During integration replace the three
declarations below by the indicated proof terms. -/

public section

namespace QS.LargeTilt.Inputs

/-- X292. Use Isotropic.Check.rigid Isotropic.Check.direct. -/
theorem signed : QS.Isotropic.Rigid := sorry

/-- X305. Use QS.LargeTilt.classification. -/
theorem origin : Classification := sorry

/-- X306. Use QS.LargeTilt.edgeClassification. -/
theorem endpoint : EdgeClassification := sorry

end QS.LargeTilt.Inputs
