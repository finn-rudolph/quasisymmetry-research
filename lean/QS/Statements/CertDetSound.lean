module

public import QS.Defs.CertMinor
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertElimDet.md`, statement 4 (inventory kind 8, small exact determinants;
`swarm/M173/result.md` §3, "Also"). If the determinant check passes, the determinant of the stored matrix is the
stored integer. -/
def CertDetSound : Prop :=
  ∀ c : DetCert, detCheck c = true → (detMat c).det = c.det

end QS
