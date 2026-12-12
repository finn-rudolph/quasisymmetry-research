# Convergence on the closed disk

Use the notation of [construction.md](construction.md), [bulk.md](bulk.md) and [inverse.md](inverse.md). In this file $X$ denotes the current map in $(y,t)$ variables. Geometry involving $\tau$ is evaluated by the operators in bulk.md. Write $Y=(X,p)$, $\tau=t+p$. The errors $E$ are (1),(2), with zero as the target, expressed in this chart. The mean gauge in (2) uses $X_*(y,t+p)$. A pure change of time transforms the errors just by composition. This includes the mean terms, since $a\,dt=d\tau$ on each line. Coefficient norms without explicit subscripts below are on the strip at the indicated stage. All $C^j$ strip norms include disk Cartesian derivatives up to the boundary. Estimates on a smaller strip can be used with any fixed fraction of the stated width loss.

## 1. Derivative bounds

We give details of the derivative counts required for smoothing. They need not be sharp. Use $k=60$, $b_*=40$, $K_*=180$. Suppose (20) holds, and
\[
 |p|_{K_*,w}\le C_*\epsilon,\qquad
 |X-X_*(y,t+p)|_{K_*,w}\le\epsilon^5.                        \tag{23}
\]
Choose $W$ small as in §2. The metric and other coefficient conditions in bulk.md and inverse.md follow from (3), (23), and the expressions in those charts. For $m\ge k$, write $B_m=1+|Y|_{m,w}$, $e_m=|E|_{m,w}$ including the boundary and disk components. In estimates involving finitely many derivatives, a letter $C_m$ or $q_m$ denotes a finite constant or power independent of small $\epsilon$ and strip decrement $\delta$. The powers can always be increased.

Solve (7) for minus the errors, giving (5), denoted $\Delta$. For $0<\delta<w$ the estimates used below are
\[
 \begin{split}
 e_m &\le C_m\epsilon^{-q_m} B_{m+1},\\
 |\Delta|_{m,w-\delta}+|(v,\eta)|_{m,w-\delta}
 &\le C_m(\epsilon\delta)^{-q_m}
            \left(e_{m+b_*}+ B_{m+b_*} e_k\right).
                                                               \tag{24}
 \end{split}
\]
The same estimates for the linear solve apply with arbitrary admissible right sides in place of $E$. In particular no angular width is lost before the boundary inverse is applied to the inhomogeneous data.

Here is a verification. Use ordinary derivative interpolation on the fixed compact disk times circle on each shift, for instance
$|f|_j\le C_m |f|_0^{1-j/m}|f|_m^{j/m}$ for $0\le j\le m$, with the full norms. This follows by extending to a fixed neighborhood with bounded norms through $m$ and optimizing the difference-quotient length. Derivatives of products, inverses with the stated lower bounds and compositions in the displayed definitions then obey the first estimate by Leibniz and the chain rule. Means and ordinary centered time primitives are bounded after every shift, by integration on a real period of the shifted data. In particular the expressions for $P,T^{-1}$ use just multiplication and those fixed operators.

For clarity consider the inhomogeneous Dirichlet equation (15) first. With zero Dirichlet data and $L^2$ spatial and time norms on a shifted disk times circle, the energy estimate of bulk.md controls $(u,\nabla_y u,\epsilon u_t)$ by the $L^2$ norms of $l,Tf$ up to bounded factors. Apply ordinary derivatives through order $j$ to this estimate in the following sense.

