STATUS 10:16 | now: package axiom audit in progress | since last: both proofs and full build passed | next: compare the 29 and 30 dependency lists

Work only in the pressure package on branch X215. The two assigned files
each give an `of_companions` implication and apply it to the frozen proofs.

* For 29 use the checked `Pressure.P6.taylorRowsThrough` from
  `CubicFirstExclusionTaylor` and X181's pointwise contradiction, then 26
  and 23 on the same interval.
* For 30 use X181's disk argument, the axis derivative in
  `DefiniteDiskScale`, and the similarity lemmas of `OneCircleSimilar`
  with spatial sign +1. Apply 08 in physical units.
* Code commit 7c05a49. The two targeted builds passed. The run of
  `SW_MEM_GB=5 SW_TIMEOUT=3600 PYTHONUNBUFFERED=1 swarm/sw lean-pressure X215 check.sh`
  at f9bc18d is in step 4. Poll `lean-pressure/scratch/X215-check.log`.
  Check the AX and PROOF rows in `lean-pressure/.lake/check/axioms.out`.
  No inbox at this update.
