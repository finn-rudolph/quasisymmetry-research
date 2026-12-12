# X149 · One transverse quasi-poloidal vacuum torus

**No example found.** I obtain several exclusion results, including
for the entire one-harmonic family in the brief and for a field
produced by an arbitrary finite set of exterior circular filament
loops. These are **CLAIMs** with written proofs and internal checks.
They await independent review. I do not have an exclusion for a
general smooth vacuum filling.

Throughout, cut at the selected torus $S$ and let $\Omega$ be
the inner solid. Require vacuum, a nonvanishing smooth field on the
solid with a collar, tangency to $S$, and a nonconstant trace
$F=|B|^2=f(\chi)$ in the normalized vacuum potential angle.
This is the QP target of [the brief](BRIEF.md). The circulation
is nonzero by the harmonic Neumann uniqueness argument. In
the filled marking the meridional period is zero, and the
tangential vacuum one-form is the normalized Boozer toroidal
differential. No other helicity is excluded here. In particular
the resonant QA example of [X141](../X141/proof.md) is unaffected.
Most of the exclusions do not even require a foliation inside
$S$. They apply to each eligible leaf separately, hence prevent
pairs of such leaves in their stated classes.

## Results and review order

### Short arguments to check first

1. **CLAIM** in [single.md](single.md). For
   $\chi=\phi+n^{-1}U(R,z)\sin n\phi$, **every** finite
   $n\ge1$ and every smooth vacuum coefficient on the projected
   region are excluded on a solid avoiding the azimuthal axis.
   No sign, smallness or angular speed hypothesis on $U$.
   This directly addresses the proposed $I_0$ search at finite
   modulation and arbitrarily small bend. Compare consecutive
   reflection sections, then use just the common value and
   second potential derivative at one section. A planar
   translation identity has the wrong sign.
2. **CLAIM** in [algebraic.md](algebraic.md). For
   $\chi=c\phi+H$, $c\ne0$, **any algebraic correction** $H$
   is excluded on a torus avoiding the given line. This covers
   finite harmonic polynomials, exterior point sources and
   multipoles, with no reflection or amplitude restriction.
   Filling forces two independent ambient observables by the
   boundary point lemma. The common phase curves are locally
   algebraic on dense patches. The exponential of a nonconstant
   algebraic function cannot be algebraic, so azimuth would
   be constant on each phase curve. The fiber through minimum
   cylindrical radius would then lie in a straight line.
3. **CLAIM** in [stress.md](stress.md). The proposed weighted
   stress identity has the stated sign. There is also a dilation
   inequality for any filled solid, including one with no
   specified axis. The scaled period expansion indeed gives
   closed equal-period contours for $\delta=c a^2$ at small
   positive fixed $c$. The stress estimate requires
   $\delta=O(a^3)$ and rules those out for QP. Thus the
   equal-period obstruction alone genuinely misses cases.

### General source classes at finite amplitude

