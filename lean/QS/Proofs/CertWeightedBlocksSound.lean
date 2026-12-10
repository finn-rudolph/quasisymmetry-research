module

public import QS.Statements.CertWeightedBlocksSound
import QS.Lib.CertWeightedBlocks

public theorem QS.CertWeightedBlocksSound.proof : QS.CertWeightedBlocksSound :=
  QS.Cert.Place.blocks_spec
