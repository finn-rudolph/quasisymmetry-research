# Round 21 · Exact quasisymmetry on selected tori

**One torus (2) is possible** in vacuum, with parallel current, and with a pressure gradient.
**A shell (2.a) is impossible in vacuum** and open with current. This also answers Question 1
in vacuum, where QS throughout forces axisymmetry even for degenerate axes.
**Two nested QS tori in the same equilibrium (2.b) remain open** both with common helicity
and with independent helicities. The full solid-torus problem remains open with current.

The [aim](aim.md) was to find examples or obstructions for [§2](../../OPEN_QUESTIONS.md#L31).
The field itself must break continuous rotational symmetry (2bf7c03, 09cae4a). This rules
out [S5's proposed shell and pair](strategy/strategy.tex#L96), where only the choice of
flux surfaces breaks the symmetry. This record covers the [research lanes](LANES.md)
of 12 Dec 2026 (df06e05..d886fba). Their results below are **ACCEPTED** with the
linked reviews' corrections, limited to the stated orders for formal expansions.

## One interior torus

Each example gives a smooth nonvanishing field with no continuous Euclidean symmetry,
in exact force balance with nested tori down to a closed axis. Strength varies on the
selected torus. All field lines close and the magnetic shear is zero throughout.
The helicity choices in each row give separate examples.

| Equilibrium | Boozer helicity $(M,N)$ | Transform $\iota$ | Phase frequency $M\iota-N$ | Proof and verdicts |
|---|---|---|---|---|
| Vacuum, quasi-axisymmetric (QA) | $(1,0)$ | $0$ | $0$ | [X141](../../swarm/X141/result.md) · [1–6](../../swarm/X141/REVIEW.md#verdicts) |
| Force-free cable, quasi-helical (QH) | $(1,3)$ | $3$ | $0$ | [X144](../../swarm/X144/result.md) · [16–17](../../swarm/X144/REVIEW.md#verdicts) |
| Force-free, QH | $(1,2m)$ or $(4,5m)$ | $m$ | $-m$ | [X144](../../swarm/X144/result.md) · [1–4, 7](../../swarm/X144/REVIEW.md#verdicts) |
| Nonzero pressure gradient on every regular torus, QA or QH | $(1,0)$ or $(1,2m)$ | $m$ | $m$ or $-m$ | [X148](../../swarm/X148/result.md) · [1–9](../../swarm/X148/REVIEW.md#verdicts) |

Here $m$ is any sufficiently large positive integer, odd for $(4,5m)$. The marking uses
a positively linking meridian and a zero-linking longitude. The proofs give no numerical
threshold for $m$.

**Closed lines need not mean resonance.** At zero phase frequency, strength is constant
along each line. The first two rows satisfy angular QS but admit no finite coefficient
in the [two-term equation](../../PROBLEM_STATEMENT.md#goal) for a regular flux label. The last
two rows are transverse and pass both tests. With $\nabla p\ne0$, resonance would force
constant strength on the entire torus because the commuting current flow gives the lines
equal periods and circulations ([X145 review, 1–3](../../swarm/X145/REVIEW.md#verdicts)).

X141 moves the boundary of the harmonic Neumann problem near any round torus. Reflection
gives identity return, and continuation places the solved boundary strictly inside the
filling. In thin examples it can be the only QS torus even across choices of foliation.

In X144's first transverse example, changing the spacing of neighboring levels lets a phase
with negative meridional winding supply the positive first meridional mode forced by bending.
Active pressure fixes that spacing.
X148 tunes a pressure profile to create a free mode of the linear boundary problem. For
QH a larger wave couples to the displacement of the torus and balances the bending stress.
In both pressure examples a cut just outside the torus makes it the only QS pressure level.
Yet through each fixed example there are smooth families of arbitrary finite rank at fixed
helicity, modulo rigid motions and pressure shifts. This answers the moving-boundary rank
questions in 3 and 3.a. Local manifold structure and the fixed-wall question remain open.

## Where vacuum rigidity starts

[X140](../../swarm/X140/result.md) proves that distinct QS tori accumulating at a regular
level already force $\mathbf B=c\nabla\phi$ about a line, with $c$ a nonzero constant,
throughout the connected vacuum region. Every invariant torus is then rotationally
symmetric. The helicities may vary. Only a regular collar of a compact solid torus needs a
common smooth invariant foliation. The field must be smooth, nonvanishing and vacuum on a
neighborhood of the entire solid and tangent to its boundary.

* **Short proof for a filling with a transversely definite axis label.** Surface identities
  independent of the helicities continue analytically on a potential section. With dense
  irrational levels the transverse case with $M\ne0$ recovers a normalized symmetry
  field. For its primitive $\Psi=\Lambda(s)$ in definite action $s$, [theorem (N)](../../lean/statements/N.md)
  excludes $\Lambda'(0)\ne0$. X140's independent integer theorem uses a binormal moment
  to force a circular axis, azimuthal field and constant primitive when $\Lambda'(0)=0$.
  For periodic return the same transverse case would give a closed form on the disk with
  nonzero boundary period, contradicting Stokes. [Review 1–5](../../swarm/X140/REVIEW.md#verdicts-and-checks-of-the-principal-results)
* **General collar.** The longer proof removes poles of the recovered symmetry and
  excludes a strict transverse extremum of the primitive for any normalized vacuum pair
  on a closed orbit. This closes [b43e3abd](../../knowledge/graph/b43e3abd.md) in its
  strict scope. For $F=|\mathbf B|^2$, use $G=\mathbf B\cdot\nabla F=-2F\Psi_Y$ in (18)
  and $2(c-b)X^2Y^2$ in the quartic
  ([review 6–9](../../swarm/X140/REVIEW.md#verdicts-on-the-longer-proof),
  [corrections including (94)](../../swarm/X140/REVIEW.md#errors-and-overstatements)).
* **Accumulation at the axis** also forces the azimuthal field if some smooth label of
  that foliation has a nonzero finite jet there, or if irrational levels are dense.
  The remaining possibility requires all such labels to be flat and the potential return
  to have order at most three. Whether the required [rotating waveform](../../swarm/X140/weak.md)
  exists is open. This gap concerns a shrinking sequence alone
  ([review 11–12](../../swarm/X140/REVIEW.md#verdicts-on-the-additional-results)).

## Two tori

In X140's nonazimuthal compact vacuum solid with finite-order return, one analytic filling
can select any **finite** nested collection of [candidate tori](../../swarm/X140/selection.md)
simultaneously, allowing a margin outside the last torus. Each candidate cuts the potential
disk in one invariant circle with a rotation angle giving the prescribed waveform.
The missing step is finding a non-axisymmetric field with two such candidates
([review 13](../../swarm/X140/REVIEW.md#verdicts-on-the-additional-results)).

Consider a jointly analytic equilibrium branch from $\nabla\phi$ on a common neighborhood
of the closed outer solid. If two QS tori converge in $C^1$ along a sequence to strictly
nested tori of revolution with circular meridional sections, [X142](../../swarm/X142/result.md)
proves field and pressure symmetry about a fitted line, allowing current and changing
helicities. The flux labels need not be symmetric.

For each frequency $n\ge2$, some noncircular pairs admit a common linear solution. The filled vacuum
realizations establish QS through first order. On a subfamily with smoothly moving tori
the forced $2n$ trace of a pure mode $n$ fails on the two curves together. Outside countably
many geometric parameters of that subfamily this excludes every symmetry-breaking Taylor
direction. Mixed frequencies, flat smooth branches and finite amplitudes remain open in general
([review 1–5](../../swarm/X142/REVIEW.md#verdicts-and-proposed-graph-statements),
[derivative corrections for the separate polynomial example](../../swarm/X142/REVIEW.md#errors-and-overstatements)).

## What the one-torus tests rule out

* [X143](../../swarm/X143/result.md) · [review 1–5](../../swarm/X143/REVIEW.md#verdicts-and-proposed-graph-text).
  For the prescribed first jet on the circular-axis analytic pressure branch, set the
  optional time and curl gauges to zero. One sufficiently small inner QS level forces
  axial symmetry for bounded analytic inputs in $|k|\le4$, or small inputs in any fixed
  finite band with the specified columns omitted.
  For a fixed analytic germ with the same leading data and negative definite quadratic
  pressure, accumulation at the axis or an interior level on the connected analytic
  pressure branch suffices without a gauge restriction or band bound.
* [X145](../../swarm/X145/result.md) · [review 4–9](../../swarm/X145/REVIEW.md#verdicts).
  The necessary surface condition $d_S F\wedge d_S G=0$ fails on every regular torus
  of the specified Landreman and Issan pressure branches. In the annular López class
  with a single-valued nonzero simple root it forces the translated azimuthal vacuum.
* The two undeformed Jacobi vacuum families and the separated real analytic ellipsoidal
  Beltrami family admit no regular angular QS flux torus wholly in the respective charts,
  even changing the smooth filling. The tests include identity return in the vacuum charts
  and the certified $q=1$ crossing in the E1 Beltrami example. [X146](../../swarm/X146/result.md) ·
  [review and scope](../../swarm/X146/REVIEW.md#errors-and-overstatements) ·
  [X147](../../swarm/X147/result.md) · [review and sign correction](../../swarm/X147/REVIEW.md#errors-and-overstatements)
* A **transverse vacuum** example remains open. For quasi-poloidal symmetry the entire
  strength profile must agree at equal potential angle. [X149](../../swarm/X149/result.md)
  finds closed contours of equal magnetic period that fail the stress test. It excludes
  this helicity for a single reversible harmonic at any amplitude on a solid avoiding
  the azimuthal axis, and for any finite set of exterior circular current loops
  ([review 1–7](../../swarm/X149/REVIEW.md#verdicts-and-proposed-graph-text),
  [correction (R) for the cyclic limit](../../swarm/X149/REVIEW.md#errors-and-overstatements)).

## Nonzero shear on the same transverse QH torus

**Still open.** For fixed $m$ the first transverse X144 example excludes nearby QS tori
with nonzero shear under $C^1$ convergence of the tori and convergence of ambient first
field jets along them. The second phase passes the averaged compatibility test. For
sufficiently small negative $\gamma=p'$ it admits sheared approximations whose force
residual is flat on the torus and smaller than every power of $|\gamma|$ throughout the
tube in each fixed smooth norm. The prime denotes differentiation with respect to
normalized toroidal flux. Exact force balance off the torus is unproved.
Both X148 examples admit formal shear expansions to all orders using angular
analyticity ([X144 review 5–12](../../swarm/X144/REVIEW.md#verdicts),
[X148 review 10 and qualifications](../../swarm/X148/REVIEW.md#errors-and-overstatements)).

[X150](../../swarm/X150/result.md) finds the pointwise mixed condition automatic after
solving tangential force balance on an interval and changing to Boozer angles. Smooth
matching from the crossing to the axis gives a separate scalar condition. For the
original profile with bend $(1,0)$ and nonzero wave $(1,-2)$, the mismatch has isolated
zeros on $-1/40\le e<0$. Here $e$ is the coefficient in $b=1+e(r^2-a^2)$.
Five disjoint brackets certify at least five negative shears with full
second-order fits. At sufficiently small fixed negative shear, exact sequences approaching
that profile require zero mismatch under the review's spatial and wave amplitude bounds
with a visible fundamental. The threshold need not include the five brackets. Adjusting
pressure permits either sign of shear through any prescribed finite order in cell
variables, including the forced crossings at the design pitch. Shear may depend on the
order. The physical helicity changes as the cells close
([review 1–3, 10–18](../../swarm/X150/REVIEW.md#verdicts),
[corrections](../../swarm/X150/REVIEW.md#errors-and-overstatements)).

**Compatible leading modes can miss a later obstruction.** X142 and X150 see this in
forced harmonics. In [X148's linear test](../../swarm/X148/REVIEW.md#L74) for one sheet
of Enciso, Peñafiel-Tomás and Peralta-Salas, fix the source, $K>1$ and an interior fraction.
Then any prescribed finite block at fixed longitudinal frequency $m\ne0$ with
$mK\notin\mathbb Z$ is controllable for sufficiently small thickness.
Yet for each sufficiently thin reference at a fixed interior
fraction the full QA trace leaves only axisymmetry and rigid motions at irrational slopes
$K>1$ outside a countable set depending on that reference and fraction.
At fixed shear the next test for X150 is the first
**different** rational slope, including lower nonlinear harmonics, axis matching and the
separate QS trace. Control as those crossings accumulate is missing.

## Lean

The [R20 check](../R20/RESULTS.md) of `QS.N.proof` still stands with only `propext`,
`Classical.choice` and `Quot.sound`. The remaining `sorry` files (`GenuineRows`, `Multipoles`
and `QuadrupoleIsC2`) are outside its dependencies. R21's results are written proofs.
The separate [paranoid comparator job 32790516](JOBS.md) against the frozen statement is pending.