4. **CLAIM** in [separated.md](separated.md). The azimuth
   exclusion extends to the precise real analytic class in §1
   there, including real logarithms and exponentials, axial
   sinusoids and finite separated cylindrical Laplace spectra
   with both Bessel branches. The proof uses the field of germs
   on one phase arc. In that field a closed one-form vanishing
   along the arc is a constant combination of the specified
   differential relations. Residues force
   $\phi+\kappa z$ constant on phase arcs for one fixed
   $\kappa$. The minimum-radius argument now gives a line or
   an unbounded helix. See [finite.md §2](finite.md) for the
   Bessel independence lemma and its use of the standard
   [Picard–Vessiot theorem](https://arxiv.org/pdf/0712.4124#page=13).
5. **CLAIM** in [toroidal.md](toroidal.md). The azimuthal
   background can also have finite toroidal harmonic and
   circular-loop corrections about arbitrary circles.
   This requires controlling the joint matrix forms at possibly
   related arguments, including the constant-argument case.
   Section 5 treats arbitrary linear-phase waves with an
   azimuthal reflection section.
6. **CLAIM** in [loops.md](loops.md). A vacuum field made
   **solely by finitely many exterior circular current loops**
   cannot have a filled QP leaf. The circles can be linked with
   the solid, need not be coaxial, and can have arbitrary
   strengths. Section 9 allows additional finite toroidal
   harmonics about exterior circles. The main review points are
   the meridian linking argument, the dimension identity (1),
   full independence of the primitive rows in §3, the sign and
   degree calculation in §4, and passage from separate algebraic
   surfaces to a local eikonal equation in §§6–7. The last step
   would force a straight segment of an analytic field line in
   a compact torus.
7. **CLAIM** in [mixed.md](mixed.md). An alternative argument
   permits an added algebraic vacuum **field** in the loop
   result. It uses §§1–3 and §§6–7 of [loops.md](loops.md)
   and the determinant ring facts of §4 there. It replaces the
   sign test by a linear constraint obtained from the primitive
   rows. The two arguments share substantial machinery and
   are internal checks only. The loop and mixed results are the
   most ambitious and would especially benefit from a referee
   comfortable with algebraic differentials and linear differential
   systems.

### Thin cyclic cells with general transverse harmonic coefficients

Use $x=n(R-1)$, $y=nz$, $t=n\phi$, $\delta=1/n$,
$n\chi=t+a v(x,y,t)$ with periodic $v$ in the cell.
A fixed longitudinal cutoff permits arbitrarily many transverse
angular modes.

8. **CLAIM** in [weak.md](weak.md), extended in
   [cyclic.md](cyclic.md). For $a,\delta\to0^+$ with a fixed
   smooth scaled collar, bounded potentials, a nonzero limiting
   scaled modulation and a nondegenerate smooth limiting section
   as specified in those files, a fixed longitudinal cutoff
   excludes QP **at all relative rates**. The cyclic version
   allows a mean mode, arbitrary phases and no initial cell
   symmetry of $S$. Even with no cutoff it requires
   $\liminf a\log n>0$. The leading common waveform and time
   force a disk by a weighted moving-plane argument. The
   first angular mode detects bending after recentering.
   Review [weak.md §§5–6](weak.md) for the large angular
   frequencies and [cyclic.md §§2,4–5](cyclic.md) for return
   and phase changes.
9. **CLAIM** in [finite.md](finite.md), extended in
   [phases.md](phases.md). Finite modulation is excluded for
   a fixed longitudinal cutoff and convergence to a nonzero
   radial straight reference on the stated disk and collar.
   The arbitrary-phase version uses a strict turning section
   and nonzero stream value, available on a periodic radial
   tube of positive angular speed across the disk. No
   differentiable branch in the bend parameter is assumed.
   The exact straight streamline gives a rational identity
   with formal Bessel variables. The pole of the first
   variation in [phases.md §3](phases.md) is the main
   fixed-frequency test. Large frequencies use the rescaled
   Taylor argument of [weak.md §6](weak.md).

## Exact internal computations

All 16 local symbolic checks completed in exact arithmetic.
They check individual algebraic identities and signs, leaving
the analytic arguments for review.

* [identities.py](identities.py) and [output](identities.txt)
  check the reflection and bending derivatives, pole calculation,
  Bessel forcing and two strict polynomial bounds.
* [loop_checks.py](loop_checks.py) and [output](loop_checks.txt)
  check the loop parameter equations, primitive flatness,
  fixed-argument differential and toroidal separation.

Reproduce from the repository root with

```sh
SW_MEM_GB=2 swarm/sw run X149 swarm/X149/identities.py
SW_MEM_GB=2 swarm/sw run X149 swarm/X149/loop_checks.py
```

The initial draft of the first checker used an unscaled symbol
inside a simultaneous substitution. I fixed that checker and ran
it through completion. No runs remain active or unfinished, and
there are no cluster requests.

## Interpretation and limits

**Heuristic.** A common potential-time waveform appears especially
restrictive because the filled interior imposes both elliptic
conditions on the trace and strong restrictions on the possible
curves of constant phase. Bending the straight examples costs
an angular mode which translations cannot absorb. For elementary
and special-function sources, the obstruction can instead appear
in a single phase arc, even far from an axisymmetric reference.
These mechanisms do not yet imply a general vacuum theorem.

* The stress test alone loses control at very small bend, and
  its dilation bound allows large or rapidly varying profiles.
  The planar sign proof uses one harmonic essentially.
* The finite-expression arguments do not bound approximation
  errors uniformly in the complexity of the expression.
  Convergence of finite sources to a general harmonic potential
  cannot transfer their exact exclusions to the limit.
  Polygonal or arbitrary smooth current filaments without the
  specified additional components are not settled in general.
* At finite modulation a nonradial straight limit and arbitrary
  nonseparated multiharmonic fields remain open. At weak
  modulation, unbounded longitudinal spectra with exponentially
  small bend survive the asymptotic estimates. Shrinking
  sections, loss of the scaled collar and general geometry are
  also outside them.
* I did not optimize a finite point-source ansatz after the
  algebraic obstruction emerged. A small residual in that class
  would not provide an exact example. No numerical branch,
  Boozer verification of a new candidate or second leaf is claimed.

## What I would try next

1. First review the two short exclusions and the loop argument.
   A mathematical rederivation needs no cluster. I would budget
   one to two hours for the short arguments and a separate
   half day for the matrix and algebraic surface steps.
2. For the surviving unbounded spectrum regime, study the
   homogeneous periodic equation $Y''+\mu D''Y=0$ arising
   from [weak.md (9)](weak.md) before imposing the finite
   Fourier restriction. With infinite Fourier content the
   polynomial comparison fails. Determine whether two nearby
   angular modes can resonate together and supply the first
   angular mode nonlinearly. I would start with one day of
   analysis and a one-core, 2 GB high-precision spectral
   check on analytic radial profiles.
3. At finite modulation seek a nonradial straight QP reference
   through the Neumann problem on a periodic tube, with a free
   analytic boundary and no finite-source requirement. Compare
   full waveforms in potential time and retain a fixed collar.
   A two-core, 2 GB exploratory continuation over a day would
   suffice to decide whether to pursue an inverse proof. A
   straight solution alone would still have to pass a bending
   test before addressing the Euclidean solid.
