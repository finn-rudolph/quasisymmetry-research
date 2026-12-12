# The entire linear EPT trace on one sheet

**CLAIM.** Fix $m\in\mathbb Z$, $|m|\ge2$, for example $m=2$. Fix a positive interior fraction $0<\lambda<1$. For each sufficiently small reference thickness $\sigma$ of [EPT §§3–5](https://arxiv.org/pdf/2611.21574), take the leaf $|y|=s=\lambda\sigma$. Then, except for a **discrete** set of $K=\kappa_*>1$ away from $mK\in\mathbb Z$, the one-sheet linearized volume and current equations in this longitudinal sector have **no** nonzero smooth solution with zero entire linear QA trace on this single leaf. This applies in particular to irrational $K$ outside that exceptional set. The conclusion is uniform in the choice of fraction on a compact subinterval of $(0,1)$ in the sense of how small $\sigma$ must be; the discrete sets can depend on the radius, the thickness and the frequency. For $|m|=1$ only rigid motions remain generically. The obstruction holds for arbitrary smooth displacements through the core, without a boundary condition at the outer edge. There is no small-divisor assertion uniform in $m$.

In contrast, every fixed finite list of poloidal harmonics can be controlled as $\sigma\to0$ at fixed nonresonant $K$. The obstruction uses the whole trace. It does not use the different large-transform pressure example in [pressure.md](pressure.md).

We use the coordinates and angle test of [braids.md](braids.md). On a single sheet $Z$ has period $2\pi$ and $\zeta=-Z$. We take $m>0$ by conjugation. The fixed-slope equilibrium in EPT (3.5)–(3.9) and its source geometry exist for every $K$; the condition $K>1$ enters their **global right inverse**. We construct our own disk inverse here, and evaluate it for auxiliary values $0<K<1$. In particular there is no application of EPT Proposition 5.1 outside its hypotheses.

## 1. First order system

Use physical coordinate components $(y,Z)$ with $y=s x$ and $|x|\le1$, where $s$ will be the selected radius. Suppress $e^{imZ}$. Put $\mu=mK$, $V=Jy\cdot\partial_y-K\partial_Z$, and
\[
 b=\omega V,\quad j_0=\beta\partial_Z,\quad
 F=K^2/R^2+\omega^2 Jy\cdot M Jy,\quad
 M=dR^2+dz^2
\]
with $M$ the meridional metric in $y$ and $\phi=-Z-Ku(y)$. The profiles $\omega,\beta$ and meridional geometry $R,z,u$ are independent of $K$. Write $Q_\mu$ for the inverse Lie transport by $V$ in this sector, multiplying the rotation weight $n$ by $1/(i(n-\mu))$. On Cartesian transverse vectors the Lie operator is $\partial_\Theta-J-i\mu$, on scalars it is $\partial_\Theta-i\mu$. The resolvent acts boundedly on each disk Sobolev space by rotation invariance, and is analytic on $\{\mu\notin\mathbb Z\}$ with complex $\mu$. On a boundary trace it additionally gains one angular derivative (including the fixed shifts for Cartesian vector components).

Use $w=[b,\xi]$ as variable. For $\mu\notin\mathbb Z$ the exact inverse is
\[
 \xi=\omega^{-1}Q_\mu w+
          (\omega'/\omega^2) Q_\mu^2(y\cdot w^y)\,V,               \tag{1}
\]
where primes denote differentiation in $|y|^2/2$. This follows by substitution using $V(|y|^2)=0$. Since $\operatorname{div} b=0$, $\operatorname{div}w=0$ implies $\operatorname{div}\xi=0$ by the scalar nonresonance. The variation of the current at fixed source is then $\operatorname{curl}w-[j_0,\xi]$ by EPT (4.5), and the current projection subtracts nothing in this sector. Set
\[
 Y=w^y,\quad \alpha=(w^\flat)_Z,\quad
 w^Z=R^{-2}\alpha-K\nabla_y u\cdot Y,\quad
 L=(w^\flat)_y=M Y+K\nabla_y u\,\alpha,\qquad
 h=[j_0,\xi]=im\beta\xi-\beta'(y\cdot\xi^y)\partial_Z .
\]
In unit-disk derivatives the full system and the scalar trace divided by $2s$ become
\[
 \begin{split}
 \operatorname{div}_x Y&=-ims w^Z,\\
 \operatorname{curl}_x L&=s h^Z,\\
 \nabla_x\alpha&=s(im L+J h^y),\\
 \mathcal B(Y,\alpha)&=\frac{\nabla_y F}{2s}\cdot\xi^y+
                   \omega Jx\cdot L-\frac{K\omega}{s}\alpha
                       \quad (|x|=1).                            \tag{2}
 \end{split}
\]
The QA condition at irrational slope is $\mathcal B=0$. Formula (1) of braids.md gives the same zero test here at rational slope if this sector is nonresonant.

## 2. Finite harmonics and coordinate freedom

For any fixed $K,m$ with $\mu\notin\mathbb Z$ these bulk equations can be solved on the **full** reference disk, taking $s$ there to be its outer radius $\sigma(1+O(\sigma^2))$. Prescribe the nonconstant part of $Y\cdot x$ at its edge and the disk average of $\alpha$. Replace the gradient equation by
$\alpha-\langle\alpha\rangle=s\mathcal P(im L+J h^y)$, where $\mathcal P$ takes a vector to its mean-zero Neumann potential, i.e. its gradient is the orthogonal projection onto gradients. It maps $H^{l-1}$ to $H^l$ by the Poisson estimate. The replacement is exact on solutions: the curl of $im L+J h^y$ vanishes by the second equation and $\operatorname{div}h=0$, since $\operatorname{div}\xi=0$. A curl-free vector on the disk is a gradient.

Use $H^l$, $l\ge3$ fixed. For prescribed divergence and curl in $H^{l-1}$ and a prescribed mean-free normal component in $H^{l-1/2}$, the ordinary div-curl problem is an isomorphism to $Y\in H^l$. The missing normal mean is determined by the divergence integral. This follows by summing a Dirichlet stream function for the curl and a Neumann gradient for the divergence, using simple connectedness for uniqueness. At thickness zero the projected gradient equation is just $\alpha-\langle\alpha\rangle=0$ and the curl equation is $\operatorname{curl}(Y+2K e_2\alpha)=0$. Thus the principal system is triangular. Smooth EPT estimates in rescaled coordinates, in particular $M=I+O(s)$, $\nabla_y u=2 e_2+O(s)$, and (1) give an $O(s)$ perturbation in these norms for fixed $K,m$. Hence the inverse exists by a geometric series. To obtain smoothness for smooth data at a **fixed** thickness, use the gain of one derivative of $\mathcal P$ in the gradient equation. Then the div-curl system with coefficient $M$ is the standard smooth elliptic Neumann problem: subtract a stream function for the prescribed curl of $MY$, and solve a scalar Neumann equation with coefficient $M^{-1}$ for its remaining gradient by the prescribed divergence and normal data. This gains one derivative from the lower order terms at every step. No infinite sequence of thickness restrictions is required.

For a homogeneous harmonic polynomial $H$ of degree $d+1\ge1$ choose the normal trace of $(\partial_\Theta-J-i\mu)\nabla H=\nabla((\partial_\Theta-i\mu)H)$ and zero mean $\alpha$. This gradient is the limiting $Y$, while $\alpha=O(s)$ and $\xi^y=\nabla H+O(s)$ in each fixed norm for sufficiently small $s$. Hence on an interior fraction $r=\lambda_0 s$, $0<\lambda_0<1$, or throughout the disk in rescaled norms, the unsplit material derivative is
\[
                         \dot F=-2K^2\partial_1 H+O(s).            \tag{3}
\]
This proves the hand-test conclusion independently. $\partial_1 H$ yields both signs of any strictly positive harmonic and the constant, with $H=x_2$ an extra independent displacement. A fixed finite Fourier block is invertible for sufficiently small thickness; this also works for the corresponding leading jets at the corner since the derivative estimates hold at fixed order. The same construction works on a cover for any fixed finite set of nonresonant $m\in N^{-1}\mathbb Z$. No appeal to a one-sheet version of (5.44) is needed. Alternatively a one-sheet datum can be lifted to a double cover with the same $K$, with even deck invariance restored by averaging the solution of the linear equation, so the finite-sector estimate also descends.

For example, to retune the exceptional braid of braids.md §5 at a nonresonant frequency, its first variation at the axis is $O(\sigma)$ and the transverse derivative $O(1)$ by (5.44),(1). The rescaled constant and first derivatives are therefore $O(\sigma)$. Subtract the corresponding columns of (3) with coefficients $O(\sigma)$; this preserves sheet separation and kills these jets exactly. At nonzero axial frequencies a relabeling that preserves $b$ would have $[b,\xi]=0$, hence is zero by (1). Euclidean rigid motions in the cylindrical frame have longitudinal frequencies only $0,\pm1$. Thus the extra finite-block kernel at $m=2$ is physical. This reasoning does not pass to the infinite block.

## 3. Fredholm dependence on the slope

Now take $s=\lambda\sigma$ as in the claim. Keep as bulk data the three left sides minus the right sides in (2), using the projected gradient equation of §2 in the mean-zero scalar space. For the last datum use $\mathcal B$. This is an analytic family for $K\in\mathbb C\setminus m^{-1}\mathbb Z$ from $H^l$ of $(Y,\alpha)$ to two copies of $H^{l-1}$, a mean-zero $H^l$, and boundary $H^{l-1/2}$. In this paragraph $s,\sigma$ are fixed. All bulk lower order terms in (2) are compact in these spaces: for the third row use the one derivative gain. The first term of $\mathcal B$ is compact by (1) and the one angular derivative gain at the boundary. Keep the terms involving derivatives or traces of $\alpha$ in the curl and trace rows. They are triangular couplings since the third row controls all but the constant of $\alpha$. Modulo finite rank, the remaining problem for $Y$ has prescribed divergence and curl of $MY$ (divergence of $Y$, curl of $MY$) and trace $Jx\cdot MY$ at the boundary after dividing by $\omega$. For $M=I$ this has index $-1$, by the one compatibility condition from Stokes and the div-curl isomorphism with tangential trace of prescribed mean-free part. The index persists for small $s$ since $M=I+O(s)$. The constant of $\alpha$ adds one to the index. This proves the analytic Fredholm property of index zero.

The domain of $K$ is connected. It remains to prove invertibility at one point for each sufficiently small $s$. This is where the *whole function* is crucial. At fixed $K$ the term of the trace carrying the large coefficient $K^2/s$ shifts angular modes, whereas a smaller unshifted term dominates at sufficiently high frequency. We use a different auxiliary value where their ratio is bounded.


## 4. An invertible point by a two-dimensional reduction

Let $K=\delta=\sqrt{s/4}$, so $s=4\delta^2$. All estimates below are in the fixed $H^l$ norm of §2 or its trace norm. Constants may depend on $m,\lambda,l$. Prescribe the mean-free normal component $f$ of $Y$ and write $\langle\alpha\rangle=K B$. For this auxiliary $K$, (1) has norm $O(\delta^{-1})$, since $Q_\mu$ has only one small divisor, of size $m\delta$, and $s Q_\mu^2$ stays bounded. Thus the bulk inverse of §2 persists uniformly (perturbation $O(\delta)$). For homogeneous bulk data let $Y_0$ be the harmonic gradient with normal trace $f$. For bounded $f,B$ this first gives
\[
 Y=Y_0+O(\delta),\qquad \alpha=O(\delta).
\]
There is no weight zero in $Y_0$, and $w^Z=O(\delta)$. Hence (1) now gives $\xi=O(1)$. Substituting back gives
\[
 Y=Y_0+O(s),\qquad \alpha=K B+O(s),\qquad
 \xi^y=Q_0^\perp Y_0+O(\delta),                                 \tag{4}
\]
where $Q_0^\perp$ divides by $in$ on nonzero weights only. For instance $\operatorname{curl}(MY)$ has size $O(s)$ since $\operatorname{curl}((\nabla_y u)\alpha)$ uses only $\nabla_x\alpha$ and smooth bounded factors. Therefore the boundary operator on these data tends in operator norm to
\[
 f,B\longmapsto
 x\cdot Q_0^\perp Y_0+Jx\cdot Y_0
                -\tfrac14(B+e_1\cdot Q_0^\perp Y_0).               \tag{5}
\]
On a Fourier coefficient $f_n$ the harmonic potential is $r^{|n|}e^{in\Theta} f_n/|n|$ in unit disk radius. The first two terms in (5) multiply it at the level of normal data by $i(\operatorname{sign}n-1/n)$. The last nonconstant operator shifts $n$ one step toward zero with coefficient of modulus $1/(4|n|)$. Consequently after fixing $f_{\pm1}$ the map from $f_{|n|\ge2},B$ to all rows except $\pm1$ is an isomorphism. In Fourier Sobolev norm the high diagonal has lower bound $1/2$ and the high shift has norm at most $1/8$, while $B$ fits the constant. This persists uniformly for small $\delta$.

We compute the remaining two rows after solving the others with zero output. Write $A\in\mathbb C^2$ and prescribe $f_{\pm1}$ by the function $x\cdot W$ with
\[
 W=(-i\mu-J)A.
\]
This parametrization is nonsingular for small $\delta$. Define
\[
 S_0=\begin{pmatrix} A_1/2&A_2\\ A_2&-A_1/2\end{pmatrix},
 \quad C_0=(A_1/2)I+S_0,\qquad
 M_0=C_0 J-J C_0-i\mu C_0,\qquad
 p_0=im(W+2JA).
\]
Consider the trial pair
\[
                  Y=W+s M_0 x,\qquad
                  \alpha=-K A_1+s p_0\cdot x .                    \tag{6}
\]
Its normal data at $\pm1$ are as prescribed. We verify that each bulk residual is $O(\delta^4)|A|$ and the boundary output is
\[
       \mathcal B=(1-m^2)\delta^2 A\cdot x+O(\delta^3)|A|.         \tag{7}
\]

Here are details. Use (4) of braids.md and
\[
 M=I+s M_1(x)+O(s^2),\quad
 M_1=\begin{pmatrix}-2x_1&-2x_2\\-2x_2&0\end{pmatrix},
 \quad \nabla_y u=2e_2+O(s).
\]
For (6) the bracket inverse gives
\[
 \xi^y=A+s C_0 x+O(s^2),\quad
 w^Z=K A_1+2i m K^2 A_2+O(s),\qquad
 \xi^Z=i A_1/m-2K A_2+O(s).
\]
In the middle expansion the omitted order-$s$ terms are linear in $x$ modulo $O(s^2)$, so do not suffer the zero-weight divisor in the last expansion. In the $Q_\mu^2$ term of (1) the piece $s x\cdot W$ has no zero weight, and the rest is $O(s^2)$. The factors $V^y=O(s)$ and $V^Z=-K$ give the errors stated. Also $\omega=1+O(s^2)$, $\beta=2+O(s^2)$, $\omega',\beta'$ bounded in the rescaled norms. The divergence residual divided by $s$ is $-i\mu A_1+im w^Z=O(\delta^2)$. For the curl, $M_0$ is symmetric and the left side divided by $s$ is
\[
 2 W_2+2K(p_0)_1+O(s)=-2A_1-4i\mu A_2+O(s)=h^Z+O(s).
\]
The gradient equation divided by $s$ holds up to $O(s)$ because $L=W+O(s)$, $h^y=2im A+O(s)$. This proves the bulk estimates.

For the trace, expand the poloidal strength using $Jx\cdot M_1 Jx=2x_1 x_2^2$, obtaining
\[
 \frac{\nabla_y F}{2s}=x-\tfrac14 e_1+K^2\operatorname{diag}(4,2)x
                         +s\nabla_x(x_1x_2^2)+O(s^2).
\]
Here the omitted $O_{\rm sc}(\sigma^3)$ in $R$ is multiplied by $K^2$ before differentiating, and the poloidal strength has two explicit factors of $y$. Further,
\[
 L=W+s[(S_0J-JS_0)x+M_1(-JA)]-2K^2 A_1e_2+O(\delta^3).
\]
The constant cancels with $-K\alpha/s$. The quadratic part of $\mathcal B$ at order $s$ divided by $s$ is
\[
 x\cdot C_0 x+\nabla(x_1x_2^2)\cdot A+
             Jx\cdot[(S_0J-JS_0)x+M_1(-JA)]
       =\tfrac12 A_1(x_1^2-x_2^2)+2A_2 x_1 x_2-x\cdot S_0 x=0 .
\]
The linear coefficient is
\[
 A-JW-K p_0+
   K^2(\operatorname{diag}(4,2)A-2A_1e_1-C_0^t e_1)
       = (1-m^2)K^2 A .
\]
This proves (7).

The trial need only be accurate through the displayed orders. Correct the bulk residual with $f,\langle\alpha\rangle$ unchanged, by the uniformly bounded inverse. This costs $O(\delta^4)|A|$ in $Y,\alpha$ and thus at most $O(\delta^3)|A|$ in $\mathcal B$ by (1),(2). Correct all trace rows except $\pm1$ by the uniform complementary inverse of (5); the trace map on its homogeneous inputs is uniformly bounded by (4), so the change of the two rows is again $O(\delta^3)|A|$. This proves (7) for the actual two-dimensional complement. When $m\ge2$ it is invertible for sufficiently small $\delta$. Together with §3 and the analytic Fredholm theorem this proves discreteness of the exceptional $K$ at fixed $s,\sigma,m$. In particular a fixed irrational $K>1$ can be selected outside the countable union of exceptional sets along any prescribed countable sequence of such shrinking references with $m$ fixed, or for a prescribed finite list of frequencies and each sufficiently small member of that sequence. The argument does not exclude a particular given number such as $\sqrt2$ from the exceptional set.

For $m=1$ replace the two $\pm1$ trace outputs by the two given normal coefficients of $Y$. This changes only finite rank and gives an invertible operator at the auxiliary $K$ by (5). Thus the full kernel has dimension at most two off a discrete set. Horizontal translations and tilts of the axis give two independent complex directions in this sector by complexifying the horizontal Euclidean motions and taking one circular polarization in each pair. They preserve the volume and field covector and have zero trace. Their radial and vertical components on the axis give independent normal data there. This proves the generic rigid-motion assertion.

## 5. A zero through the disk cannot start again outside the leaf

For completeness, suppose the displacement vanishes on the inner disk. In any compact annulus outside zero radius the third equation of (2) gives both derivatives of $\alpha$ in terms of $Y,\alpha$ by bounded operators in angular $L^2$, smooth in radius, by (1). In the unit radial and tangential frame, with $t=\log |y|$, the divergence and curl equations have principal radial system
\[
 \partial_t\binom{Y_r}{Y_s}=
 \begin{pmatrix}0&-1\\ M_{rr}/M_{ss}&2M_{rs}/M_{ss}\end{pmatrix}
              \partial_\Theta\binom{Y_r}{Y_s}
                 +\text{bounded terms in }(Y,\alpha).
\]
Here $s$ as subscript denotes the unit tangent direction. The matrix has eigenvalues $a\pm i b_1$ with $b_1=\sqrt{\det M}/M_{ss}>0$ and smooth periodic eigenvectors (take first component one). Diagonalize and include $\alpha$ with zero principal derivative. The new vector satisfies $U'=\mathcal A U+\mathcal K U+\mathcal E U$ where $\mathcal A$ is the self-adjoint diagonal $\pm i(b_1\partial_\Theta+\partial_\Theta b_1/2)$ on the two components, $\mathcal K$ the skew-adjoint $a\partial_\Theta+\partial_\Theta a/2$ on both, both zero on $\alpha$, and $\mathcal E$ bounded. Derivatives of coefficients in these expressions mean multiplication by half their ordinary derivative. Since the commutator is first order,
\[
 \|(\mathcal A'+[\mathcal A,\mathcal K])U\|
                         \le C(\|\mathcal A U\|+\|U\|).
\]
On a nonzero interval let $q=(\mathcal A U,U)/\|U\|^2$. Differentiation gives a positive term $2\|(\mathcal A-q)U\|^2/\|U\|^2$, the displayed commutator term divided in the pairing by $\|U\|^2$, and $2\operatorname{Re}((\mathcal A-q)U,\mathcal E U)/\|U\|^2$. Absorb the linear errors to get $q'\ge-C(1+|q|)$. Thus $q$ is bounded above backwards from any interior point on this interval (integrate on its positive components). Since $(\log\|U\|)'=q+O(1)$, $\|U\|$ cannot tend to zero at a finite left endpoint. This excludes restarting and completes the full-disk conclusion.

The argument leaves exceptional slopes, shrinking fractions without the stated scale control, and frequencies not fixed before choosing the thickness. It gives no global rigidity of the nonlinear EPT problem. It does explain why independent control of any predetermined number of harmonics is compatible with a generic obstruction for a single entire angular trace.

