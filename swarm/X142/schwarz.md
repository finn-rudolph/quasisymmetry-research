# Circular outer section with noncircular inner sections

**Theorem (CLAIM, written proof, internally checked).** Let the outer section be any circle in $R>0$. Suppose the inner meridional curve is the image of the unit circle by a complex polynomial $P$ of **odd degree**, univalent on a neighborhood of the closed unit disk in the variable $\zeta$, using $w=R+i z$. Then the simultaneous kernel is zero for all $n\ge2$. More generally the proof excludes a class of analytic continuations of the inner Schwarz relation specified in Section 2. This gives both branch consequences of [audit.md](audit.md). The proof uses Schneider's theorem through [resonances.md](resonances.md). The unrestricted two-circle proof in [circles.md](circles.md) uses no transcendence result.

## 1. The regular angular expansion never terminates

Use the notation of circles.md with $n\ge2$, $p=n^2$, $\ell=p-1/4$, $\beta=p-1/2$. Suppose a nonzero real solution of the one-circle problem has a last positive angular coefficient $c_M$. A constant alone cannot work since $a_0>0$ by [realization.md](realization.md). The row at $M+1$ in (3) of circles.md gives $u_M=0$. Equivalently, setting $x=C=\cosh Q$ and $D=x^2-1=S^2$,
\[
 x D y_M'(x)+(-M-\beta D)y_M(x)=0                                     \tag{1}
\]
with the prime here on the regular solution in the $x$ variable. Thus $x$ is transcendental. Indeed (4) of resonances.md applies to this nonzero boundary row exactly as there with the sign of $M$ changed. The reduction to the regular solution of the degree $-1/2$ equation uses only invertibility and works also for $M=1$. The Schneider argument of that file then excludes every algebraic $x>1$.

At such a putative termination the numbers $R_j=S r_j$ for $0\le j\le M$ are values of rational functions over $\mathbb Q$ in $x$, specified by
\[
 R_M=\frac{\beta D+M}{x},\qquad
 R_{j-1}=(j-1)x+\frac{(\ell-j(j-1))D}{R_j+jx}\qquad(j=M,\ldots,1).       \tag{2}
\]
Indeed use the associated Legendre solutions $(x^2-1)^{j/2}y_0^{(j)}$ of resonances.md, proportional to the regular solutions. In the original $q$ variable the operator $\partial_q-(j-1)\coth q$ raises this normalization from $j-1$ to $j$, by direct differentiation. Applying $\partial_q+j\coth q$ next gives $\ell-j(j-1)$ times the input by its equation. Multiplying the logarithmic-derivative factors gives (2), with positive denominators at the putative solution.

The determinant conditions for the finite recurrence (3) of circles.md are rational in $x$ after this substitution, separately for the even and odd parts in $\alpha$. In fact the diagonal entries are $a_j=\beta x-R_j$ and the off-diagonal entries occur in products
\[
 d_j u_{j-1}=
 \frac{(x R_j-\beta D+j)(x R_{j-1}-\beta D-(j-1))}{4D}\qquad (1\le j\le M).
\]
The positive indices $1,\ldots,M$ give the odd block, where $c_0=0$. The even block includes index 0 and doubles the product at $j=1$ since the row there from index 0 reads $a_0 c_0+2d_1 c_1=0$. At least one determinant must vanish. We show neither rational function vanishes identically by taking $x\downarrow1$ **in (2)**, with no claim of termination at those nearby arguments.

In this limit $R_j\to j$, and for $0\le j<M$,
\[
 R_j=jx+\frac{\ell-j(j+1)}{2(j+1)}D+O(D^2).
\]
Consequently for matrices multiplied by 4 the diagonal tends to $4p-2-4j$ and the off-diagonal product at $j$ tends to
\[
 16d_j u_{j-1}\longrightarrow (2j-1)(2j-4p+1).
\]
Let $O_k,E_k$ be the leading determinants of these limiting recursions ending at index $k$, odd and even respectively. Set $A_k=4p-2k-1$, $B_k=2k+1$. For either determinant $Z$, tridiagonal expansion yields
\[
 Z_k+B_k Z_{k-1}=A_k(Z_{k-1}+B_{k-1}Z_{k-2}) .
\]
Here $O_0=1,\ O_{-1}=0$. For $E_0=4p-2$ take $E_{-1}=2$ to encode the doubled first product. It follows for
$L_k=(-1)^k\prod_{j=1}^k B_j$ and $P_k=\prod_{j=0}^{k}(2j+3-4p)/(2j+1)$ that
\[
 \frac{O_k}{L_k}=\frac{1-P_k}{4p-2},\qquad
 \frac{E_k}{L_k}=4p\frac{1-P_k}{4p-2}-2 .
\]
For example the increment in $O_k/L_k$ from $k-1$ to $k$ is $(-1)^k\prod_{j=1}^k(A_j/B_j)=(P_{k-1}-P_k)/(4p-2)$, and the even increments are $4p$ times these. For $k\le2p-3$ the absolute numerator factors in $P_k$ in decreasing order strictly exceed their denominator counterparts, so $|P_k|>1$. For $k\ge2p-2$ there are exactly $2p-1$ negative factors, so $P_k<0$. In particular $P_k\ne1$. Also $P_k\ne-(p-1)/p$ since a product of odd integers divided by odd integers cannot have this reduced fraction with one even entry. Both determinants are nonzero at the limit.

