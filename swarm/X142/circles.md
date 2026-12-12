# Two circular sections need not be confocal

**Theorem (CLAIM, written proof, internally checked).** Suppose the two strictly nested meridional curves of [audit.md](audit.md) are Euclidean circles in $R>0$, with arbitrary centers and radii. For every integer $n\ge2$ the simultaneous kernel is zero. Consequently the vacuum and pressure branch conclusions in that file hold for any such pair. No assertion for a circular outer boundary with a completely arbitrary inner curve is implicit in this theorem.

The argument uses two ways of examining the same complexified solution. One circle gives global continuation to the product of two right half-planes via a three-term recurrence. A second circle removes fractional powers at infinity in one variable. That forces the angular expansions about both hyperbolic centers to terminate. Finite expansions cannot have two different hyperbolic centers.

## 1. Continuation from one circle

Write $p=n^2,\ \ell=p-1/4,\ \beta=p-1/2$, and take a nonzero real solution (one real projection suffices). For independent complex variables $w=R+i z$, $v=R-i z$ the equations for $f=\sqrt R\,h$ and the trace in audit.md become
\[
 f_{wv}=\frac{\ell}{(w+v)^2}f,\qquad
 \mathcal W=f_w+f_v+\frac{2\beta}{w+v}f=\frac{W}{\sqrt R}.                  \tag{1}
\]
Initially $v=\bar w$. A circle with complex Euclidean center $A=c+i z_0$ and radius $\rho<c$ has hyperbolic center $P=d+i z_0$, $d=\sqrt{c^2-\rho^2}$. Set
\[
 t=\frac{w-P}{w+\bar P},\qquad s=\frac{v-\bar P}{v+P},\qquad
 C=\cosh Q=c/d,\quad S=\sinh Q=\rho/d,\quad \tau=\tanh(Q/2).
\]
These maps take the right half-planes to the unit disks. On the real section write $t=\tanh(q/2)e^{i\alpha}$, $s=\bar t$. The circle is $q=Q$.

