# A lower bound when the target winding is wrong

**X166 CLAIM, internally checked.** This is an elementary quantitative companion to the [R22 helicity restriction](../../rounds/R22/RESULTS.md) and the usual classification at first order. [Rodríguez, Sengupta & Bhattacharjee, *Phases and phase-transitions in quasisymmetric configuration space*, §III B, Fig. 1 and Eq. (7)](https://arxiv.org/pdf/2202.01194#page=3) already identify the QS type with the self-linking of the axis displaced along its Frenet normal, and the role of zero curvature in changing type. The additional deductions here are inequalities for imperfect QS. They use no high-order obstruction from R22.

## 1. A test on one resolved torus

Use [the notation of the surface identity](diagnostics.md#1-what-the-two-term-objective-measures), with $v=1/b$, $\|\,\|$ the normalized flat angular $L^2$ norm in the indicated angles, and
$$
 f_m(\phi)=\int_0^{2\pi}v(\theta,\phi)e^{-im\theta}\,\frac{d\theta}{2\pi},
 \qquad H_m=\frac{\sqrt2\,\|f_m\|}{\|v\|}\quad (m>0).
$$
For the target $(1,N)$ let $z_m=e^{imN\phi}f_m$. Suppose $z_m$ repeats every $2\pi/P$. One may always take $P=1$. A larger $P$ works for a $P$-period Boozer spectrum and $P\mid mN$. The two-term RMS satisfies
$$
 E_N^2=\frac{\|f_0'\|^2+2\sum_{m>0}\|z_m'\|^2}{\|v\|^2}.
$$
A radial change of Boozer angle origins translates a loop and rotates its complex values by a constant phase. None of the conclusions depends on those choices.

**Winding test.** If $z_m$ touches zero or winds nontrivially about zero, then
$$
 E_N\ \ge\ (P/2)\,H_m. \tag{W}
$$
In fact this holds whenever the closed convex hull of the loop contains zero. The squared lower bounds add over distinct positive $m$ with this property.

*Proof.* Both real and imaginary parts of such a loop have a zero, possibly at different longitudes. Cut one period of each real function at a zero. The Dirichlet sine expansion on a length $2\pi/P$ interval gives $\|h'\|\ge(P/2)\|h\|$. Sum the squares. A nonzero loop winding around zero cannot be contained in an open half-plane through zero, proving the criterion. For a nonvanishing loop with modulus $\rho$, a second bound is
$$
 \|z_m'\|^2\ \ge\ \|\rho'\|^2+
 \frac{(\operatorname{wind}(f_m)+mN)^2}{\langle\rho^{-2}\rangle_\phi}.
$$
Integrate the phase derivative over a full turn and use Cauchy–Schwarz. Unlike this second bound, (W) survives an isolated zero.

Thus $E_N<(P/2)H_m$ guarantees a nonvanishing loop with winding $-mN$ for $f_m$. This also follows on a whole continuous interval on which the inequality holds. If two regular tori have different such windings in a coherent marking, some intermediate $f_m$ must vanish at some longitude. On that torus (W) applies to **every** target $(1,N)$ with the appropriate period. A nonvacuous lower bound then needs a lower constraint on $H_m$. The harmonic can collapse entirely. The claim of an intervening zero uses continuity, without assuming any shear or any pressure.

**How to use it.** From a converged Boozer spectrum of the reciprocal strength, compute the angular energy $H_m$, preferably beginning with $m=1$. Inspect the complex loop, its distance to zero, and the change in unwrapped phase. Resolve the latter two in longitude. A useful sufficient guard for the winding of a trigonometric approximation is an error bound in supremum norm smaller than its minimum modulus. For example, lower bound that minimum by the minimum at sampled longitudes minus half the maximum sampling gap times $\sum_n |n v_{mn}|$. Use a separate bound on discarded coefficients. With no such guards, test angular refinement and label the winding empirical. If the selected helicity disagrees with the observed winding and $(P/2)H_1$ exceeds the intended tolerance, reconsider the target or axis. A winding agreement only removes one obstruction. A ratio divided by an unresolved $H_m$, and a cost encouraging $H_1$ to disappear, would both be poor objectives.

For completeness there is an even simpler arithmetic exclusion. For a target $(M,N)$, if $n\in P\mathbb Z$, the $m$th pair contributes at least $\operatorname{dist}(mN,MP\mathbb Z)^2 H_m^2$ to $E^2$, by [Eq. (1)](diagnostics.md#1-what-the-two-term-objective-measures). This includes $M=0$. In particular for a primitive pair with $|M|\ne1$ the $m=1$ distance is at least one.

## 2. A bound from the axis and a cap on elongation

Assume the smooth disk and orientation of [core.md](core.md#statement), **without** imposing any angular symmetry. Let $B_0$ be constant axial strength. When it varies the off-target $m=0$ error already has a nonzero limit for $(1,N)$. Write $g=\mathcal L/(2\pi)$ for the axis length divided by $2\pi$, $a=\sqrt{2\psi/B_0}$ in length units and $e_*$ an upper bound for the ratio of the larger to smaller semiaxis in the first-order normal cross-section. Let $h$ be the linking number of a small Frenet normal offset with the oriented axis, in the preferred marking. If
* curvature is positive everywhere and $h\ne N$, or
* curvature vanishes somewhere,

then
$$
 \boxed{\displaystyle
 \lim_{a\downarrow0}\frac{E_N(a)}{a/g}
 \ \ge\ \frac{P}{2\sqrt{2e_*}} .}
 \tag{A}
$$
As above take $P=1$ unless $e^{iN\phi}$ times the leading first poloidal coefficient repeats every $2\pi/P$. A matched target on an axis of positive curvature can have a much smaller error. Equation (A) is **asymptotic for one field**, not a finite-radius value with known remainder.

*Proof.* On the core $d p=0$ and the MHD acceleration identity gives $\nabla b=B_0\boldsymbol\kappa$, with $\boldsymbol\kappa$ the curvature vector. The linear position map at fixed Boozer longitude has the form $aD(\phi)(\cos\theta,\sin\theta)^t$. The columns of $D$ are normal to the axis by the covariant Boozer equations at the origin ($I=O(\psi)$ and the radial coefficient is smooth). Their oriented area is one by toroidal flux, equivalently by the positive Boozer Jacobian $(G+\iota I)/b^2$ at zero with $G(0)=g B_0$. The longitude is arclength divided by $g$ there. Hence the singular values are reciprocal and the smaller one is at least $1/\sqrt{e_*}$. Put $d=D^t\boldsymbol\kappa$. It follows that
$$
 f_1=-\frac{a}{2B_0}(d_1-i d_2)+O(a^3),\qquad
 \|d\|\ \ge\ \|\boldsymbol\kappa\|/\sqrt{e_*}\ \ge\ 1/(g\sqrt{e_*}).
$$
The last inequality follows from the periodic Poincaré inequality for the unit tangent, whose mean in arclength is zero. Smooth disk parity gives the remainder also in one longitude derivative.

At a curvature zero the leading complex function vanishes. At positive curvature the loop $D d$ is homotopic through nonzero normal vectors to $\boldsymbol\kappa$, since their dot product is $|d|^2>0$. Therefore the winding of $d_1+i d_2$ is $h$. Indeed a constant poloidal angle in the disk has linking zero in the preferred marking, and a positive meridian contributes one. The leading complex function of $z_1/a$ has winding $N-h$. Apply the proof of (W) directly to that leading function, even if higher terms remove a zero. Now $\|v\|\to1/B_0$ and $H_1/a\to\|d\|/\sqrt2$. These imply (A). The limit exists by the Taylor expansion and the constancy of $B_0$.

**Design consequence.** If transform, aspect ratio and elongation constraints matter, a mismatch of the axis type can be much more costly at small radius than the high-order obstruction to exact symmetry. Use the actual small-radius ratio $E_N/H_1$ with a resolution check. Do not assign a finite-radius tolerance from (A) without controlling higher terms. In the matched class the [degree-four and degree-five tests](core.md) constrain a different question, namely how late the first nonzero error could occur. Neither bound is on particle confinement.

