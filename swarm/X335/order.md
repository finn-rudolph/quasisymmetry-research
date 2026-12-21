# Why a cubic or higher zero is necessary in an angularly analytic closed-line chart

**Theorem. CLAIM for review.** On an exterior band of closed lines suppose the smooth magnetic-time surface chart described below has uniform angular analyticity up to the join. If rotation holds on the inner side and is lost arbitrarily near the join, then
$$
                      D(0)=D'(0)=D''(0)=0 .                         \tag{1}
$$
This includes infinite-order vanishing. The chart and both profiles can be merely smooth in the flux label. No reflection assumption on the rotational meridians, sign condition, smallness, pressure monotonicity or nonzero shear is used. X167's examples show the order three threshold is sharp in this regularity class.

The issue is that even if no **individual** harmonic admits a flat growth law, a smooth family can in principle run to higher and higher frequencies as one approaches the join. The argument below addresses the entire nonlinear solution. The estimates use the fixed positive angular strip. They do not settle the assertion under smoothness alone.

## 1. Scope and chart

Use [the surface notation](series.md#1-surface-operators) and the [exact equations (S)](series_proof.md#1-surface-equations). Here are all the chart hypotheses. On $0\le s\le s_0$ take a smooth embedding $X(s,t,\alpha)$, or a finite period cover thereof, with angles of period $2\pi$. Let
$$
 B=b(s)X_t,\quad b>0,\quad p=p(s),\quad H=\det(X_s,X_t,X_\alpha)>0.
$$
Assume the mean over $t$ of the two tangent shift coefficients of $X_s$ is zero, and normalize the mean of $H$ over both angles to one. The field is a nonvanishing solenoidal MHS field, so $H$ is independent of $t$. At $s=0$ assume every $s$ jet of $X$ is equivariant for the rotation by $\alpha$ about $z$. Assume a common positive strip of holomorphy in the two angles, with a uniform bound for $X$. It follows that every fixed finite jet is bounded on any smaller strip. For radial derivatives apply the one-dimensional interpolation inequality to Fourier coefficients using their exponential decay in the angles and arbitrarily high bounded real radial derivatives. For example bounds for a fixed derivative of order $j$ follow by a finite difference formula of order $n-j$ with step proportional to $\exp(-\rho(|k|+|l|)/n)$ and an $n$th derivative bound, choosing $n$ arbitrarily large. This also works one-sided at the endpoints. Flat real jets imply flatness in smaller strip norms by the same interpolation, or simply by integrating the bounded higher derivatives.

This is the chart of the constructed examples on the closed side. In particular this angular assumption does not impose radial analyticity. For nonazimuthal rotational trace, a natural choice of covering takes one full return in $t$, and $\alpha$ the initial azimuth, with the possible discrete identifications for a rational advance. If $p'$ is nonzero on a dense set in a closed-line band, the speed coefficient can be taken to depend on $s$ alone. Indeed curl and field commute by force balance and span the leaves where $p'\ne0$. Thus the primitive period is common there and by smooth return also on the closure. Straight leaf angles and return time are smooth as in [the periodic chart](periodic_beltrami.md#1-coordinates). Translate the time phase and reparametrize the line-label circle as functions of $s$ to make the two shift means zero. In detail the angular change along $s$ is obtained by flowing with the negative of the old mean shift vector on the angle torus. Its coefficients are independent of $t$. The new mean shift is the old mean plus this velocity, acted on by the inverse angular Jacobian. A scalar change of $s$ normalizes the volume mean. Starting with an equivariant phase and label at zero, rotational matching of the foliation gives equivariant jets in this gauge by the flow equations or the smooth section construction. Any common discrete covering translations of the angular chart commute with the gauge changes. We require the strip condition in the stated gauge. The condition $b=b(s)$ itself is substantive in a region of constant pressure, though a wholly constant-pressure exterior is separately excluded by [periodic force-free continuation](periodic_beltrami.md).

In particular, for a putative closed-form solution in such a chart, (1) is a test on the first two jets only. Compute $D$ either on the actual surfaces or on their averages in the rotating frame. These have the same jets at zero.

## 2. A scalar and one function of magnetic time per frequency

Work in the orthogonal frame rotated by $\alpha$, taking its derivative in the surface operators. Let $X_0$ be the zero harmonic of $X$ in this frame, put $y=X-X_0$, $h=H-1$, $\zeta=p'/b^2$, and define on $X_0(s)$
$$
 \begin{split}
   F&=D(X_0),\qquad G=G(X_0),\qquad
   L=d_X(G+\zeta A),\\
   \ell&=-d_X(D+\zeta Q),\qquad C u=L(G u)-G' u,\qquad
   \nu u=\ell(G u).
 \end{split}
$$
Here primes on reference quantities take the full $s$ derivative. We only need a comparison surface. It need not be an exact rotational solution. Projecting (S) away from zero frequency gives
$$
             y'=Ly+G h+f,\qquad Fh=\ell y+e,                          \tag{2}
$$
where $f,e$ are the projections of the second and higher remainders in $y,h$. All $y,h,f,e$ are flat at zero, with no zero harmonic. The linear operators are diagonal in label frequency $k\ne0$, and affine in $ik$ there. Write
$$
       \ell_k=\ell_0+ik\ell_1,\quad \nu_k=\nu_0+ik\nu_1,\quad
       C_k=C_0+ik C_1,\quad L_k=L_t+ik L_a .
$$
Subscripts 0 and 1 on these coefficients denote polynomial coefficients here, and all operators before multiplication by $i$ preserve real functions. In particular the two $\nu$ coefficients are real. At a double zero, $\nu_0(0)=0$. Indeed at zero the true tangential constraint holds, $X_0'=G+\zeta A$, and $AD=GQ+DQ$ by [the winding identity](../X167/winding.md#2-why-the-scalar-coefficients-persist). Thus $\nu_0(0)=-F'(0)+\zeta Q F(0)$. We make no assumption on $\nu_1$.

Suppose $F=s^p d(s)$ where $p\in\{0,1,2\}$ and $d(0)\ne0$. Here the letter $p$ in exponents denotes this order only. Introduce flat unknowns
$$
             u=\int_0^s h\,ds,\qquad y=G u+s Z,\qquad Y=(u,Z).
$$
Use $\tau=\log s$, with dot denoting $s\partial_s$. Directly from (2) we have for each $k\ne0$
$$
 \begin{split}
      \dot u&=\frac{s^{1-p}}d\nu_k u+\frac{s^{2-p}}d\ell_k Z
                                          +\frac{s^{1-p}}d e_k,\\
      \dot Z&=C_k u-Z+s L_k Z+f_k .                                  \tag{3}
 \end{split}
$$
This isolates the most singular part in one scalar. In particular no derivative of a nonlinear error has been taken.

## 3. Bounds in angular norms

Use the Hilbert norms
$$
 \|Y\|_{\rho,j}^2
   =\sum_{k,l}(1+|k|+|l|)^{2j}e^{2\rho(|k|+|l|)}|Y_{kl}|^2 ,
$$
placing the scalar at $l=0$. Omit $j$ for order zero. We work with $\rho$ in a closed interval of strictly positive widths sufficiently small compared with the available strips. Fixed losses in the preliminary choice of widths will always leave a larger positive width available. At any one such $\rho$ the estimates are uniform.

For every fixed integer $j\ge0$, the quadratic remainders satisfy
$$
     \|f\|_{\rho,j}+\|e\|_{\rho,j}
        \le C_j(\|y\|_{\rho,j+4}+\|h\|_{\rho,j+4})^2 .
$$
This follows by the [angular algebra estimate](series_proof.md#3-analytic-angular-estimates), with a polynomial frequency weight and at most two further powers for the passage to an absolute Fourier sum. In fact to bound the inputs in terms of $Y$ one can use the second equation of (2) directly in the **absolute** Fourier norm with weight $(1+|k|+|l|)^m e^{\rho(|k|+|l|)}$. In that norm $\ell y$ costs at most one angular derivative. The remainder is bounded by the square of the norm of $(y,\partial y,h)$ there, with only first angular derivatives. Since all three are flat, absorb the factor multiplying $h$ into $|F|/2$. This gives a bound for $h$ by $C s^{-p}$ times the one-derivative norm of $y$ at that same weight. Consequently, writing $\mathcal E$ for the last column of sources in (3),
$$
      \|\mathcal E\|_{\rho,j}
       \le C_j s^{-5}\|Y\|_{\rho,j+8}^2
       \le C_{j,N}s^N\|Y\|_\rho\qquad\text{for every }N.               \tag{4}
$$
For the last inequality use Cauchy–Schwarz with orders $0,2j+16$ and flatness of the second norm. This is a relative estimate for the actual solution including all nonlinear mixing.

At each $k$, the remaining operators act on a scalar and the $t$ Fourier series of a three-vector. The columns $C_i$, and the rows $\ell_i$ in the dual Fourier coordinates, decay exponentially in $|l|$, uniformly also for fixed radial derivatives. The matrix entries of $L_a,L_t$ satisfy respectively
$$
             C e^{-c|l-m|},\qquad C(1+|m|) e^{-c|l-m|} .              \tag{5}
$$
Indeed, linearizing at $X_0$ gives analytic multiplications and time averages and primitives. The second derivative in $K$ occurs only as a time derivative on a first derivative under an average or primitive. In Fourier coordinates the extra factor $|m|/\max(1,|l|)$ is bounded by $1+|l-m|$ and can be paid by decreasing $c$. The $ik$ coefficient then has no additional derivative. The same proof applies to fixed radial derivatives. We choose $\rho<c$ with a margin. An order-one operator in (5) costs at most $C\sum_l(1+|l|)e^{2\rho|l|}|Z_l|^2$ in its quadratic form, by the convolution inequality and $(1+|m|)/(1+|l|)\le 1+|l-m|$. These estimates persist after bounded changes of coordinates with exponentially localized matrices. A finite row or column with exponential decay absorbs the time derivative entirely.


## 4. Rapid rotational drift

First suppose $p=2$ and $\nu_1(0)\ne0$. Let $P$ project onto the scalar, $a=\nu_1/d$. The coefficient of $ik$ in (3) is
$$
          (a(s)/s)P+B_o+O(s),
$$
where $B_o$ has only the two off-diagonal blocks, with exponentially decaying row and column. The $O(s)$ operator satisfies the order-zero estimate in (5). Use the change $Y=(1+sM)\widetilde Y$ with $M$ off diagonal, $M_{12}=-(B_o)_{12}/a(0)$ and $M_{21}=(B_o)_{21}/a(0)$. The commutator $a(0)[P,M]$ cancels $B_o$. The remaining large term $ik(a(s)/s)P$ is skew-adjoint for our weighted norm.

Take $\rho=\rho_0-Ks$ with $K$ large. In differentiating the squared norm in $\tau$, the weight supplies $-2Ks(|k|+|l|)$ on each squared weighted component. By (4)–(5) it absorbs the $O(s|k|)$ terms and the order-one time term. All other terms are bounded in norm. Hence $\partial_\tau\|\widetilde Y\|_\rho^2\le C\|\widetilde Y\|_\rho^2$. Flatness as $\tau\to-\infty$ means decay faster than every exponential there, so integration gives $\widetilde Y=0$ near zero.

## 5. The regular matrix

In all remaining cases (3) has the form
$$
 \dot Y_k=(ik B(s)+A_0)Y_k+s L_*(s)Y_k+\mathcal E_k.                  \tag{6}
$$
Here $B(s)$ is smooth with the order-zero estimate (5), $L_*$ has the order-one estimate in $t$, and $A_0$ is the constant-in-$s$, constant-in-$k$ matrix of terms of order zero at the join. In $p=2$ we have used the smooth extension of $\nu_i(s)/s$. As operators on the time space, $A_0+1$ and $B(0)$ are finite rank with exponentially decaying columns and rows. In particular
$$
                        B(0)=\begin{pmatrix}b_*&r_*\\ c_*&0\end{pmatrix}
$$
with a real scalar, a real row and a real column. Real refers to the action on real time functions. The nonzero eigenvalues are among the roots of $z^2-b_* z-r_*c_*$. This leaves just two cases.

### 5.1. All eigenvalues of $B(0)$ real

Include possible Jordan blocks. Choose a fixed finite dimensional space $\mathcal V$ containing the ranges of $A_0+1,B(0)$ and of their adjoints in the unweighted space. It has a basis of exponentially decaying time coefficients. The orthogonal complement is annihilated by both operators. We can use finite Euclidean coordinates on $\mathcal V$ and the original $t$ Fourier norm on its complement, with the factor $e^{\rho |k|}$ for both. The resulting norms are uniformly equivalent to the original ones by the row and column bounds. Finite changes of basis on $\mathcal V$ preserve this equivalence.

**A preliminary lower bound.** Put $T=-\tau$ large. On $\mathcal V$ use fixed Jordan coordinates for $B(0)$ and weight successive coordinates in each lower Jordan block by $1,T^{-2},T^{-4},\ldots$. Denote this scaling by $S(T)$ and leave the complement unchanged. It reduces each nilpotent part to $O(T^{-2})$. The diagonal of $ikB(0)$ is now skew. The scaling and its inverse cost at most fixed powers of $T$, and its logarithmic derivative is bounded. Use $\rho=\rho_0-K/T$, so $\dot\rho=-K/T^2$. As in §4 the negative weight derivative absorbs the nilpotent parts at cost $C|k|/T^2$, together with the terms of order $C T^j e^{-T}(|k|+|l|)$ from $B(s)-B(0)$ and $s L_*$ for some fixed $j$. For this estimate on the complement use (5), and between finite coordinates and the complement the time derivative is absorbed by the exponential rows and columns. The bounded terms including $A_0$ cost at most $C T^j$ after increasing $j$. Thus by (4)
$$
       \partial_\tau\|S(T)Y\|_\rho^2
                         \le C T^j\|S(T)Y\|_\rho^2 .
$$
If the solution is nonzero at some sufficiently negative $\tau_0$, it follows for all $\tau\le\tau_0$ and some fixed larger width $\rho_f>\rho_0$ that
$$
                          \|Y\|_{\rho_f}\ge e^{-C T^J}               \tag{7}
$$
with a finite $J\ge1$. This already excludes zeros at a finite earlier $\tau$. The larger width still leaves a further margin to the available strip.

By (7) each fixed angular derivative in the **fixed** $\rho_f$ norm costs only a polynomial in $T$ relative to $\|Y\|_{\rho_f}$. To see this split the frequencies at $|k|+|l|=C_1 T^J$. The part above the cutoff is bounded by the uniform larger-strip norm times $\exp(-c_1 C_1 T^J)$ even after any specified finite derivative. Choose $C_1$ sufficiently large. The part below the cutoff has only the stated polynomial loss.

**The constant matrix at each $k$.** On $\mathcal V$ split $A_0+ik B(0)$ into its generalized eigenspaces, taking the direct sum with a separate copy of the Euclidean norm on each. The cost of this change is at most polynomial in $1+|k|$, with inverse uniformly bounded by summing the components. Here is a justification covering multiple roots. Take the square-free part of the characteristic polynomial over $\mathbb C(k)$, made monic. Apart from finitely many $k$, specialization has exactly the distinct eigenvalues as roots, by polynomial divisibility in both directions after taking a power. Its nonzero discriminant is a rational function bounded below in modulus by a negative power of $1+|k|$ up to a constant for all large real $|k|$. All eigenvalues are $O(1+|k|)$. The product formula for the discriminant therefore bounds each distinct pair separation below by an inverse polynomial. Integrate the matrix resolvent on small circles of such radii about the distinct roots, using the adjugate formula. This bounds all generalized spectral projections by a polynomial. The remaining finite set uses individual projections.

Apply unitary triangularization on each generalized eigenspace in the induced Euclidean norm, ordering the block lower triangular. If $n=\dim\mathcal V$, weight the successive coordinates by $1,s^\gamma,\ldots,s^{(n_i-1)\gamma}$ for each block of dimension $n_i$, with $0<\gamma<1/(4(n+1))$. Again leave the complement unchanged, where the matrix is $-1$. Denote all these transformed components together by $W$. Their norm at $\rho_f$ is bounded below by $c s^{n\gamma}\|Y\|_{\rho_f}$ and they remain bounded at a larger width. Hence (7), with possibly larger constants, and the derivative estimate hold also for $W$.

In the $\tau$ equation for $W$, put the constant diagonal terms, including logarithmic derivatives $j\gamma$ of the weights, in a diagonal operator $\mathcal D$. The strictly triangular part costs at most $C s^\gamma(1+|k|)$ modewise. All changes to the remaining terms of (6) cost at most polynomial frequency factors, and in the comparison with $\|W\|_{\rho_f}$ an extra factor $C s^{-n\gamma}$. By (4), (5), (7) and the derivative estimates, we obtain
$$
      \dot W=\mathcal D W+E,\qquad
             \|E\|_{\rho_f}\le C e^{-c T}\|W\|_{\rho_f}                 \tag{8}
$$
for some $c>0$. Indeed the first derivative terms outside the constant matrix originally have a factor $s$, and any fixed power of $T$ can be absorbed by decreasing $c$. The diagonal is normal in the fixed norm, including on the complement with its scalar operator.

For completeness let $K=\operatorname{Re}\mathcal D$, and use $z=\langle W,KW\rangle/\|W\|^2$. Then, omitting the fixed norm subscript,
$$
       \dot z=\frac{2\|(K-z)W\|^2+2\operatorname{Re}\langle(K-z)W,E\rangle}
                      {\|W\|^2}\ \ge -C e^{-2cT}.
$$
The imaginary part commutes with $K$. All differentiated sums are legitimate by the larger strip. Consequently $z$ is bounded above backwards, and so is $\partial_\tau\log\|W\|$ by (8). This contradicts flatness. This proves uniqueness in the real-spectrum case even for repeated and defective eigenvalues.


### 5.2. A nonreal pair of eigenvalues of $B(0)$

The two nonzero eigenvalues are then distinct, and $B(0)$ vanishes on the complementary generalized eigenspace. Indeed its rank is at most two and both directions with nonzero eigenvalue belong to the range. For each sign $\varepsilon=\pm1$ the operator $i\varepsilon B(0)$ has one simple eigenvalue with positive and one with negative real part. They are separated from zero. For $|k|\ge k_0$ large use the two spectral projections $P_\pm$ near these eigenvalues for
$$
         M=i\operatorname{sign}(k) B(s)+A_0/|k| .
$$
Denote the corresponding eigenvalues by $\mu_\pm$. All bounds below are uniform for these $k$ and small $s$. We have
$$
 \operatorname{Re}\mu_+\ge c,\quad \operatorname{Re}\mu_-\le-c,\quad
 |\partial_s\mu_\pm|+\|\partial_s P_\pm\|\le C,\quad
        \|M(1-P_+-P_-)\|\le C(s+1/|k|).                               \tag{9}
$$
In the last bound take the difference from $s=0,1/|k|=0$.

Here are details on the norms of the projections. On fixed small circles around the two isolated eigenvalues the limiting resolvent is a scalar times the identity plus a finite sum of exponentially decaying columns times rows. The difference of $M$ from its limit tends to zero as $O(s+1/|k|)$ on time spaces with weights $e^{\pm c'|l|}$, for sufficiently small $c'>0$ by (5). The Neumann series and contour integral give bounded projections and first $s$ derivatives on these spaces, of the same ranks by closeness. Applying each projection to a fixed limiting eigenvector, and the adjoint to a fixed dual eigenvector, gives uniformly exponentially decaying columns and rows, with their pairing bounded away from zero. This also proves the smooth eigenvalue bounds. Thus on all sufficiently small widths each projection absorbs any one time derivative either before or after it. These choices of widths can be made from the start in §3.

Split $Y_k$ into $P_+Y_k,P_-Y_k,(1-P_+-P_-)Y_k$. Keep the full $Y_k$ at $|k|<k_0$. Take $\rho=\rho_0-K_0s$ with $K_0$ large. Multiply each component's coefficients by $e^{\rho(|k|+|l|)}$, and denote the resulting positive components by $P$ and **all** the others by $R$, using the direct sum norm. Write $\mathcal N^2=\|P\|^2+\|R\|^2$. The splitting has uniformly equivalent norms and its dotted derivative is $O(s)$ before weighting. Equations (4)–(6) and (9) give
$$
 \begin{split}
 \dot P_k &=(|k|\mu_+-K_0s|k|)P_k+E_k^+,\qquad
                          \|E^+\|\le Cs\mathcal N,\\
 \operatorname{Re}\langle R,\dot R\rangle
           &\le C\|R\|^2+Cs\mathcal N\|R\| .                         \tag{10}
 \end{split}
$$
Indeed $|k|M$ acts exactly by its eigenvalues on the first two components. On the third it costs at most $C(1+s|k|)$ in the weighted norm, absorbed up to a constant by the term $-K_0s|k|$. The low modes have bounded $|k|M$. The time derivative of $s L_*$ on the third and low components is absorbed by $-K_0s|l|$ up to $O(s)$ in the quadratic form, by (5). Here “time derivative” means the order-one action in magnetic time. On couplings to or from the positive component the time factor costs only $O(s)$ by the column and row estimates above, including the $-K_0s|l|$ weight derivative on that component. This proves (10).

Let $K$ denote the real diagonal operator on the direct sum with entries
$$
       \kappa_k=|k|(\operatorname{Re}\mu_+-K_0s)
$$
on the positive components and zero elsewhere. Shrinking the interval gives $\kappa_k\ge c|k|/2$ and $|\dot\kappa_k|\le Cs\kappa_k$. On any interval where $\mathcal N>0$ put $z=\langle P,KP\rangle/\mathcal N^2\ge0$. Use (10) to differentiate. With $D_+=\|(K-z)P\|$ this gives
$$
 \dot z\ge -Cs z+
 \frac{2D_+^2+2z^2\|R\|^2
       -Cs\mathcal N D_+ -Cz\|R\|^2-Csz\mathcal N\|R\|}{\mathcal N^2}.
$$
For $z$ larger than a fixed constant the two squares therefore imply
$\dot z\ge -Cs z-Cs^2$. Both coefficients are integrable at $\tau=-\infty$. Integrate backwards on the components where $z$ exceeds that constant to bound $z$ above backwards from any nonzero value of $\mathcal N$. By (10), $\partial_\tau\log\mathcal N\le z+C'$. This excludes a finite left zero, and also excludes flat decay at $\tau=-\infty$. It proves uniqueness in the remaining case.

## 6. Conclusion and reach

Thus $Y$ vanishes near the join, hence so do $h$ and $y$. Equivariance of $X$ and rotationality of $B$ follow on a whole subcollar. This proves (1) by contraposition. In particular with these chart hypotheses the pure poloidal isodynamic case is excluded by [the strict period derivative](isodynamic.md#1-two-derivatives-of-the-period), whereas the mixed isodynamic example there realizes a quartic zero. The [filled example](quartic.md) likewise has order four.

The argument uses no analytic continuation to remote points of a complexified orbit. It applies to analytic angular charts on arbitrarily small fixed strips. It does use uniform angular control up to the join, including the line-label angle. The [force-free argument](periodic_beltrami.md) recovers angular regularity from smoothness in that different setting. An arbitrary smooth active-pressure band might have more singular angular behavior. Also (1) is a necessary condition in this chart, and by itself makes no claim that a given high-order zero admits a departure.

