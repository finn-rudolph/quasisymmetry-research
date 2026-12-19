module

public import QS.Statements.ParticularPlaces_witness
import QS.Proofs.HalfSpeedExampleWitness
import QS.Proofs.ConstantTiltExamplePlaces
import QS.Proofs.ConstantTiltExampleCheck

namespace QS

/-- Both examples of companion 21, each with its places taken in the
field of the eight lower germs at the real center zero. -/
public theorem ParticularPlaces_witness.proof : ParticularPlaces_witness :=
  ⟨HalfSpeedExample.places, ConstantTiltExample.places ConstantTiltExample.rows⟩

end QS
