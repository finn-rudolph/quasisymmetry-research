# X166 · What a stellarator designer can use

**R22 rules out a particular exact endpoint. It supplies no engineering tolerance.** A three-dimensional stellarator can still have excellent approximate quasisymmetry (QS). No result here says how many more orders of reduction are worth paying for, or assigns a minimum loss fraction. In particular I would not add an algebraic residual from X161 to a design objective.

**Do the results suggest new optimization metrics? Yes, as research candidates.** My first choice to test for trapped particles in a vacuum field is a [finite-width estimate of mirror-point motion](tip.md). One bounce in the symmetric projection predicts a mean square over all starting phases and a chosen number of bounces. A [local response](response.md) aims at a different decision, reducing radial magnetic drift for a stated pitch distribution. Keep the ordinary target-specific two-term error as a constraint or companion objective. A [precession-reversal score](precession.md) diagnoses a narrow angular-drift contribution. A [two-parameter fit along field lines](tracing.md) could screen vacuum fields before fitting surfaces. These last two should not be sole minimization targets. None of these tests has established a reduction in reactor losses.

**How to use this review.** The next two sections give the scope and the published design comparisons. The design experiments below use related harmonic vacuum fits and a fixed physical core flux per family. The [local](use.md) and [finite-width](mirror.md) calculation guides include runnable examples and gradients. The analytic obstruction motivates testing additional quantities. It does not order nearby candidate designs.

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


## First choice for a new optimization test

