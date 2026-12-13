# Flat departure on a filled Euclidean torus at the level of perturbation theory

**CLAIM.** There is a real-analytic, nowhere vanishing, rotational, nonlinear force-free base on a Euclidean solid torus with a regular nested filling, an interior torus and a smooth nonaxisymmetric first variation of the field **and label**, vanishing on the whole inner side. All poloidal harmonics are included. This variation extends to each finite order of force-free perturbation theory with the same current profile as a function of the moving label. For each finite order one has a positive exterior width, which may depend on that order. Neither convergence on a fixed collar nor an actual nonsymmetric equilibrium is asserted.

The departure is **outward**. This allows exact regularity at the magnetic axis with no shooting condition. It addresses a different issue from the cylinder boundary-value problem. One-sided uniqueness of smooth first variations fails even in the Euclidean geometry and even for filled analytic bases.

## 1. Local setup and a sufficient test

Use an analytic axisymmetric force-free collar, with real analytic coordinates $(s,\theta,\phi)$, positive orientation, volume density $H$, and coefficients independent of the geometric toroidal angle $\phi$. Shift the joining label to zero and work towards $s>0$. Assume
$$
 B=g(\partial_\theta+q(s)\partial_\phi),\qquad H g=K(s)\ne0,\qquad
 \operatorname{curl}B=\lambda(s) B.
$$
Here $q$ is toroidal advance per poloidal turn. Suppose, with integers $n>0,m$,
$$
 q_0=q(0)=m/n,\qquad \delta=q-q_0=s^d l(s),\qquad
 d\ge3,\quad l(0)\ne0,\qquad -\lambda'(0)/l(0)>0 .           \tag{1}
$$
The signs refer to the stated orientation. We construct a first variation in toroidal frequency $n$ obeying
$$
 \operatorname{div}b=0,\qquad
 \operatorname{curl}b=\lambda b+\lambda'h B,\qquad
 B h+b^s=0,                                                 \tag{2}
$$
with $b,h$ flat at zero and nonzero on the unknown side arbitrarily close to zero. Thus $s+\epsilon h$ is the label to first order and the scalar pressure can stay constant. The mechanism below works for each multiple of the resonant frequency. The required filled base is constructed in §5.

## 2. Reduction with all sidebands

Suppress $e^{in\phi}$, so $\partial_\phi=i n$. Let $U=H b^s$, $V^a=H b^a$ for $a=\theta,\phi$, and $\beta=b^\flat$. Use the vector $X=(U,\beta_\theta,\beta_\phi)$. The metric recovers $V$ and $\beta_s$ algebraically. If $G$ is the metric and $G_\parallel$ the angular block then
$$
 V=M\beta_\parallel-G_\parallel^{-1}G_{\parallel s} U,\qquad
 M=H G_\parallel^{-1}>0,\qquad
 \beta_s=(G_{ss}U+G_{s\parallel} V)/H .
$$
With $D=\partial_\theta+i n q(s)$ the invariant-label equation gives $K h=-D^{-1}U$ on a small positive interval where $nq$ is not integral. Divergence and the two curl components containing radial derivatives are exactly
$$
 \begin{split}
 U'&=-\partial_\theta V^\theta-i n V^\phi,\\
 \beta_\theta'&=\partial_\theta\beta_s+\lambda V^\phi
                   -\lambda' q D^{-1}U,\\
 \beta_\phi'&=i n\beta_s-\lambda V^\theta+\lambda' D^{-1}U .
 \end{split}                                                \tag{3}
$$
Here primes are $s$ derivatives. The remaining curl constraint $\partial_\theta\beta_\phi-i n\beta_\theta=\lambda U$ propagates: its residual has zero radial derivative by (3). Its endpoint value will be zero by flatness. Equivalently the right hand side of the curl equation has zero divergence by the other two equations of (2).

For a scalar $Z$ write $[Z]=\fint e^{im\theta} Z\,d\theta$, with the integral over a poloidal turn. Define $\pi X=[U]$. There is one simple pole in the inverse as a function of $q$:
$$
 D^{-1}U=\frac{e^{-im\theta}\pi X}{i n\delta}+D^{-1}_{\rm reg} U ,
