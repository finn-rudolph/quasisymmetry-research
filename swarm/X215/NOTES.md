STATUS 09:26 | now: queued for incremental check of 29 | since last: drafted 29 and 30 in 7c05a49 | next: check both modules and audit dependencies

Work only in the pressure package on branch X215. The two assigned files
each give an `of_companions` implication and apply it to the frozen proofs.

* For 29 use the checked `Pressure.P6.taylorRowsThrough` from
  `CubicFirstExclusionTaylor` and X181's pointwise contradiction, then 26
  and 23 on the same interval.
* For 30 use X181's disk argument, the axis derivative in
  `DefiniteDiskScale`, and the similarity lemmas of `OneCircleSimilar`
  with spatial sign +1. Apply 08 in physical units.
* Run one command at a time with `SW_MEM_GB=5 swarm/sw lean-pressure X215`.
  Current command is `lake build QS.Proofs.PressureP6Rigidity`, output
  in `lean-pressure/scratch/X215-p6.log`. Next use `lake build QS.Proofs.DefiniteCircle`
  and `check.sh`. Check the AX and PROOF rows in the resulting
  `lean-pressure/.lake/check/axioms.out`. No inbox at this update.
