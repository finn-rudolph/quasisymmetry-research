STATUS 03:14 | now: done, result.md written | since last: both 08 declarations proved, check PASS at 2606e89, axioms propext/choice/Quot.sound | next: none
# M195 notes

Done. See result.md. Both `QS.ClosedFrenetCircle.proof` and `QS.ClosedFrenetCircle_witness.proof` are proved
(no sorry); `swarm/sw lean-pressure M195 check.sh` PASS on 2606e89 (evidence/check.txt).

Files (all new, no port from lean/):
- lean-pressure/QS/Lib/FrenetCross.lean: coordinates, cross algebra, frame decomposition, Leibniz rule for cross.
- lean-pressure/QS/Lib/FrenetPlanar.lean: rotation ODE, circle coverage, tangent on a circle.
- lean-pressure/QS/Lib/FrenetFrame.lean: Frenet equations under HasConstantFrenetData.
- lean-pressure/QS/Lib/FrenetVec3.lean: calculus of !₂[f, g, h].
- lean-pressure/QS/Proofs/ClosedFrenetCircleClosure.lean: τ = 0, circle, P = 2π/κ, rotation form, whole turns.
- lean-pressure/QS/Proofs/ClosedFrenetCircleOrbit.lean: corollary, rotation form of the orbit.
- lean-pressure/QS/Proofs/ClosedFrenetCircle{,_witness}.lean: the two proofs.
- lean-pressure/QS/Tests/ClosedFrenetCircleChecks.lean: orientation (−e selected) and period checks on the witness.

No comparator.json in lean-pressure/, so --comparator was not run.
