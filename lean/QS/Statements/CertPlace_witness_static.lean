module

public import QS.Data.CertPlaceStatic

@[expose] public section

namespace QS

open Cert.Place Cert.Place.Examples

/-- Kind 11 on real data (`swarm/M152/cert/static_M146_6.4_scaling.json`, residual L0 = R0_Xi; English
text `lean/statements/CertPlaceSound.md`, Witnesses). The checker accepts the stored leading form of R0_Xi
(768 terms) at its top weight 3, as one polynomial in X91's alphabet and in 8 blocks, and the certificate's
closing identity; it rejects a changed form, R0_Xi with a term `omF a^3` added (as M152's `--mutate-row`),
the top weights 2 and 4, a block sum with a changed form, a form that ignores Laurent cancellation
(`t ti a + a` against `a`), and the forms `1` and `t ti - 1` for the zero polynomial `t ti - 1` (the
second is what a checker without Laurent normalization would accept). -/
def CertPlace_witness_static : Prop :=
  chartWeights staticWeights staticR0 staticDegree staticForm = true ∧
  checkBlocks staticBlocks = true ∧
  staticClosing = true ∧
  chartWeights staticWeights staticR0 staticDegree staticFormChanged = false ∧
  chartWeights staticWeights staticR0Mutated staticDegree staticForm = false ∧
  chartWeights staticWeights staticR0 (staticDegree - 1) staticForm = false ∧
  chartWeights staticWeights staticR0 (staticDegree + 1) staticForm = false ∧
  checkBlocks { staticBlocks with form := staticFormChanged } = false ∧
  chartWeights staticWeights cancelSource 1 cancelForm = true ∧
  chartWeights staticWeights cancelSource 1 cancelHalf = false ∧
  chartWeights staticWeights cancelZero 0 cancelOne = false ∧
  chartWeights staticWeights cancelZero 0 cancelZero = false

end QS
