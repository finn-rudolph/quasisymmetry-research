# Independent interior calculation for M187

I work with the three **periodic components** of the map. I compare a derivative of three nonlinear rows directly with its limit on the straight rotating disk. In particular I do not use the finite-parameter material derivative, the pressure mean elimination, or the nonlinear counting constants in analytic.md. The third row is redundant on solutions and essential in the estimate.

## 1. Equations in a periodic frame

Use the physical diagonal of the two constructions. Write $u=m^{-2/3}$, $\epsilon=u^2$, $m^2\epsilon^2=u$, $t=m\tau$, $T=\partial_t$, $K=T^{-1}Q$, $\Pi$ the mean over one $2\pi$ cell and $Q=1-\Pi$. Let $E=(e_R,-e_z)$ at $\tau$, $R=R(t)$ planar rotation, $J=R'(0)$. Set
\[
 w=(A,Z),\qquad U=RA,\qquad X=e_R+\epsilon E U+m\epsilon^2 e_\phi Z.
\]
Thus $X(t+2\pi)$ is a physical rotation of $X(t)$ by $2\pi/m$. The full physical circle has $t$-period $2\pi m$. All scalar and rotating component operations below are on the **short** cell. For $V=X_\tau$ and $h=V\cdot V$, write $B\circ X=a V/h$. In the force-free case take $a=1$. Put
\[
 b_i=\frac{V\cdot X_i}{m\epsilon^2 h},\quad
 \mu=\log\frac{\det(V,X_1,X_2)}{\epsilon^2h},\quad
 F=\frac{h-1}{2u},\quad S=\Pi F,\quad P=KF .
\]
This auxiliary $F$ is convenient even in the force-free case where it drops out. The pulled-back flux and metric dual are $\epsilon^2 a e^\mu dy_1\wedge dy_2$ and $a(d\tau+m\epsilon^2 b)$. For $a=a(S)$ and $p=p(S)$, closure of the former and contraction of the exterior derivative of the latter with $B$ give
\[
 T\mu=0,\qquad uTb=d_y\log a + h\,d_yp/a^2.
\]
Averaging gives $dp=-a\,da/(1+2uS)$. Subtract the average and integrate in time to get
\[
 Q\mu=0,\qquad Q\tilde b=0,\qquad
 \tilde b=b+c(S)P\,d_yS,\qquad c=\frac{2(\log a)'}{1+2uS}.
\]
This includes X148 with $a=(1+2S/d_0^2)^{\gamma/4}$ for its fixed positive profile scale $d_0$. Factors of $m$ in these formulas come from $\partial_\tau=mT$ on invariants.

Differentiating $X$ gives $V=\sqrt u\, E D+\ell e_\phi$ with $D=R(TA+JA)-\epsilon Z e_1$, $\ell=1+u(uU_1+TZ)$. Taking inner products and expanding the determinant gives
\[
\begin{aligned}
 h&=\ell^2+uD\cdot D,\qquad
 F=uU_1+TZ+\tfrac u2(uU_1+TZ)^2+\tfrac12 D\cdot D,\\
 b_i&=L(t,w,Tw)\cdot w_i,\qquad L=(R^tD,\ell)/h,\\
 \mu&=\log\left(\det
 \begin{pmatrix}R\partial_y A&D\\u\partial_y Z&\ell\end{pmatrix}/h\right).
\end{aligned}
\]
All dot products extend bilinearly. The formulas are regular at $u=0$. Take the jet $W=(w,Tw,w_1,w_2)$, where $w_i=\partial_i w$. The nonlinear rows are
\[
 \mathcal E(W)=(Q\mu,\ Q\tilde b,\ K\operatorname{curl}_y\tilde b).
 \tag{1}
\]
For a function $f(t,w,Tw)$ define $f_i=f_w w_i+f_{Tw}T w_i$. The exact formula for the last row before $K$ is
\[
 L_1\cdot w_2-L_2\cdot w_1
 +c(S)\big[(K F_1)(\Pi F_2)-(K F_2)(\Pi F_1)\big].
 \tag{2}
\]
The pressure term in the middle row uses $\partial_i S=\Pi F_i$. These identities follow from $d_y^2=0$. They define (1) on independent jet components, with no explicit $y$. In particular a product can contain **two** occurrences of $T w_i$ in separate time operations.

## 2. Multilinear estimate with a designated factor

Let $B_b$ have Fourier weights $\langle n\rangle e^{b|n|}$ in $\ell^2$, and give $B_b^+$ the norm $\|f\|_b+\|Tf\|_b$. Use sums or Hilbert products on finitely many components. For $0\le b\le b_0$ these are algebras with uniform constants, by convolution, $\langle n+l\rangle\le\langle n\rangle+\langle l\rangle$ and $\sum\langle n\rangle^{-2}<\infty$. Both dominate the sup norm on the strip. The projections and $K$ have norm at most one. A time derivative from $b'$ to $b<b'$ costs at most $1/(e(b'-b))$ in $B$. Bounded holomorphy on a strictly wider strip gives the required norms by bounding Fourier coefficients exponentially.

At the seed $w=(y,0)$ on the real disk and $u=0$, $h$ and the determinant are one, and $S=|y|^2/2$. In a small fixed $B_b^+$ ball about these jets all expressions have convergent power series as algebra operations, uniformly in $b$. For example use the geometric and logarithmic series at one and for the scalar $c$ keep $d_0^2+2S$ and $1+2uS$ bounded away from zero. Allow a slightly enlarged bounded range of real $y$. All constants may depend on $d_0$, bounds on $\gamma$, the chosen strip and the size of this ball. Take the actual jets in a smaller ball.

At such jets, for any designated argument, say the first,
\[
 \|D^q\mathcal E(W)[H_1,\ldots,H_q]\|_b
 \le C^{q+1}q!\,\|H_1\|_b\prod_{i=2}^q\|H_i\|_{b,+},\qquad q\ge1 .
 \tag{3}
\]
Indeed $D\mathcal E$ is a bounded analytic map of $W$ in the stronger space into operators from the **weaker** space to itself. To see this, the only apparent loss on the variation is when $Tw_i$ varies. In the first part of (2) this occurs inside $K$. In the pressure part, and in $d_y S$ in the middle row, it occurs inside an individual $K$ or $\Pi$. In each occurrence use
\[
 K(aTf)=Q(af)-K((Ta)f),\qquad \Pi(aTf)=-\Pi((Ta)f).
\]
The inside multiplier $a$ has no $Tw_i$ and its derivative is controlled by $W$ in the stronger space. The other bracket of a pressure product is left intact. This proves the assertion first on smooth inputs, then by density for the bounded extension. Cauchy on the ball applied to this operator proves (3), with polarization absorbed into $C^q$ (radii proportional to $1/(q-1)$ for unit increments suffice). The same formulas give continuity in the parameters and Lipschitz dependence on the base jet in the stronger norm. This estimate permits a time derivative on **every factor except the largest**. No counting of individually marked time derivatives is needed.

## 3. Direct linear estimate

At $u=0$, before taking the derivative,
\[
 \mu=\log\det\partial_y A,\qquad
 b_i=(TA+JA)\cdot A_i+Z_i,\qquad
 F=TZ+|TA+JA|^2/2.
\]
For a variation $H=(Y,h_1)$ about $(y,0)$ write $z=QY$, $v=Q(h_1+Jy\cdot Y)$. The variation of $b$ is $TY+2JY+\nabla(h_1+Jy\cdot Y)$, since $(\partial_y(Jy))^tY=-JY$. The variation of $F$ is $T(h_1+Jy\cdot Y)+y\cdot Y$. At this point $P=0$, $\nabla S=y$. Hence for $\mathcal J H=(H,TH,\partial_1H,\partial_2H)$ the three components of $D\mathcal E_{\rm seed}\mathcal J H$ are
\[
\begin{aligned}
 f&=\operatorname{div}z,\\
 p_1&=\nabla v+Tz+2Jz+\Lambda(v+K(y\cdot z)),\\
 p_2&=\operatorname{curl}z+2K\operatorname{div}z+
       \operatorname{curl}\big[\Lambda(Kv+K^2(y\cdot z))\big],
 \qquad \Lambda=\frac{\gamma y}{d_0^2+|y|^2}.
\end{aligned}
\tag{4}
\]
Use $\Lambda=0$ for X144. The last row follows by applying $K\operatorname{curl}$ to the middle row, including differentiation of $y$. For both pressure limits $|\Lambda|\,|y|\le\gamma<0.63$ (QA uses $9/20$). Constants for $|\Lambda|$ and its derivatives can be large at fixed $d_0$.

Here and below spatial norms are $L^2$ with values in $B_b$. Let $0\le\chi\le1$ be a smooth disk cutoff. For the seed, the second row controls $\chi\nabla v$ by $\chi p_1$ and $C\chi(H,TH)$ in norm. Insert that estimate and the first row into the third. The only uncontrolled derivative is a contraction of $K^2\partial_i z_j$ with the coefficients $(\Lambda_2,-\Lambda_1)_i y_j$. Its norm is at most $0.63\|\chi\nabla z\|$ by Cauchy–Schwarz in both indices. All other terms cost at most $C$ times the norms already listed and those of $\chi(f,p_2)$. Plancherel gives
\[
 \|\nabla(\chi z)\|^2=\|\operatorname{div}(\chi z)\|^2+
                              \|\operatorname{curl}(\chi z)\|^2 .
\]
Moving derivatives past $\chi$ costs $C\||\nabla\chi|H\|$. Absorb $0.63\|\chi\nabla z\|$, and use $Qh_1=v-Jy\cdot z$ and $\Pi H$ to recover the full gradient. We obtain
\[
 \|\chi\nabla H\|
 \le C\left(\|\chi D\mathcal E(W)\mathcal J H\|
 +\|\chi\nabla\Pi H\|+\|\chi(H,TH)\|+\||\nabla\chi| H\|\right).
 \tag{5}
\]
For clarity, the argument so far gives (5) at the seed. For the actual rows the change costs at most $C\eta\|\chi\mathcal J H\|$ by (3) and parameter continuity, where $\eta$ bounds $u$, the profile parameter change and the $B_b^+$ distance of $W$ to the seed. Absorb the gradient part by taking $\eta$ small. This proves (5) with a uniform larger constant for all $b\le b_0$. It includes *all* mean coupling, with no need to differentiate an eliminated mean. A small fixed strip inside the construction strip suffices. Constants are independent of the order of label differentiation.

## 4. A factorial estimate

Assume the solution has all fixed spatial derivatives bounded on a time strip wider than $b_0>0$ on a closed label disk of radius $R\le1$. Use (3), (5) and an analytic mean $\Pi w=G$ there. The proof also works with $\Pi$ in the gauge term of (5) replaced by any fixed linear gauge on $H$ commuting with label derivatives, with analytic prescribed values. In (1) there is no explicit label argument.

Use concentric disks $D_\rho$, $R/2\le\rho<R$, and put $d=R-\rho$, $b=b_0\rho/R$, $\tau_*=L/d$ with $L\ge1$. Define
\[
 a_j(\rho)=\max_{|\alpha|=j}\|\partial^\alpha W\|_{D_\rho,b},
 \qquad N_j(d)=A_0\tau_*^{(j-5)^+}((j-5)^+)! .
\]
I show $a_j\le N_j$ by induction. Choose $A_0\ge1$ large enough for the $L^2$ and pointwise $B^+$ norms through $j=12$ at width $b_0$. In the following, constants may depend on $A_0,R,b_0$, the two operator estimates, and an analytic bound $C_G H_G^j j!$ for derivatives of $G$. They are independent of $k,\rho,L$.

Suppose $k>12$ and the bound holds through $k-1$. Put $\rho'=\rho+d/(4k)$. Work on $D_{\rho'}$ at width $b$. For $j\le k-1$ we have the bound $2N_j(d)$ in $L^2(B_b)$ because $(1-1/(4k))^{-k}<2$. A single time derivative of such a factor costs at most $C k/d$ times $N_j(d)$ by using the strip at $\rho'$.

For $1\le j\le k/2$ use the stronger pointwise bound
\[
 M_j=\begin{cases}
 A_0,& j\le 5,\\
 C A_0\,\tau_*^{j-2}(j-2)!,& j>5 .
 \end{cases}
 \tag{6}
\]
Indeed $H^2(D_{\rho'})\subset L^\infty$ costs a uniform constant depending on $R$ since the radii are in $[R/2,R]$. For Hilbert values apply the scalar bound to projections on unit vectors. For the derivatives up to $j+2\le k-1$ use the induction hypothesis at radius $\rho''=\rho'+d/(4(j+3))$. Then $R-\rho''\ge d(1-1/(2(j+3)))$, giving bounded inflation of the weights through $j+2$. Going down to $b$ costs at most $C(j+3)/d$ for one extra $T$. Multiplying $N_{j+2}$ by this cost proves (6), using $1/d\le \tau_*$ and $(j+3)/(j-2)\le 9/4$ for $j\ge6$. This use of unscaled Sobolev on a fixed range of radii saves some bookkeeping.

Differentiate (1) with $k$ labeled derivatives. The single-block term is $D\mathcal E(W)\mathcal J\partial^\alpha w$. Denote the sum over partitions with $q\ge2$ blocks by $\mathcal R_\alpha$. For each partition put a largest block in the first slot of (3), in $L^2(B_b)$. All other blocks have size at most $k/2$ and use (6). Writing $j_i$ for ordered block sizes and $j_1$ for a largest, this gives
\[
 \|\mathcal R_\alpha\|\le
 \sum_{q=2}^k q C^{q+1}
 \sum_{\substack{j_1+\cdots+j_q=k\\1\le j_i\le j_1}}
 \frac{k!}{\prod_i j_i!}\,2N_{j_1}(d)\prod_{i=2}^q M_{j_i}.
 \tag{7}
\]
Indeed labeling blocks costs $q!$, exactly canceling the factorial in (3), with at most $q$ choices for the largest slot. No constant depends on how often either coordinate occurs in $\alpha$.

Divide by $N_k$. For any largest block, including $j_1\le5$,
\[
 \frac{k!}{(k-5)!}\,
 \frac{((j_1-5)^+)!}{j_1!}\,
 \tau_*^{(j_1-5)^+-(j_1-5)}
 \le C q^5\,\tau_*^{(5-j_1)^+}.
\]
Here $j_1\ge k/q$ and the falling product of five integers for $j_1\ge5$ is bounded below by $(j_1/5)^5$. The other weights are $M_j/(j!\tau_*^j)$, at most $A_0\tau_*^{-j}/j!$ for $j\le5$ and $C A_0\tau_*^{-2}/(j(j-1))$ for $j>5$. Their sum is at most $C_1/\tau_*$. Thus for $j_1\ge5$, freely summing all smaller slots ($j_1$ is determined) yields at most
\[
 \sum_{q\ge2} C^{q+2} q^6(C_1/\tau_*)^{q-1}\le C_2/L
\]
for $L\ge 2 C C_1$ after enlarging constants. For $j_1<5$ all other weights take their low form. Their exact powers give $\tau_*^{5-k}$ after the excess above. There are at most $2^{k-1}$ ordered compositions of $k$, so the total in this case is bounded by $C_3^{k+1}\tau_*^{5-k}\le C_4/L$ for sufficiently large fixed $L$, as $k\ge13$. This proves the requisite estimate for the whole remainder. It also proves the bound on the sum of individual product norms if desired. In (3) take absolute majorants for the power series of the finitely many operations in §2 after transferring the designated derivative by parts. Products, projections, primitive and the convergent inverse and logarithm series obey the same geometric coefficient bounds, so polarization or ordered expansion still costs at most $C^{q+1}q!$.

Apply (5) with $H=\partial^\alpha w$, $\chi=1$ on $D_\rho$, supported in $D_{\rho'}$, $|\nabla\chi|\le 8k/d$. The differentiated equation replaces the first term by the remainder above. The $H,TH$ and cutoff costs, including recovering $H,TH$ as components of $\partial^\alpha W$, are bounded by $C(k/d)N_{k-1}\le (C'/L)N_k$, since $H$ is a derivative of order $k-1$ of some $w_i$. The mean term is at most $C C_G H_G^{k+1}(k+1)!$. Its ratio to $N_k$ is bounded by $C'/L$ for all $k\ge13$ by increasing the lower bound on $L$ in terms of $H_G$, since $(k+1)!/(k-5)!\le (k+1)^6$. Thus $a_k(\rho)\le (C''/L)N_k(d)$ with $C''$ fixed before choosing the final $L$. This closes the induction.

At $\rho=R/2$, two further spatial derivatives and Sobolev give a bound $C H_*^j j!$ in sup norm for $\partial_y^j w$ on the real disk and the time strip of width $b_0/2$. For example one can take $H_*=8L/R$ after increasing $C$. The Taylor remainder along real segments tends to zero on smaller disks, and the same series converges normally for small complex displacements in $y$, with holomorphic time coefficients. This proves joint analyticity.

## 5. Application and physical domain

* In X144 first fix the cutoff. On the original disk set $G_0(y)=(1+\zeta d)y$ as in transverse.md (4), and use $G_0$ as new label. For the phase example use $d=u d_1$. Small $C^1$ distance to the identity makes this a diffeomorphism onto its image by convexity and the inverse function theorem. The new mean is $(y,0)$. The disk form pulls back and $\mu$ acquires an additive log Jacobian independent of time. The relabeling is smooth, leaves time alone, and preserves the required strip bounds and smallness in low norms. Use spin-iteration.md 49–55 and phase-inverse.md §4 with the phase parameter fixed. The disk in the new labels need not be round. Interior balls suffice.
* For X148 use $\Pi w=(y+\eta_0 y\mathcal H q,0)$ with $\eta_0=u$ for QA and $\eta_0=\sqrt u$ for QH. The harmonic series extends beyond the closed disk by exponential boundary decay. The hypotheses follow from pressure-inverse.md §6 and helical.md §§1,3,5, including the short period and the correct profile bound. The low norms of the changes of $W$ in $B^+$ are small by taking $b_0$ strictly inside the available strip. The axis is at the minimum of $S$, which can move. No polar chart is used at that point.
* At $r=1$ in the **original** charts use X144 collar.md §2 as modified in transverse.md §4, and X148 pressure-collar.md §3 with the corresponding mean targets. In each case the time primitive restores the one time derivative used in evaluating the radial velocity, in the sup strip algebra including one time derivative. On a smaller angular strip the coefficient estimate in their recurrence costs at most $e(n+2)/(n+1)$ times a fixed inverse width gap per step, absorbed by the scalar convergent majorant. The uniqueness bound tends to zero by $n!\ge(n/e)^n$ for short radial intervals. Thus the convergent series equals the given solution on an inner collar. Its joint holomorphy follows by normal convergence on sub-strips. This proves analyticity across the leaf without a uniform exterior width or a low-norm estimate on an enlarged disk.
* Assemble $X$ by the physical frame and use all cells. Local analytic inverses exist by the positive Jacobian. Integrate $F$ over a whole compact time cell using a common complex label neighborhood locally, to obtain analytic $S$. The profile and $p'=-aa'/(1+2uS)$ are analytic throughout the actual range, where $S>-d_0^2/4$ and $1+2uS>0$. Consequently $B=aV/h$ in physical coordinates and $p$ are real analytic. The union of the interior and collar contains a closed tube cut slightly outside the prescribed surface. Compactness and the accepted nesting give the cut. This uses no assertion about analytic continuation of a particular flux spacing.

The same estimates apply member by member to the X148 finite-rank families of families.md, after shrinking each fixed-dimensional parameter neighborhood. The leading constants in (3) and (5) only require a sufficiently small neighborhood in finitely many strip norms of a fixed sufficiently large-$m$ base. Convergence on a smaller fixed strip and continuity there in those norms are provided in families.md §1, and the pressure collar and harmonic mean gauges persist. The conclusions here concern spatial analyticity. They do not require joint parameter analyticity or a uniform radius over the family dimensions.

## 6. Cross-check of the original sum in M187 Lemma 6.2

There is one distinction between (7) and summing the norms of the individual terms *as expanded* in analytic.md §5. In X144, if a designated largest factor still carries the extra $T$, then $j_1\le k/2$. To check exactly that version, use (6) on the other factors as above, now for the jets of §5 in their periodic frame. Their coefficient bounds follow by Cauchy on a slightly larger strip and a fixed jet neighborhood with nonzero speed and determinant. In the physical frame the components are rotated together after each short cell. Equivalently take their periodic components, adding the bounded frame derivative when transferring $T$. This affects constants only.

For each partition into $q$ positive blocks, the special subset $S$ in §5 is empty or one of the $q$ blocks. There is at most one choice with size $>k/2$, costing at most $q+1$ terms per component after integration by parts. The other choices cost one each. A zero-size $T\Psi$ costs a fixed norm. Thus the count and coefficient norms together cost at most $C^{q+1}q!$, with any polynomial in $q$ absorbed in the exponential. If the largest is unraised (7) applies directly. For the remaining case $j_1\le5$ use the low-order bounds also for the raised factor. For $j_1>5$ use the $Ck/d$ loss on the largest factor from §4. At least one other slot has size at least $k/(2q)$. The weights in (7) satisfy
\[
 \sum_{j\ge J} M_j/(j!\tau_*^j)\le C/(\tau_*\max(1,J)),
\]
where one extends (6) as numerical weights to all $j$. This follows by telescoping $1/(j(j-1))$ above five. Pay $q-1$ choices and sum that slot on the tail. Including the extra loss, it costs at most $C(k/d)q^2/(k\tau_*)=Cq^2/L$. The other $q-2$ slots still give $(C_1/L)^{q-2}$. The same geometric sum with a larger polynomial in $q$ closes. This proves the actual sum bound with the stated lag, including ties and the extra choice of a large slot. The argument of §§1–4 avoids this case entirely and deals also with the pressure product.
