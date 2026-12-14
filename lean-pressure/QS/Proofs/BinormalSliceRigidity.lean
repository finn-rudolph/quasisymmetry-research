module

public import QS.Statements.BinormalSliceRigidity
public import QS.Statements.RankOneDisk
import QS.Proofs.RankOneDisk
import QS.Proofs.RankSliceDrift
import QS.Proofs.RankSlicePhysical

/-! Companion 15 (lane M233). Both parts use 12 only through its second conjunct, the free
identities `FreeIdentitiesOn`, and from them only the recentered `R₂₁`, which gives
`4E' = -w d₃`.

* Part one: `RankSlice.part_one` (`RankSliceDrift.lean`), open through `RankSlice.row_identities`
  (`RankSliceRows.lean`, the exact evaluation of `R₃₂, R₃₁`; `moment_laws` is proved from it) and
  `RankSlice.drift_arc_S_const` (`RankSliceForcing.lean`, X156 §§2–4 with the drift).
* Part two: `RankSlice.part_two` (`RankSlicePhysical.lean`), open in addition through
  `RankSlice.slice_vanishes` (X157 §§1 (5), 2, 3, the slice estimate).

`binormalSliceRigidity_of_free` takes the free identities alone. Lane M225 proves them without
`sorry` (`QS.RankDisk.freeIdentitiesOn` in `QS/Lib/RankDiskFree.lean`, same type as the
hypothesis). Once that module is integrated, `proof` can be
`binormalSliceRigidity_of_free QS.RankDisk.freeIdentitiesOn`. Then 15 no longer depends on the
open physical lemmas of 12. -/

namespace QS.RankSlice

/-- Companion 15 from the free identities of 12 (its second conjunct). -/
public theorem binormalSliceRigidity_of_free
    (free : ∀ (d : RankOne.Data) (J : Set ℝ), d.RegularOn J → d.RiccatiOn J →
      d.FreeIdentitiesOn J) : BinormalSliceRigidity :=
  ⟨part_one free, part_two free⟩

/-- Companion 15 from companion 12. -/
public theorem binormalSliceRigidity_of (h12 : RankOneDisk) : BinormalSliceRigidity :=
  binormalSliceRigidity_of_free h12.2

end QS.RankSlice

public theorem QS.BinormalSliceRigidity.proof : QS.BinormalSliceRigidity :=
  QS.RankSlice.binormalSliceRigidity_of QS.RankOneDisk.proof