* In the interior commute Cartesian and time derivatives with the weak form using cutoffs. Near the circle first use $s,t$ derivatives, which preserve zero boundary. All coefficients in the form with scaled derivatives are multiplication operators and sums, products and inverses of time operators as in bulk.md. A differentiated operator entry of order $h$ has $L^2_t$ operator norm at fixed $y$ bounded by
$C_h\epsilon^{-q_h}(1+|Y|_{h+5,w})$. For inverses this follows from the differentiated inverse identity. The estimate includes commutators with time differentiation, since the ordinary time primitive and mean commute with that differentiation. Each derivative hitting a coefficient leaves at least one fewer derivative on the unknown. The estimates follow first with tangential differences by the product identity for a difference of a product and the inverse difference identity, then by passing to the weak derivative. Cutoff derivatives give terms controlled by the previous energy levels, using nested interior cutoffs. For example differentiating a cutoff times a first derivative of order $j-1$ costs at most $j$ derivatives of $u$ on the cutoff terms of the weak estimate. One may use the already controlled unscaled derivatives there, with a factor $\epsilon^{-1}$.
* In the outer annulus the coefficient of $u_{rr}$ in the strong equation, up to invertible scalar factors, is $\nu\cdot H\nu$ at fixed $(r,s)$, the time operator identity plus $O(\epsilon)$. It is invertible on $L^2_t$. This recovers the other derivatives by increasing the number of normal derivatives at each fixed total order. Mixed second derivatives have fewer normal derivatives. Differentiating a coefficient gives lower total order on $u$. Derivatives of the right side through order $j-1$ use at most $j$ derivatives of $l,f$. These recovery identities hold distributionally and so also justify regularity. The same interior and annular argument at a fixed shift uses the same bounds.
* In more detail, counting $j$ derivatives beyond the energy level, a differentiated coefficient with $h\ge1$ derivatives multiplies a level at most $j-h$ of the solution or data. The two-level estimate after iteration of the inequalities is bounded by a constant times
\[
 \epsilon^{-q_j}\big(|(f,l)|_{j+3,w}+
       B_{j+8}|(f,l)|_{3,w}\big)
\]
for the $L^2$ norms through $j$ of the energy components. To see the tame count, expand down to data. The strictly positive numbers $h$ of derivatives falling on factors have sum at most $j$ minus the number remaining on the data, allowing three extra data derivatives for the source. At a recovery step a first derivative already on a coefficient in the strong equation counts as one of those $h$. Undifferentiated factors are bounded at low order. Interpolate coefficient factors from order $8$ to $j+8$ and data from $3$ to $j+3$. The total interpolation exponent is at most one. The terms with fewer normal derivatives but unchanged total order terminate in the tangential estimates. This proves the bound, increasing the power of $\epsilon^{-1}$ for ordinary unscaled derivatives if necessary.

For nonzero boundary data one can subtract a lifting by the trace times a fixed cutoff supported in the annulus. This uses at most two additional ordinary derivatives of the data, and the same product count applies. These arguments give estimates for smooth shifted data holomorphically compatible with the shifts, by the uniqueness and continuation argument in bulk.md.

For the particular solve with zero trace use just $j=10$ and Sobolev embedding on each shift. Equations (15),(16) and the mean matrix then bound the inhomogeneous right side of (17) in $\|\cdot\|_w$ by $C\epsilon^{-q} e_k$. The trace of the unknown homogeneous solution in inverse.md therefore satisfies the same bound in (22). On a strip smaller by $\delta/2$ this bounds its ordinary $C^{m+10}$ trace norm by an additional $C_m\delta^{-m-12}$, by the exponentially weighted Fourier series. Apply the Dirichlet estimates to $Qz$, using the product bound for the projection with $a$, then recover $\xi,\eta,v$ and (5) by their explicit formulas. Sobolev embedding needs at most three extra derivatives. All counts fit within $m+b_*$. This proves (24).

We use two further elementary consequences at low order. Put $\widetilde X=X+V_1$ with $p$ unchanged, on a common strip. For small $|V_1|_{k+1}$ the Taylor remainder in $E$ is bounded in $C^k$ by
$C\epsilon^{-q}|V_1|_{k+1}^2$, provided the scaled geometry stays in its neighborhood. The difference between the actual derivative on $\Delta$ and the approximate derivative used in (7) is bounded by
\[
 C\epsilon^{-q} e_{k+1}|(v,\eta)|_{k+1}.                      \tag{25}
\]
These follow directly from (6), including its error description after (7). Division by small powers of $\epsilon$ here and in (24) is harmless since §3 will start from a finite approximation of sufficiently high order.

## 2. Changing the width and restoring (20)

We detail this step since the boundary metric has no assumed parity. For $s$ near $\pi$ on the complex strip put
\[
 D_0=-e^{-is},\qquad l(s)=\langle\sqrt{\mathcal D(s,t)}\rangle_t,\qquad
 \mathcal R(s,t)=\sqrt{\mathcal D(s,t)}/l(s)-1
\]
using the square root near positive real. Choose $x$ near $\pi$ by $\operatorname{Im} l(x-iw)=0$. At the reference the $x$ derivative of this imaginary part is $-e^{-w/2}/2$. Thus the root exists uniquely near $\pi$ with $x-\pi=O(\epsilon)$ by monotonicity and continuity. Write $\rho_+(t)$ for the ordinary centered primitive of $\mathcal R(x-iw,t)$ and $\rho_-(t)=\overline{\rho_+(\bar t)}$. Extend to the disk by
\[
 \rho(y,t)=\tfrac12(\rho_++\rho_-)
       +\frac{\rho_+-\rho_-}{-2i\sinh w}
                      (-y_1\sin x+y_2\cos x).                    \tag{26}
\]
At $s=x-iw$ this equals $\rho_+$. The real time change $\tilde t=t+\rho(y,t)$ gives (20) with $d=l(x-iw)^2$ by (18). We work where its inverse is close to identity on the desired strip. This formula is applied **incrementally** in the current chart.

