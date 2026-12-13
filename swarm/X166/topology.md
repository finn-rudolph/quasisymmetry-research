# When is a simple-well objective even applicable?

The [M182 survey](../M182/result.md) found many split wells on new QA data, and a striking separation by $E/(|w|\,\text{depth})$ in that sample. Can we tell directly which surfaces are at risk, at low cost and before tracing or differentiating any bounce? Here is a count on the **actual angular field**. It uses the same first derivatives as a two-term score plus one poloidal derivative. It can detect narrow ranges of bad turning fields missed by a pitch grid. It is a **domain check**. Reducing its value alone need have no benefit for confinement.

## A count and a sufficient condition

**X166 CLAIM.** Work on one regular surface, with $w=\iota-N\ne0$. Specify a band $[y_-,y_+]$ of turning strengths, $\delta y=y_+-y_->0$. Choose a constant $\chi$ for the center, e.g. the minimum of the projected strength. Let $t=\theta-N\phi-\chi$. Take a lifted line $\phi=u+t/w$, $-\pi\le t\le\pi$ and define $F(t,u)=b(t+N\phi+\chi,\phi)$. Write $L=\partial_\theta+K/w$ with $K=N\partial_\theta+\partial_\phi$, so $dF/dt=Lb$. Use uniform phase $u$ over the period and uniform $y$ on the band. Expect one well containing the center, with the ends of the interval above $y$.

For a given $u,y$, count every strictly **upward** crossing of $y$ on the left half and **downward** one on the right. Add one for each failed cut condition $F(0,u)<y$, $F(-\pi,u)>y$, $F(\pi,u)>y$. For a.e. phase and height the result is a nonnegative integer, zero exactly when the cut conditions hold with two simple crossings and no others. If all cuts hold and there are $2r$ crossings, this integer is $r-1$. Indeed the difference of the two oriented counts on either side is fixed by its endpoints.

Write $B(t,\phi)=b(t+N\phi+\chi,\phi)$, and $R(v)=\min(1,\max(0,(v-y_-)/\delta y))$. With $\langle\cdot\rangle_\phi$ the angular average at fixed $t$, the expected count is
$$
 \mathcal C=\frac1{\delta y}\int_{-\pi}^{\pi}
 \left\langle {\bf1}_{y_-<B<y_+}\,
       [-\operatorname{sgn}(t)(\partial_t+w^{-1}\partial_\phi)B]_+
 \right\rangle_\phi dt
 +\langle R(B(0,\phi))+2(1-R(B(\pi,\phi)))\rangle_\phi .
 \tag{1}
$$
In particular the probability of failure for this **specified cut and measure** is at most $\min(\mathcal C,1)$. A zero count implies a single simple pair almost everywhere. The formula extends to other prescribed densities in height by replacing the normalized indicator by the density and $R$ by the corresponding cumulative distribution.

**Proof.** Fix a line. Smoothness makes critical values a null set. The three cut values are another null set. On the open union of intervals where $F_t>0$ on the left, integrate the number of hits against $dy$ by the change of variable $y=F(t,u)$ on each such interval. Sum the nonnegative contributions. The negative derivative on the right gives the other count in the same way. Boundary failures give the three terms involving $R$. At each fixed $t$, $u\mapsto\phi$ is a translation. The two endpoints have identical angular distributions by periodicity. This proves (1) and the bound. Tangent roots, extrema at critical heights, discontinuous field data and launch distributions with atoms can require separate checks. There is no conclusion about lifetime or trapped volume from this unweighted probability.

**Computing and checking.** [well_count.py](well_count.py) evaluates (1) with a two-dimensional FFT and a tensor trapezoid rule. It also applies the following bounds to a real finite spectrum. In coordinates $t$ and $P\phi$ for $P$ field periods use an even grid with nodes at both cuts. The frequencies are $(m,j)$ with $j=(mN-n)/P$. For any series with complex amplitudes $c_{mj}$ including both signs, its bilinear interpolant on the grid has uniform error at most
$$
  e(c)=\frac18\sum_{mj}|c_{mj}|\big((m h_t)^2+(j h_{P\phi})^2\big).
