# Removing the rational-surface compatibility obstruction

**Additional CLAIM for review.** There is a variant of the [transverse example](transverse.md) with $(M,N)=(4,5m)$ for every sufficiently large odd $m$, still with $\iota=m$ throughout. On its selected torus the two functions $L,D$ from [shear.md](shear.md) are nonconstant and obey $L+c_*D=$ constant for a nonzero constant $c_*$. Thus the necessary condition (2) of that file for a shear perturbation with pressure holds **exactly** at this base point. This is a candidate from which to vary shear. The example itself has **zero** shear. I have not used a theorem that supplies the sheared continuation.

This file proves the boundary formulas and phase choice. [phase-inverse.md](phase-inverse.md) gives the augmented inverse and convergence.

## 1. Scaled unknowns and symmetry

Retain the geometry of transverse.md and write $u=\sigma=\kappa=m^{-2/3}$, $\epsilon=u^2$. Use
\[
 U=R(t)(y+u\,Y),\qquad Z=u Z_1,\qquad d=u d_1,\qquad A=u A_1 .
\]
Divide all five residuals of (3),(4) there by $u$. The equations continue regularly to zero. Use
\[
 \chi=4s-z(s),\qquad E=e^{-i\chi},\qquad a=a(z)=\widehat E_1,
\]
where $z$ is real odd with period $2\pi/5$. We will arrange $a\ne0$ real and $\chi'>0$. Restrict $Y,Z_1$ to the symmetries in which
\[
 (y,t)\mapsto(R(b)y,t-b),\quad b=2\pi/5,\qquad
 (y,t)\mapsto(S y,-t),\quad S=\operatorname{diag}(1,-1)
\]
act on $Y$ by $R(b),S$ and on $Z_1$ by identity and negation, respectively. Equivalently $U$ is unchanged under the first and transforms by $S$ under the second. Take $d_1$ even with period $2\pi/5$ and $A_1$ real. Equivariance follows by substitution in (1)–(4) of transverse.md. In particular $E(s+b)=e^{ib}E(s)$. All averaged scalar quantities below are even with period $2\pi/5$. In (1) of shear.md use the same $\alpha=\vartheta_B-m\varphi_B,\phi=\varphi_B$ as there. The phase now is $4\alpha-m\phi$, and the $\phi$ mean of the Jacobian on the QS leaf is still constant.

In the period and flux-spacing computation of transverse.md §5 the only change is
\[
 \alpha'(s)=\frac{\chi'(s)+\kappa b_s}{4+m I},
 \qquad 4\alpha-m f=\chi,\qquad f'=m\epsilon^2 b_s-I\alpha'.
\]
The new phase is exactly $\chi(s)-t$. The integer pair is primitive when $m$ is odd. The proof of field-only asymmetry in §6 now gives the impossible winding $-4$ instead of $-1$.

At $u=0$ the equations for the scaled corrections are linear for fixed $z$. The bulk system is (9) of transverse.md, with $\eta=Y$ and $v=Z_1+(Jy)\cdot Y$ in its unprojected variables. The mean solution is $\Pi Y=\zeta y/4$, $\Pi Z_1=0$, $d_1=1/4$. The trace forcing is $\cos(s+t)-1/4$ by the logarithm. Hence $A_1=1/a$. Write $E_j=\widehat E_j$, $w=y_1+i y_2$, and set
\[
 q_+(w)=\sum_{j\ge2}\frac{E_j}{j-1}w^j,\qquad
 q_-(\bar w)=\sum_{j\ge1}\frac{E_{-j}}{j+3}\bar w^j .
\]
The zero-mean solution with free translations set to zero is
\[
 QY=\frac1a\operatorname{Re}\{e^{it}\nabla(q_++q_-)\},\qquad
 Qv=\frac1a\operatorname{Re}\{i e^{it}(q_+-3q_-)\}.
\]
Indeed $E_j$ vanishes unless $j\equiv1\bmod5$, so there is no $j=0$ term. Equation (10) there gives these denominators. The freedom of translations in the homogeneous pair does not change the spatial derivative of $Y$. These formulas define a smooth disk solution analytic in the angles for every analytic $z$ as above.

## 2. Exact boundary formulas

