# Computing a pitch-band response from a numerical equilibrium

[metric.py](metric.py) is a standalone NumPy/SciPy implementation of [response (7)](response.md#4-a-quadratic-score-for-finite-radius-candidates) at **one** regular flux surface. It accepts complex amplitudes, including fields without stellarator symmetry. It is intended to test a candidate objective locally around a well-resolved, nearly QA or QH field with one dominant well. Use [direct validation](bounce.md) and [the limitations](#limits) below when interpreting it.

## Inputs and example

1. Obtain the surface transform $\iota$ and strength spectrum in joint Boozer angles at the same physical toroidal flux and in the same sign and homology convention. Take target $M=1$, i.e. $b_s$ depends on $\theta-N\phi$ with signed integer $N$. The convention is $\exp i(m\theta-n\phi)$, both angles increasing through $2\pi$. If the toroidal mode is stored as an index per period, multiply by the number of periods. Some codes already do this. Cross-check by plotting the strength and checking the expected $n=mN$ family. Test a refined angular decomposition. Any consistent field strength unit can be used.
2. Supply the full signed or complex table, retaining phase. If the data are cosine and sine coefficients, use rows $\left[m,n,C,S\right]$ for $C\cos(m\theta-n\phi)+S\sin(m\theta-n\phi)$ **once** per real wave, including $[0,0,B_{00},0]$. For a general complex Fourier table supply both conjugate entries instead. Magnitudes alone are insufficient.
3. Specify $0<q_-<q_+<1$ in the fractional height $q$ of **turning strength** across the projected well. These are not quantiles of pitch angle or fractions of all particles. The default $[0.15,0.85]$ is for a test. The calculated $D_{\rm lin}$ is the band's contribution to an unconditioned RMS. Use $D_{\rm lin}/\sqrt{P_{b,s}}$ if a conditional RMS is intended. Avoid implicitly rewarding disappearance of the trapped population when this is not the design goal.
4. Compare at several radii using weights chosen for the goal. For a combination $\sum_i w_i D_{{\rm lin},i}^2$, multiply each squared-score gradient by $w_i$. A flux integral, volume average, source distribution and peak produce different objectives. Recompute the gradients through the equilibrium and coordinate map before updating boundary or coil variables.

[example.json](example.json) gives synthetic angular data, with a shifted and slightly skewed projected well. Its last two off-line waves have $k=mN-n<0$. From the repository root run

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/metric.py swarm/X166/example.json --refine --gradient
~~~

The two quadratures use 128 and 256 pitches, 512 and 1024 inner nodes. The refinement report gives absolute changes only. For larger $|m+k/(\iota-N)|$ or shallow, irregular wells increase both counts and check convergence of values and gradients. For Python use the following from a script alongside the module.

~~~python
from metric import build, from_real

rows = [[0, 0, 1., 0.], [1, 0, -0.05, 0.],
        [0, 2, 0.0001, 0.], [2, 2, -0.0002, 0.0001]]
table = from_real(rows)
kernel = build(table, iota=0.42, N=0, band=(0.15, 0.85))
D2, gradient = kernel.cost_gradient()
derivatives = kernel.real_gradient(rows)
~~~

The value is the **squared** response. The complex gradient has the convention $d D_{\rm lin}^2=\Re(g^\dagger dc)$ for perturbations of the **raw** amplitudes $c$ in kernel.keys order, one member of each conjugate pair with $k>0$. The real gradient gives $[m,n,\partial_{C} D_{\rm lin}^2,\partial_{S}D_{\rm lin}^2]$ just for off-line waves, with the original signed indices. Use this convention for the input rows. The derivatives are exact for the **frozen quadratic model**, holding the entire projected waveform, transform and band fixed. Their units are inverse field strength. There are no derivatives with respect to the symmetric coefficients or transform here. For actual changes in them rebuild the kernel, or take differences of the complete score.

To apply a frozen kernel to new coefficients, pass a complex array in kernel.keys order to kernel.cost_gradient. Include explicit zero pairs at construction if they may be varied. The code checks the simple-well guards again for the proposed vector. Refresh the kernel when the target, transform or mode set changes. A consistent origin matters when interpolating between designs. The failure of long-range spectral interpolation is measured in [the path test](bounce.md#results).

## What the program checks

The projection keeps exactly $k=0$. Normalize by $B_{00}$ and choose the origin of $t$ to put the **first harmonic's** minimum at zero. Denote its amplitude by $H$. For the remaining projected harmonics let $E_j$ be the sum of complex moduli over both signs, times $|m|^j$. If $E_1^2+E_2^2<H^2$, some $\delta\in(0,\pi/2)$ has $E_1<H\sin\delta$, $E_2<H\cos\delta$. On $[\delta,\pi-\delta]$ the projection increases and on its reflection it decreases. The second derivative is positive near zero and negative near $\pi$ in the complementary windows. Thus one finds a unique true minimum and maximum and brackets the two roots for each interior pitch. For the off-line terms use the triangle bounds
$$
 a=\sum_{\rm off}|c_{mn}|/B_{00},\qquad
 d=\sum_{\rm off}|m+k/w|\,|c_{mn}|/B_{00},\qquad w=\iota-N.
$$
On a list of angles $\zeta$ between $\arcsin(E_1/H)$ and $\pi/2$, require the lower turning strength above both projected values at $\pm\zeta$ by more than $a$, and the upper one below both values at $\pi\pm\zeta$ by more than $a$. Also require $H\sin\zeta-E_1>d$ and positive total strength by the minimum minus $a$. This verifies the two simple crossings in the retained finite series subject to rounding. A failed guard can mean a conservative test. It need not mean an additional well exists. Resolve the topology directly.

Compute $T_0,W$ by midpoint quadrature after a cosine endpoint substitution on the **projected** interval. A change from $t$ to the centered variable includes the factor $e^{im\chi_0}$ on every column. Include the conjugate energy, the pitch weights, amplitude conversion and $T_0$ in the matrix. A reduced QR factorization in each $k$ block gives an equivalent small factor $R_k$. Thus evaluating the actual score on a new off-line vector needs only $\sum_k\|R_k c_k\|^2$ and its gradient $2R_k^\dagger R_k c_k$. This implementation avoids forming ill-conditioned normal equations to recover a spectrum. It does not try to invert the kernel.

## Limits

* This estimates a radial magnetic **drift** averaged over unperturbed mirror motion on a single surface, in the units of [drift §1](drift.md#1-an-inexpensive-pitch-weight). No electric precession, finite orbit width, collision operator, wall, transport or stability calculation enters. It cannot guarantee a design improvement in any of them.
* This is a first variation around a projected strength with the actual transform. It is neither a bound nor a test of exact QS. It can have unbounded relative error at cancellation. See [controls](controls.md). It can be poorly conditioned even with distinct limiting frequencies. See [stability](stability.md#5-how-poor-can-the-constants-be). Require independently refined direct bounce estimates in promising candidates and retain an ordinary target-specific symmetry error.
* The input must already resolve the actual angular spectrum and transform. No check includes unmeasured modes, island topology or the force-balance residual. The sufficient single-well test deliberately excludes more general legitimate cases. Do not add a small arbitrary constant to $w$ at resonance. The response expansion does not apply there.


## Internal checks

**Numerical CLAIM**, float64. [Example output](example.txt). Here $D_{\rm lin}=3.61569\,10^{-5}$ and the projected band probability is $0.1407865$. [metric_check.py](metric_check.py), [first run](metric_check.txt), [refined run](metric_check_fine.txt). Angle translations, a change of poloidal angle by three toroidal turns with corresponding helicity and transform shift, and a field-strength unit change preserved the squared score to $10^{-12}$ relative. In both runs the largest absolute error in the twelve real derivative entries, divided by the complex gradient norm, was below $10^{-13}$ by centered differences. The test includes an empty off-line spectrum, a missing conjugate, resonance and loss of the simple-well guard.

I also computed the actual action by direct evaluation of the asymmetric trigonometric polynomials on each line. I used bisection for the true turning points, a Gauss rule with sine substitution, and differentiated the resulting action by FFT in the label. Scaling the off-line terms by $\epsilon=1, 1/8, 1/64$ gave relative differences from $\epsilon D_{\rm lin}$ of $3.85\,10^{-4},4.93\,10^{-5},6.18\,10^{-6}$, respectively. This checks the expected first variation including phases. It does not assert its accuracy for large perturbations. At the original launch radius on four fitted fields the calculator matched [the real symmetric code](response.py) for the same finite data and quadrature to $10^{-12}$ relative in both response and probability. Truncation and quadrature errors are separate. For example the B2 value itself moved about $1.3\,10^{-5}$ relatively on increasing the pitch resolution.

~~~sh
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/metric_check.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/metric_check.py --fine
~~~

