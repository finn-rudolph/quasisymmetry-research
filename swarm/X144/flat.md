# Smooth nonzero shear with an error flat at the selected torus and in the shear parameter

**CLAIM, internally checked.** Fix any sufficiently large odd $m$ of [phase.md](phase.md). For all sufficiently small negative $\gamma$ there are smooth Euclidean fields on filled solid tori with the following properties.

* $B$ is nonvanishing and exactly divergence free, with no continuous rotation symmetry. It has a smooth flux function with a single nondegenerate closed magnetic axis and nested regular tori through an exterior collar of the design torus. The pressure $p$ is a smooth flux function.
* The surface Boozer equations on the design torus hold exactly. The strength has the nonconstant quasi-helical profile with primitive pair $(4,5m)$ there. In the physical marking $\iota=m$, $4\iota-5m=-m$, $dp/d\psi=\gamma$ and $d\iota/d\psi=\gamma/C\ne0$ on that torus, with $C$ positive and tending to a positive limit. Here $\psi$ is toroidal flux divided by $2\pi$.
* For each $\gamma$ the residual $(\operatorname{curl}B)\times B-\nabla p$ vanishes with **all spatial derivatives on that torus**. Throughout the filled tube its $C^j$ norm is $O_{j,N}(|\gamma|^N)$ for every fixed $j,N$ as $\gamma\uparrow0$.

**This is approximate MHD.** A smooth function flat on a surface need not vanish off it. The errors are controlled for the full vector equation. Only the force-balance assertion off the design surface is approximate. The construction uses two distinct recursions at their intersection, without claiming convergence of either series.

## 1. Realize the formal family first

Use the coefficients on the common extended disk of [formal-shear.md](formal-shear.md). Shrink the outer collar initially to a fixed closed subcollar retaining $r=1$ in its interior. Realize the formal series in $\gamma$ for
\[
 X,\quad s,\quad \Omega,\quad z,\quad A_{\rm wave},\quad
 c_0,\quad J_*,\quad L_*
\]
by smooth asymptotic sums. Use the scaled equivariant components of $X$ for the sum. For fixed $m$ this is equivalent to summing $X$ itself with the fixed frame. The form $\Omega$ is an independent sum of its already determined formal coefficients. It is positive near $\gamma=0$. The other profiles $H,\rho,R$ are determined by (5) and §1 of formal-shear.md. In this step we denote all sums and quantities computed from them by a tilde when necessary. No exact equation such as (1) there is imposed on the sums except those imposed by definition.

Here and below one may perform the Borel summation directly. Multiply the term of degree $n\ge1$ by a smooth cutoff in $\gamma/\delta_n$, equal to one near zero and supported in the unit interval about zero. Use the same cutoffs for the listed unknowns. On a fixed common positive angular strip from formal-shear.md the finite-order norms of all coefficients are finite, reducing the strip slightly first if needed. Take $\delta_n\downarrow0$ so fast that the cutoff term is bounded by $2^{-n}$ through combined parameter and spatial order $\lfloor n/2\rfloor$ on this strip. This is possible by the positive powers left upon differentiation. Then all differentiated sums converge uniformly, with the required Taylor coefficients at zero. The sums preserve the finite symmetries, $s=0$ on $r=1$, and the fixed first coefficient of $z$. Denote bounds in every spatial $C^j$ norm by $O(|\gamma|^\infty)$ when each such bound holds with every power, allowing constants depending on both indices. For the initial sums, all formal identities have residual of this size by Taylor expansion, including identities on narrower angular strips by the same construction. Positivity, regularity, the single minimum and the embedding persist by closeness to the base. The near-surface transition to $x=s(y),\theta=\arg(y)$ is smooth on a common small annulus because $\partial_r s>0$ there. No analytic dependence on complex $x$ is needed.

## 2. Match the surface and radial solutions

Apply the surface solve of [surface-shear.md](surface-shear.md) to the summed initial trace, amplitude, $z,c_0$. Its residual is $O(|\gamma|^\infty)$ on a fixed smaller angular strip. To verify this, in the formal family restrict to $r=1$. The first two equations of (11) follow from the prescribed trace and (4) of formal-shear.md. The coordinates $x=s(y),\theta$ turn (1)–(4) there into (1)–(3) of [radial-shear.md](radial-shear.md), with $k|_{x=0}$ given by (5) of that file by the spacing (8) of formal-shear.md. Thus (8) of radial-shear.md holds formally, being just the differentiated mean equation with the tangential expressions substituted. The use of a formal change of radial coordinate here is justified by its nonzero leading derivative. The final expression (11) depends only on the original trace at $r=1$, so this verification requires no uniform complex strip for the changed radial coordinates.

The corrected surface data satisfy (11) exactly and differ from the sums by $O(|\gamma|^\infty)$. Use the corrected $z,c_0$ to define $C,\rho$, and the amplitude to define $H(0)$. Set $H'(0)$ by the mean of (8) of radial-shear.md. Keep $\widetilde L_*$ and set
\[
 J_*=H'(0)-\widetilde L_*/C,\qquad
 H(x)=H(0)+J_*x+\widetilde L_*\rho(x),\qquad
 R^2=1-2\gamma\int_0^x H(v)\,dv .
\]
These are flat changes from the summed profiles on a fixed compact label interval containing the full domain of interest.

