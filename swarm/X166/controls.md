# What phase information can buy

**CLAIM, kinematic example.** These are smooth strength tables on a formal Boozer disk. I do **not** know that they come from an MHD equilibrium. They separate an information question from the realizability question. The [field trials](bounce.md) check actual harmonic fields numerically.

## A phase change invisible to every unsigned strength coefficient

Take $N=0$, $w=\iota=1$, $t=\theta$, $h=r/5$, $\delta=r/2$ and define
$$
 b_A=1-h\cos(t+\delta\sin(\phi-t)),\qquad
 b_B=b_A+2h J_1(\delta)\cos\phi .
$$
Here $J_l$ denotes a Bessel function, defined by $e^{i\delta\sin u}=\sum_l J_l(\delta)e^{ilu}$. Smooth Cartesian dependence follows from writing $r\cos t,r\sin t$ in the first formula and using the odd Taylor series for $J_1$. Both have mean one. The off-target coefficient of $\cos\phi$ in $b_A$ is $-hJ_1(\delta)$, since the terms are $-hJ_l(\delta)\cos((1-l)t+l\phi)$. The added term flips just that sign. Thus **every** strength Fourier modulus agrees, to all orders. This includes the target harmonics. Any quadratic score diagonal in the strength coefficients, with weights depending on that projected waveform and transform, gives a tie. The reciprocal in [two-term $E$](diagnostics.md#1-what-the-two-term-objective-measures) can mix modes. The leading $E$ still agrees because the first breaking coefficients differ only by signs.

Along a line $\phi=u+t$ the two fields are
$$
 b_A=1-h\cos(t+\delta\sin u),\qquad
 b_B=1-h\cos(t+\delta\sin u)+2hJ_1(\delta)\cos(t+u).
$$
The first is a translated cosine of fixed amplitude. Its action is independent of $u$ and its averaged radial drift vanishes exactly on any fixed interior band for sufficiently small $r$ by [response (4)](response.md#2-exact-integral-in-this-model). In the second the breaking term to order $h\delta$ is
$$
 h\delta [\sin t\sin u+\cos(t+u)]=h\delta\cos t\cos u .
$$
It gives a nonzero response by the analytic test of [response §3](response.md#3-proof-of-3). Hence $D_{\rm cond}\sim c r^2$ and the unconditional band contribution $D_b\sim c' r^{9/4}$ with both constants positive. A shift away from $w=1$ leaves the coefficients unchanged and activates the leading term also for A unless the two frequencies coalesce again. [The detuning calculation](response.md#7-resonances-field-periods-and-conditioning) gives linear growth of that leading amplitude near one.

For **exactly equal $E$** one can alternatively take the two tables above as $v=1/b$. Their Fourier moduli agree, so $E$ agrees identically by Parseval. Reciprocation preserves the translated shape for A and negates the first off-target difference up to higher orders, giving the same separation of the two drift orders. In this version the *strength* moduli need not agree. The two illustrations do not jointly prescribe identical values of both sets of Fourier moduli.

## Internal checks

[drift_check.py](drift_check.py) checks algebraic steps in [drift](drift.md) and [response](response.md), using exact SymPy expressions. [controls.py](controls.py) evaluates the **strength** version of A and B. It reconstructs the signed table using $|l|\le12$ and checks it against the closed form on a mesh, then runs the same direct and response routines as [the path study](bounce.md). It also compares $2W^\top W c$ against a centered directional difference of the squared response for frozen quadrature, real coefficients and the stacked weights of (7). The printed gradient discrepancy is divided by $\|\Delta c\|\|W\|_F^2\|c\|$.

These are internal controls. Close to zero the relative discrepancy between two methods of evaluating $D_b$ is uninformative. The program checks an absolute tolerance for the exact translation. Its outputs do not bound truncation and rounding errors rigorously.


**Results.** [Exact checks](drift_check.txt) passed for invariant pitch, weighted divergence, both total derivatives, the three pitch integrals, change of variables, action derivative and frequency collision algebra. In the [base](controls.txt) and [refined](controls_fine.txt) float64 tests, the largest computed $D_b$ for A at $w=1$ was below $5.1\,10^{-18}$. For B at $r=0.08$ the same number was $3.124\,10^{-5}$, with a relative $E$ change of only 0.064%. The last halving to $r=0.005$ gave exponents 2.0026 and 2.2529 in B. At $r=0.01$ for A, decreasing $w-1$ from $10^{-4}$ to $10^{-5}$ reduced $D_b$ from $5.56\,10^{-11}$ to $5.56\,10^{-12}$. The projected response remained about $7.06\,10^{-10}$ even at $w=1$, missing the nonlinear cancellation between orders. This is an important failure mode of the linearized score. It is a first variation, and its **relative** error can be arbitrarily large.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/drift_check.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/controls.py
SW_THREADS=4 swarm/sw run X166 -u swarm/X166/controls.py --fine
~~~