The equation $(1-ts)^2 f_{ts}=\ell f$ follows from (1). Its regular mode $m\ge0$ has the form $t^m H_m(ts)$, where
\[
 x H_m''+(m+1)H_m'=\ell H_m/(1-x)^2,\qquad H_m(0)=1 .                     \tag{2}
\]
This also follows from the radial equation in audit.md. The analytic power series at zero has positive coefficients by recursion and extends to $|x|<1$ by the equation. On $0\le x<1$, integrating $(x^{m+1}H_m')'=\ell x^m H_m/(1-x)^2$ gives
$0\le H_m'/H_m\le\ell/((m+1)(1-x)^2)$. Thus these functions are uniformly bounded on compact subdisks, by the positive coefficients. If $y_m(q)=\tanh(q/2)^m H_m(\tanh(q/2)^2)$ and $r_m=y_m'(Q)/y_m(Q)$, then
$r_m=m/S+O(1/(m+1))$.

Let $c_j$ be the signed Fourier coefficients of $f$ on the circle, so $c_{-j}=\overline{c_j}$. Its normal derivative in $q$ has coefficients $r_{|j|}c_j$ by regularity at the center. Since $1/R=(\cosh q-\sinh q\cos\alpha)/d$ and $\partial_R=-\nabla_g(1/R)\cdot\nabla_g$ in the hyperbolic metric, on that circle
\[
 d\,\mathcal W=\big[\beta(C-S\cos\alpha)-(S-C\cos\alpha)\partial_q
                  -(\sin\alpha/S)\partial_\alpha\big] f .
\]
Taking the coefficient of order $m\ge1$ in the zero trace gives
\[
 d_{m+1}c_{m+1}+a_m c_m+u_{m-1}c_{m-1}=0,\qquad
 \begin{cases}
 d_j=(C r_j-\beta S+j/S)/2,\\
 a_j=\beta C-S r_j,\\
 u_j=(C r_j-\beta S-j/S)/2 .
 \end{cases}                                                               \tag{3}
\]
Only the tail of (3) is needed. In particular no nonvanishing assumption at a low index is made. For all sufficiently large $m$ the transfer matrices sending $(c_m,c_{m-1})$ to $(c_{m+1},c_m)$ are invertible and tend to
\[
 T=\begin{pmatrix}2\tau&-\tau^2\\1&0\end{pmatrix}.
\]
This follows directly from the estimate on $r_m$. Both eigenvalues equal $\tau$. Hence either the sequence terminates, or
$\limsup |c_m|^{1/m}=\tau$. Indeed in a rescaled Jordan basis $\|T\|\le\tau+\eta$ for any fixed $\eta>0$. Use this estimate with an additional $\eta$ for the tail matrices. The same argument for the inverse matrices bounds the reverse growth by $(\tau^{-1}+2\eta)$ per step, giving the lower bound for a nonzero tail of consecutive pairs. Let $\eta\downarrow0$.

Put $b_j=c_j/(\tau^j H_j(\tau^2))$ for $j\ge0$. The regular expansion
\[
 f=b_0 H_0(ts)+\sum_{j\ge1}\big(b_j t^j+\overline{b_j}s^j\big)H_j(ts)        \tag{4}
\]
converges normally on the whole bidisk by the upper growth bound. This gives the promised continuation to $\Re w,\Re v>0$. It coincides with the original solution on the interior by separation, also for an outer boundary only assumed smooth. In particular $f(t,0)$, with the arguments here denoting disk variables, has radius of convergence **exactly one** unless (4) terminates. When both circles are used their two continuations agree by uniqueness from a real open set (the real section is totally real of maximal dimension).

## 2. One more circle and the point at infinity

The Schwarz relation of each circle is $v=B_j(w)=\overline{A_j}+\rho_j^2/(w-A_j)$. We have
\[
 \mathcal W(w,B_j(w))=0\qquad(\Re w>0,\ |w-A_j|>\rho_j).                   \tag{5}
\]
Indeed in this connected region $B_j(w)$ belongs to the right half-plane, and (5) follows by analytic continuation from an annular neighborhood of the real circle. The functions $B_1,B_2$ are distinct.

First consider any finite point $w_*$ on $\Re w=0$ and either circle. For fixed $v_*$ in the right half-plane, $f(w,v_*)$ extends across $w_*$. To see this, take a bounded convex open set $D$ with closure in $\Re v>0$ containing $v_*$ and $B_j(w_*)$ in its interior. Since the closed circle is strictly in the right half-plane, $B_j(w_*)$ indeed has positive real part. Work in the Banach space of functions holomorphic on $D$ and continuous on its closure, with supremum norm. For $w$ near $w_*$, (1) and (5) give
\[
 \partial_w f(w,v)= -f_v(w,B_j)-\frac{2\beta}{w+B_j}f(w,B_j)
             +\int_{B_j}^{v}\frac{\ell}{(w+\xi)^2} f(w,\xi)\,d\xi .      \tag{6}
\]
The operator on the right is bounded and holomorphic in $w$ by Cauchy estimates at the interior point and integration on segments. The linear ODE thus continues through $w_*$ (e.g. successive integration on a small disk). This handles all points of $|t|=1$ except $t=1$.

For infinity take $r=1/w$, $b(r)=B_1(1/r)$, $b_2(r)=B_2(1/r)$. They are analytic at $r=0$ with values in the right half-plane. Choose $D$ as above now containing both limiting values and $v_*$. Use $F(r,v)=f(1/r,v)$, $q(r)=r F_r(r,b(r))$ with the partial derivative in $r$. Then
\[
 F_{rv}=-\ell(1+rv)^{-2}F,\qquad
 F_v(r,b)=r q-2\beta r a F(r,b),\qquad a=(1+rb)^{-1}.
\]
The latter identity is (5). Integration of the former and differentiation along $b(r)$ of the latter give the following system on the Banach space above times $\mathbb C$:
\[
 \begin{aligned}
 r F_r(r,v)&=q-r\int_b^v\ell(1+r\xi)^{-2}F(r,\xi)\,d\xi,\\
 r q'&=(2\beta a-1)q+
 [2\beta(ra)'-\ell a^2]F(r,b)+2\beta r a b' F_v(r,b)+b' F_{vv}(r,b).
 \end{aligned}                                                              \tag{7}
\]
In particular this is $r Z'=M(r)Z$ for a bounded operator analytic at zero. The range of $M(0)$ lies in the two-dimensional subspace where $F$ is constant. On it the matrix is
\[
 \begin{pmatrix}0&1\\2\beta-\ell&2\beta-1\end{pmatrix}.
\]
Its two distinct eigenvalues are $\lambda_-=-1/2,\ \lambda_+=2p-3/2$. Both are nonzero, so the full space splits as the direct sum of the kernel of $M(0)$ and these two eigenspaces. The eigenvectors can be normalized to $(1,\lambda_\pm)$.

For clarity, the local form of all solutions along small positive real $r$ follows by the following power series argument. For the exponent $\lambda=0$ with arbitrary leading vector in $\ker M(0)$, or $\lambda=\lambda_+$ with leading vector $(1,\lambda_+)$, insert $r^\lambda\sum_{j\ge0} z_j r^j$. With $M=\sum M_j r^j$ the equation is
\[
 ((\lambda+j)I-M_0) z_j=\sum_{i=1}^j M_i z_{j-i}\quad(j\ge1).
\]
All inverses here exist. For $\lambda_-$ and leading vector $(1,\lambda_-)$ there is one resonance at $L=2p-1$. Add a constant times $\log r$ times the already constructed $\lambda_+$ solution. This subtracts that constant times its power series from the right side starting at $j=L$. Choose the constant to cancel the $\lambda_+$ projection at that index and set the free component of $z_L$ to zero. This solves the recursion. Convergence in norm follows from a geometric majorant: $\|M_i\|\le C K^i$, the inverses are $O(1/j)$ at large $j$, and a bound $C_1 K_1^j$, $K_1>K$, propagates at large $j$ since $\sum_{i\ge1}(K/K_1)^i$ is finite. For the logarithmic forcing take $K_1$ also larger than the growth rate of the already convergent series. The estimates for exponent zero are uniform in unit leading vector. These solutions span all data at each small positive $r$: after dividing each of the three families by its leading power the map on the indicated direct sum tends to the identity in operator norm, as $r^L\log r\to0$. Ordinary uniqueness at positive $r$ finishes the assertion.

Consider the divided difference of (5) at $b(r)$ and $b_2(r)$. This is the segment average of
\[
 \partial_v\mathcal W
   =F_{vv}+2\beta\,\frac{r}{1+rv}F_v+(\ell-2\beta)\frac{r^2}{(1+rv)^2}F    \tag{8}
\]
by (1). Since $b_2-b$ is not identically zero, the average vanishes for all sufficiently small positive $r$, even if the two curves have the same Euclidean center. The exponent-zero solution contributes an analytic function of $r$.

For either of the other two normalized solutions,
\[
 F=r^\lambda(1+r f_1(v)+r^2 f_2(v)+\cdots),\qquad
 f_1'=-\frac{\ell}{\lambda+1},\qquad f_2'=-\frac{\ell}{\lambda+2}(f_1-2v)
\]
by (7), since the first equation gives the mixed derivative equation. The possible log term starts strictly later, $L\ge7$. Thus (8) starts at $r^{\lambda+2}$ with constant-in-$v$ coefficient, writing $b_*=\ell/(\lambda+1)$,
\[
 \frac{\ell}{\lambda+2}(b_*+2)-2\beta b_*+\ell-2\beta
 =\frac{1-(b_*-\lambda-1)^2}{\lambda+2}
 =\frac{1-(2p-1)^2}{\lambda+2}\ne0.                                        \tag{9}
\]
Here $2\beta=\lambda+b_*$ by the indicial equation. Segment averaging does not change this leading coefficient. The lower half-integral power cannot cancel against an analytic function or the higher power, so the $\lambda_-$ coefficient vanishes. Its log term is then absent. The same argument eliminates the $\lambda_+$ coefficient. It follows that $f(1/r,v_*)$ extends holomorphically across $r=0$ by the ordinary series, which agrees on the positive ray and hence by analytic continuation.

## 3. The two centers

For each circle choose $v_*=\bar P$, so $s=0$ in (4). Section 2 has just continued $f(t,0)$ through every point of the unit circle. By compactness its Taylor radius exceeds one. Thus the recurrence conclusion in Section 1 forces (4) to terminate, for **each** circle.

Suppose $P_1\ne P_2$. Fix $v=\bar P_1$. In the first coordinates the function is a nonzero polynomial in $t_1$, since the solution is real and (4) is nonzero. As a function of $w$ it is rational and meromorphic at $w=-\bar P_1$. In the second coordinates $s_2\ne0$ is now fixed, and $x=t_2s_2$ tends to 1 with nonzero derivative at $w=-\bar P_1$. Indeed $1-t_2s_2=2\Re(P_2)(w+v)/((w+\bar P_2)(v+P_2))$. The two formulas can be continued to a punctured neighborhood there along a path avoiding the finite singularities of (2) and the two Möbius maps.

At $x=1$, equation (2) has regular singular exponents $1/2\pm n$ from $\gamma(\gamma-1)=\ell$. In particular every local branch is a sum of half-integral powers times convergent series, with at most one power of a logarithm. For instance the larger exponent gives a convergent Frobenius series by the same recursion estimate as above, and reduction of order integrates $x^{-m-1}/H_m^2$ for that solution, producing at most one logarithm. The finite expression (4) about $P_2$ therefore has this half-integral form as well, since $t_2$ is analytic at the point. Its first nonzero power would have half-integral order even allowing a logarithm, which is impossible for a meromorphic function. This contradiction leaves $P_1=P_2$, precisely the confocal case already excluded by the Wronskian proof in audit.md.
