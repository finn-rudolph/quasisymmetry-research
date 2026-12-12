# A family with a linear kernel and full Taylor rigidity

**Theorem (CLAIM, written proof, internally checked).** For every integer $n\ge2$, take $M=4$ in [every-n.md](every-n.md), and choose perturbations even in $z$. Set the two construction parameters to $a=t,\ b=t^5$, where $t>0$ is sufficiently small. Then

1. At frequency $n$ the simultaneous real kernel has dimension exactly one. Frequency $2n$ has zero simultaneous kernel. The forced double-frequency condition (1) of [second.md](second.md) fails.
2. For all but at most countably many such $t$ there are **no other** simultaneous kernel frequencies above 1. Consequently all smoothly moving two-QS-torus equilibrium branches through the azimuthal field at these reference pairs are axisymmetric to every Taylor order in the fitted frame. Jointly analytic ones have actual field symmetry near zero. Normalized vacuum branches have the field $\nabla\phi$ in this frame, to the same extent.

The parameter $t$ chooses the reference pair. The branch parameter $\epsilon$ is separate. This supplies examples where linear solvability does not imply even formal nonlinear solvability. The countable exception set concerns possible other initial frequencies. There is no frequency restriction in statement 2.

## Geometry and compactness

All notation for $Q,C,S,\ell,\beta$ and the basic solution $h_*$ is as in every-n.md. Reflection averaging of $h_a,h_b$ is allowed since $h_*$ is even, all prescribed center data respect reflection, and the boundary conditions on the jets come in reflected pairs. The resulting curves are reflection invariant by uniqueness of the implicit graphs. Denote the prescribed nonzero kernel element by $h(t)=h_*+t h_a+t^5 h_b$, and write $W(t)=W_n(h(t))$. At $O=(1,0)$, $W_*$ starts with a nonzero harmonic homogeneous cubic in $(R-1,z)$ because the leading quartic of $h_*$ is a nonzero real multiple of $\Re(R-1+i z)^4$ and $R\partial_R$ gives its leading derivative. In particular
\[
 t^{-5} W(t)(O+t^2 X)
   =-1+\tfrac12 n^2(n^2-1)|X|^2+O(t)
\]
for bounded planar $X$, with analytic dependence through $t=0$. The inner curve in scaled $X$ tends to the circle of radius $\sqrt{2/(n^2(n^2-1))}$ by the analytic implicit function theorem, with analytic dependence on $t$. The outer graphs depend analytically on $t$ too. The vanishing jets in the construction give
\[
 \Delta W(t)(O)=2n^2(n^2-1)t+O(t^5) .                                  \tag{1}
\]

For a fixed frequency $m\ge2$, work on $C^{2,\alpha}$ of the closed outer disk, $0<\alpha<1/2$, with the one-curve operator
\[
 A_m g=(\mathcal L_m g,\ W_m(g)|_{\Gamma_2})\in
 C^{0,\alpha}\times C^{1,\alpha}(\Gamma_2).
\]
This is Fredholm of index two by the proof in [ranges.md](ranges.md), multiplying the boundary component by $R$. Pull back to the reference disk $t=0$ by a collar displacement supported away from $O$ to see norm continuity at zero. If $t_i\to0$, a bounded sequence of pullbacks whose operator outputs converge has a convergent subsequence. Indeed the $t=0$ operator on that sequence has convergent outputs, and on a closed complement to its finite-dimensional kernel has bounded inverse onto its range. Solutions of $\mathcal L_m g=0$ additionally converge in all fixed interior derivative orders near $O$ by interior elliptic estimates. We use this for both homogeneous and forced outer traces. This argument does not require a uniform estimate in $m$.

Here are two consequences of collapse of the inner curve for functions $J_i$ vanishing on it, converging in $C^4$ near $O$. The limit has zero value and gradient at $O$, by Taylor expansion and differences of values at the rescaled points on two independent chords. If in addition $\Delta J_i(O)=0$ **exactly for each $i$**, the limiting cubic Taylor polynomial on the centered unit circle has no angular harmonic of order three in its degree-three part. To see this, let $r_i=t_i^2$, expand $J_i(O+r_i X)$ through cubic order and divide by $r_i^3$. The terms of degrees zero through two are a linear combination of $1,X_1,X_2,X_1^2-X_2^2,2X_1X_2$, with possibly varying coefficients. They are independent on the limiting circle, so evaluation at five suitable angular points with an invertible limiting matrix bounds all five coefficients, since the cubic and remainder stay bounded. Passing to a subsequence, the whole divided polynomial tends to zero on that circle. The third angular harmonic can only come from the cubic, as claimed.

## What can vanish at the center on a circle?

Apply the Fourier analysis of [circles.md](circles.md) to frequency $m$. In this paragraph suppress $m$ in $d_j,a_j,u_j,r_j$ and use $\ell=m^2-1/4,\ \beta=m^2-1/2$. Let $c_j$ denote the signed Fourier coefficients of $\sqrt R\,g$ at $q=Q$ for a real solution of the **homogeneous** outer problem.