$$
Apply one-dimensional interpolation in succession. Each error is at most the step squared times the sup second derivative divided by eight, and the interpolation operator is a contraction in sup norm. Use the formula for $B$ and for the derivative with coefficients $i(m+Pj/w)c_{mj}$. On each rectangle take the range of the four corners enlarged by the corresponding error. Discard rectangles missing the height band. Upper-bound the integral using the possible wrong slope on every remaining rectangle. Lower-bound it using the necessary wrong slope on those **entirely** in the band. Use analogous one-dimensional bounds on the cuts. The quadrature and bounds are separate estimates.

* **simple** requires strict endpoint inequalities and correct strict slope on every rectangle meeting the band, a sufficient single-well test **throughout**. It can succeed when [a coefficient triangle bound](use.md#what-the-program-checks) fails. It is still conservative.
* **failure** requires a grid node violating a cut strictly, or a wrong slope strictly inside the band. By continuity such a witness affects a positive-measure set. A bad choice of cut can itself be at fault.
* **unknown** means refine or do a direct topology check. The implementation uses floating point and **does not enclose rounding or truncation errors**. A projection minimum used to set the cuts and band is itself computed numerically. The bounds are relative to those choices.

## Why a global symmetry threshold cannot do this in general

**X166 CLAIM**, for angular data. Fix $w\ne0$, $0<h<1/2$, $N=0$, and use the same nondegenerate compact band of fractional heights interior to $(0,1)$ in the well $1-h\cos t$. Let
$$
 B_m=1-h\cos t+\epsilon\cos(mt+k\phi),\qquad k>0\ \text{integer}.
$$
For fixed $h,k,\epsilon$ the two-term $E$ is independent of $m$. At each $t$, uniform phase gives the same joint distribution of $B$ and $K B$. Thus the ordinary off-target strength RMS, the two-term RMS, its [pitch-weighted upper bound](drift.md#1-an-inexpensive-pitch-weight), the projected depth and $E/(|w|\,2h)$ are identical. Nevertheless the topology can differ everywhere in the band.

Choose a large positive integer $M$, let $\nu=M+k/w$ and $\epsilon=6\pi h/\nu$. With $m$ the nearest integer to $-k/w$, the line frequency is at most $1/2$ in modulus. The perturbation is uniformly small in $C^1$ on every line. Since projected roots have uniform margins on the closed interior band, there is exactly one simple pair with good cuts for all labels when $M$ is large enough.

With $m=M$, take either unperturbed root $t_*$ at any height in the band. Within $|t-t_*|\le3\pi/\nu$ the unperturbed strength differs from the turning field by at most $3\pi h/\nu=\epsilon/2$. At the alternating extrema of the extra cosine, the difference of the **total** strength from the turning field therefore alternates in sign. There are at least six such extrema for every label, hence at least five distinct crossings near **each** root. For large $M$ both intervals stay in their respective halves. The cuts are good and the count is at least four almost everywhere. Meanwhile $E=O(k\epsilon)$ tends to zero for fixed $k$. The issue is unrestricted poloidal frequency. This does not contradict a statement on a uniformly regular compact class or the empirical separation found by [M182](../M182/domain.txt). No realization of these sequences by Euclidean equilibria is assumed.

## Reproduction

Use the input convention of [metric.py](use.md#inputs-and-example) for the first example. Optionally supply the number of field periods as nfp, otherwise use one full turn. [Synthetic check](well_check.py) computes the FFT formula, and separately counts crossings on a piecewise linear interpolant along fixed lines by differencing its clipped height. For the post hoc [survey](well_survey.py) use [M182's read-only input routines](../M182/data.py) with [the staged public inputs and hashes](../M182/INBOX.md) and [the comparison data](../M182/survey.json). Neither those equilibrium calculations nor the comparator labels are my own. The public input transformation is shared. This is a test of a different mathematical criterion on that same sample. The survey records the input hashes again.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/well_count.py swarm/X166/example.json
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/well_check.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/well_survey.py
~~~

## Checks on synthetic data and public equilibria

**Numerical CLAIM, float64.** The [small example](well_example.txt) passes the strict cell check. In [synthetic tests](well_check.txt) with $w=1/\sqrt5$, $k=1,\ h=.1$ and $M=128$, the low-frequency variant gave zero at both resolutions. The high-frequency variant gave 12.42739 on the fine grid against 12.42736 by the line method. In a case chosen to exercise the cut terms, their contribution was .08309 of a total 4.56276, versus 4.56248 for the total by the line calculation. The upper and lower bounds printed there can be much farther apart on the coarse mesh, as expected for high poloidal frequency.

[Public-field data](well_survey.json) and [log](well_survey.txt). Apply (1) in $b$ units to the middle 70% of each projected well. Use the minimum of that projection as center, the same surfaces and Fourier cutoffs as [M182's initial survey](../M182/survey.json). Measure $t,P\phi$ on $512\times256$ then $1024\times512$ points. For comparison mark any nonzero number of bad orbits on either of M182's two grids for that band. Important differences are the fixed angular cell here, their moving interval centered on the selected pair of roots, and their **unweighted number of Gauss nodes** vs integration with uniform turning height here. Their sampled fractions cannot be compared directly to the bound in (1).

| Initial M182 flags | Pass slope and cut checks | Witness of failure | Unresolved |
|---|---:|---:|---:|
| Neither grid found a failure | 22 | 2 | 1 |
| At least one grid found a failure | 0 | 20 | 0 |

The table was identical at both FFT resolutions. The maximum absolute count change was .000746. Relative change reached 4.49% for small positive counts. All three surfaces with an explicit cut penalty were in LSP53. The median time for **both** meshes was .113 s per surface, excluding equilibrium processing. These are numerical checks on finite Fourier series. In particular no statement here establishes the topology of an experimental field.

The two extra flags were both HSX, $s=.19841,.64286$. The respective fine counts were $5.81\,10^{-5}$ and $2.56\,10^{-5}$. The positive lower estimates $3.06\,10^{-5}$ and $5.29\,10^{-6}$ and strict cut margins suggested a real issue on a small range of angles and pitch. The unresolved surface was HSX at $s=.50$, where the upper estimate was $2.62\,10^{-6}$.

### Direct four-root witnesses in HSX

**Numerical CLAIM.** [Script](hsx.py), [full parameters, brackets and output](hsx_check.txt). For these series $N=4,\ P=4$ and the projected minimum is at $t=\theta-4\phi=0$. Fix the line by $\phi=u+t/w$. I searched the previous $1024\times512$ grid for an interior wrong slope with a large product of wrong slope and distance from the band limits. I retained the resulting $(u,q)$ when changing from the original $(m_{\max},n_{\max}/P)=(40,24)$ transform to $(56,32)$. Both use [the same HSX input and transform implementation](../M182/data.py), with increased integration resolutions at the higher cutoff. The physical turning field changes with the extrema of that projection. Solve $B(t)-y=0$ directly in the original signed Fourier series on a fixed line.

| $s$ | $u$ in radians | Fractional height $q$ | Four $t$ crossings at higher cutoff |
|---|---:|---:|---|
| $25/126$ | .584902864280 | .162429553105 | −.802769, −.724042, −.662309, .735508 |
| $9/14$ | 1.286959748565 | .162326258043 | −.755382, .983346, 1.024765, 1.071086 |

The slopes of $B/B_{00}$ alternate in sign, with least absolute value over both cases and both cutoffs above .002. The logged signed samples at the cell ends and between consecutive roots alternate, with least absolute value above $4.4\,10^{-5}$. These signs alone already imply four crossings in the represented field up to numerical error. The interval of length $2\pi$ **centered on the pair enclosing the principal minimum** contains all four with margin exceeding 2.18 radians. The two flags therefore survive the change in cell convention. There is a separate narrow well in each case. A small number of sampled lines and heights can easily miss it. The maximum change in any of these roots on increasing the cutoff was under .00007 radian.

The [initial bracket run](hsx.txt) stopped when a selected witness coincided with a bracket endpoint and scalar summation did not reproduce the bracketing signs from the vectorized scan. The completed check uses 8191 intervals and recalculates any near-zero grid value with the same scalar evaluator as the root finder. The $s=.5$ surface showed no wrong crossing on a regular grid extended to $4096\times2048$, but the rectangle upper estimate was still $6.9\,10^{-8}$ there. A zero numerical integral alone is insufficient to certify this band.

~~~sh
SW_THREADS=4 SW_TIMEOUT=480 swarm/sw run X166 -u swarm/X166/hsx.py
~~~

## Which heights can be used on every phase?

**Further CLAIM.** One can search for a common pitch band without testing individual pitch values. Let $q=(B-b_{\min})/(b_{\max}-b_{\min})$ in the cell, using the extrema of the **projection**. Choose $q_0$ in $(0,1)$, e.g. .5. Seek the maximal open interval about $q_0$ within $(0,1)$ for which the strict cuts hold for all phases and every point on each selected level has strictly correct slope. This excludes even isolated tangencies. It is a stricter test than a zero integral.

The heights forbidden by the cuts are $q\le \max_\phi q(0,\phi)$ and $q\ge\min_\phi q(\pi,\phi)$. In each open half-cell the remaining forbidden heights are exactly the image under $q$ of the set where the wrong-direction slope $z=-\operatorname{sgn}(t)(\partial_t+w^{-1}\partial_\phi)q$ is nonnegative. Work on the two closed half-cells separately, since the endpoints are handled by the cuts. This gives a way to bracket both ends of the allowed interval.

1. Use intervals from the cut bounds and exclude sampled heights with positive wrong slope. The nearest confirmed exclusions on each side of $q_0$ give **outer** bounds on the available interval. A cell where $z$ is strictly positive throughout and corner heights straddle $q_0$ proves that the anchor is blocked by continuity.
2. To get a guaranteed **inner** interval for the finite series in exact arithmetic, keep all possible exclusions. At any point the pair of bilinear interpolants of $(q,z)$ lies in the convex hull of the four corner pairs. If $z\ge0$ the interpolated second coordinate must be at least $-e_z$. Intersect the hull with that half-plane. Its projected height range, expanded by $e_q$ on both sides, contains all forbidden heights from the cell. The extrema occur at retained vertices or on segments joining pairs of vertices at the cut. Intersecting all six segments also covers diagonals and degenerate hulls. Use the same remainders as above after changing strength units to fractional height.
3. Refine only cells that could still exclude part of the current outer interval. Dropping the others is safe because the outer interval can only shrink. Repeat with fresh Fourier corner values. Take the open interval around $q_0$ avoiding every possible exclusion. Stop when both end uncertainties meet tolerance, a blocking condition is witnessed, or report that the test is inconclusive. An arbitrary selected band strictly inside the returned inner interval passes the test. No convergence claim is needed at a degenerate endpoint.

[well_band.py](well_band.py) implements this algorithm using the same signed spectrum input. It returns inside and outside intervals, or a blocking or unresolved status. Columns of the input and the radial location stay fixed. Each surface's band is measured relative to its own projected height range. For a common band use the intersection. Do not silently drop the excluded region from physical tests. Keep multiwell and near-separatrix states as separate cases.

[Survey code](band_survey.py). Base grid $512\times256$ with tolerance .0002 in fractional height. Repeat HSX with $1024\times512$, increased Fourier cutoffs $(56,32)$ and tolerance .00005. Check any HSX bracket separately with the original rectangle test after moving its inner endpoints a further .01 inward. The comparison with the initial survey is post hoc.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/well_band.py swarm/X166/example.json
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/band_survey.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/band_survey.py --hsx --fine --out band_hsx_fine.json
~~~

### Analytic interval for a test family

**CLAIM.** Let $B=1-h\cos t+r h\cos(mt+k\phi+\beta)$ with $k\ne0$, $h>0$, $0\le r<1$ and $h(1+r)<1$. The poloidal origin may be shifted. Write $a=r|m+k/w|$. For $a<1$ the maximal interval about .5 is $(l,1-l)$, where
$$
 l=\begin{cases}
 r/2 & r\ge a^2,\\
 \tfrac12(1-\sqrt{1-x}+r\sqrt{1-x/a^2}),\quad x=(a^4-r^2)/(a^2-r^2)&r<a^2 .
 \end{cases}
$$
In fact on the right half-cell, the wrong slope condition demands $\sin t\le a|\sin(mt+k\phi+\beta)|$ with the appropriate sign. The left half gives the same attainable heights. A phase at any fixed $t$ can be chosen freely. Near $t=0$ the largest forbidden height for $x=\sin^2 t\le a^2$ is the second line's expression as a function of $x$. Maximizing gives $x=0$ in the first case and the stated interior value in the second, by differentiation. For $a=0$ only the cuts matter. In all cases $l<.5$. The upper end follows by reflection of height. For $a>1$ a phase with vanishing cosine and the appropriate sign at $t=\pi/2$ gives a strictly wrong slope at .5. For $r>1$ the cuts already fail there. The boundary cases $a=1$ or $r=1$ involve equality and need separate handling in a numerical test.

[Eight test cases](band_check.py) include a shifted projection, opposite signs of $w$, a constant perturbation along each line, both interior and cut limits, and a high-frequency case.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/band_check.py
~~~

### An application to selecting a common interval

The following is a post hoc use of the public HSX data. I set the selection rule before seeing the adaptive intervals. If the seven HSX brackets at both cutoffs exist, intersect their inside intervals with $[.15,.85]$. Move both ends .02 farther in and round each farther inward to the next .01. Use this **one common interval** in each field, with its own projected height scale. Check the slope boxes of the projection and the full strength again. Compare $D_{\rm lin}$ and the full local $D_b$ on all seven surfaces, with a change in both Fourier cutoff and quadrature. Report the fraction of actual isotropic pitch weight on the original band that is retained. No multiwell bounce integration is needed to compute that weight. At angular strength $b$, the available absolute parallel speed fraction up to turning field $y$ is $\sqrt{[1-b/y]_+}$. Take the difference at the two band endpoints, averaging with weight $b^{-2}$.

This tests whether a narrow restriction can make the calculation possible, and what that choice would discard. It cannot establish that the retained particles dominate radial transport. A band selected separately on each candidate during optimization could be gamed by shrinking its width. Select and freeze the interval on a training set, keep the original checks, and handle states outside it explicitly.

[Code](band_drift.py). Integrate the **same** signed drive $K b$ twice, once using projected turning points, times and weights and once using the full field. This uses [bounce.py](bounce.py) and [bounce.c](bounce.c) from the earlier [direct test](bounce.md#direct-reference), with the spectrum centered at the projected minimum. The first integral implements [the response formula](response.md#4-a-quadratic-score-for-finite-radius-candidates) by line summation. It uses the new topology guard instead of relying on the triangle test of [metric.py](metric.py). Both angular grids resolve more than twice the highest retained toroidal frequency in the helical frame, so the phase averaging of the *linearized squared* response uses exact Fourier orthogonality in exact arithmetic. The full nonlinear response has no such cutoff. Compare its signed integrals with the derivative of the action computed on the phase grid. The two meshes use 256 and 512 phases, 64 and 128 pitch nodes, 2048 and 4096 panels along each line, 384 and 768 midpoint samples per half bounce. The refined phase grid has a .39 mesh offset and uses the higher Fourier cutoff. The angular probability check uses $512\times256$ and $1024\times512$ meshes. This is neither a test of M182's program nor a rerun of their protocol.

~~~sh
SW_THREADS=4 SW_TIMEOUT=600 swarm/sw run X166 -u swarm/X166/band_drift.py
~~~
