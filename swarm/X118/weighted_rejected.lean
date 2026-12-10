module

import QS.Statements.M152StaticM148Prop3Side1W1Weights
import QS.Statements.M152StaticM148Prop3Side1W3Weights
import QS.Statements.M152StaticM148Prop3Side2W3Weights
import QS.Statements.M152StaticM148Prop2Weights
import QS.Statements.M152StaticM148Prop3Side2W1Weights
import QS.Statements.M152StaticM148Prop3Side1W2Weights
import QS.Statements.M152StaticM148Prop3Side2W2Weights
import QS.Statements.M152StaticM14664ScalingWeights

/-! Run against archived certificate source 5f535a9. These 26 equalities record the
kernel's rejection of the original band export. The regenerated export is at 64004e6. -/

namespace QS

example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W1WeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W1WeightsL1.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W1WeightsX.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W3WeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W3WeightsL1.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W3WeightsX.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W3WeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W3WeightsL1.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W3WeightsX.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop2WeightsT3.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop2WeightsT5.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W1WeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W1WeightsL1.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W1WeightsX.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W2WeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W2WeightsL1.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side1W2WeightsX.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W2WeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W2WeightsL1.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM148Prop3Side2W2WeightsX.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM14664ScalingWeightsL0.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM14664ScalingWeightsL3.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM14664ScalingWeightsL4.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM14664ScalingWeightsL5.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM14664ScalingWeightsL6.cert = false := by decide +kernel
example : Cert.Place.checkBlocks Cert.Data.M152StaticM14664ScalingWeightsL7.cert = false := by decide +kernel

end QS
