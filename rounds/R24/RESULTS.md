# Round 24 · Quasisymmetry on finitely many tori

18 December 2026

**One QS torus need not force rotation.** An [interval of one helicity](../../swarm/M180/REVIEW.md#verdicts)
already does (R23). The [aim](aim.md) concerns [nested fillings](../../OPEN_QUESTIONS.md#notation)
with $B$ real analytic in physical space through the axis. QS means nonconstant strength in one
primitive phase $M\vartheta_B-N\varphi_B$ in joint Boozer angles. For a nonrotational field two
questions remain open. Can two distinct tori be QS, with independently chosen helicities or even the
same helicity (2.b)? Can one QS torus have nonzero shear (2.c)?

## One torus

[M187](../../swarm/M187/REVIEW.md) proves spatial analyticity of $B$ and $p$ for four earlier examples using the
[corrected interior estimates](../../swarm/M187/review/interior.md) near the rotating seed.
In both [force-free examples](../../swarm/X144/REVIEW.md) the quasi-helical torus can be
[unique even across foliations](../../swarm/M183/REVIEW.md#rapid-spin-and-the-harmonic-disk-problem).
The [pressure examples](../../swarm/X148/REVIEW.md) have just one QS pressure level,
quasi-axisymmetric or quasi-helical, with $\nabla p\ne0$. All four lack continuous symmetry, have closed lines
and constant transform $\iota\equiv m$, and satisfy $M\iota-N\ne0$ on the selected torus.

* **Vacuum.** Existence with $M(M\iota-N)\ne0$ remains open. Let the vacuum field extend across the
  boundary of a compact invariant solid torus. A plane reflection preserving the solid and reversing
  the field excludes such a selection on any filling leaf. Suppose an analytic invariant torus meets
  a potential section in one circle fixed pointwise by an iterate of the one-turn return. Nowhere-zero
  return shear fixes the Boozer section angle density of any smooth regular filling up to normalization.
  [M188](../../swarm/M188/REVIEW.md#proposed-graph-text) obtains a formal invariant of the one-turn map
  to all normal orders. Convergence remains open. The [Gardner deformation](../../swarm/X170/gardner.md)
  of the reference ellipsoidal vacuum admits no QS torus in its common regular tube for $|\epsilon|\le1/10$
  ([review B1](../../swarm/X170/REVIEW.md#b-exact-families-and-physical-space-restrictions)).
* **Shear at resonance.** Assume nonconstant pressure on the domain, $M\iota=N$ on the torus and
  uniformly bounded Fourier support of $|B|^2$ in joint angles on a collar. Complete the primitive phase
  to an integral angle basis. If the degree in that phase is $d$ on the torus, shear $\iota'\ne0$ requires
  degree at least $d+2$ on the collar, at least $3d$ for simple complex zeros of the central Laurent
  polynomial. [X170](../../swarm/X170/bandwidth.md) uses closed-line averages on nearby rational tori
  on both sides ([review A1](../../swarm/X170/REVIEW.md#a-moving-rational-surfaces)). Analyticity alone
  gives no finite cutoff.

## Two tori

In [X169's one-turn pressure chart](../../swarm/X169/pair.md) assume smooth convergence to the rotating
cylinder in the stated gauges. Use the chart's $S$ spacing even on pressure plateaus. Let the limiting
slope $\lambda=r\partial_r\log(a_0(r^2/2)^2)$ be nondecreasing with $0\le\lambda\le0.63$.
QS of one helicity on the outer boundary and one inner regular level forces rotation, with no lower
bound on separation or inner radius. The linear strength can have many zeros. For each exceptional
index $p=1,2,3$ the strengths of a regular nontrivial homogeneous mode and its forced square cannot
both vanish at two distinct positive radii. For arbitrary helicities rotation follows for
[scaled deviations](../../swarm/X169/escape.md#4-a-size-consequence-at-finite-differentiability-order)
of order $O(\sigma^{1/3}\log^{598}(1/\sigma))$ in $C^{2000}$, with bending parameter $\sigma$.
This covers both X148 regimes ([review R1–R11](../../swarm/X169/REVIEW.md#pressure-near-the-rotating-cylinder)).

In the [force-free rapid-spin class](../../swarm/X169/REVIEW.md#force-free-rapid-spin-and-the-disk-question)
the rotation theorem for arbitrary pairs assumes joint analyticity of the scaled chart and parameters
through $u=0$. [M187](../../swarm/M187/REVIEW.md#important) gives spatial analyticity for each field. Separately,
[X144's resonant cable](../../swarm/X169/REVIEW.md#thin-cables) has only its designed QS level in the
filling with a sufficiently short exterior collar. With [planar field lines](../../swarm/X169/REVIEW.md#planar-lines)
one resonant QS torus forces $B=c\nabla\phi$. In vacuum with planar lines any QS torus suffices.

## QS throughout a filling

For analytic $B$ and varying strength on every regular torus, [M189](../../swarm/M189/REVIEW.md)
shortens the proof from a circular axis to rotation. One nonclosed line eliminates the transported
remainder. In the definite Hessian case this leaves the particular P6 test.

For smooth fillings [X186](../../swarm/X186/REVIEW.md) allows constant strength on an arbitrary set of
regular tori and separate primitive phases on the others. The axis is a circle and strength varies on
every sufficiently small torus. Uniform Fourier estimates continue one rotation of the field and every
prescribed torus through accumulations of isodynamic tori.

## Lean at the close

The [frozen smooth pressure theorem](../../lean-pressure/statements/PressureRigidity.md) requires varying strength
on every regular torus. The last merged audit at `1210782` (merge `f2f4386`, recorded at `b011df0`)
verified **32 of 44 proofs and 34 of 44 witnesses** with only `propext`, `Quot.sound` and
`Classical.choice` allowed. These include
[circularity at rank zero](../../swarm/M251/result.md), [rotation near a circular axis](../../swarm/X217/result.md)
and [continuation](../../lean-pressure/statements/PropagateRotation.md). The public proof still depends on
25 named `sorry` lemmas in the [transverse kernel, algebraicity and clock arguments](../../lean-pressure/DEPENDENCIES.md)
(13, 20 and 25).

Targeted checks including unmerged work passed for [25](cluster_out/X270_clock/clock_33517375.txt)
and all 44 witnesses. The [X299 application log](cluster_out/X299_application/application_33527830.txt)
covers witnesses 20, 21, 22 and 26. These checks leave the merged totals unchanged.
For the audit and witness counts see `git show b011df0:swarm/ORCH/WORKING_MEM.md`, lines 95–98 and 125–128.

At the close [X261/combined](JOBS.md), the final integrated check of all 44 proofs and 44 witnesses
and the [six-kernel pressure comparator](../../lean-pressure/README.md#proof-checks) remained pending.
See the [live tracker](../pressure-verification/LANES.md) for later verification.

For the separate [vacuum theorem (N)](../../lean/statements/N.md), the [optional comparator](N_comparator.md)
matched the frozen statement and passed the axiom check. The job ran out of memory. No kernel accepted the export.