The two rational determinant conditions are therefore impossible at the transcendental $x$ forced by (1). This proves nontermination.

## 2. An exterior branch with odd ramification

Let $B(w)=\bar A+\rho^2/(w-A)$ be the Schwarz relation of the outer circle as in (5) of circles.md. Suppose the inner zero trace implies there is a second identity
\[
 \mathcal W(w,v_2(w))=0
\]
along large positive real $w$, where $v_2$ is analytic in $w^{-1/d}$ at zero for some positive odd integer $d$, has limiting value of positive real part, and differs as a germ from $B(w)$. The assertion includes identities obtained by continuation within $\Re w,\Re v>0$.

Use exactly system (7) of circles.md at $r=1/w$, constructed using the outer circle alone. Average (8) on the segment from $B(w)$ to $v_2(w)$. The average vanishes by the two identities, since their difference in $v$ is nonzero for large enough $w$. The exponent-zero solution now contributes a series analytic in $r^{1/d}$. Each normalized half-integral solution still contributes at leading order the nonzero constant (9) times $r^{\lambda+2}$, as the coefficient is independent of $v$. Neither of these two powers is an integer multiple of $1/d$ for odd $d$. Thus the same elimination as in circles.md gives analyticity at $w=\infty$ for $f(w,\bar P_{\rm hyp})$, where $P_{\rm hyp}$ denotes the **outer hyperbolic center**. The ordinary continuation at finite points on the imaginary axis uses just the outer circle as well. Hence (4) of circles.md would terminate, contradicting Section 1.

## 3. Producing the branch

Let $w=P(\zeta)$ as in the theorem, $d=\deg P$, and put $v=\overline{P(1/\bar\zeta)}$. For $|\zeta|>1$ this $v$ is holomorphic in $\zeta$ with values in the right half-plane, since the polynomial maps the disk into the bounded inner section. For $|\zeta|=1$ the two arguments are conjugate, so by the identity theorem $\mathcal W(P(\zeta),v(\zeta))=0$ throughout the connected exterior component of $|\zeta|>1,\ \Re P(\zeta)>0$ containing a collar of the unit circle.

This component is unbounded. Otherwise $\Re P$ would have a positive maximum on the closure of the bounded component of $\{\Re P>0\}$ containing the disk, impossible by the harmonic maximum principle. Removing the closed disk does not disconnect that component, since paths entering the disk can be detoured in the positive collar. At infinity the map $P$ has a pole of order $d$. In the local coordinate $u=1/\zeta$, $P(1/u)^{-1/d}$ is analytic with a simple zero after fixing a root of the leading constant. Thus the preimage of a sufficiently far exterior half-annulus $\Re w>0,\ |w|>L$ consists of $d$ sectors in this coordinate, each covering the target once. At least one sector belongs to the unbounded component. It gives along large positive $w$ precisely a branch analytic in $w^{-1/d}$ with $v_2(\infty)=\overline{P(0)}$.

Finally $v_2$ cannot agree identically with $B$. If it did, the rational functions $v(\zeta)$ and $B(P(\zeta))$ would agree everywhere, putting the given inner boundary on the outer circle. This contradicts strict nesting. Section 2 now applies and proves the theorem.

This method has two restrictions. An arbitrary smooth inner curve need not supply such an analytic continuation to infinity. Even degree in this polynomial parametrization permits half-integral corrections in the divided difference, so Section 2 alone then fails to separate the exponents.

## 4. All polynomial degrees outside a countable set of aspect ratios

**Further theorem (CLAIM).** There is a countable set of outer aspect ratios such that for every outer circle of aspect ratio outside the set, at **all** integer frequencies $n\ge2$, the exclusion in Sections 2–3 works for **any** positive integer $d$, including even degrees. The exceptional set depends neither on the polynomial nor on the second germ. Its complement includes no assertion about inner curves with no such continuation.

