STATUS 10:20 | now: finished 29 and 30 modulo upstream proofs | since last: pressure check passed, same 45 open dependencies for both | next: referee review

Work only in the pressure package on branch X215. The two assigned files
each give an `of_companions` implication and apply it to the frozen proofs.

* For 29 use the checked `Pressure.P6.taylorRowsThrough` from
  `CubicFirstExclusionTaylor` and X181's pointwise contradiction, then 26
  and 23 on the same interval.
* For 30 use X181's disk argument, the axis derivative in
  `DefiniteDiskScale`, and the similarity lemmas of `OneCircleSimilar`
  with spatial sign +1. Apply 08 in physical units.
* Code commit 7c05a49. Both targeted builds and the incremental pressure
  check passed. The AX rows for both conditional proofs use only the
  standard axioms. See [result](result.md) and [audit](check.txt).
  No inbox at this update. No outstanding runs.