Only the boundary embedding and its tangential derivatives are needed for the projected compatibility. Write
\[
 w_b=W/\epsilon,\quad W=X_s-\frac{V\cdot X_s}{h}V,\qquad
 H=w_b\cdot w_b,\qquad N=\frac{w_b\times V}{\sqrt{H h}} .
\]
On physical vectors $T=m^{-1}\partial_\tau$ includes frame derivatives with coefficient $1/m=u^{3/2}$. On scalar equivariant functions it is the ordinary fast derivative. Define
\[
\begin{split}
 \mathfrak L &=-2\frac{\Pi[(w_b\times V)\cdot T w_b/H^2]}{\Pi[h/H]},\\
 Z_c &=T^{-1}\left[\mathfrak L\,h/H+2\sqrt h\,N\cdot T w_b/H^{3/2}\right],\\
 \mathfrak D &=-\alpha'(s)\Pi\left[\frac{T V}{\sqrt u}\cdot
               (Z_c w_b+\sqrt h\,N/\sqrt H)\right].
\end{split}                                                     \tag{1}
\]
In an off-solution evaluation take $b_s$ in the formula for $\alpha'$ and $I$ to be its time average. The first line guarantees that the primitive in the second line is of mean-zero data.

For an exact solution these are
\[
              \mathfrak L=L/m,\qquad
              \mathfrak D=\epsilon^2 D/(2u).                    \tag{2}
\]
Indeed, in (31) of [collar.md](collar.md) the difference between the radial derivative of the tangential covector and the angular derivative of its radial component is the physical multiplier $L$ times $\epsilon^2 k$ with $k=r e^\mu$. In that equation $\partial_\tau\beta=0$, and $\rho=\epsilon^2 k\sqrt h/|W|$. Solve for the fast derivative of the tangential displacement coefficient. Its mean-zero condition gives the first line in (1), and the coefficient is $l_c+k Z_c$ for time-independent $l_c$. Next
$\partial_r\Pi h=-2\Pi[(\partial_\tau V)\cdot X_r]$.
The contributions from $V$ and $l_c W$ vanish by periodicity and $\partial_s\Pi h=0$ on this circle. Divide by $\partial_r\psi=\epsilon^2 k/\alpha'$ and use $m\epsilon=\sqrt u$ to obtain the third line. Constancy of $\Pi h$ on the circle makes this derivative independent of any tangential motion of the labels.

## 3. Expansion without radial derivatives

For any bounded smooth scaled data the two expressions
\[
 \frac{\mathfrak L-2+2u}{2u^2},\qquad \mathfrak D
\]
extend analytically in $u$ to zero. The second has limit $\chi'/4=1-z'/4$. Here are details for the first. In the planar basis rotating by $t$ write
\[
 w_b=(A,\sqrt u\,c),\qquad V=(\sqrt u\,D_0^*,l),\quad
 p=Jy,\qquad
 A=p+u A^{(1)}+O(u^2),\quad A^{(1)}=Y_s-p,
 \qquad D_0^*=p+u(JY+TY)+O(u^2)
\]
on the unit circle. We have $c=-A\cdot D_0^*/l=-1+O(u)$ and $l=1+u^2[(R(t)y)_1+T Z_1]+O(u^3)$. Thus $H=1+u(1+2p\cdot A^{(1)})+O(u^2)$. All half powers cancel in the scalar expressions since physical-frame differentiation has factor $u^{3/2}$ and pairs an axial and planar component. In particular $(T V)/\sqrt u$ has planar leading part $-R(t)y$ in the azimuthal section, and the apparently singular term from the azimuthal vector has size $u$. These facts and $Z_c\to0$ prove the statement for $\mathfrak D$.

For the first numerator, ignoring the physical-frame derivative for a moment but **including** planar rotation,
\[
 -(w_b\times V)\cdot T w_b
  =l H+l(JA)\cdot T A-u c(JD_0^*)\cdot T A
                                  -u(JA\cdot D_0^*)T c.
\]
The omitted physical-frame term is $O(u^2)$ with mean zero at that order because the leading planar components rotate and the leading axial coefficients are constant in fast time. The order-one coefficient of $(JA)\cdot TA$ has mean zero. So $\mathfrak L=2-2u+O(u^2)$ also off solution, as asserted.

On the limiting scaled solutions of §1 the contribution of $\Pi(l/H)/\Pi(h/H)$ is $1-u+u^2/2+O(u^3)$. Indeed $h=1+u+u^2 h_2+O(u^3)$ with $\Pi h_2=1/2$ by the mean displacement $y/4$, and $l$ has zero mean correction at order two. The last two terms of the numerator identity have zero mean through order two. Put $A^{(1)}=d p+e Jp$ for scalar $d,e$. The remaining contribution to the coefficient of $u^2$ in $\mathfrak L/2$ is
\[
 \Pi[(J A^{(1)})\cdot T A^{(1)}
              -2(1+2d) T e]=-2\Pi[d\, T e].
\]
In the two harmonic parts of $Y_s$ the real vectors rotate at opposite time frequencies. For $q_+$ they rotate negatively, with length $|q_+''|/|a|$, and for $q_-$ positively with length $|q_-''|/|a|$. Thus the cross terms in $d T e$ cancel. This gives
\[
 \left.\frac{\mathfrak L-2+2u}{2u^2}\right|_{u=0}
      =\tfrac12+\frac{|q_+''|^2-|q_-''|^2}{a^2}.                \tag{3}
\]
This boundary calculation also recovers (7) of [shear.md](shear.md) for the earlier phase.