If some $d_J=0$ for $J\ge1$, all $c_j$ with $|j|<J$ are zero. In fact the system on those indices closes since there is no input from $|j|=J$. Each column $0\le j<J$ has negative off-diagonal coefficients $d_j,u_j$ when present, since $d_j<0$, and
\[
 a_j+d_j+u_j=(C-S)(\beta+r_j)>0 .
\]
The zero column has the two equal off-diagonal coefficients when present, and the negative-index columns follow by reflection. Strict column dominance gives the claim. All coefficients above $J$ then follow from $c_J$ by recurrence. At the chosen frequency $m=n$ this proves that every nonzero real outer solution has $\sqrt R\,g$ starting at order four with a nonzero harmonic quartic, hence $W_n(g)$ with a nonzero harmonic cubic. The recurrence arguments use only $C^{2,\alpha}$ at the boundary.

For $m\ne n$, [resonances.md](resonances.md) shows $d_j\ne0$ for every $j\ge2$. We claim that $W_m(g)(O)=0$ and $\nabla W_m(g)(O)=0$ force $g=0$. The outer Fourier coefficients of $g/\sqrt R$ are
\[
 b_j=Cc_j-S(c_{j-1}+c_{j+1})/2 .
\]
By the sign-test decomposition of audit.md, $W_m(g)/\sqrt R$ is a nonzero constant times the difference of the two regular hyperbolic eigenfunction extensions of these $b_j$, at eigenvalues $(m\pm1)^2-1/4$. For each $j$ the leading radial coefficients of the two extensions of a unit boundary mode differ because the Wronskian gives a strictly increasing ratio of the regular radial functions normalized equally at zero. Thus the vanishing value and gradient imply $b_0=b_1=0$. The equations for $b_0$ and the zeroth recurrence row give
\[
 Cc_0-S\Re c_1=0,\qquad a_0 c_0+2d_1\Re c_1=0 .
\]
Here $2C d_1+S a_0=C^2r_1-S^2r_0+C/S>0$ by strict increase of $r_j$. Hence $c_0=\Re c_1=0$. Next $b_1=0$ gives $C c_1=S c_2/2$ while $a_1c_1+d_2 c_2=0$. Again $2C d_2+S a_1=C^2r_2-S^2r_1+2C/S>0$. This gives $c_1=c_2=0$, and the whole series vanishes by the recurrence.

## Separating all competing frequencies

For each fixed $m\ne n$, $m\ge2$, the simultaneous kernel must be zero for all sufficiently small $t>0$ depending on $m$. Otherwise take an offending sequence and normalize pullbacks to unit norm. Compactness above gives a nonzero limit with homogeneous outer trace, and the collapsing curve forces zero value and gradient of $W_m$ at $O$, impossible. For $m=n$ any sequence of simultaneous kernel dimensions at least two would allow unit vectors $g_i$ subject to the extra scalar constraint $\Delta W_n(g_i)(O)=0$. The second collapse test then contradicts the nonzero harmonic cubic of every nonzero limit at that frequency. This proves the dimension assertions for fixed frequencies near zero.

To pass to all $m\ne n$ at once, take a common connected interval $0<t<t_0$ of the geometric construction. Locally about any positive parameter, transport both boundaries by disjoint collar diffeomorphisms analytically dependent on $t$ in fixed smooth norms. Such maps are obtained by graphing the analytic curves over their fixed values and multiplying their normal displacements by fixed cutoffs. Then both the Fredholm operator $A_m(t)$ and the additional inner trace $L_m(t)$ are real analytic as bounded operators on the fixed Hölder spaces. The domain pullback matters here, as raw point evaluation on a moving boundary need not be analytic in operator norm. In fixed coordinates only the coefficients vary, and the traces are on fixed curves.

The exceptional parameters for each fixed $m$ are discrete unless they fill the interval. For a local proof split the domain at any base parameter into its outer kernel and a closed complement, and the target into its outer range and a finite-dimensional complement. Solving the range-projected equation analytically for the complementary domain variable leaves a finite-dimensional family of inputs. The remaining equations, including the inner trace, are a finite list of columns analytic into a Banach space. Noninjectivity is equivalent to all maximal minors after continuous linear functionals on these columns vanishing (linear functionals separate independent finite lists). Thus a local accumulation of noninjectivity forces it throughout a neighborhood by analytic continuation. The interior of the exceptional set is then also relatively closed whenever nonempty, by this same argument at a limit point. Since each $m\ne n$ has a good interval near zero, there are only countably many exceptions over all those frequencies.

## The forced double frequency fails

