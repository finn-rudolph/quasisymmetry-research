# X166 · What a stellarator designer can use

**R22 rules out a particular exact endpoint. It supplies no engineering tolerance.** A three-dimensional stellarator can still have excellent approximate quasisymmetry (QS). No result here says how many more orders of reduction are worth paying for, or assigns a minimum loss fraction. In particular I would not add an algebraic residual from X161 to a design objective.

**I would test one additional minimization term**, a phase-sensitive estimate of the bounce-averaged radial magnetic drift in a specified pitch band. A different proposal, a two-parameter fit to nearby field lines, looks useful for screening vacuum fields before fitting surfaces. I would keep the target-specific two-term check in both workflows. These proposals are research candidates. Neither has been validated as a predictor of reactor performance.

**Evidence convention.** “Accepted” below refers to project referee verdicts. The links give their scope. All X166 mathematical deductions are **CLAIM**, internally checked and awaiting independent review. All X166 numerical evidence is **CLAIM**, float64 with resolution checks, no rigorous error bars. Published comparisons are attributed to their authors. Recommendations and generalizations beyond the tested cases are hypotheses.

## What changed about exact targets

* **Accepted.** [R22](../../rounds/R22/RESULTS.md) covers smooth, nonvanishing, solenoidal fields in Euclidean scalar-pressure magnetohydrostatics. Compact nested magnetic tori regularly fill the complement of a single embedded magnetic axis in a solid torus, and shrink to it. The label may degenerate at the axis. Pressure is constant on each torus. On **every** regular torus strength must be nonconstant and a function of one primitive helical angle in joint covariant and contravariant Boozer coordinates. Even separately supplied helicities then agree up to sign. [X162](../X162/proof.md) and [the force-free supplement](../X162/force_free.md) force a circular axis and one spatial rotation group preserving the field and every torus. The helicity is $\pm(1,0)$ in the linking meridian and zero-linking longitude. This includes constant pressure and rational closed lines. In the force-free case $\nabla\times\mathbf B=\lambda\mathbf B$ it also forces $\lambda$ to be a surface function. Vacuum reduces to $c\nabla\varphi$ about the rotation axis, with zero transform. Axisymmetric fields with current need not have zero transform. The theorem does not cover islands replacing the filling, isodynamic leaves violating the nonconstancy condition, anisotropic stress or flow.
* **Why X161 matters.** On a regular transverse disk a leading extra linear term in the transported part of the radial covariant coefficient would force a nonzero integer $\iota-N$ on a whole interval down to the axis. The earlier algebraic reduction left a case with two independent variables, curvature and a periodic phase. [X161](../X161/theorem.md) and [its review](../X161/REVIEW.md) exclude that term using four necessary identities in this case. This closes a loophole about extra current freedom along closed lines. It provides no reason to avoid a rational transform crossing or penalize a fitted value of a formal series coefficient at a complex pole.
* **Accepted.** [R21](../../rounds/R21/RESULTS.md#one-interior-torus) realizes exact QS on one interior torus with no continuous spatial symmetry. The vacuum QA example has $\iota=0$, the force-free $(1,3)$ example $\iota=3$. Both have $M\iota-N=0$. There are also transverse examples with force-free current and with pressure gradient, including QA and QH for active pressure, at sufficiently large integer transform. All these examples have closed field lines and zero shear. They refute an inference from one perfect surface to the whole volume. They do not demonstrate good confinement. In vacuum [accumulation at a regular level](../../rounds/R21/RESULTS.md#where-vacuum-rigidity-starts) already forces the azimuthal field. The general two-torus problem and the shell question with current [remain open](../../OPEN_QUESTIONS.md#L31).

## Compare like quantities

Put $b=|\mathbf B|$, $K=N\partial_\theta+M\partial_\phi$ and use harmonics $e^{i(m\theta-n\phi)}$ in full-turn Boozer angles. [Landreman & Paul, PRL 128, 035001 (2022), Eq. (1)](https://terpconnect.umd.edu/~mattland/assets/pdf/LandremanPaul_2022_PRL_Precise_quasisymmetry.pdf#page=2) sum squared residuals over normalized toroidal flux $s=0,0.1,\ldots,1$ with other design constraints. Their **undivided** pointwise residual equals $-K\log b$. With normalized flat angular norms and the true flux average,
$$
 E^2=\langle (K\log b)^2\rangle_{\psi}
   =\frac{\|K(1/b)\|_2^2}{\|1/b\|_2^2}
   =\frac{\sum (Nm-Mn)^2 |(1/b)_{mn}|^2}{\sum |(1/b)_{mn}|^2}.
$$
[Derivation and checks](diagnostics.md#1-what-the-two-term-objective-measures). Use the physical $n$, including the field-period factor. This residual remains regular at resonance. R21's resonant examples have zero residual but fail a divided two-term criterion requiring a finite proportionality coefficient. A constant-strength leaf passes for every helicity. A zero continuum integral with positive weight throughout, all angles resolved and the remaining hypotheses, gives R22 by continuity. A small value, finitely many zeros or a truncated Fourier table cannot supply that premise.

In the same paper [Fig. 4](https://terpconnect.umd.edu/~mattland/assets/pdf/LandremanPaul_2022_PRL_Precise_quasisymmetry.pdf#page=3) reports a different statistic, individual off-line **strength** amplitudes at most $50\,\mu{\rm T}$ for the QA example scaled to unit mean in tesla. [Fig. 6](https://terpconnect.umd.edu/~mattland/assets/pdf/LandremanPaul_2022_PRL_Precise_quasisymmetry.pdf#page=4) shows worse alpha confinement for QA than QH despite smaller symmetry-breaking amplitudes, for 5,000 collisionless 3.5 MeV launches from $s=0.25$ followed up to 0.2 s. [Wiedman, Buller & Landreman, JPP 90, 905900307 (2024), Table 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022377824000540#page=16) show substantial changes in the two-term objective on replacing target fields by coils, with differing effects on losses. [Primary comparisons](practice.md) also cover area projection, triple products, near-axis optimization, transport, bootstrap current and experiment.


## What the proof suggests measuring

**1. Estimate a specified drift before doing full particle tests.** For QA or QH, put $M=1$, $t=\theta-N\phi-\chi_0$, $w=\iota-N\ne0$. Project strength onto the target $b_s(t)$. Keep the signed or complex off-line coefficients $c_{mk}$ in $e^{i(mt+k\phi)}$ with $k=mN-n$. For each turning field strength $y$ within a selected simple well, integrate on the projected interval $b_s(t)<y$,
$$
 T_0=\int\frac{dt}{b_s\sqrt{1-b_s/y}},\qquad
 W_{mk}=\int\frac{(1-b_s/(2y))\,e^{i(m+k/w)t}}{b_s^2\sqrt{1-b_s/y}}\,dt .
$$
Use the **response score** [defined and derived here](response.md#4-a-quadratic-score-for-finite-radius-candidates),
$$
 D_{\rm lin}^2=\frac{1}{4\pi w^2\overline{b_s^{-2}}}
 \int_{\rm band}\sum_{k\ne0} k^2\left|\sum_m c_{mk}W_{mk}(y)\right|^2\frac{dy}{y^2 T_0(y)} .
$$
The overbar is an angular mean. Factor one positive semidefinite matrix per $k$ and reuse it locally. Rebuild when the waveform or transform changes. The sum over $m$ **before squaring** captures cancellation over a bounce that unsigned Fourier amplitudes cannot resolve. [A sign-flip example](controls.md) gives identical strength amplitudes with zero versus nonzero drift in angular data. The score approximates a contribution to an isotropic shell RMS, with drift in toroidal flux per radian divided by particle mass times squared speed over signed charge. It assumes zero orbit width, unperturbed mirror motion, and controlled simple roots. Check well topology, vary profiles, include other pitch ranges and compare direct orbit metrics. This is a first variation, with neither an upper bound nor an implication for losses.

**How to try it.** [Input, normalization and tests](use.md), [standalone code](metric.py), [example](example.txt). It accepts real cosine and sine pairs or complex coefficients from a numerical Boozer transform. Use full toroidal indices. It returns derivatives of the squared score with respect to the off-line amplitudes with projection and transform held fixed. A design gradient still needs the change of the spectrum with design variables.

**Link to R22.** [Fixed-disk deduction](core.md) and [pitch calculation](response.md). In a fixed smooth Cartesian Boozer disk, axis strength constant and first term $-hr\cos t$ with $h>0$, $r=\sqrt{2\psi}$, nonzero $w_0=\iota(0)-N$, vacuum must have a first breaking coefficient at some $2\le j\le4$. This uses the accepted P5 equations at **fourth physical order**. If $\ell w_0\notin\mathbb Z$ for $\ell=1,2,3$, that coefficient cannot average away across any nondegenerate closed interior band of fractional well heights. The RMS conditional on that band is asymptotic to $c r^j$ with $c>0$, the unconditioned band contribution to $c' r^{j+1/4}$. The leading squared conditional coefficient is comparable to an energy with **one** power of $|k|$, suggesting a cheap intermediate score. [Rodríguez & Mackenbach, App. B, (B2)–(B7)](https://doi.org/10.1017/S0022377823001125) already treat breaking by $B_{20}(\phi)$ alone. The new claim concerns simultaneous harmonics and the forced finite order. Constants are unevaluated and can deteriorate near resonances. No estimate here describes the confinement of fixed-width orbits in a shrinking core.


**Under reoptimization** the leading coefficients can change and cancel. In [a compact class of smooth disks](stability.md#3-three-radii-separate-more-than-one) the conditional fourth-order obstruction survives on three distinct positive flux fractions under small angular error relative to the projected well depth, with angular derivatives controlled. The three radii separate some modes invisible at one radius. The [numerical conditioning check](stability.md#5-how-poor-can-the-constants-be) illustrates how little a norm comparison alone says about design rankings.

**Test in harmonic fields.** [Pilot and provenance](pilot.md#inputs), [four paths](decision.md), [drift comparison](bounce.md#results). I optimized a finite choice on each of four 17-point line segments in external source strengths at fixed physical toroidal flux. These are related, already optimized vacuum fits from [M13](../M13/result.md). They are neither the published equilibria nor physical coil sets. Evaluate direct nonlinear mirror motion in reconstructed spectra at normalized core flux .25, .60 and .90, on the middle 70% of projected well height, using an equally weighted RMS over the three surfaces.

| Criterion minimized | Choices A–D out of indices 0–16 | Largest excess in direct drift |
|---|---|---:|
| Two-term $E$ | 10, 15, 14, 13 | 9.41% |
| Off-line strength RMS | 9, 16, 16, 12 | 4.53% |
| Half-derivative or diagonal response | 9, 16, 14, 12 | 4.53% |
| Full response or direct drift | 11, 16, 16, 13 | 0 |

On these 204 tori, after refinement the largest relative discrepancy of the full response from direct drift was $8.67\,10^{-5}$. The most it cost in RMS $E$ was 3.02%. This is an unusually favorable regime and the same input spectra and pitch rules enter both evaluations. Freezing the kernel at one endpoint worked with measured spectra throughout. Estimating all the intermediate spectra from just two endpoints cost up to **54.45%** in drift. The shortcut is unreliable.

