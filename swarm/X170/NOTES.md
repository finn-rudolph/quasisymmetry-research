STATUS 20:57 | now: resonant line geometry and current on a sheared torus | since last: read rules, brief and named context | next: derive return shear and pressure constraints, compare transverse rational tests

# X170 working record

Started 2026-12-13 20:56 EST. Finish before 2026-12-14 01:56 EST. Only write in this directory. Run computations with `SW_MEM_GB=1 swarm/sw run X170 ...`. No inbox on first read. Before learning the lane's command rule I included two read-only git queries in the first command. All subsequent repository synchronization uses `swarm/sw sync`.

## Scope and starting checks

- [Brief](BRIEF.md), [R24](../../rounds/R24/aim.md), [open questions](../../OPEN_QUESTIONS.md). The target is a single nonconstant angular QS surface with nonzero shear, nonrotational field analytic in physical space including the axis, nested smooth surfaces. The time limit is the workstation limit in the brief.
- The resonant line integral in [the brief test](brief/resonant_shear.py) follows by differentiating `B^phi (partial_phi + iota partial_theta) F`. The derivative of the prefactor disappears and the full-period integral of the derivative of F_s vanishes. This proves the formula for M>0, not just the four samples. Vanishing of G through normal degree 1 is impossible at nonzero shear.
- X144's [flat force example](../X144/flat.md) has all spatial residual jets zero for fixed small negative gamma and exact QH trace. It precludes general finite-jet exclusions in those smooth data. It does not give residual zero away from the surface or settle analytic growth, and does not apply to resonant traces. X148's [deformation](../X148/shear.md) is formal in the shear. X150's [cylinder results](../X150/result.md) leave other rational slopes open. Start with the less explored resonant branch and compare the rational transverse problem after extracting the single-torus identities.
