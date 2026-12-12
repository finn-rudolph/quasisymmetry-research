# Pressure determines the phase, and radial continuation

Use [pressure.md](pressure.md) §§1–2. This proof modifies the radial evolution in [X144](../X144/collar.md). The pressure correction is needed both for the phase and for the propagation of the covector constraint.

## 1. Geometry on a circle

In the annulus let $T=m^{-1}\partial_\tau$ act also on physical frame vectors, thus differentiating the cylindrical frame with coefficient $1/m=u^{3/2}$. With $b_s,b_r$ the components of the covector in polar coordinates write
\[
 W=X_s-m\epsilon^2 b_s V=\epsilon w,\quad H=w\cdot w,\quad
 N=\frac{w\times V}{\sqrt{H h}},\qquad
 X_r=m\epsilon^2 b_r V+\eta W+k\epsilon\sqrt{h/H}\,N .             \tag{1}
\]
This is the decomposition in an orthogonal frame, where $k=r e^\mu$. For a vector $Y'$ along the circle put $\mathcal A(Y')=(\partial_\tau V)\cdot Y'/u$. Abbreviate its values on $m\epsilon^2 V,W,\epsilon\sqrt{h/H}\,N$ by $a_v,a_w,a_N$. They are
\[
 a_v=u T F,\qquad a_w=(T V/\sqrt u)\cdot w,\qquad
 a_N=\sqrt{h/H}(T V/\sqrt u)\cdot N .
\]
Differentiating $F$ gives
\[
 \begin{split}
 F_r&=T(h b_r)-\mathcal A(X_r),\\
 S_r&=-\Pi\mathcal A(X_r),\qquad
 P_r=Q(h b_r)-T^{-1}Q\mathcal A(X_r).                             \tag{2}
 \end{split}
\]
Likewise $S_s=-\Pi(a_w+b_s a_v)$. Directly,
\[
 \partial_r b_s-\partial_s b_r
 =u(b_r T b_s-b_s T b_r)+(H/h)T\eta-k G,\qquad
 G=\frac{2N\cdot T w}{\sqrt{hH}} .                               \tag{3}
\]
For example, put $\beta=m\epsilon^2 b_s$. The numerator for $\partial_r\beta$ is
$W\cdot\partial_\tau X_r+V\cdot(\partial_s-\beta\partial_\tau)X_r$, divided by $h$. Use $(\partial_s-\beta\partial_\tau)V=\partial_\tau W+(\partial_\tau\beta)V$. The undifferentiated $\eta$ terms cancel, and both normal terms give the same sign. Consequently
\[
 \partial_r\widetilde b_s-\partial_s\widetilde b_r
 =u(b_r T b_s-b_s T b_r)+(H/h)T\eta-k G
                       +c(S)(S_s P_r-S_r P_s).                   \tag{4}
\]
The derivatives of $c$ cancel. In particular this expression needs no derivative of the unknown radial speed $S_r$.

All the scaled geometry in (1)–(4) has a regular limit in the fast variables. For instance $w$ has planar part $\partial_s U-u b_s D$ and axial part $\sqrt u(\partial_s Z-b_s L)$, using (3) of pressure.md. The same parity of powers holds for $N$, and $TV/\sqrt u$ has planar part $TD-u L(1,0)^t$ and axial part $\sqrt u(T(uU_1+TZ)+u D_1)$, where $D_1$ is the first component. Thus scalar formulas involving them use integral powers. At the seed at $u=0,r=1$,
\[
 H=h=1,\quad w=E\mathcal R(t)Jy,\quad N=E\mathcal R(t)y,\quad
 G=-2,\qquad (a_v,a_w,a_N)=(0,0,-1),\quad P=0 .
\]
These limits also hold for $G,a_w,a_N$ computed by derivatives in the physical frame since $1/m$ tends to zero.

## 2. Definition of the phase functional