Use the initial summed $\widetilde s$ unchanged throughout. Write the initial summed embedding and area form in the annulus in coordinates $(x=\widetilde s,\theta)$ as $\widetilde X$ and $\widetilde k\,dx\wedge d\theta$. Evaluate $\bar v,\bar\eta$ from the summed embedding with the summed profiles and density by the decomposition of radial-shear.md §2. This just decomposes the actual $\widetilde X_x$ into $V,A,N$ components and averages the first two. Prescribe these two mean functions' radial jets at zero. The radial construction now gives exact jets for $X,k$ at every sufficiently small fixed negative $\gamma$.

At each fixed radial order the difference from the jets of $\widetilde X,\widetilde k$ is $O(|\gamma|^\infty)$ in every angular $C^j$ norm. Indeed the initial differences are flat by the surface correction and the spacing identity for the formal family. At the first radial step use (7) of radial-shear.md. At all higher orders (10) there is strictly positive with reciprocal bounded at each fixed order as $\gamma\uparrow0$. The solved jets are obtained by finitely many smooth operations including angular derivatives and primitives. The original sums in the changed coordinates have Taylor expansions in $\gamma$ on the real annulus and satisfy these identities formally. Induction proves the assertion, including all angular derivatives. It is important here that (10) has a nonzero limit for **each fixed order**, and that its sign persists for **all** orders on one side of zero shear.

## 3. Realize the jet differences

Correct $X,k$ only in this annulus. For either correction let $f_n(\theta,\tau;\gamma)$ be the difference of the desired and summed coefficients of degree $n$ in $x$. For the density these are independent of time. The differences just proved flat can be realized with the same flat bounds throughout the annulus by a second Borel sum
\[
     \sum_{n\ge0} x^n f_n(\theta,\tau;\gamma)\,\xi(x/\delta'_n),
\]
where $\xi$ is a smooth cutoff equal to one near zero. Take supports in the interior of the annulus. For $n\ge1$ choose $\delta'_n$ sufficiently small that the term through spatial order $\lfloor n/2\rfloor$ divided by $|\gamma|^{\lfloor n/2\rfloor}$ is bounded by $2^{-n}$ uniformly for $-\gamma_0<\gamma<0$, $\gamma_0<1$. This is possible by the bounds on each $f_n$ and the remaining powers of $\delta'_n$. For each desired order and power the finitely many earlier terms already have the flat bounds. The sum is smooth in space and flat in the stated sense, has the exact jets, and respects the symmetries by the use of a radial cutoff and equivariance of the recursion. Expand the density back as a two-form and convert both corrections back to disk coordinates. Uniform bounds on the real coordinate changes preserve all flat estimates. This constructs the final $X,\Omega$ on the common disk and collar.

## 4. Exact geometry and error

For the final functions in Cartesian disk coordinates use
\[
 \iota_{w_y}\Omega=-\gamma\rho(s)d_y s/R(s),\qquad
 B\circ X=\frac{\Omega_{12}}{\det(X_\tau,X_1,X_2)}
                    (X_\tau+X_y w_y),\qquad p=\gamma s .
\]
Here $w_y$ is a disk vector and $s=\widetilde s$. Then
$\iota_B d{\rm Vol}=\Omega-d\tau\wedge\iota_{w_y}\Omega$ is exactly closed and $B s=0$. The determinant is positive and $B$ nonvanishing. The jet equations prove that the geometric ratio in $B$ agrees with $R/h$ to every order on $x=0$, and (1) of radial-shear.md there to all orders gives the full force equation to all orders. The global asymptotic identities from §1 and the flat changes in §§2–3 give the stated residual bound on the entire compact tube by ordinary differentiation and the uniform inverse embedding bounds at fixed $m$. In Euclidean notation the covector $\iota_B d B^\flat$ corresponds to $(\operatorname{curl} B)\times B$.

The minimum of $s$ is a single Morse minimum and every other level in a possibly slightly reduced tube is a regular circle by formal-shear.md §2 and smooth closeness. Cut the enlarged disk at a small fixed positive regular value, so its boundary is a flux surface and there is an exterior collar of $s=0$. Take $\psi$ equal to enclosed $\Omega$ area divided by $2\pi$. This is smooth with nondegenerate minimum by smooth Morse coordinates and averaging the positive area density on circles in those coordinates. The core is the line at the critical point since $w_y=0$ there. In the annulus the drift is $w=\gamma\rho/(R k)$ and $\psi'(0)=1$ by (5) of radial-shear.md. The winding and the constant-label linking are unchanged by the small deformations of the product chart and movement of the core. Formula (9) of formal-shear.md is therefore exact for the transform here. At $x=0$ the tangential covector is exactly $d\tau+b\,d\theta$, the density is exactly (5) of radial-shear.md, and $h=|X_\tau|^2$ has the prescribed trace. The marking and phase calculation of phase.md §1 applies verbatim. In particular the normalization of the angle comes from actual magnetic flux spacing on both sides.

Finally absence of a field-preserving Killing field persists on this tube. Otherwise normalize its six Euclidean coefficients to unit norm along a sequence $\gamma\uparrow0$ and pass to a limiting nonzero Killing field. On every compact subset of the common interior its Lie derivative of the limiting magnetic field vanishes by $C^1$ convergence. This contradicts transverse.md §6 as applied in phase.md, which needs only a neighborhood of the compact design torus. This argument does not infer preservation of a chosen foliation from preservation of the field.

The issue left by this result is a smooth correction **off** the selected torus. See [resonances.md](resonances.md) for the exact obstruction to simply estimating the transport term as a small perturbation.