For the initial map $X_*$ use $p=0$ at first and (26) at $w_0=2W$. All required strips are available for this finite approximation. We have $\rho_+=O(\epsilon)$, and
$\rho_+-\rho_-=O(W\epsilon+\epsilon^2)$ through any fixed number of time derivatives, on a fixed small strip. To verify the latter bound, the order-one term in $\epsilon$ of $\operatorname{Im}\mathcal D(\pi,t)$ on the real chart is independent of $t$. Indeed $L_s=\partial_s F-\epsilon^2 (P b)_s T F$, and on the circle $F$ is time independent at that order while $\partial_s y_1$ vanishes at $\pi$. The value of $g_{ss}$ starts at one. The imaginary part constant in $t$ cancels in division by $l$, and the shift of $x$ contributes only another constant at that order. Continuing the expansion from $w=0$ changes the first-order coefficient by $O(W)$ with all the fixed derivatives, since $\mathcal R$ vanishes identically at $\epsilon=0$. This proves the bound for the conjugate difference as a holomorphic function. In particular the initial change is bounded by $C\epsilon$ in every fixed low norm used below with $C$ independent of small $W$, once $\epsilon$ is sufficiently small depending on $W$. The inverse is defined by contraction near identity using the extra strip. This yields initial (23) with zero physical error relative to the composed seed.

Here are uniform estimates for subsequent steps. Set
\[
 w_i=W(1+2^{-i}),\qquad \delta_i=w_i-w_{i+1}.
\]
Abbreviate $w=w_i,\ w'=w_{i+1},\ \delta=\delta_i$. In the old chart first change the map by $V_1$ with $|V_1|_{K_*,w-\delta/8}\le l_1$. Estimates below use a positive error allowance $h_i=C_W(\epsilon\delta)^{-q}l_1$, increasing $q$ and $C_W$ finitely as needed. The iteration makes $h_i$ smaller than $\epsilon^6 2^{-2i}$ and arbitrarily small compared with $\delta$. Use (26) for the changed map at $w'$. In addition to (23) track
\[
 H_i=|\mathcal D-D_0|_{K_*,w}\quad\text{on the boundary}.
\]
At the first step $H_0\le C\epsilon$. Pure angular derivatives even of $L_r$ are included. These exist for smooth approximants, with their estimates propagated below.

Separate from $H_i$ the quantity
\[
 M_i=|\mathcal D-D_0|_{K_*-1,w}
     +\sum_{j=0}^{K_*-1}|\partial_s\partial_t^j(\mathcal D-D_0)|_{0,w}.
\]
With $R_i$ an upper bound for $|\rho|_{K_*,w-\delta/4}$ the step satisfies, with $C$ independent of $W$ except where indicated,
\[
\begin{split}
 R_i&\le C(\delta/W)M_i+h_i,\\
 M_{i+1}&\le (1+C R_i)M_i+C R_i(1+H_i)+h_i,\\
 H_{i+1}&\le (1+C R_i)H_i+C_W \delta^{-1} R_i+h_i .         \tag{27}
\end{split}
\]
The change of $\mathcal D$ from the physical correction in the old chart is bounded through $K_*$ angular derivatives by $C_W(\epsilon\delta)^{-q} l_1$ at width $w-\delta/4$. Use its dependence on only two derivatives of the map, then Cauchy estimates in $s,t$ with the unused margin. This estimate can include extra factors $1/W,1/\delta$ by enlarging the allowance. The new $x$ differs from the old by at most $C\delta$ plus the physical error by the nonzero derivative of the defining equation. For the old map $\mathcal R$ is zero at $x_{\rm old}-iw$, and $\partial_s\mathcal R$ through $K_*-1$ time derivatives has bound $C M_i$ between the two points, since the reference ratio is identically one. Make the comparison with the old map all the way to the old edge and add the physical change only at the new point. Taking the primitive and extending by (26) proves the first line. One extra derivative on width $w-\delta/3$ costs at most $C\delta^{-1}R_i$.