$$
where the regular multiplier sets that Fourier coefficient to zero. All remaining denominators are bounded below by $1/2$ for $|n\delta|<1/2$. Thus
$$
 X'=\mathcal L(s)X +f(s)\frac{\pi X}{\delta},\qquad
 f=\frac{\lambda'e^{-im\theta}}{i n}(0,-q,1)^t.                \tag{4}
$$
$\mathcal L$ is (3) with the regular multiplier. Its coefficients are analytic, with a loss of at most one angular derivative. In particular $\pi f=0$. The row
$$
 \ell=\pi\mathcal L,\qquad
 \ell X=-i n [V^\phi-q_0 V^\theta],\qquad
 \gamma=\ell f=-\lambda'\fint(-q_0,1) M(-q,1)^t\,d\theta
$$
is regular and $\gamma/\delta$ has **positive** leading coefficient by (1). Put $T=\ell'+\ell\mathcal L$. Both $\ell$ and $T$ are bounded scalar functionals on a small fixed strip of angular analyticity, since $\partial_\theta$ can be moved onto the smooth test coefficients. This is a rank-one singularity of the radial evolution, with all angular dependence retained in the regular operator and the test coefficients.

Write $G_1=f/\gamma$ (so $\ell G_1=1$), and seek $X=G_1 z'+Y$ with $z=\pi X$. The equivalent scalar and regular equations are
$$
 \begin{split}
 z''&=(\gamma/\delta)z+A z'+T Y,\qquad A=T G_1,\\
 Y'&=(\mathcal L-G_1 T)Y+F_1 z',\qquad
 F_1=\mathcal L G_1-G_1'-G_1 T G_1 .
 \end{split}                                                \tag{5}
$$
In fact these equations give $X'=\mathcal L X+f z/\delta$ and then $(\pi X)''=T X+\gamma z/\delta=z''$. For solutions flat at zero the affine difference vanishes. No constraint has been lost in using (5).

## 3. A smooth flat solution of the coupled problem

Here are analytic estimates for the regular evolution. Use the Banach scale with norm
$\|v\|_\rho=\sum_{j\in\mathbb Z} |v_j|\exp(\rho|j|)$ for poloidal Fourier coefficients, summed over components. Choose radii $0<\rho_1<\rho_2$ strictly inside a common analytic strip for all coefficients and sources. Multiplication is bounded by the product of norms. $\partial_\theta$ from radius $\rho$ to radius $\rho'<\rho$ costs at most $C/(\rho-\rho')$, and the regular inverse is bounded at unchanged radius. Thus $\mathcal A=\mathcal L-G_1 T$ costs at most $C/(\rho-\rho')$. The ordered integral series for its evolution $\mathcal U(s,t)$ from $\rho_2$ to $\rho_1$ converges uniformly on $0\le t\le s\le b$ for small $b$. In the term with $j$ operators use $j$ equal losses of radius, obtaining the bound
$$
 \frac{(s-t)^j}{j!}\left(\frac{Cj}{\rho_2-\rho_1}\right)^j .
$$
There is room to reduce $b$ and work on intermediate radii. Differentiation on a slightly smaller strip verifies the evolution equation. This also proves the variation-of-constants formula for continuous strip-valued sources. No general smooth Cauchy well-posedness of an elliptic problem is invoked.

Write $V_0=\gamma/\delta$. It is positive on a small positive interval and $V_0\sim C s^{-d}$ with an analytic unit factor. Let $u_0$ be the positive recessive solution of $u_0''=V_0 u_0$. More explicitly with $y=\int_s^b\sqrt{V_0}\,dt$ it satisfies
$$
 u_0\sim V_0^{-1/4}e^{-y},\qquad u_0'\sim\sqrt{V_0}\,u_0 .
$$
Indeed $V_0^{1/4}u_0$ satisfies the equation with potential $1+O(y^{-2})$ in $y$ by the change of variables in [the cylinder check](cylinder.md#two-analytic-bases-and-a-flat-mode-on-each), taking $f=1$, $g_1=V_0$ and reversing the independent variable. The same terminal contraction proves the formulas. In particular $u_0$ is increasing on a small interval and decays faster than every power, with the same flatness for every derivative by the equation.

Allow $A$ to be complex. Set $a(s)=\exp(\tfrac12\int_0^s A)$ and $z=a u_0 w$. Let $C_0=A^2/4-A'/2$. With $w(0)=1$, solve
$$
 \begin{split}
 Y_w(s)&=\int_0^s\mathcal U(s,t)F_1(t)(a u_0 w)'(t)\,dt,\\
 (\mathcal M w)'(s)&=u_0(s)^{-2}\int_0^s u_0(t)
           \big(C_0(t)u_0(t)w(t)+a(t)^{-1}T(t)Y_w(t)\big)\,dt,
 \qquad (\mathcal M w)(0)=1 .
 \end{split}                                                \tag{6}
$$
These formulas give (5) at a fixed point. Since $\int_0^s u_0'=u_0(s)$ and $u_0$ increases, $\|Y_w(s)\|_{\rho_1}\le C u_0(s)\|w\|_{C^1[0,b]}$. The derivative in (6) is at most $C s\|w\|_{C^1}$ in absolute value. The same estimates hold for differences, so this is a contraction for small $b$. It gives $w=1+O(s^2)$, $w'=O(s)$.

Consequently $z,z',Y$ vanish faster than any power and $z$ is nonzero for small positive $s$. All fixed radial and angular derivatives of (5) have the same flatness, by induction on the radial order with a small further loss of analytic radius at each differentiation. For example, for every fixed number of derivatives one can bound them by $C s^{-M}u_0(s)$ with finite $C,M$ on a smaller strip. Only finite powers are lost by $D^{-1}$ and its derivatives. Thus (3) reconstructs $b,h$ smooth after extension by zero. The nonzero $\pi X$ gives a nonzero normal field perturbation. Taking the real part with $e^{in\phi}$ proves (2) in real fields.

## 4. Each finite nonlinear order as a germ along the join

The same construction gives a stronger **formal** assertion. Keep $p$ constant and use
$$
 B_\epsilon=B+\sum_{i=1}^L\epsilon^i b_i,\qquad
 S_\epsilon=s+\sum_{i=1}^L\epsilon^i h_i
$$
with leading coefficient as in §3. For each positive integer $L$ the coefficients can be chosen smooth, flat on the inner edge and zero throughout the core, so that through order $L$
$$
 \operatorname{div}B_\epsilon=0,\qquad
 \operatorname{curl}B_\epsilon=\lambda(S_\epsilon)B_\epsilon,\qquad
 B_\epsilon S_\epsilon=0.                                    \tag{7}
$$
One may make consistent choices of germs. Only finitely many toroidal frequencies occur at each order.

Assume coefficients below order $i$ are constructed. At order $i$ the last two equations read
$$
 \operatorname{curl}b_i=\lambda b_i+\lambda'h_i B+C_i,\qquad
 B h_i+b_i^s=G_i=-\sum_{j=1}^{i-1} b_j h_{i-j}.              \tag{8}
$$
Here $b_j h_{i-j}$ is directional differentiation. $C_i$ is the known coefficient of $\lambda(S_\epsilon)B_\epsilon$ with the order-$i$ unknowns set to zero. Both sources involve at least two previous perturbation factors. Two compatibility checks are needed.

* Taking divergence of the truncated product before inserting the unknowns gives $\operatorname{div} C_i=-\lambda' G_i$, since the lower label equations and all divergence equations through $i-1$ hold. Thus the radial curl constraint will still propagate.
* The full angular mean of $H G_i$ is zero on every leaf. In fact integrate $\operatorname{div}(\Xi(S_\epsilon)B_\epsilon)$ using only orders below $i$ in the two inputs. For any smooth $\Xi$ compactly supported in the label interval, its order-$i$ integral is $-\int \Xi'(s) H G_i\,ds\,d\theta\,d\phi=0$. The mean is therefore constant and vanishes by flatness. Equivalently one can take an antiderivative of an arbitrary compactly supported test function, since all positive-order boundary fluxes of the truncated divergence-free field vanish.

All new toroidal frequencies are $j n$, $|j|\le i$. For each $i$ shorten the positive collar to have $i n |\delta|<1/2$. For $j\ne0$ repeat (3)–(4) with $(n,m)$ replaced by $(j n,j m)$, $K h_i=D^{-1}(H G_i-U)$, and the two known curl terms. This adds a known vector $E_i$ to (4). The radial divergence row has no source, so $\pi E_i=0$; in (5) the scalar equation gets $\ell E_i$ and the regular one gets $(I-G_1\ell)E_i$. The crucial point is that $\gamma$ is unchanged: the factors $j n$ cancel exactly. Therefore one may use the same $u_0$ at every nonzero harmonic. For the zero toroidal harmonic the full angular mean of $U$ stays zero by divergence and zero initial data. Use the zero-mean inverse of $\partial_\theta$ on $H G_i-U$ and set the free mean of $h_i$ to zero. This is a regular evolution, solved by the same ordered integral series from zero.

For completeness, use the inductive bound from §3 on each fixed derivative of previous coefficients, allowing a smaller angular strip. Products and finitely many derivatives then give $E_i$ and its derivatives bounds of the form $C s^{-M}u_0^2$, including divisions by the pole. For the inhomogeneous version of (6) take $(\mathcal M w)(0)=0$ and add the indicated sources. Their contributions to $Y$ are $O(u_0)$ and to $(\mathcal M w)'$ are $O(s)$ since $s^{-M}u_0$ is bounded. The contraction for differences is unchanged. The resulting coefficients again satisfy the bound $C s^{-M}u_0$ on each fixed derivative. The regular zero mode has this bound as well. Propagation and flatness verify the remaining curl component of (8). Use conjugate choices at opposite frequencies for reality. Induction proves (7). Taking restrictions of previous orders is permitted throughout.

For every finite $L$ this gives a divergence-free polynomial family with residuals $O(\epsilon^{L+1})$ in the other equations on a fixed smaller compact subsolid for that $L$. The label has actual regular nested tori there for small $\epsilon$ away from the unchanged axis, by the implicit function theorem in the collar. Exact invariance of those tori is asserted only to the displayed order. As $i$ grows, extra rational values in the angular inverses approach $s=0$ on every fixed outer interval. This argument imposes no solvability conditions at them. The construction gives neither an infinite series on a common open outer interval nor an exact family by taking a limit.

## 5. A filled analytic base satisfying the sign test

We give a family for any prescribed finite order $d\ge3$. The proof uses analytic Cauchy data near a circle and a finite-dimensional implicit function theorem. The circle circumference will be chosen **after** tuning the jets at the cylindrical limit.

Write
$$
 (X_1,X_2,X_3)=((R_*+x)\cos\phi,(R_*+x)\sin\phi,-y),\qquad
 \zeta=R_*\phi,\qquad \eta=1/R_*,\qquad H_*=1+\eta x .
$$
The coordinates $(x,y,\zeta)$ are right-handed, with metric $dx^2+dy^2+H_*^2 d\zeta^2$. Use the field one-form
$$
 B^\flat=(-\Psi_y dx+\Psi_x dy)/H_*+Z(\Psi)\,d\zeta .
$$
Divergence and $B\Psi=0$ hold identically. The first two components of curl are $Z'\Psi_y/H_*,-Z'\Psi_x/H_*$, and the third contravariant component is $(\Delta\Psi-\eta\Psi_x/H_*)/H_*^2$. Thus $\operatorname{curl}B=\lambda B$, $\lambda=-Z'(\Psi)$, if
$$
 \Delta\Psi-\eta\Psi_x/H_*=-Z(\Psi) Z'(\Psi).                \tag{9}
$$
Here primes on $Z$ denote its argument derivative.

First choose $\eta=0$. Put $t=(x^2+y^2)/2$, and for a small positive $t_*$ and parameters $a_0,\ldots,a_{d-1}$ near zero use
$$
 \mu(t)=1-(t-t_*)^d+\sum_{j=0}^{d-1} a_j(t-t_*)^j .
$$
Define $Z_0(t)$ and $\Psi_0(t)$ by
$$
 \frac{(Z_0)_t}{Z_0}=-\frac{2\mu(\mu+t\mu_t)}{1+2t\mu^2},
 \qquad Z_0(0)=1,\qquad (\Psi_0)_t=\mu Z_0,\qquad \Psi_0(0)=0.
$$
These functions are analytic uniformly near $t=t_*=a=0$ with $Z_0,\mu,(\Psi_0)_t$ positive. Define $Z$ by $Z(\Psi_0(t))=Z_0(t)$. Radial balance with cylindrical physical components $T=r\mu Z_0$ and $Z_0$ gives (9) at $\eta=0$; this also follows by substitution using $\Delta\Psi_0=2(\Psi_0)_t+2t(\Psi_0)_{tt}$. In this limit the advance of $\zeta$ per unit poloidal angle is $1/\mu$, and
$$
 \lambda(\Psi_0(t))=\frac{2(\mu+t\mu_t)}{1+2t\mu^2}.
$$
At $a=0$, $t=t_*$, this gives $\lambda_t=-4/(1+2t_*)^2<0$ where the subscript differentiates the composite.

For small $\eta$ solve (9) with $\Psi(x,0)=\Psi_0(x^2/2)$ and $\Psi_y(x,0)=0$. The analytic Cauchy–Kowalevski theorem applies with $y$ as evolution variable, since the coefficient of $\Psi_{yy}$ is 1 and the right side after solving for it is analytic in all arguments and lower $y$ derivatives, including the parameters. Equivalently include the parameters as passive spatial variables in this theorem. Thus a single neighbourhood of $x=y=t_*=a=\eta=0$ suffices, and at $\eta=0$ uniqueness gives the radial solution. The origin in the meridional section is a critical point with positive definite Hessian uniformly for small parameters (at the limiting origin the Hessian is the identity). Consequently after fixing a sufficiently small $t_*>0$ the levels $\Psi=\Psi_0(t)$ fill a disk up to some $t>t_*$, with one magnetic axis at its centre and regular ovals elsewhere. For example shrink to a common ball where the Hessian stays positive definite and use monotonicity on each radial ray. With $\eta>0$ these levels rotate into a genuine Euclidean solid-torus filling. The axial component stays nonzero.

Measure the advance of $\zeta$ divided by $2\pi$ over one meridional turn and call it $Q(t,a,\eta)$. It is analytic near $t=t_*,a=\eta=0$. Indeed in polar angle $\alpha$ the radial graph of the level is analytic by the implicit function theorem with a positive radial derivative, and
$$
 Q=\fint \frac{B^\zeta}{B\alpha}\,d\alpha,\qquad
 B\alpha=\frac{x\Psi_x+y\Psi_y}{2t_{\rm geom} H_*}>0,
 \quad t_{\rm geom}=(x^2+y^2)/2.
$$
The toroidal advance per unit poloidal angle is then $q=\eta Q$. At $\eta=0$, $Q=1/\mu$. Prescribe the Taylor coefficients through degree $d-1$ in $t-t_*$ of $Q$ to be $(1,0,\ldots,0)$. At $a=\eta=0$ these conditions hold, with Jacobian $-I$ in the parameters $a_j$: the factor $\mu^{-2}$ is $1+O((t-t_*)^d)$. The analytic implicit function theorem gives $a(\eta)$ with these exact jets. The degree-$d$ coefficient of $Q$ stays positive and $\lambda_t$ stays negative. Finally take $\eta=1/n$ for any sufficiently large positive integer $n$ and $m=1$. With $s=t-t_*$ we have (1), with $l(0)>0$. Using the reparametrization $\theta_\alpha=(B^\zeta/B\alpha)/Q$ gives straight analytic angles with $\phi$ unchanged, $\theta$ of period $2\pi$ and positive orientation. Divergence and axisymmetry give $H g=K(s)$ as required.

The base has varying strength on every small regular torus: at $y=0$, $x=\pm\sqrt{2t}$ the numerator of $|B|^2=(|\nabla\Psi|^2+Z^2)/H_*^2$ is the same and the denominators differ. In joint Boozer angles it is QA since rotation preserves the two closed forms of [continuation §1](continuation.md#1-statements-and-geometry) and acts freely with primitive period. Indeed preserving the forms forces constant angular components on each torus, and the primitive integer direction is fixed by continuity. Thus the unchanged inner open interval has precisely the type of QS required in Question 2.a.

No other continuous Euclidean symmetry of this base can account for the variation. The only nonzero Killing fields commuting with the base on the inner solid are multiples of $\partial_\phi$. To see it, $\lambda_t$ remains nonzero on an inner interval near the join, so any such field is tangent to each of those compact rotational tori. A nonzero Killing field tangent to a compact surface generates a rotation. Two different axes would generate unbounded orbits or a sphere, impossible for an embedded torus. Even a moving normalized rotation at first order would have its variation commuting with $B$ on the unchanged interior, hence proportional to the same generator there and thus everywhere. But $[\partial_\phi,b]\ne0$. This is field symmetry breaking at first order, not a change of labels with fixed field.
