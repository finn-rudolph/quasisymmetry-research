module

public import QS.Statements.BinormalSliceRigidity
public import QS.Statements.RankOneDisk
import QS.Proofs.RankOneDisk
import QS.Proofs.RankSliceDrift
import QS.Proofs.RankSlicePhysical

/-! Companion 15 (lane M233). Both parts use the free identities of 12 (second conjunct of
`QS.RankOneDisk`) only through the recentered `R₂₁`, which gives `4E' = -w d₃`.

* Part one: `RankSlice.part_one` (`RankSliceDrift.lean`), open through `RankSlice.moment_laws`
  (`RankSliceRows.lean`, the exact evaluation of `R₃₂, R₃₁`) and `RankSlice.drift_arc_S_const`
  (`RankSliceForcing.lean`, X156 §§2–4 with the drift).
* Part two: `RankSlice.part_two` (`RankSlicePhysical.lean`), open in addition through
  `RankSlice.slice_vanishes` (X157 §§1 (5), 2, 3, the slice estimate). -/

namespace QS.RankSlice

/-- Companion 15 from companion 12. -/
public theorem binormalSliceRigidity_of (h12 : RankOneDisk) : BinormalSliceRigidity :=
  ⟨part_one h12.2, part_two h12.2⟩

end QS.RankSlice

public theorem QS.BinormalSliceRigidity.proof : QS.BinormalSliceRigidity :=
  QS.RankSlice.binormalSliceRigidity_of QS.RankOneDisk.proof