On a solution with $S$ constant around the selected circle we have $T b_s=0$ by (1) of pressure.md. Also $b_r=b_0-c P S_r$ with $b_0$ independent of time. The right side of (4) must be time independent. For arbitrary nearby boundary data define the linear operator
\[
 \mathcal J f=T^{-1}\left[\frac hH
       \left(f-\frac{\Pi((h/H) f)}{\Pi(h/H)}\right)\right].
\]
The input to the primitive is centered. Put
\[
 \eta_0=\mathcal J G,\qquad
 \eta_1=\mathcal J\left[c(P_s-u b_s T P)\right].
\]
On solutions (4) gives $\eta=l+k\eta_0+S_r\eta_1$ for $l$ independent of time. The equations $\Pi a_v=0$, $\Pi a_w=0$ hold on this circle by (2) and the corresponding $s$ identity. Substituting in (2) now gives
\[
 \boxed{\displaystyle
 \mathcal D=\frac{-\Pi(a_N+a_w\eta_0)}
                {1+\Pi(a_w\eta_1-cP a_v)}=\frac{S_r}{k}.}          \tag{5}
\]
Use the quotient on the left even off solutions. It is regular and equals one in the limiting seed. The phase (7) in pressure.md is therefore determined purely by tangential data. Under the reflection there $b_s$ is even under $(s,t)\mapsto(-s,-t)$, $\mathcal D$ is even in $s$ (the factors $a_w,\eta_i$ are odd under the joint reflection), and the phase correction $\chi-s$ is odd.

Here is a bound used in the inverse. In Fourier $L^2$ weighted by $\exp(w_0(|j|+|n|))$ at a common small angular width $w_0$, the derivative of $\chi-s$ on an unscaled variation $(\delta U,\delta Z)$ is bounded by
\[
                 C\|(\delta U,\delta Z)\|_{\partial}
                                                                    \tag{6}
\]
in that same norm. The bound is uniform in small $u$ and widths, when the coefficients have bounded strip derivatives through order 30 and the denominators have uniform lower bounds there. Indeed (5) is a composition of smooth multiplications, centered time primitives, projections, and derivatives in $s,t$. On linearization all occurrences of time derivatives on the variation lie under a final time average. Move them to the smooth factors by periodic integration by parts, commuting through $Q,\Pi,T^{-1}Q$ by the product rule. This also works on shifted tori since an average of an analytic function is unchanged by shifting the time contour. At most two such derivatives occur, from $TV$. At most one $s$ derivative occurs on the variation, including in $P_s$ and $Tw$. Commute it to the outside, generating terms with differentiated smooth coefficients. The centered $s$ primitive in (7) absorbs this derivative, with any full means bounded by integration by parts. On each edge of the angular strips all these operations are bounded on $L^2$, proving (6) by the equivalent finite sum of edge norms. The same reasoning gives ordinary sup norm chain rule estimates with at most three extra derivatives of the input, even without moving derivatives. In particular an $O(u)$ variation of the physical unknowns $(U,Z)$ changes the phase by $O(u)$ at the boundary in (6).

## 3. Evolution on an annulus

We now keep the full right side of (4). Given $X$ on a circle and its tangential derivatives, solve for $X_r$ by imposing
\[
 k=k(s),\quad b_r=b_0(s)-c P q_0(s),\quad
 q_0=-\Pi\mathcal A(X_r),\qquad
 Q[\text{right side of (4)}]=0 ,                                 \tag{7}
\]
where (2) supplies $P_r$ and $q_0$ replaces $S_r$. For this solve only, $q_0$ is an extra scalar function on the circle. Prescribe also the three time means from differentiating (5) of pressure.md radially, with the **already determined** boundary function $q$. Equivalently use the means of $\mathcal R(-t)U_r,Z_r$ with targets
\[
 \partial_r[y+u y\mathcal H q],\quad 0 .
\]
The harmonic extension continues to a thin annulus by its series $\sum q_j r^{|j|}e^{ijs}$ since $q$ is analytic on an angular strip. In the mean equations use the planar components of $X_r/\epsilon$ and the axial component of $X_r/(m\epsilon^2)$. These are regular in (1) since the axial component of $N$ is $O(\sqrt u)$.

