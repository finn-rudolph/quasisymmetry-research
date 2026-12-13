# X167 — A smooth rotational QA shell can lose its rotation outward

**Main result, CLAIM pending independent review.** My construction gives **yes to [2.a](../../OPEN_QUESTIONS.md#2a-can-quasisymmetry-hold-on-an-interval-of-flux-values)** in exactly the smooth filling setting of [M180](../M180/BRIEF.md#the-problem). It also gives **no to [2.c](../../OPEN_QUESTIONS.md#2c-does-quasisymmetry-on-one-flux-surface-force-zero-magnetic-shear-there)**. Any two tori in the interval give the same-helicity pair asked about in 2.b, whose proposed negative premise for 2.a would fail.

There is a $C^\infty$ nonvanishing solenoidal field $B$ on a Euclidean solid torus with $(\operatorname{curl} B)\times B=\nabla p$, a circular magnetic axis and a smooth regular nested magnetic foliation of its punctured complement, with $p$ a smooth function of the label. On an open interval strictly between the axis and outer end, all tori have

* exact angular QA with $(M,N)=(1,0)$ in the marked joint Boozer angles, and nonconstant strength on each torus,
* both poloidal and toroidal field, finite nonzero rotational transform with **nonzero shear**, and strictly outward increasing pressure.

The field itself has **no continuous Euclidean symmetry** on the full solid. It is rotational from the core through that interval and farther, then leaves the rotation with infinite-order contact on a pressure torus with closed lines. In the [stronger version](winding.md), $B\cdot\nabla\phi>0$ everywhere, toroidal flux is a regular label off the axis, and the departure takes place at a constant finite rational transform, which may be any sufficiently large positive rational.

The departure is **outward**. The inward direction specifically asked about in [M180 Problem X](../M180/smooth.md#4-the-open-extension-problem) remains a separate filling problem. The construction uses a vacuum core and a regular global first integral distinct from pressure. The example is smooth and nonanalytic across the join. It makes no claim to QS on every leaf or to a nonrotational QS seed.

## Proof and recommended review order

1. [Closed lines and the field test](closed.md). Write $B=b(s)X_t$ in magnetic-time coordinates. The divergence constraint fixes $H=\det DX$ to be constant along each line. The two means of the tangential evolution determine a current coefficient and give a scalar equation $D(X)H=E(X,s)$. A homogeneous transport equation preserves the remaining curl constraint. The gauge fixing excludes a mere relabeling. All sufficiently small nonzero amplitudes give a nonzero rotation defect arbitrarily close to the join.
2. [Geometry of the rates](rates.md). On a rotational poloidal reference meridian $D=2b^2\oint \rho\kappa |\nabla s|^{-2}d\ell/(2\pi)$. At a negative cubic zero the scalar reduction has opposite exponential rates with squares $(c_0+c_2 k^2)/c$ for every toroidal harmonic $k$. The explicit signs are essential. [Earlier Eulerian derivation](closed_geometry.md) is an additional internal check.
3. [Convergence on a common collar](closed_convergence.md). A strict gap between the fundamental rate and the rates per perturbation degree for all higher harmonics follows from $c_0>0$. The two scalar equations and the regular angular evolution admit uniform weighted inverses. This sums the nonlinear series on a single interval, including every generated harmonic. The exponentials are flat at the joining torus.
4. [Filling and sheared shell](filling.md). A smoothed polygon with two notches gives signed curvature moments $F_1=0$, $F_3<0<F_5$ at a simple zero in one shape parameter. A thin rotational transition out of the vacuum core, followed by adjustment of the shape and three pressure jets, realizes the target data exactly. This also supplies a QA interval with shear in the same equilibrium.

5. [Finite winding](winding.md). The first four steps suffice for 2.a and 2.c, with meridional closed lines on the departing collar. This extension uses a twisted coordinate lattice and a reflection-symmetric reference to preserve the signs and cancellations at small positive rational azimuthal advance. The layer equation acquires one scalar mean that can be solved explicitly. This removes the zero toroidal component of the first version.

All five steps are written proofs, **CLAIM**, internally checked. No use of the overbroad graph statement 88a3983a. The known analytic filling theorem and the theorem requiring angular QS throughout a filling do not apply. I recommend rederiving the surface system and the signs from force balance, checking the uniform radial inverse and strip estimates, then checking the thin-layer argument independently. The finite-winding extension can be reviewed separately. No cluster computation is needed for that review.

## Other results and limits

| Evidence | Result |
|---|---|
| CLAIM | [Cylinder check](cylinder.md). Both replacement examples of the M180 referee work. The positive interior mode at the first threshold also excludes higher multiples under the same endpoint conditions. This includes the smooth first-order label. The two original rejected examples are unused. |
| CLAIM | [Continuation](continuation.md). For an actual smooth equilibrium, a rotation extends across tori with nowhere-zero pointwise local shear. In the force-free case nonzero transform derivative suffices. [Stationary extensions](ends.md) include a finite-order force-free criterion and an azimuthal join to a closed-line plateau. |
| CLAIM | [Toroidal first variation](toroidal.md) and [pressure version](pressure.md). Analytic rotational bases on filled Euclidean tori admit nonzero flat one-sided nonaxisymmetric first variations including the label, at a cubic force-free or quadratic pressure resonance. Finite higher orders work as germs. New rational surfaces at growing harmonic numbers obstruct this method of obtaining a common interval. |
| Exact internal checks | [Surface, layer and curvature identities](surface_check.txt) from [script](surface_check.py), [cylinder identities](cylinder_check.txt) from [script](cylinder_check.py) and [toroidal identities](torus_check.txt) from [script](torus_check.py). These are algebraic checks of specified steps. |
| Numerical internal check | [Surface derivatives](rates_check.txt) from [script](rates_check.py). Direct metric differentiation of the surface maps on a Gaussian-smoothed polygon, constant and variable $u$, three resolutions and $k=0,1,3,12$. Relative differences in the second scalar coefficient were below $10^{-10}$ in this run. This tests a sign and formula on the joining data only. |
| Numerical internal check | [Twisted surfaces](winding_check.txt) from [script](winding_check.py). Three rational advances, two resolutions, both on and off the tuned data. The first scalar identity agreed within $10^{-10}$ absolute and the even quadratic fit within $10^{-12}$ scaled by one plus magnitude. These sample tests do not give a quantitative range of advances for the theorem. |

Run a check from the repository root by replacing SCRIPT with the indicated Python filename in the following command.

    PYTHONDONTWRITEBYTECODE=1 SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X167 swarm/X167/SCRIPT

**Structure, heuristic.** The transition from a rational crossing to a whole interval of closed lines removes the moving sequence of small divisors. The obstruction then resides in a signed average of curvature. Nonconvex meridians allow this average to vanish, and the strict gap in the radial rates permits a smooth one-sided branch even with nonlinear coupling. Shear on the selected QS torus itself cannot control what happens at a different torus.

**Open work.** For an inward construction with rotation on the outside, the local branch would have to meet regularity conditions deeper in the solid. The present proof only attaches its rotational side to the axis. I would first study the two-ended scalar boundary conditions on a closed-line band (one to two days of analysis, one workstation core for symbolic tests). A departure at an isolated resonance would require control of higher rational crossings. No fixed outer shape, QH interval or force-free nonlinear example is claimed.

No unfinished runs or cluster requests.