For $m=2n$ the necessary equation derived in [second.md](second.md) takes the form
\[
 \mathcal L_{2n}g=0,\qquad W_{2n}(g)=T(t)
       :=nR^2|\nabla h(t)|^2+\frac{R^2}{2n}\nabla h(t)\cdot\nabla W(t)
 \quad\text{on both curves}.                                              \tag{2}
\]
All quantities are now in physical meridional coordinates. Suppose solutions existed along a sequence $t_i\downarrow0$. Average $g_i$ under reflection to take them even. They are bounded in the pulled-back norm, since otherwise division by a diverging norm and compactness would give a nonzero homogeneous outer solution at $2n$ with $W_{2n}$ and gradient zero at $O$, just excluded. Thus a subsequence converges to $g_0$ solving the limiting forced outer problem.

Let $J_i=W_{2n}(g_i)-T(t_i)$. Its limit has value and gradient zero at $O$. In fact $\Delta J_0(O)=0$ too. Otherwise the ratio $\lambda_i=\Delta J_i(O)/\Delta W(t_i)(O)$ diverges in modulus by (1). Then $J_i/\lambda_i-W(t_i)$ vanishes on the same small oval, with zero Laplacian at the center. Its limit $-W_*$ has a nonzero harmonic cubic, contradicting the second collapse test.

At $t=0$, $T(0)$ vanishes to order at least five at $O$ since $h_*$ has order four and $W_*$ order three. Thus the value, gradient and Laplacian of $W_{2n}(g_0)$ vanish at $O$. By the commutator in audit.md, $g_0(O)=0$. The zero value of $W_{2n}(g_0)$ then gives $g_{0,R}(O)=0$ and evenness gives $g_{0,z}(O)=0$. The zeroth and first modes of $\sqrt R\,g_0$ on the outer circle must vanish by regular radial separation, since they are detected by exactly these center data. Applying the tridiagonal expression for $\mathcal W$ in circles.md shows that $W_{2n}(g_0)/\sqrt R$ has **zero angular mean** there.

We finish by showing $T(0)/\sqrt R$ has strictly **positive** angular mean. First bound the circle size. From the estimate for $H_j$ in circles.md one gets
\[
 r_j\le j/S+\ell S/(2(j+1)).
\]
At $S=5/2$ for $n=2$ this gives $r_4\le8/5+15/16$, and
$2d_4\le(\sqrt{29}/2)(8/5+15/16)-(7/2)(5/2)+8/5<0$.
Since $d_4$ decreases with $n$, the least root chosen in every-n.md has $S<5/2$ for all $n\ge2$. In particular
\[
                       S e^{Q/2}=S\sqrt{C+S}<6 .                           \tag{3}
\]

Set $V=W_*/\sqrt R$, $H=h_*$. At the boundary, in the hyperbolic metric of audit.md,
\[
 T(0)/\sqrt R=n R^{-1/2}|\nabla_g H|^2+\frac{1}{2n}H_q V_q .
\]
Indeed $V=0$ there. Let $\|\cdot\|$ denote $L^2(d\alpha)$ on the circle and $D=\|R^{-1/4}\nabla_g H\|$. The oblique condition gives
$D\ge n^2\|R^{-1/4}H\|>0$. By the two-eigenvalue formula, $V_q$ is obtained from $H/\sqrt R$ by the Fourier multipliers
\[
 \frac{n(n^2-1)}2\, (r_j^+-r_j^-)
\]
where the logarithmic derivatives are at eigenvalues $(n\pm1)^2-1/4$ and index $j$ taken in absolute value. Only $j\ge3$ occur, because $\sqrt R H$ starts with angular index four, and multiplication by $1/R=C-S\cos\alpha$ lowers that by at most one. For these modes
\[
 0< r_j^+-r_j^-
   =\frac{4n}{S}\int_0^Q
      \sinh q\,\frac{y_j^+(q)y_j^-(q)}{y_j^+(Q)y_j^-(Q)}\,dq
   \le \frac{4n S}{2j}.
\]
Indeed both logarithmic derivatives along the interval are at least $j/\sinh q\ge j/S$ by positivity of the regular power series factor. Thus the product ratio is at most $\exp(-2j(Q-q)/S)$. On the circle $e^{-Q}\le R\le e^Q$, so by (3)
\[
 \|R^{1/4}V_q\|
 \le \frac{n(n^2-1)}2\,\frac{4n S}{6}\,e^{Q/2}\|R^{-1/4}H\|
 < 2 n^2(n^2-1)\|R^{-1/4}H\|
 \le 2(n^2-1)D .
\]
The integral of $T(0)/\sqrt R$ therefore exceeds $nD^2-(n^2-1)D^2/n>0$ by Cauchy–Schwarz. This contradicts (2) in the limit and rules out (2) for all sufficiently small $t>0$.

Finally, outside the countable exceptional parameters, [audit.md](audit.md) leaves only the constructed real direction at $n$ for a first nonaxisymmetric coefficient, up to amplitude and angular phase. The argument leading to (1) of second.md applies because the homogeneous $2n$ kernel is zero. It yields (2), now excluded. This proves both parts of the theorem. The proof allows earlier axisymmetric pressure and current corrections, independent or changing helicities and the resonant QS test.