For clarity on invertibility, write $\eta=l+\eta^\circ$, with $\Pi\eta^\circ=0$, and integrate the projected equation in (7) by solving for $T\eta$ just as in $\mathcal J$ above. At the seed the resulting equation is $\eta^\circ=0$, since $G$ is constant and $P=S_s=0$. The other four scalar equations reduce to $q_0=k$, the planar mean $l Jy+k y$ equal to its target, and the axial mean $b_0-l$ equal to its target. This matrix is invertible. For small parameters and nearby data the system is still linear in $(\eta^\circ,l,k,b_0,q_0)$, with an inverse by a convergent perturbation series. In particular it does not require $S_s=0$ away from the chosen torus.

Here are analytic details for this assertion and the radial extension. Fix the positive small parameters now. In a strip of width $b$ in $(s,t)$ use supremum norm and additionally supremum of one time derivative, in frame components. Treat $V,X_s$ as the data (or equivalently use the scaled frame representation). All coefficients may be expressed through these, using $\partial_s V=\partial_\tau X_s$ to evaluate $S_s,P_s$. The right side for $T\eta$ uses at most one time derivative of these data, and only undifferentiated $\eta$ after moving the $T\eta$ term to the left. One centered time primitive recovers the norm with its time derivative. The other equations only take averages of these expressions. Thus the perturbation series above converges uniformly for all $0<b\le b_0$ after taking a small common initial width $b_0$ and a small neighborhood of the boundary data. For uniformity in the small parameters in checking the initial invertibility use the scaled expressions of §1, with $S_s,P_s$ obtained by differentiating (3) of pressure.md (so the time derivative of the scaled $X_s$ is used). For fixed parameters the resulting evolution
\[
               X_r=\mathcal G(r,V,X_s)
\]
is analytic as a map on that scale, with bounds on a ball independent of the width. Frame derivatives act by bounded additional matrices.

To be explicit, for $\mathcal U=(V,X_s)$ solve
$\partial_r\mathcal U=(\partial_\tau,\partial_s)\mathcal G$.
The Taylor coefficients of $\mathcal G$ in $r-1,\mathcal U-\mathcal U(1)$ have multilinear bounds $C^{1+j+l}$ at bidegree $(j,l)$ on every one of those balls. This follows from the analytic operations, convergent inverse series and Cauchy bounds with polarization. If the coefficients $\mathcal U_n$ at positive orders have bounds $a_n(b_0-b)^{-n}$, the order $n$ bound for $\mathcal G$ is majorized by the corresponding coefficient of $C/(1-C(z+\sum_{i\ge1}a_i z^i))$ times $(b_0-b)^{-n}$, reducing $b_0\le1$. To take the angular derivative use the estimate first at $b+(b_0-b)/(n+2)$ and divide by $n+1$ in the recurrence. Cauchy's inequality leaves a fixed multiple of $(b_0-b)^{-1}$ extra. Thus the convergent positive series solving $A=C'C z/(1-C(z+A))$ suffices as majorant. Integration of $\mathcal G$ recovers $X$ with these derivatives. Agreement with the original solution on an inner collar follows by the same width estimate for differences. Indeed on a smaller strip the integral equation gives a Lipschitz factor $C/(b'-b)$ for $b<b'$ at each integration. Iterate $n$ times with equal width spacings from a common unused width to get a bound by a fixed multiple of $(Cn|r-1|/(b'-b))^n/n!$, tending to zero for sufficiently short radial intervals. The smooth inner solution has all required bounds on such widths by the convergence proof.

Finally (2) identifies $q_0$ as the actual $S_r$. Equations (7) imply $Q\mu=0$, $Q\widetilde b_r=0$, and $\partial_r Q\widetilde b_s=0$ by (4). Thus $Q\widetilde b_s$ stays zero from its initial value. The two bulk equations hold on the whole continuation, as required.

