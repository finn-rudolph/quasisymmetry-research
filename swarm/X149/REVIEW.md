# Referee report on X149

12 December 2026. I reviewed the repository lane through `67e2f14` under [the referee rules](../../rules/REFEREE.md). No independent-lane dictionary applies.

## Important

**ACCEPTED in the scopes below.** The brief's single reversible harmonic fails at every finite $n$ and every amplitude. A finite collection of exterior circular filament loops also cannot produce a filled quasi-poloidal (QP) leaf, even with the specified algebraic background. The first test really does give closed contours of equal magnetic period. They fail the full waveform test.

**Correct [cyclic.md (5), lines 236–246](cyclic.md#L236) before reusing it.** The moving endpoints give $L/b^2$ in place of $1/L$. I reject the printed general identity and accept the weak cyclic conclusions with the correction below. No accepted graph fact needs reversal.

**The general filled vacuum QP problem remains open.** These are exclusions for one specified helicity in specified classes. X149 supplies no example. I propose a [finite-modulation extension](review/monotone.md), **CLAIM** for a fresh referee. It is independent of the grades below.

## Verdicts and proposed graph text

I read the brief and first test, notes, result, all eleven proof files and both programs. The numbered statements below are proposed graph text, with evidence and scope. Numbers follow [result.md](result.md). All accepted mathematical results have written proofs. No additional computation is required for those grades. My detailed checks are in [sources.md](review/sources.md) and [cells.md](review/cells.md).

**Common setting for the filled results.** Work in real Euclidean three-space. Cut at a smooth embedded torus $S$ bounding a compact solid torus $\Omega$. Assume $B$ smooth, nonvanishing, curl and divergence free on the solid with a collar, and tangent to $S$. Normalize the longitude circulation to $2\pi$ by scaling and orientation, with local potential $B^\flat=d\chi$. The excluded trace is $F=|B|^2=f(\chi)$ on $S$ with $f$ periodic and nonconstant. No internal foliation, transform, field symmetry, knot type or return assumption is needed for results 1–7 unless explicitly specified. These statements concern one boundary of the inner solid, so they also apply to an interior leaf of a larger equilibrium.

### 1. Single harmonic — ACCEPTED

On $\Omega\subset\{R>0\}$ there is no such trace, even allowing constant $f$, for $\chi=\phi+n^{-1}U(R,z)\sin n\phi$ at any integer $n\ge1$. Allow rigid motions, constant phase and rescaling. Require $U$ smooth on a neighborhood of the projected solid and $U_{RR}+R^{-1}U_R+U_{zz}-n^2R^{-2}U=0$ there. In fact $|U|<1$ and positive angular velocity follow from the field hypotheses. No amplitude or small-bend condition occurs. The common values at consecutive reflection sections and the second potential derivative at a minimizing section already contradict the planar translation identity. Evidence in [single.md 7–180](single.md#L7) and [my §1](review/sources.md#1-one-fourier-harmonic).

### 2. Analytic phase curves and algebraic corrections — ACCEPTED

For any filled QP trace as above, $S,f$ are analytic and the ambient two-form $dF\wedge dG$, $G=B\cdot\nabla F$, cannot vanish on an open neighborhood. On dense open patches each phase arc is a regular intersection of levels of $F$ and a second observable, either $G$ or a derivative of a coefficient of that two-form. Thus algebraic field components imply locally algebraic phase arcs there. If $S$ avoids a specified line and $d\chi=c\,d\phi+dH$ near $S$ for its azimuth, $c\ne0$ and $H$ locally analytic algebraic in Cartesian position, the trace is impossible. This includes any finite harmonic polynomial, exterior point-source and multipole corrections. The exponential relation forces constant azimuth along phase fibers, impossible at minimum $R$. Evidence in [algebraic.md](algebraic.md), [separated.md 48–72](separated.md#L48) and [my §3](review/sources.md#3-analyticity-and-the-phase-arcs). My direct rank calculation there uses $G$ itself near a maximum degenerate to any finite order. Algebraicity of $B$ alone gives the arc conclusion.

### 3. Stress, time and the first test — ACCEPTED

With $w=f^{-1/2}$ and $f$ extended by potential angle, every smooth vector field $X$ satisfies
$$
 \int_\Omega w\big((F-f)\operatorname{div}X-2(B\otimes B):\nabla X\big)
 =\int_\Omega(F-f)w' B\cdot X .
$$
In particular $3m^2-M^2\le d M^4\|w'\|_\infty$ for $m=\min\sqrt f$, $M=\max\sqrt f$ and any enclosing radius $d$. Even a constant positive boundary strength is impossible. For $R>0$ use $X=e_R/R$ to get (3) of [stress.md](stress.md), including its minus sign.

For items 3, 8 and 9 use $q=(x,y)=n(R-1,z)$, $t=n\phi$, $h=1+\delta x$, $\delta=1/n$, $n\chi=t+a v(q,t)$ with $v$ periodic of period $2\pi$ in $t$. For $a,\delta\to0^+$ on a fixed bounded scaled region containing the solid, uniform $C^2$ control of $v$ already requires $\delta=O(a^3)$ under QP. No cutoff is needed here.

In the [brief writer's Dirichlet family](BRIEF_NOTES.md#L14), for small fixed $c>0$ and $\delta=c a^2$, the one-turn period divided by $2\pi$ has a nondegenerate minimum and nearby regular closed contours on an inner disk for all sufficiently large integers $n$. Its expansion is $1+2\delta x_0+a^2(I_0^2+I_1^2)/2+O_{C^2}(a^3+a\delta+\delta^2)$ at initial radius $r$. The period condition passes, the stress condition fails, and the straight radial common waveform lives on a periodic cylinder. The exact straight period formula (5) requires equal endpoint values of $v$, as for sine modes. Evidence in [stress.md 3–98](stress.md#L3) and [my §2](review/sources.md#2-stress-and-the-hand-test).

### 4. Separated and implicit corrections — ACCEPTED

The azimuthal exclusion of item 2 holds when $H$ has a finite regular analytic representation on one open ambient patch meeting $S$ using the precise operations of [separated.md §§1,3](separated.md). These include regular implicit systems with invertible auxiliary Jacobian, real exponentials and positive-argument real logarithms, axial trigonometric functions at real frequencies, and both radial branches of the integer-order cylindrical equations (1) at finitely many complex parameters, using real and imaginary parts. The physical arguments are as specified there. In particular this excludes finite separated cylindrical Laplace sums at arbitrary amplitudes. The proof forces a single covector $d\phi+\kappa dz$ to vanish on phase fibers, $\kappa$ in the rational span of the axial frequencies. The minimum-radius fiber would lie in a line or an unbounded helix. Evidence in [separated.md 48–251](separated.md#L48), [finite.md §2](finite.md#L55) and [my §4](review/sources.md#4-the-germ-field-special-functions-and-residues).

### 5. Toroidal and loop corrections to a nonzero azimuth — ACCEPTED

With the explicit nonzero $c\,d\phi$ and line avoidance of item 4, the regular expressions may also use finite toroidal Laplace harmonics of either branch about arbitrary circles, local scalar potentials of exterior circular loops, and the indicated Bessel systems at different regular arguments such as distances to other axes. Correlations of arguments and constant arguments along an arc are allowed. If a meridional half-plane contains a closed section curve on which $B$ is purely azimuthal, finitely many trigonometric factors of arbitrary real linear phases are also allowed. The exclusion persists in all these cases. Evidence in [toroidal.md 3–250](toroidal.md#L3) and [my §4](review/sources.md#4-the-germ-field-special-functions-and-residues).

### 6. Exterior circular currents without an azimuthal background — ACCEPTED

No filled QP trace exists for the field of finitely many circular current filaments disjoint from $\Omega$, with arbitrary positions, orientations, linking and real strengths. This also holds after adding finite real toroidal Laplace potentials of [toroidal.md §2](toroidal.md#L68) about exterior circles if at least one actual loop remains after combining duplicates and the resulting field has the common regularity. Neither coaxiality nor a background circulation source is required. Evidence in [loops.md §§1–9](loops.md), items 2, 4–5 for the arc and matrix lemmas, and [my §5](review/sources.md#5-removing-the-explicit-azimuth). The dimension count, including both primitive entries for each independent loop at full position dimension, is essential.

### 7. Mixed fields — ACCEPTED

The same exclusion holds for $B=B_0+B_1$ near $S$ with $B_0$ vacuum and given on a surface neighborhood patch by **regular real algebraic field formulas**, and $B_1$ a nonzero field from the loops and optional toroidal harmonics of item 6, retaining at least one genuine loop. The potential of $B_0$ may be multivalued and nonalgebraic. With toroidal harmonics alone in $B_1$, require that contribution nonzero, $B_0$ smooth vacuum on the solid and the added potentials single valued along a representative of the generator. Evidence in [mixed.md §§1–5](mixed.md), [loops.md §§1–4,6–7,9](loops.md) and [my §5](review/sources.md#5-removing-the-explicit-azimuth). The linear relation from the primitive rows replaces the homogeneous sign test for the total field. Neither argument covers an arbitrary algebraic field with $B_1=0$.

### 8. Weak cyclic cells — ACCEPTED with (R) below

In the scaling of item 3 let $a,\delta\to0^+$ and
$$
 \Delta_qv+\delta h^{-1}v_x+h^{-2}v_{tt}=0 .
$$
Assume $v$ uniformly bounded on a fixed transverse open set times the cell circle, the selected filled solid in a compact subset there, its initial section a disk converging in $C^2$ to a smooth bounded Jordan disk, and smooth convergence on compact sets to $v_*$ with $\partial_t v_*$ nonzero somewhere over that disk. Work along such a subsequence. A QP trace forces a circular limit and radial $v_*$ there, exact rotational invariance of the solid by $2\pi/n$ for all sufficiently large indices, and $\liminf a\log n>0$. No initial symmetry of the section, zero mean or reflection assumption is needed. **Any fixed cutoff in the longitudinal frequency of $v$ excludes the sequence at all relative rates**, with no transverse angular cutoff. In the reversible finite sine case the uniform bounds and nonzero smooth subsequential limit on a fixed neighborhood of the limiting closed disk suffice for the swept-disk hypotheses. Evidence in [weak.md §§1–6](weak.md), [cyclic.md §§1–5](cyclic.md), item 3 and [my cell checks §§1–2,4](review/cells.md).

### 9. Finite modulation near a round straight cell — ACCEPTED

Use the same scaling with $a=1$, $\delta\to0^+$, fixed longitudinal cutoff and $C^1$ section graphs tending to a circle $r=r_*>0$. Require smooth convergence on compact subsets of a common neighborhood of the closed disk to a regular radial straight correction
$$
 V=\mathrm{const}+\sum_{k=1}^K I_0(kr)(A_k\sin kt+B_k\cos kt)
$$
with some active frequency. For sine-only data throughout the sequence assume $1+V_t(r_*,0)>0$. For arbitrary phases and a possible mean assume a strict local extremum of the reference line radius at the section, positive $1+V_t$ there and nonzero stream value $C=\int_0^{r_*}s(1+V_t(s,0))\,ds$. Such a section exists on a nonconstant periodic radial tube of positive angular speed across the filled disk, provided the common neighborhood is available there. Then a common waveform even locally in potential time around that crossing is impossible along the sequence. No differentiable branch assumption is needed. Evidence in [finite.md §§1–5](finite.md), [phases.md §§1–5](phases.md), [weak.md §6](weak.md#L344), [cyclic.md §5](cyclic.md#L327) and [my cell checks §§3–4](review/cells.md#3-finite-modulation-at-fixed-angular-frequency).

**Auxiliary result used by 4, 5 and 9 — ACCEPTED.** For finitely many nonzero complex parameters with distinct squares, the order-zero modified Bessel fundamental matrices over $\mathbb C(r)$ are algebraically independent subject to their individual determinant equations. In particular the regular pairs $I_0(kr),I_1(kr)$ for distinct positive integers $k$ are algebraically independent over $\mathbb C(r)$. See [finite.md 55–129](finite.md#L55), [separated.md 156–197](separated.md#L156) and [my special function checks](review/sources.md#4-the-germ-field-special-functions-and-residues). For distinct arguments only the individual projections and perfectness are used in item 5.

## Errors and overstatements

1. **Rejected as printed**, [cyclic.md 236–246](cyclic.md#L236), second identity in (5) and the stated variation of $\Delta v$. At each endpoint the radial displacement $Y$ is measured at fixed physical time. Holding potential time fixed moves the endpoint by $-aL(W+V_rY)/b^2$ since $d\tau/dt=b^2/L$ on the straight reference. In the lane's notation $J=aV_r$, $b^2=L^2+J^2$. The corrected identities are
   $$
    \delta_{\rm var}(\Delta v)=\frac{L(0)V_r(r_0,0)}{b(0)^2}(Y(2\pi)-A),\qquad
    \frac{Q_m}{E}=I-\frac{(1+b(0)^{-2}) V_r(r_0,0)}{2\pi}\frac{R_m}{E}. \tag{R}
   $$
   **ACCEPTED with this replacement.** At a turning section the difference disappears. At a general section $R_m/E=O(E^{1/2}+\delta/E)=o(1)$ and the corrected multiplier stays bounded, which is all line 249 needs. No change to the claims in §1. See [derivation](review/cells.md#1-the-time-endpoints).
2. [BRIEF_NOTES.md 9–10](BRIEF_NOTES.md#L9) records X144 at an earlier grade. [X144's review](../X144/REVIEW.md) now accepts the two transverse QH examples with nonzero current. This has no bearing on the vacuum premise.
3. Read “excluded” in [result.md 28–32](result.md#L28) as excluding the QP trace. The fields and closed contours themselves can exist. In [result.md 110–135](result.md#L110) retain the convergence, collar and nondegeneracy hypotheses above. The asymptotic exclusions supply no universal numerical threshold. The discussion in lines 164 onward is heuristic or a proposal, with no asserted quantitative residual gap.

## Exact checks and provenance

**ACCEPTED as exact local identities.** The eleven labeled checks in [identities.py](identities.py) cover reflection curvature, its single-mode and metric specializations, the two quadratic signs, highest-degree bend coefficient, pole numerator, time and transversality terms, even variation and Bessel forcing. The five checks in [loop_checks.py](loop_checks.py) cover both parameter derivatives, row flatness, the fixed-argument differential and separated Laplacian. I read both programs and reran copies. Their stdout matched [identities.txt](identities.txt) and [loop_checks.txt](loop_checks.txt) byte for byte. They do not certify the analytic steps or the erroneous endpoint formula.

From the repository root, with `SW_MEM_GB=2 SW_CORES=8-11 SW_THREADS=1` exported, I copied the submitted scripts, ran the following commands and removed the duplicate scripts and outputs after comparison. The separate referee checker remains in place.

~~~sh
cp swarm/X149/identities.py swarm/X149/loop_checks.py swarm/X149/review/
swarm/sw run X149 swarm/X149/review/identities.py
swarm/sw run X149 swarm/X149/review/loop_checks.py
swarm/sw run X149 swarm/X149/review/independent.py
~~~

Elapsed times were 0.48 s, 0.45 s and 0.44 s, each under 67,000 KiB peak RSS. Initial reruns also matched under a tighter inherited virtual-memory cap that produced a wrapper warning. The recorded reruns above used the standard 2 GB wrapper limit without warnings. [My separate checker](review/independent.py) and [its output](review/independent.txt) verify the endpoint calculation, the loop equation from curl curl and the reflection curvature directly in potential time. The proofs and derivations above are the decisive evidence.

I checked [Singer §1.3](https://arxiv.org/pdf/0712.4124#page=12) against the precise Galois claims, [X146 §1](../X146/lift.md) for the closed-form method, [X72 §5](../X72/lane/result.md#L327) for the period test, [X141 §§8–9](../X141/proof.md#L391) and [S5](../../rounds/R21/strategy/strategy.tex#L668) against the premise. `git ls-files --error-unmatch` confirmed the 19 submitted X149 files and the cited local dependencies and graph files are tracked. The new review files are left uncommitted per the referee rule. No cluster request is needed.

## Relation to the graph

The common setting and verdict paragraphs above give copy-ready statements and evidence. I would group the new facts as follows.

| Items | Placement |
|---|---|
| 1 and 3 | **New** single-harmonic and stress exclusions. The necessity of equal periods in the one-turn case is already in [d67d502a](../../knowledge/graph/d67d502a.md), X72 §5. The closed contours demonstrate the limit of that test. [91e264cc](../../knowledge/graph/91e264cc.md) concerns transport up to time shift under weak symmetry. QP requires agreement at the same potential angle. |
| 2 | **New** boundary regularity, phase arcs and algebraic-correction obstruction. [3d5d4760](../../knowledge/graph/3d5d4760.md) uses an ambient three-form for local weak QS. Here two ambient differentials cut out a curve on a single invariant torus. [44cf2841](../../knowledge/graph/44cf2841.md) concerns an elliptic axis with a normalized witness. |
| 4–5 and the Bessel lemma | **New** exact finite-expression exclusions and a reusable independence argument. Related to the special-family tests [796115d9](../../knowledge/graph/796115d9.md) and [2e5d241d](../../knowledge/graph/2e5d241d.md), with a different source class and only the QP helicity excluded. X146's closed-form argument is extended to coupled matrix equations. |
| 6–7 | **New** circular-current exclusion, with item 7 extending item 6. Preserve the nonzero matrix-dependent contribution and the extra period assumption in the harmonic-only variant. No implication of genericity from [d67d502a](../../knowledge/graph/d67d502a.md) could exclude an individual exceptional source configuration. |
| 8–9 | **New** shrinking-cell results. [3a5d9eb7](../../knowledge/graph/3a5d9eb7.md) uses a fixed reference and QS on a collar. [f9b10ec8](../../knowledge/graph/f9b10ec8.md) asks about closeness on a fixed solid in field topology and remains open. [950a3d5f](../../knowledge/graph/950a3d5f.md) uses the finite two-term identity throughout a punctured tube, and [2f15dd88](../../knowledge/graph/2f15dd88.md) requires a normalized pair at an elliptic axis. The fields and the selected tori may both vary in X149. |
| Programs | Reproduced algebra supporting the listed proofs. No separate equilibrium claim. |

## What it answers

The [brief](BRIEF.md) asks the right question for the transverse vacuum part of [Round 21](../../rounds/R21/aim.md). A zero longitude period would give a globally exact harmonic Neumann potential on $\Omega$ and zero field by the energy identity. The meridian bounds in $\Omega$ and its period vanishes. Thus in a filled Boozer marking the tangential covariant form is $d\varphi_B=d_S\chi$ after normalization. A QP profile is exactly $F=f(\chi)$ there. Its phase covector takes the positive value $F$ on $B$, so the symmetry is transverse and the finite two-term coefficient is zero. Also $\nabla^S_B B=\nabla_S F/2$ is parallel to $B$, giving geodesics on reparametrization. These are necessary tests on any proposed filled example. There is no inference of a global Boozer chart or nested dynamics from an arbitrary boundary solution.

This meets the requested **obstruction where the period test is inconclusive**. In particular the finite polynomial or point-source correction to the azimuth suggested by [S5 line 893](../../rounds/R21/strategy/strategy.tex#L893) cannot give an exact QP solution even if a numerical fit is excellent. The proofs give no uniform approximation bound as source complexity grows.

[Question 2](../../OPEN_QUESTIONS.md) already has a resonant angular vacuum answer in [X141](../X141/REVIEW.md) and transverse current-carrying QH answers in [X144](../X144/REVIEW.md). The first has $G=0$ on its selected leaf and fails finite two-term QS there. The second uses nonzero current. Neither is a vacuum QP example. [X145](../X145/REVIEW.md), [X146](../X146/REVIEW.md) and [X147](../X147/REVIEW.md) concern other specified families. Excluding one eligible QP leaf excludes a pair or shell requiring that leaf, with the same sequential qualifications for 8–9. This does not decide 2.a or either version of 2.b in general, other helicities, arbitrary vacuum fillings, or the full equilibrium problem. There is no new candidate requiring a field-only asymmetry or Boozer verification.

## Tools and techniques

* The Hopf argument gives regular analytic phase arcs even when an initially smooth flux label need not be analytic. The rank check in [sources.md §3](review/sources.md#3-analyticity-and-the-phase-arcs) avoids differentiating an exceptional rank locus.
* Restricting the flat matrix equations to one arc gives an exact dimension count. The primitive-row period test detects an obstruction even when all divisorial residues vanish. The final moving polynomial argument needs only local normality and bounded degree on a phase interval.
* In the cell problems, the divided time and return observables separate the mean drift and translation from the bend. Testing a rational identity on the formal streamline allows specializations inaccessible on the real trajectory.

## Open questions and next steps

1. **General vacuum QP.** Can a nonvanishing vacuum filling with nested tori and a collar have one nonconstant QP leaf outside the classes above? First test a nonradial straight periodic cell with a free boundary and positive angular speed. Its potential-time data must match throughout the cell. A straight solution would still need a bending and filling argument.
2. **Unbounded longitudinal spectrum.** Under item 8's compactness assumptions, can $a\log n$ bounded away from zero actually support QP? For a limiting radial displacement $D$ in [weak.md (9)](weak.md#L319), characterize positive $\mu$ allowing periodic solutions of $Y''+\mu D''Y=0$ with the trace and return constraints. In particular test whether two neighboring large angular frequencies can jointly produce a first angular mode through quadratic terms. The highest-frequency comparison fails for infinite Fourier series.
3. **Algebraic fields alone.** Can one rule out a QP leaf for regular algebraic field components when the potential lacks the azimuth-plus-algebraic representation and there is no loop contribution? Polygonal current circuits are a concrete test. Item 2 still forces algebraic meridian arcs, but the positive matrix quadratic of item 7 is absent.
4. **First check proposed for another referee.** [review/monotone.md](review/monotone.md), **CLAIM**. Keep item 9's convergence, disk and cutoff in the arbitrary-phase case and require only $L(r_*,0)>0$ at the section. I propose dropping the strict extremum and $C\ne0$ conditions. Check the normal derivative test when $C=0$, the formal time involution at one frequency, and the growing and decreasing sides of a fixed monotone segment for large $m$. The same segment argument simplifies the fixed-cutoff $am\to\infty$ test in item 8. A separate proof review is missing for promotion.
