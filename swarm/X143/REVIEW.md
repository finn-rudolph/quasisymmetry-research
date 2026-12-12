# X143 first test · 12 Dec 2026

**Keep S5 lane 5 open.** The numerical pilot reproduces. I reject the inference in
BRIEF_NOTES.md:8–10,45–52,85–96 that it rules out a bifurcation. S5 (strategy.tex:878)
asks for two **even** frequencies. Discrete rotations are allowed (OPEN_QUESTIONS.md:33).
The pilot treats odd sectors, where the pressure, label and phase corrections drop out.
Do the even test with both phase equations and pressure through one extra degree before
replacing the lane with a search for exceptional radii.

**ACCEPTED for the stated example and odd linearisation** (notes 32–44).
I checked [de Lacy–Sato, Definition 2.2 and Appendix A](https://arxiv.org/pdf/2611.16688).
For their fixed $0<\epsilon\le1$, the free quadratic term contributes
$2(w_1^f+\partial_t w_\phi^f)=-2w_1^f$ to $F$. Moving to $p=-2r_0^2$ changes
$r$ by $O(r_0^2)$ independent of $t$, so the ninth coefficient is
$i\epsilon r_0^2 e^{2i\alpha}/4+O(r_0^3)$. The second winds once. The phase
equation requires equal winding divided by frequency, impossible for the ninth.
This excludes all sufficiently small positive levels of $-p$ for each such $\epsilon$.

At $\epsilon=0$, $F_0=f(\alpha+2t)$ and $v_0=-1/2$. On a regular leaf with varying
strength, $\partial_\alpha-\partial_t/2$ multiplies sector $\kappa$ by $-i\kappa/2$.
Label-only shifts and $\delta v\,F_{0,t}$ have even time frequencies. Thus odd
$\kappa$ requires $\delta F=0$, which also gives $\delta A=0$ by
$\partial_t\delta A=\partial_\alpha\delta F$ and odd parity. The parallel case
would force constant strength by equal periods and equal circulations.

**Independent coefficient check for odd $\kappa$.** For the first changed datum,
$N\ge2$, put $m=2N+\kappa$. The positive column gives
$\delta X_N=e^{i\kappa t}\zeta^N(1,2i/m,i)$ in frame components.
Its strength coefficient is $-2$. Using $X_2^0=-|y|^2e_R/2$
in the determinant, $W$ and transverse force at the next step gives the pure
$\zeta^N$ sources
$J=-1-m+N(5/2+3/m)$, $W=N(m-4/m)$,
$E=\partial_{a_1}\mathcal F=N(3m/2-3)+2-m^2+2m$.
The planar correction at $\zeta^{N+1}$ is
$[-J+(W+4J+E)/m]/[4(N+1)]$ in component one. Substituting the tangential
primitive in $2X_t^0\cdot\delta X_t$ gives
$$
\frac{3-5N-2m^2}{N+1}+\frac2m-\frac{(m+2)(4N-m)}{2m^2(N+1)}
=-8N+3-8\kappa+O_\kappa(N^{-1}).
$$
Replace $\kappa$ by $-\kappa$ for the negative column by conjugation.
All 66 printed magnitudes agree to rounding.

**CLAIM, finite float64 tests** (notes 45–81). For each fixed truncation the
scaled high block tends to $-2I$ after ordering rows, with no uniform radius
shown. At $\kappa=3$, $r_0=.02$, its minimum singular value falls from .594
to .05955 ($D=12$ to 20). The extended finite matrices have nullity two.
The $D=24$ coefficient ratios and tail ratios .1355–.1388 at .02, .03, .04
are evidence of growth. Neither the asymptotics of one diagonal nor these
finite solves establish a limiting kernel, factorial divergence, two Stokes
conditions, an unbounded inverse or convergence radius .5. The $\kappa=1$
control is consistent with rigid motions. It prints scaled data up to
$1.3\,10^{-15}$ and does not compare vectors to rigid motions.

**Reproduction.** All tracked outputs matched apart from timings. With prefix
`SW_MEM_GB=1 swarm/sw run X143 swarm/X143/brief/` the arguments were

~~~
dls_lin.py check 6                          0.4 s
dls_lin.py lin 3 12 .02 .05                 3.3 s
conv_D.py 3 12,16,20 .02,.05               29.9 s
kernel_pair.py 1 18 .05                    12.9 s
kernel_pair.py 3 22 .02,.05                26.5 s
kernel_taylor.py 3 24 .02                  36.7 s
stokes_scan.py 3 24 .02 .06 .01            36.9 s
subdiag.py {3,7,15} 14                      3.0 s each
radius.py 16                                4.5 s
~~~

The maximum residuals through degree $D-1$ were $1.14\,10^{-13}$ at
$D=6$ through $\epsilon^2$, $7.28\,10^{-11}$ at $D=12$ and $1.4\,10^{-6}$
at $D=24$ in the linear runs. The notes' $1.5\,10^{-11}$ covers only $J$.
