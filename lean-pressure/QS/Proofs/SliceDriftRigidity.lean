module

public import QS.Statements.BinormalSliceRigidity
import QS.Proofs.RankSliceDrift
import QS.Proofs.RankSlicePhysical
import QS.Lib.RankDiskFree

/-! An independent entry point for companion 15. Its two implications
only require the free identities of companion 12. The existence of a
gauged disk is a separate question. -/

public theorem QS.RankSlice.rigidity_from_free_identities : QS.BinormalSliceRigidity :=
  ⟨QS.RankSlice.part_one QS.RankDisk.freeIdentitiesOn,
   QS.RankSlice.part_two QS.RankDisk.freeIdentitiesOn⟩