If $R_i$ is small compared with $\delta$, the inverse $t=q(y,\tilde t)$ of $t+\rho$ takes width $w'$ inside $w-\delta/3$. Indeed the equation $t=\tilde t-\rho(y,t)$ is a contraction in the complex time disk of radius $2R_i$ about $\tilde t$ with $y$ shifted as specified. Differentiation gives $|q-\tilde t|_{K_*}\le C R_i$, and one order higher a bound $C\delta^{-1} R_i$. The coefficient transforms as $q_{\tilde t}^2\mathcal D(s,q)$ after the physical change. The chain rule gives the third line of (27). For the mixed derivatives in $M_{i+1}$ the possible term with $K_*+1$ derivatives of $q$ is $\partial_s\partial_{\tilde t}^{K_*}q$ multiplying bounded factors. Differentiating the inverse identity shows this is $O(R_i+R_i^2/\delta)$, hence $O(R_i)$. Indeed an explicit $s$ derivative of $\rho$ costs no time derivative in (26), whereas a pure extra time derivative of $\rho$ is multiplied by $q_s=O(R_i)$. The term differentiating the old coefficient through $K_*$ pure time derivatives comes with $q_s$ as well and costs $C R_i H_i$. The remaining highest derivatives are those already included in $M_i$ with leading multipliers $1+O(R_i)$. This proves the second line, accounting separately for the reference $D_0$ which has no time dependence.

Assume $M_i\le A\epsilon$ up to a given stage. Then
\[
 R_i\le CA\epsilon\,2^{-i}+h_i,\qquad
 H_i\le C_W(1+A)\epsilon (1+i)
\]
by the third line. The contribution from $R_i H_i$ to the sum in the second line is at most $C_W(1+A)^2\epsilon^2$. The remaining recurrence has multiplier $1+C\delta_i/W+C R_i$ and summable independent errors $O(\sum h_i)$. Thus taking $A$ large independent of $W$, then $\epsilon$ sufficiently small depending on $W,A$, closes the bootstrap with room to spare.

Composition of $p$ with the inverse and addition of $q-\tilde t$ grows its $K_*$ norm by at most a factor $1+C R_i$ plus $C R_i$. Likewise the physical displacement from $X_*(y,t+p)$ is merely composed after adding $V_1$, with factor at most $1+C R_i$. This proves (23) recursively for a fixed $C_*$ independent of small $W$, since the $l_1$ sum will be $o(\epsilon^5)$. These constants can be chosen in order. The estimates on $M_i$ use only closeness of the coefficients to the reference in the indicated lower norms and smallness of the allowances. Initial constants for (23),(27) depend for small $\epsilon$ only on finitely many leading coefficients of the seed. Take $C_*$ large enough, choose $W$ small enough for the imaginary-part requirement of bulk.md by the derivative bound on $p/\epsilon$, and finally take $\epsilon$ small. Terms involving the detailed constants of the linear estimates enter only the allowances. In particular the variation of the charts does not require a fixed positive width loss per step.

## 3. Smoothing and iteration

A smoothing operator $S_N$ on the closed disk times circle can be used at the same angular width. For integers $0\le i\le j$ it satisfies
\[
 |S_N u|_{j}\le C_j N^{j-i}|u|_i,\qquad
 |(1-S_N)u|_i\le C_j N^{i-j}|u|_j,\qquad N\ge1.                \tag{28}
\]
Here and below scalar smoothing acts componentwise on the ambient map. One explicit extension from the disk, for $r>1$, is the sum of
$a_\ell (\zeta u)(1-2^\ell(r-1),s,t)$ for $\ell\ge0$, with a cutoff $\zeta$ equal to one near the circle and zero below $r=1/2$ (terms outside the support are zero). Take
\[
 a_\ell=\prod_{j\ge0,\ j\ne\ell}
            \frac{1+2^j}{2^j-2^\ell}.
\]
These are limits of finite Lagrange coefficients for evaluation at 1 on nodes $-2^j$. Finite products with $j$ up to an upper cutoff at least $\ell$ have uniform bounds $C2^{-\ell(\ell+1)/2}$ by factoring powers of two and the convergent products of $1\pm 2^{-k}$ for $k\ge1$. Thus $\sum a_\ell(-2^\ell)^m=1$ for every $m\ge0$ by the polynomial identity and a limit. This verifies matching of all derivatives and bounded extension at every integer order. Convolve on the extended space with the dilation at scale $1/N$ of a Schwartz function whose Fourier transform is smooth, radial, identically one near the origin and compactly supported, periodizing in time. Derivatives of the kernel and Taylor's formula with its vanishing higher moments give (28). The extension and convolution commute with real rotations and time shifts, so they act on the shifted families with the same estimates by continuation.