Fix $n$, normalize the hyperbolic center to $1$, and write $c=\cosh Q$, $\rho=\sinh Q$ so the outer aspect ratio is $\coth Q$. Use
\[
             r=1/(w+c),\qquad y=v-c,\qquad
             b(r)=\frac{\rho^2 r}{1-2cr}.
\]
The outer Schwarz relation is $y=b(r)$. This simply translates the independent variables in (7) of circles.md by opposite constants, preserving $w+v=1/r+y$, so the system, its proof and (8)–(9) are unchanged with $v$ replaced by $y$. The convex domain for the second variable now has closure in $\Re y>-c$. Equivalently one can translate the same argument back to $v$ throughout. In particular both half-integral leading coefficients and the logarithmic coefficient are the same in either radial coordinate $1/w$ or $1/(w+c)$ with the given leading normalization, since the two coordinates agree to first order at zero.

There are two things to check for generic $Q$:
* the solution of lower exponent in (7) really contains a logarithm,
* every nonzero **real** one-circle solution has a nonzero component of that lower exponent.

### Logarithmic obstruction

First work formally with $\sigma=\rho^2$ independent of $c>0$. For exponent $\lambda=-1/2$, suppose $F=r^\lambda\sum_{k\ge0}r^k f_k(y)$ with $f_0=1$ and no log. Recursively, the mixed equation determines $f_k'$ by
\[
 (\lambda+k) f_k'=-\ell\sum_{i=0}^{k-1}(-1)^i(i+1)y^i f_{k-1-i}
 \quad(k\ge1).
\]
The $f_k$ are polynomials. Write the corresponding $\mathcal W$ as $r^{\lambda+1}\sum_{k\ge0}r^k g_k(y)$, where
\[
 g_k=-(\lambda+k) f_k+f_{k+1}'+2\beta\sum_{i=0}^k(-1)^i y^i f_{k-i}.
\]
In the coefficient of $r^k$ of $\sum r^i g_i(b(r))$, the multiplier of the new constant $f_k(0)$ is
\[
 D_k=-(\lambda+k)-\frac{\ell}{\lambda+k+1}+2\beta
     =\frac{k(2p-1-k)}{k+1/2}.
\]
Thus the constants for $1\le k<L=2p-1$ are uniquely determined by vanishing of the trace, and at $k=L$ there is a polynomial obstruction $\mathcal R(c,\sigma)$ independent of $f_L(0)$.

At $\sigma=0$ the outer relation is $y=0$ and the lower solution is homogeneous with each $f_k$ a multiple of $y^k$. This follows immediately by recursion, taking $f_L(0)=0$. Each $g_k$ is then a multiple of $y^k$, and $g_1'(0)$ is the nonzero coefficient (9) of circles.md at $\lambda=-1/2$. To first order in $\sigma$ the shifted evaluation of the unperturbed $g$'s contributes only
$r g_1'(0)\sigma r/(1-2cr)$. Changes to $g_k$ via the constants can contribute to first order only through $g_k(0)=D_k f_k(0)$, which at the resonant index gives zero. Therefore
\[
 [\sigma]\mathcal R(c,\sigma)=g_1'(0)(2c)^{L-2}\ne0,\qquad
 \mathcal R(c,0)=0 .
\]
In particular $\mathcal R(c,c^2-1)$ has nonzero derivative at $c=1$, so is a nonzero polynomial in $c$. Outside its finite root set a log-free series of the lower exponent is impossible. System (7) constructs the lower solution with at most the one log multiple of the upper solution, so its multiplier is nonzero there.

### The leading singular amplitude of real solutions

For this step it is convenient to use $1/w$ at infinity throughout. The coefficient of $r^{-1/2}$ in $f(1/r,1)$, denoted by $a(f)$ here, is linear in the solution. It varies real analytically with a real analytic family of solutions on compact subsets of the product of the right half-planes, with the circle relation and radius varying analytically. Indeed at any fixed finite $Q$ (including the limit $Q=0$) choose a common convex domain in (7) containing $1$ and the nearby limiting centers $c$. The Frobenius recurrence of circles.md depends analytically on $Q$ on this fixed space, using fixed exponents and the analytic spectral projections of $M(0)$ (polynomials in that operator). Its series converge locally uniformly in the parameter by the given majorant, also for complex $Q$ sufficiently close. At a small fixed positive $r$ the family of solution operators with leading data on the three spectral subspaces is invertible. For a fixed-space formulation apply the analytic projections to an arbitrary input in the entire Banach space and sum the three corresponding families after dividing each by its leading power at this $r$. This map is close to the identity, hence has analytic inverse. Applied to the actual data $(F,rF_r(r,b(r)))$ it recovers the three coefficients after undoing the scalar powers. This proves the assertion, also for meromorphic dependence by linearity after locally clearing poles.

