# X298 · Definite circle witness (30)

**Proved** `QS.DefiniteCircle_witness.proof` at `71fb2322409bdf605746ae341a656de88aba1fc2`.
The actual frozen field and label satisfy all three assertions on the specified
solid for every real constant pressure and both signs. There are no new or
inherited open lemmas, mathematical gaps or proposed statement changes.

## Proof route

- [Geometry](../../lean-pressure/QS/Proofs/DefiniteExampleGeometry.lean) uses
  the disk coordinates $2(q-4,-2\sqrt{6-q}\,z)$. The label is one quarter
  of their squared norm. The explicit inverse and `CoreExample.IsMeridianChart`
  give the whole solid. Closed sublevels are compact. Minimizing $s$ outside
  a neighborhood of the axis proves shrinking.
- [Field](../../lean-pressure/QS/Proofs/DefiniteExampleField.lean) derives
  the Cartesian components from the frozen gradient formula. The same
  derivatives give zero divergence and $\operatorname{curl} B=48\epsilon B/A$.
  The latter identity implies force balance for any constant pressure.
- [Chart](../../lean-pressure/QS/Proofs/DefiniteExampleChart.lean) restricts
  the solid chart to the circle of radius $2r$ for $0<r<1/2$. This gives the
  full level $s=r^2$ and both angle identifications. With
  $\sigma=\sqrt{2-r\cos\alpha}$, the meridian derivative is
  $\epsilon(B-AK/q)/(8\sigma)$.
- [Leaf](../../lean-pressure/QS/Proofs/DefiniteExampleLeaf.lean) supplies the
  joint angles explicitly. On $bB+cK$ the two forms give $bF+cA$ and
  $c\epsilon$, where $F=\lVert B\rVert^2$. The reusable `normalize_angles`
  makes $bF$ constant by the weight $F/(8\sigma)$ and makes $c$ constant
  by subtracting the mean drift from the longitude correction. The determinant
  is the positive mean weight. The equatorial values
  $(64-96r^2)/(4\pm r)+16r^2$ differ for every regular level.
- [Axis](../../lean-pressure/QS/Proofs/DefiniteExampleAxis.lean) scales the
  unit circle in space and time, computes curvature $-x/4$, and derives
  $\epsilon D^2(\epsilon s)[v,v]=8(v\cdot x)^2+16v_z^2$.
  The normal eigenvalues of $D^2s$ are 32 and 16. The plane rank calculation
  uses `CoreExample.finrank_range_plane`.
- [Assembly](../../lean-pressure/QS/Proofs/DefiniteCircle_witness.lean) uses
  `RotationExample.isRegularAngularAction_rot` for all primitive charts
  and the family orientation. The positive rotation stays fixed when
  the poloidal component changes sign.

The explicit disk and normalized angles replace the local existence and
translation arguments in the source. The older force-free control has a
different meridian polynomial. Its integration lemmas apply unchanged.
The signed gradient, pairing, tangency, rotation and axial field formulas
hold even for arbitrary real $\epsilon$. No generated data were needed.

## Internal checks

Both commands passed on the proof revision with the shared lock and cached
dependencies. For the second, put the Lean block below in
`lean-pressure/scratch/X298Axioms.lean`.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X298 lake build QS.Proofs.DefiniteCircle_witness QS.Tests.DefiniteCircleInterfaces
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X298 lake lean scratch/X298Axioms.lean
```

```lean
module

import QS.Proofs.DefiniteCircle_witness
import QS.Proofs.DefiniteExampleAxis
import QS.Proofs.DefiniteExampleLeaf

#print axioms QS.DefiniteExample.solid
#print axioms QS.DefiniteExample.equilibrium
#print axioms QS.DefiniteExample.div_curl
#print axioms QS.DefiniteExample.meridian_tangent
#print axioms QS.DefiniteExample.representation
#print axioms QS.DefiniteExample.magnetic_axis
#print axioms QS.DefiniteExample.axial
#print axioms QS.DefiniteExample.signature
#print axioms QS.DefiniteCircle_witness.proof
```

All nine queries returned only `propext`, `Classical.choice` and `Quot.sound`.
The frozen definition and witness statement hashes match the register.
The cached build replayed linter warnings in older dependencies. There
were no warnings in the new proofs. The combined audit and comparator
remain with ORCH under the pressure guide.