Use the correction $\Delta_i$ of (24) at $(Y_i,w_i)$, apply $V_1=S_{N_i}\Delta_i$, then change time by §2 to obtain $Y_{i+1}$ on width $w_{i+1}$. Set
\[
 N_0=\epsilon^{-P_*},\qquad N_{i+1}=N_i^{3/2}.
\]
We verify the inductive bounds
\[
 e_k\le N_i^{-1000},\qquad B_{20000}\le N_i^{200}             \tag{29}
\]
at the current stage, together with (23),(27). Large exponents here simplify the accounting. For any **fixed finite** set of estimates, choose $P_*$ sufficiently large that their constants times any indicated fixed powers of $(\epsilon\delta_i)^{-1}$ are bounded by $N_i$ for all $i$ once $\epsilon$ is small. This is possible since $\delta_i=W2^{-i-1}$. All powers in the estimates may be chosen independently of the approximation order $L$ in construction.md. Only fixed low bounds on the finite seed and its derivatives are used in them, bounded as $\epsilon\to0$ for each fixed $L$. Take $L>1000P_*+10$. The seed after the initial normalization satisfies (29) for small $\epsilon$ and has zero displacement error in (23).

For the low estimate, (24) gives $e_{19999}\le N_i^{201}$. Interpolation on each shift between this and $e_k$ gives $e_{K_*+b_*}\le N_i^{-980}$ including constants. Similarly $B_{K_*+b_*}\le N_i^{5}$ using (23) for low derivatives. Therefore
\[
 |\Delta_i|_{K_*,w-\delta/8}+|(v,\eta)|_{K_*,w-\delta/8}
 \le N_i^{-970},\qquad |V_1|_{K_*,w-\delta/8}\le N_i^{-965}.
\]
This suffices for the allowances of §2. For the smoothing error (24) also gives
$|\Delta_i|_{19959,w-\delta/8}\le N_i^{205}$, so
$|V_1-\Delta_i|_{k+1,w-\delta/8}\le N_i^{-3000}$ by (28).
By the Taylor estimate and (25), including the derivative on this last smoothing error, the new residual before the change of time is at most $N_i^{-1800}$ in $C^k$ there. The time change merely composes this residual at bounded cost. This proves the first bound in (29) at the next stage.

For the high estimate, for any fixed $m\ge k+b_*+1$, (24) at order $m-b_*-1$ gives
\[
 |V_1|_{m,w-\delta/8}\le
 C_m(\epsilon\delta)^{-q_m} N_i^{b_*+1} B_m .
\]
At width $w'$ all derivatives of $q-\tilde t$ through $m$ are bounded by $C_m\delta^{-q_m}$, increasing the power if necessary. Indeed (26) is affine in $y$ before inversion, with analytic time dependence and the unused width margin. Repeated implicit differentiation uses only the denominator $1+\rho_t$ bounded away from zero. The chain rule therefore gives
\[
 B_m^{\rm next}\le C_m(\epsilon\delta)^{-q_m} N_i^{41} B_m .      \tag{30}
\]
At $m=20000$ this is less than $N_i^{300}=N_{i+1}^{200}$. This completes the induction. For any further fixed $m$ the same recurrence implies $B_m\le C_{m,\epsilon} N_i^{200}$ since the prefactor excluding $N_i^{41}$ is eventually less than $N_i$.

The increments of $Y$ through $K_*-1$ are summable by §2 and the low correction estimate, giving a limit in at least that regularity on width $W$. For smoothness at all orders it is convenient to undo the time reparametrizations. At fixed action the physical increments are just $V_1$ composed with the inverse to $\tau=t+p_i$. Their real $C^k$ norms are at most $C N_i^{-965}$. At every fixed higher order $m$ the real norms of the maps in action variables are bounded by $C_{m,\epsilon} N_i^{200}$. To see the linear dependence on $B_m$, implicit differentiation of the inverse gives products of derivatives of $p$ of orders $j\ge2$ with $\sum(j-1)\le m-1$, bounded denominators and first derivatives. Interpolate from order one to $m$. The same count including the derivatives of $X$ works for the final composition. Interpolating the increments against arbitrarily high $m$ yields summability at every fixed order on the real domain. Thus the physical solution is smooth up to the circle. In a closed annulus near it we also have a common positive strip of analyticity in $s,\tau$ with continuous first radial derivative, by the low-order limit and inversion of $t+p$ on a smaller strip. For this inversion $p$ and its first derivatives are uniformly small compared with the fixed width. Equations (1),(2) now follow by the vanishing residuals. The displacement from $X_*$ is $O(\epsilon^5)$ at low order.