Use the signed Fourier notation of circles.md. Apart from a locally finite set of radii where $d_j=0$ for some $j\ge2$, choose the following two bases, one in each parity:
\[
 \text{even:}\quad c_0=1,\ c_1=-a_0/(2d_1),\qquad
 \text{odd:}\quad c_0=0,\ c_1=i\tau .
\]
Also omit the isolated zeros of $d_1$ for this normalization. Here $a_0$ denotes the diagonal entry of (3), unrelated to the amplitude $a(f)$. The remaining coefficients follow by (3) of circles.md, negative coefficients by parity. These bases are meromorphic in $Q$ on the real half-line, with analytic limits through $Q=0$ as functions of $(t,s)$ on compact subbidisks. We give the convergence details so the thin-circle limit here does not involve any uncontrolled normalization.

With $z_j=c_j/\tau^j$ for $j\ge0$, the recurrence has entries $d_{j+1}\tau,\ a_j,\ u_{j-1}/\tau$. By
\[
 r_j=j/S+(1-\tau^2)\tau H_j'(\tau^2)/H_j(\tau^2)
\]
they are analytic at zero, and uniformly on a small complex neighborhood of any compact real $Q$ interval have large-index forms $(j+1)/2+O(1)$, $-j+O(1)$, $(j-1)/2+O(1)$ respectively. Indeed $H_j-1=O(1/j)$ with first derivative on compact subdisks. The leading terms also use $(C+1)\tau=S$ and $C-1=S\tau$. Thus the large-index denominators are nonzero there. At any fixed $j\ge1$, $d_j\tau\to j/2$ at $Q=0$, so the possible exceptional set is locally finite and the two initial columns have analytic scaled limits. After clearing finitely many poles locally, the transfer matrices for $z_j$ tend uniformly to a single matrix with both eigenvalues 1. The rescaled Jordan norm argument of circles.md gives a uniform $C_\eta(1+\eta)^j$ bound for every $\eta>0$. Dividing by $H_j(\tau^2)$ preserves such bounds, and the finitely many low denominators cause no trouble near the real interval by positivity. This proves the asserted meromorphic compact convergence.

The limiting solutions at $Q=0$ obey $\mathcal W(w,1)=0$ for real $w>1$ by (5) of circles.md and convergence on compact subsets. Let $F_0(w)=f(w,1)$ in this limit. Differentiating the trace along that line and using (1) of circles.md gives
\[
 F_0''+\frac{2\beta}{w+1}F_0'+\frac{\ell-2\beta}{(w+1)^2}F_0=0 .
\]
The powers of $w+1$ are $1/2$ and $-2p+3/2$. In the even basis $F_0(1)=1$ and $F_0'(1)=-\beta/2$ by exchange symmetry and the trace. This is incompatible with the second power alone for $p>1$. In the odd basis $F_0(1)=0$ and $F_0'(1)=i/2$ by the scaled coefficient $z_1=i$ and $t_w(1)=1/2$, again incompatible with the second power alone. Both amplitudes are therefore nonzero at $Q=0$. Each can vanish only at isolated points away from the poles, by meromorphic dependence along the connected line. On positive real $w,v$, the even series is real and the odd series purely imaginary by (4) of circles.md. Thus their two nonzero amplitudes cannot cancel in any nonzero real linear combination.

### Consequence for the second germ

For $Q$ outside the collected countable exceptions, the log term in any nonzero real solution is a nonzero multiple of the upper-exponent solution times $\log r$. In the divided difference of Section 2, a second branch analytic in $r^{1/d}$ for **any** $d$ gives convergent Puiseux series and one Puiseux series times $\log r$. The coefficient of $\log r$ has a nonzero leading term by (9) of circles.md at the upper exponent. No convergent Puiseux series can cancel it. This proves the further theorem after taking the countable union over all integer $n\ge2$. The same argument works for an arbitrary convergent Puiseux germ with finite right-half-plane limit, provided the continuation supplies the identity used in Section 2.

**Rational extension.** The argument also works when the conformal map $P$ of the inner disk is rational, without poles on the closed disk, and univalent on a neighborhood of it. Outside the countable exceptional ratios it suffices to use any accessible pole. For all ratios it suffices that one such pole have odd order (in particular, all poles may be simple). To see accessibility, let $U$ be the component of $P^{-1}(\Re w>0)$ on the Riemann sphere containing the closed disk. Its image is open by holomorphicity and closed relative to the right half-plane by compactness of the sphere and closedness of $U$ relative to the preimage. Thus the image is the whole half-plane. Lifts in $U$ of a sequence of positive $w$ tending to infinity have a subsequence approaching a pole, necessarily outside the closed disk. Near that pole the inverse has the finite-root description in Section 3 with $d$ its pole order, and at least one sector belongs to $U$. The function $\overline{P(1/\bar\zeta)}$ is holomorphic on the exterior including infinity and takes values in the right half-plane there. As before $U$ minus the closed disk is connected. This proves the required second identity with a Puiseux branch. Rational agreement with the outer Schwarz relation would contradict strict nesting. In particular, if all poles have odd order the result holds for every ratio.