## 4. A bifurcation of phases

Let $\mathcal Q_s$ subtract ordinary angular mean in $s$. Since the required relation is equality up to a constant, the choice of averaging measure does not matter. Add the exact equation
\[
 \mathcal C=\mathcal Q_s\left[
        a^2\frac{\mathfrak L-2+2u}{2u^2}+4 c_0 \mathfrak D\right]=0
                                                                  \tag{4}
\]
with $c_0$ a new scalar unknown. At $u=0$ after solving the other equations this becomes
\[
 \mathcal H(z,c_0)=\mathcal Q_s\big[|q_+''|^2-|q_-''|^2-c_0 z'\big]=0 .
                                                                  \tag{5}
\]
This last expression is regular even at $a=0$, and we work there only to find solutions with $a\ne0$.

Use real odd $2\pi/5$-periodic $z$ in the analytic Fourier space with $H^1$ norm on a fixed strip of small positive width, and even zero-mean range with $L^2$ norm on the same strip. The distinction between this scale for the derivative and the following scale for the nonlinear map matters. The multipliers producing $q_\pm''$ have order one, so each is bounded to $L^2$, and a product of two arbitrary such outputs need not be in $L^2$. For the **initial bifurcation solve** use instead $H^2$ domain and $H^1$ range on a fixed wider strip, where the range is a Banach algebra by the one-dimensional product rule or convolution. We shall use the $H^1$ to $L^2$ bound only for the **linearization at an analytic solution on a narrower strip**, with one factor a smooth multiplier.

The zero solution of (5) exists for every $c_0$. At zero $q_+''=0$ and $q_-''$ has just mode $-2$ with coefficient $b_4$, where
\[
 b_j=\frac{j(j-1)}{j+3}=j-4+\frac{12}{j+3}.
\]
An increment $\sin(k s)$, $k=5,10,\ldots$, changes $E$ by
$(e^{i(k-4)s}-e^{-i(k+4)s})/2$. The derivative of (5) on this increment is therefore
\[
        (b_4 b_{4+k}-c_0 k)\cos(k s).
\]
The ratios $b_4 b_{4+k}/k=b_4(1+12/(k(k+7)))$ decrease strictly. The first is $c_{00}=72/35$ and stays separated from every subsequent ratio and their limit.

Set $z=\beta(\sin 5s+z_*)$ with the first sine coefficient of $z_*$ zero. Divide (5) by $\beta$ and extend at $\beta=0$. At $(0,0,c_{00})$ the derivative in $(z_*,c_0)$ is a bounded isomorphism. The first row is $-5\,\dot c_0$ and the other rows are diagonal with factors bounded above and below by positive constants times $k$ in absolute value. The Banach implicit function theorem on the wider strip gives $z_*,c_0$ with $z_*=O(\beta)$, $c_0=c_{00}+O(\beta)$. For any sufficiently small fixed $\beta\ne0$ this gives
$a=\beta/2+O(\beta^2)\ne0$, $\chi'>0$. Fix this $\beta$ for the rest of the construction. The linearization in $(z_*,c_0)$ remains invertible uniformly in $H^1$ to $L^2$ on all the narrower strips used by the iteration. Indeed at $\beta=0$ the diagonal inverse has this bound directly, and on the narrower strips each coefficient in the linearization differs by $O(\beta)$ in smooth multiplier norms, using the wider-strip solution and the analytic expansion of the divided equation. Equivalently use increments $\dot z$ with first sine coefficient zero and increments $\dot c_0$ without dividing the equation, at a bounded cost for this fixed $\beta$.

By the augmented solve below, (4) holds exactly on the perturbed solution with $a$ near its nonzero value. The functions in (2) are nonconstant because $\mathfrak D$ remains close to $1-z'/4$ and the fixed first sine coefficient is nonzero. The resulting constant in $L+c_*D=$ constant is $c_*=4m u\epsilon^2 c_0/a^2$. In particular it is positive.