**Estimate how far mirror points move in a specified time window.** In vacuum with $I=0$ the canonical momentum conjugate to longitude at fixed helical angle $t=\theta-N\phi-\chi_0$ is conserved in exact QA or QH. At each mirror the parallel velocity vanishes, so the momentum depends only on toroidal flux. Take a regular annulus with $w=\iota-N$ of one sign. The [momentum equation](orbit.md#equations-and-internal-checks) gives a practical first variation of the successive mirror fluxes around the symmetric projection. This is a direct way to ask whether a small symmetry error matters for a particular trapped orbit. It does not charge an exactly symmetric field for the finite radial motion **between** its mirrors.

1. From a numerical equilibrium obtain signed Boozer harmonics and transform on several radii covering the orbit, in consistent vacuum longitude. Use $s=\psi/\psi_c$, a fixed field scale $b_*$ and $\eta=m_*v_0 G/(e_*b_*\psi_c)$ for particle mass, speed and positive charge. Specify the trapped pitch distribution, launch radii and bounce count. Reject unresolved well transitions. Details and a runnable example are in [mirror.md](mirror.md) and [mirror.py](mirror.py).
2. Retain $k=mN-n=0$ in $B=b/b_*$ and follow **one** finite-width bounce in that projection per pitch. For every $k>0$ integrate the corresponding signed $ik B_k(s,t)e^{ik\phi}$ along that orbit with the known momentum weight. Save the first-half and full-bounce shifts $a_k,b_k$ and the projected advance $\Delta\phi$. These integrals include radial variation within a bounce.
3. With $z=e^{ik\Delta\phi}$ and $S_j=1+z+\cdots+z^{j-1}$, $S_0=0$, the signed responses at the two mirrors of period $j$ are $S_j b_k+z^j a_k$ and $S_{j+1}b_k$ per positive harmonic, up to the common launch phase. Average their squared moduli over $2n$ tips and pitches, sum over $k>0$ and double for the conjugates. This gives [the positive quadratic score $D_{\rm tip}^2$](tip.md#1-formula-and-proof). Apply its gradient to the sensitivity of the off-target modes and refresh the projection after a step. Use an ordinary symmetry safeguard and validate the final orbits.

**What is gained.** The two-term residual weights derivatives but cannot distinguish coherent addition over repeated bounces from oscillatory cancellation. Here $|S_j|$ can reach $j$ at a resonance and is bounded by $2/|1-z|$ away from it. The polynomial itself is finite throughout. The construction builds on prior work on [banana-tip motion and particle losses](https://arxiv.org/pdf/2208.02351#page=9), [integrability and resonances](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/fast-particle-trajectories-and-integrability-in-quasiaxisymmetric-and-quasihelical-stellarators/15BC7EDE235629960E5BF4D64E3AB85A) and [an island-width objective](https://arxiv.org/abs/2609.01890). The specific proposal here is a finite-horizon first variation of sampled displacements. No priority claim about optimizing resonances.

**What R22 contributes.** [Fixed-disk argument](core.md), [pitch lemma](response.md), [finite-width extension](orbit_order.md), all **CLAIM**. In a fixed smooth vacuum Boozer disk with the usual nonzero first-order QA or QH well, let $r=\sqrt{2\psi}=a\sqrt{s}$ and exclude $\ell w(0)\in\mathbb Z$ for $\ell=1,2,3$. The accepted vacuum P5 equations used in the rigidity argument force a symmetry-breaking term at some physical degree $2\le j\le4$. For a launch at fixed $0<s_0<1$ the normalized flux shift after one full bounce has RMS comparable to $\lambda a^{j-1}$ on **any** nontrivial compact interior band of fractional well heights, for all sufficiently small $a$ and $0<\lambda=\sqrt a\,\eta\le\lambda_0$. At fixed small positive $\lambda$ the motion within a bounce can span a nonvanishing fraction of this core. The shift between corresponding mirrors cannot be $o(a^3)$. This scaling shrinks the physical gyroradius like $a^{3/2}$. It supplies no numerical tolerance at fixed particle energy. The practical score uses the underlying momentum identity, without needing the small-core limit.

### Did this change a choice?

**Numerical CLAIM.** Starting from two [M13](../M13/result.md) harmonic vacuum fits, give every objective the same 32 source directions, RMS field-change budget, axis-radius and two transform constraints. Restore the three equalities in the actual fields after each linearized step. [Details of the steps](redesign.md), [restoration](second.md), [orbit test with both resolutions](orbit.md#thirty-two-bounce-comparison). The reference **joint** choice minimizes the equally weighted sum of squared two-term error and squared interior-band radial response, each divided by its starting square. For a left-mirror launch at $s_0=.50$ take uniform phase and turning strength across the middle 82% of the projected well. At 32 bounces compare full nonlinear trajectories in each refitted annulus, 1,920 launches per field. All entries are ratios to joint, smaller is better.

| Large-budget step | QA all-tip RMS | QA max per launch, RMS | QH all-tip RMS | QH max per launch, RMS |
|---|---:|---:|---:|---:|
| Two-term | 1.029 | 1.034 | 1.359 | 1.355 |
| Local radial response | 1.053 | 1.056 | 1.152 | 1.176 |
| Reversal estimate alone | 1.638 | 1.657 | 2.164 | 2.117 |
| $D_{\rm tip}$ | **0.663** | **0.702** | **0.768** | **0.808** |
| $D_{\rm tip}$ with caps | 0.799 | 0.811 | 0.827 | 0.843 |
| Several settings with caps | 0.816 | 0.826 | 0.909 | 0.914 |

The caps limit predicted training $E$ and local radial response to 110% of joint. Without them the 32-bounce step spent up to **2.17 times** joint's predicted $E$. After just **one** bounce it increased all-tip RMS by 57% in QA and 46% in QH. Even lower 32-bounce RMS can accompany a worse single worst excursion. This is a tradeoff within two closely studied families at chosen particle inputs. The model has no wall, electric field, collisions or demonstration of long-time confinement.

![Changing the bounce count changes which design wins](trajectories.png)

The top row uses the joint choice at each horizon as reference. The bottom row separates the pitches. Neither a single pitch nor the best window can represent them all.

## A cheaper objective for radial drift

**Estimate a specified drift before doing full particle tests.** For QA or QH, put $M=1$, $t=\theta-N\phi-\chi_0$, $w=\iota-N\ne0$. Project strength onto the target $b_s(t)$. Keep the signed or complex off-line coefficients $c_{mk}$ in $e^{i(mt+k\phi)}$ with $k=mN-n$. For each turning field strength $y$ within a selected simple well, integrate on the projected interval $b_s(t)<y$,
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


### Giving each score the same field-change budget

[One constrained redesign step](redesign.md#results) each for six scores from each of two other starting fits in the same families, at two budgets. Vary 32 independent combinations of external source strengths. Hold axis crossing radius, axis transform and core-edge transform fixed to first order. Recompute the actual fields and nonlinear local drift on four new radii $.185,.41,.74,.98$. At both resolutions the response gave the lowest middle-band drift of all six proposals in all four comparisons. The corresponding advantage over the two-term step was under 1% at the smaller budget. At the larger budget the tradeoff was substantial.

| Response step divided by two-term step | Middle 15–85% | Outer bands 9–15% and 85–91% | Combined 9–91% | Symmetry $E$ |
|---|---:|---:|---:|---:|
| QA | 0.859 | 1.340 | 0.910 | 1.258 |
| QH | 0.627 | 1.663 | 0.767 | 1.377 |

Smaller is better. Every entry compares outcomes on withheld flux surfaces. For the combined band the **joint** step minimizing the mean of the two squared scores relative to their initial squares beat the response step narrowly in all four comparisons. A diagonal approximation beat both once. All steps improved on their starting fields. The transform moved by up to $8.6\,10^{-5}$ after the finite step. A pitch band, an error budget and the accuracy of constraint enforcement need to be chosen explicitly.

## A diagnostic where precession reverses

[Velasco et al. (2021), (14), (20)–(21)](https://arxiv.org/pdf/2106.05697#page=9) use a bounded drift angle. For a stated core flux scale and a bounded field-line lift write its squared-angle contribution on a pitch band as
$$
 \mathcal G_2=\int\left\langle M(q,u)
  \left[\tfrac{2}{\pi}\arctan |A/Z|\right]^2\right\rangle_u\,dq ,
$$
with $A,Z$ proportional to the line-label and flux derivatives of the bounce action, $M$ the phase-space weight, $q$ fractional turning height and $u$ the line label. [Derivation and conventions](precession.md#1-a-bounded-angle-and-its-near-symmetry-limit), **CLAIM**. As the off-line spectrum scales to zero like $\epsilon$, write $A=\epsilon A_1+O(\epsilon^2)$. When the projected $Z_0$ has only simple interior zeros $q_i$ and no endpoint zero,
$$
 \mathcal G_2=\frac{8\log2}{\pi}\,\epsilon
 \sum_i\frac{M_0(q_i)\langle |A_1(u,q_i)|\rangle_u}{|Z_0'(q_i)|}
 +O(\epsilon^2\log(1/\epsilon)).
$$
With a precession gap the leading term is quadratic. Thus even a squared angle can depend to first order on the **absolute** response at just one pitch. Take adjacent surfaces for the fixed-angle derivative of strength and shear, find projected reversals, and reuse the radial kernel there. Check the direct reference by resolving each line's actual reversal separately.

**Numerical CLAIM.** [Test on 104 rings](second.md#primary-comparison-on-the-four-withheld-radii). The estimate correctly selected the lowest resolved squared angle in all four comparisons between the six original proposals. Choosing by middle-band radial drift cost up to 74% on the angle. Even a 192-point Gauss rule without locating the zero gave median absolute relative errors in the squared angle of 50% QA0 and 6.35% QH0. The corresponding resolved values changed by at most 0.011% on refinement. **Use this to diagnose under-resolved pitches and challenge a choice.** Minimizing just the reversal estimate gave the worst 32-bounce RMS among the eight new steps. The angle is a local proxy with a specific normalization and label convention.

## A screen before fitting a surface

**Screening proposal.** A symmetry would move a whole field-line trace into one with identical strength. In vacuum let $G>0$ be the circulation per $2\pi$ and $F_\ell$ the flow of $Y=G\mathbf B/b^2$. Set $v=1/b$. At each launch $x$ solve
$$
 L(x)^2=\min_{\mathbf B(x)\cdot a=G}
  \int |d(v\circ F_\ell)_x\, a|^2\,d\mu(\ell)
$$
for a probability distribution of shifts. Trace $Y$ and two first variations from directions perpendicular to the field. Least squares in their two coefficients uses only the field and first derivatives. Use several shifts or one or two turns. No transform or candidate surface enters this local number. On a true torus $E_{1,N}\ge\|L\|_2/\|v\|_2$, since the actual helical direction transports with the trace. On a filled core $V$, any **known** subset $U$ gives $\int_V E_{1,N}^2\,dV\ge\int_U b^2 L^2\,dV$. [Derivation](tracing.md#1-field-line-data-without-a-fitted-surface) and [one-section implementation](prescreen.md#a-one-section-bound). This can in principle reject bad candidates given reliable inclusion and error estimates. A small lower bound cannot accept a candidate or establish a surface.

* On [24 fitted tori](lsfit.md) dense two-turn sampling retained 99.24–100% of the RMS for the intended target. The five-time version could retain only $2.48\,10^{-7}$ **of** the RMS after deliberately switching the target. This is a relaxation over all directions. It needs a separate helicity check.
* [Without fitting candidate tori](prescreen.md#trial-protocol), launches on scaled linear-axis ellipses recovered all four best flux-RMS choices on A–D. Peak error cost at most 0.256%. Some estimated scores ran 16% high. Guessed launch curves give a heuristic. [Short-window harmonic fits](waveform.md) offer a comparator.
* [An added constraint](target.md) recovers target sensitivity using the weighted transform $2\int_0^{\psi_c}\psi\iota\,d\psi/\psi_c^2$. A pair-winding estimator was too noisy. [Return-map action on a known section](action.md) worked better. On eight refined cases the corrected score retained about 99–100% for the intended target and 97–100% for the deliberately wrong one. Coarse quadrature overstated a matched score by 14.7%. **I would benchmark this as a screen, with direct checks on finalists.** Its cost advantage over a good torus solver remains unmeasured.

### A quantitative mathematical target

The strongest new mathematical claim here is a [uniform vacuum estimate](tracing.md#7-stronger-sampling-conclusions) for varying designs. Fix units, positive lower and upper bounds for axis length and strength, and an embedded normal tube of fixed radius carrying the bounded vacuum field. Keep the trace of the linear transverse magnetic return in a compact subset of $(-2,2)\setminus\{-1\}$. On **three** regular tori sufficiently close to the axis, at three distinct fixed positive fractions of flux radius squared $2\psi_i=a^2 t_i$, one has
$$
 \max_i E_{1,N_i}(\psi_i)\ge c a^4,\qquad c>0,
$$
for sufficiently small $a$, even allowing a different integer $N_i$ on each torus. Each needs straight angles in vacuum longitude and a simple enclosing section curve. There need be no foliation between them. The axis and two positive radii also work. [One field period](period.md) can suffice for the return test. [Strength errors](strength.md) need their own proof, with angular shape control for the three-surface RMS. [Ten section moments](area.md) remove the order-three resonance exclusion in a volume version.

The mechanism is local. Fitting much too well would recover a vector commuting with the vacuum flow through degree four. It generates a periodic disk to the required order, contradicting the particular vacuum P5 equations. Three limiting ellipses detect every polynomial of degree at most four. Compactness comes from the ambient harmonic field bounds. **Neither the constant nor the onset radius is evaluated.** For [one fixed smooth disk](core.md) one obtains further case distinctions with current and pressure. For the exceptional circular zero-transform QA case, [explicit nonsymmetric nested vacuum examples](core.md#6-an-exact-family-with-arbitrarily-late-breaking) give arbitrarily late breaking and arbitrarily small amplitudes. Nonaxisymmetry alone cannot give a universal QA error gap.

## Checks I would use now

* **Specify a radial norm.** A peak, a weighted flux integral and a sum on selected surfaces answer different questions. On [paths A–D](decision.md#results), three-point Gauss or Radau weighting selected all four 12-point flux-RMS minima. The worst excess in peak was 27%. Edge alone found all four sampled peak minima, costing up to 42% in RMS. The [finite-order fit](diagnostics.md) had no selection benefit over the edge here and underestimated one pilot peak by 6.47%. Hold back extra surfaces and resolve the angular tail. Three tori test an asymptotic obstruction under specific hypotheses. They cannot certify a full design.
* **Check the winding and amplitude of the dominant poloidal harmonic.** A [periodic-loop inequality](helicity.md) bounds how small a target error can be if the winding is wrong. Report it as a branch diagnostic. If the harmonic collapses the test loses power. A target-independent trace score can miss this failure.
* **Check current consistency at active pressure.** The [parallel-current identity](diagnostics.md#4-a-local-check-with-an-imposed-current-budget) connects each nonconstant Fourier component of $1/b^2$ to a current harmonic times $m\iota-n$. At resonance it can expose inconsistent data. A quantitative lower bound on $E$ from this argument needs an independently justified budget on current variation within a torus. It can be zero. It does not replace a bootstrap or stability calculation.

