# A moving pole test for rational normal data

**Referee's proposal, CLAIM, for a fresh check.** This is additional to X145 and plays no role in the verdicts. It addresses [result.md](../result.md) 36, in the coordinates suggested by [X72 §7](../../X72/lane/result.md#L380). The new argument concerns two lines on **one** torus. [C7](../../C7/harmonic_morphism_class.md) compares open sets of lines.

## Statement

Let $h,g$ be complex rational functions holomorphic on a circular annulus. Suppose on an open neighborhood of a smooth compact connected embedded invariant torus there is a global nonzero simple root $z$ taking values in this annulus with
\[
 N(h(z))\cdot X=g(z),\qquad N(H)=(1-H^2,i(1+H^2),2H),
 \qquad \mathbf B=\nabla\arg z.
\]
Put $F=|\mathbf B|^2$, $G=\mathbf B F$. I claim $d_S F\wedge d_S G=0$ on that torus forces an ordinary azimuthal vacuum up to rigid motion and sign. For nonconstant $h$ the only possibility is $h$ a rotation of the sphere applied to $c z$, $c\ne0$, and $g=N(h)\cdot X_*$ for a real constant point $X_*$. This includes finite Laurent data in the potential coordinate. It does not require that $h$ have an inverse. In the general holomorphic-potential setting this applies when the normal and right side in the exponential of the normalized complex potential are single-valued rational data as above.

## 1. Real line labels and a differential identity

Write $w=\log z=u+it$, $\rho=e^u$, $L=1+|h|^2$. A dot on a holomorphic function denotes the derivative in $w$. With
\[
 D=\dot g-\dot h\,N'(h)\cdot X,\qquad \nabla w=N(h)/D ,
\]
nullity and $N\cdot N'=0$ give $\Delta w=0$ locally. The gradients of $u,t$ are orthogonal with squared length $F=L^2/|D|^2>0$. The fibre over $z$ is
\[
 X=X_0+\xi n,\qquad X_0=\Re(g\overline{N(h)})/L^2,\qquad
 n=(2\Re h,2\Im h,|h|^2-1)/L .
\]
In potential time, $Y=\mathbf B/F$ satisfies $Yu=0$, $Yt=1$, $Y\cdot n=0$. Thus $\xi_t=-\kappa_t$ on a line, with the primitive fixed at $\kappa(u,0)=0$ and
\[
 \kappa_t=n\cdot X_{0,t}=-X_0\cdot n_t
 =i(g\overline{\dot h}-\bar g\dot h)/L^2 .
\]
On the torus boundedness forces zero drift for every attained $u$. Each line closes in one turn by reconstruction. As in [vacuum.md](../vacuum.md) 49–51 the $t=0$ section embeds as a circle in $(u,\beta)$ with $\beta=\xi+\kappa$. Write $[a,b]$ for the nontrivial $u$ range. Every $a<u<b$ has at least two distinct labels. The coefficients of the quadratic $H(u,\beta,t)=1/F$ from $|D|^2/L^2$ extend analytically in real $u$ across this closed interval, even for labels away from the torus. This follows by integration of the drift over finite $t$, with no division by $D$. On $[a,b]$ the coefficients are periodic in $t$. By [surface.md](../surface.md) §3, either $H$ is constant in time on each line, or all the profiles on this torus are translates of one nonconstant profile.

If $h$ is constant, $H=|\dot g|^2/L^2$ is independent of $\beta$. Its time average is a sum of positive multiples of $e^{2ku}$, $k\ne0$, by the Laurent expansion of $\dot g$. The sum is nonempty by simplicity, hence strictly convex. This excludes the nonconstant translation case. Time constancy makes $\log|\dot g|$ harmonic and radial on the open band, so affine in $u$. Then $\dot g$ is a constant multiple of $\exp(k w)$ by constant modulus after removing this exponential, with integral $k$ by periodicity and $k\ne0$ since $g$ is periodic. Thus $g=g_0+c z^k$. This is an azimuthal field scaled by $1/k$ up to rotation because $\Re N,\Im N$ are orthogonal of equal length. A global $z$ on a complete physical circle requires $|k|=1$.

From here let $h$ be nonconstant. On subintervals avoiding zeros of $\dot h$ on the time circle, put
\[
 E=\dot g/\dot h-2\bar h g/L,\qquad B=\Re E/2-\kappa,\qquad C=\Im E/2,\qquad A=4|\dot h|^2/L^2.
\]
Here $B$ is scalar. Since $N'\cdot X=2\bar h g/L-2\xi$ we have
\[
 H=A\big[(\beta+B)^2+C^2\big],\qquad
 \boxed{B_t=-C_u}.                                                     \tag{1}
\]
Indeed $E_{\bar w}=-2g\overline{\dot h}/L^2$, whose imaginary part is $\kappa_t$. In $(u,t)$ this is $(\partial_u\Im E+\partial_t\Re E)/2$. The derivative identity in (1) is independent of the primitive. These local calculations are checked in [rational.py](rational.py).

## 2. A pole whose modulus varies

Use $y=e^{it}$. In complexified time, continue $h$ as $h(\rho y)$ and $\bar h$ as $h^*(\rho/y)$ where star conjugates coefficients, and similarly for $g$. For fixed $\rho$, $A,C,\kappa_t$ and $\Re E$ continued this way are rational in $y$. Thus $H$ continues along paths in $\mathbb C^*$ avoiding a finite set, with possible monodromy from the primitive. For the translation alternative take one reference profile at a radius avoiding critical values of the time parametrization of $h$. Every translate can have singularities only at a rotation of this same finite set. In particular their possible nonzero finite **moduli** belong to a single finite set. In the linewise constant alternative that set can be empty.

Write $h=P/Q$ in coprime polynomials, $W=P'Q-PQ'$ with ordinary polynomial derivatives. Set
\[
 R(\rho,y)=P(\rho y)P^*(\rho/y)+Q(\rho y)Q^*(\rho/y),\qquad
 A=4\rho^2 W(\rho y)W^*(\rho/y)/R^2.                                   \tag{2}
\]
Suppose $R$ depends on $y$ and let $m>0$ be its largest exponent as a Laurent polynomial over $\mathbb C(\rho)$. The smallest is $-m$. For every $\rho>0$, $R$ is strictly positive on $|y|=1$ by coprimality. Hence $y^m R$ has exactly $m$ roots in the disk counting multiplicity, allowing zero, by the argument principle. Their product is real analytic in $\rho$ throughout the positive ray. Indeed their power sums come from integrating $y^j\partial_y\log(y^m R)$ along the fixed circle, and Newton identities give the product. This argument allows collisions and degree drops. The product tends to zero at $\rho=0$ since $y^m R$ tends to a positive constant times $y^m$. It is nonzero generically since the coefficient of $y^{-m}$ in $R$ is not identically zero.

The squared modulus of the product cannot be constant on any open interval. Outside finitely many radii the distinct nonzero roots can be followed locally analytically with fixed multiplicities, by using the square-free part over $\mathbb C(\rho)$. Thus on some open subinterval inside $(a,b)$, one root $y_*(u)$ has varying modulus. We may shrink so it avoids the finite set of possible singular moduli above. Also avoid critical points of $h$ and poles of $h,g$ at $\rho y_*,\rho/y_*$ (using starred data for the latter), and zeros of $\dot h$ on the real time circles. These remove at most finitely many radii. For example if $\rho y_*=z_0\ne0$ is prescribed then $P(z_0)P^*(Z)+Q(z_0)Q^*(Z)$ is a nonzero polynomial in $Z$ since $h$ is nonconstant and $P,Q$ have no common zero. Here $Z=\rho^2/z_0$. The other argument works the same way. We now have a pole of $A$ of order at least two at $y_*(u)$ throughout the subinterval.

## 3. Cancellation on both lines forces constant separation

Fix $u$ in this subinterval. Take any two labels $\beta_\pm=M\pm\Delta$ there with $\Delta>0$. Both $H_\pm$ continue holomorphically to the pole along a common path. More precisely, start on the unit circle and avoid the finitely many rational singularities and both rotated reference singular sets en route, approaching $y_*$ in a slit disk. The equality of the analytic germs to the two translates (or constants) continues along this path and gives two regular germs at its end. The branch of $\kappa$ used in (1) is common to the two labels on that path. With $\delta=y-y_*$, subtraction and addition give
\[
 B+M=\frac{H_+-H_-}{4\Delta A}=O(\delta^2),\qquad
 C^2+\Delta^2=\frac{H_++H_-}{2A}-(B+M)^2=O(\delta^2).                   \tag{3}
\]
In particular $C$ is regular and nonzero at $y_*$, with $C_t=0$ there. Also $B_t=0$ there, so $C_u=0$ by (1), taking $u$ derivatives at fixed $y$. No derivative of a phase shift was taken. The $C$ singularity is jointly removable along the root arc. Indeed the denominator has constant order there and numerator Taylor coefficients below that order vanish for every $u$ in the interval. Thus $C(u,y_*(u))$ is constant by the chain rule, since $\partial_t=iy\partial_y$ and $y_*\ne0$. By (3) **every such pair has the same positive separation** $2\Delta$. In particular there are only two labels there.

Here is why even local constant separation is impossible. In the common-profile case use the polynomial in $\beta$ obtained by subtracting the fixed mean from the time average of $H$. In the constant-on-each-line case choose two fixed real times $t_1,t_2$ and take $H(t_1)-H(t_2)$. Choose them so $A(t_1)\ne A(t_2)$ at one point of the subinterval, possible since $A$ there has a complex pole. Either way we have
\[
 a_2(u)\beta^2+a_1(u)\beta+a_0(u)=0
\]
on the whole label circle, with analytic coefficients across $[a,b]$ and $a_2$ not identically zero. On the subinterval off isolated zeros the discriminant is $4\Delta^2 a_2^2$. This identity extends across $[a,b]$. Near the minimum $a$ and to its right take $a_2\ne0$ after shortening the interval. Both graphs $-a_1/(2a_2)\pm\Delta$ occur since there are at least two labels. Boundedness removes any pole of the ratio at $a$. The two analytic graphs have finite slopes there. By compactness their endpoints belong to the embedded label circle, which would then have a tangent with nonzero $du$ at a minimum of $u$. This is impossible. The argument also excludes an attempted vertical joining arc at an exceptional radius.

## 4. Reduction when there is no moving pole

Thus $R$ must be independent of $y$. If $v_j$ is the vector of coefficients of $z^j$ in $(P,Q)$ then $\langle v_j,v_k\rangle=0$ for $j\ne k$, by comparing the distinct monomials $\rho^{j+k} y^{j-k}$. Only two vectors can be nonzero. One is $v_0$ by coprimality, the other $v_d$ for $d\ge1$ by nonconstancy. If $\alpha=h(0)$ is finite, $\tilde h=(h-\alpha)/(1+\bar\alpha h)=c z^d$ by this orthogonality. For $\alpha=\infty$ take $\tilde h=-1/h=c z^d$.

These changes are physical rotations up to a nonzero scalar multiplier of the equation. In the finite case define $O$ by
\[
 O N(q)=\frac{(1-\bar\alpha q)^2}{1+|\alpha|^2}
           N\!\left(\frac{\alpha+q}{1-\bar\alpha q}\right).
\]
It exists since the components of $N$ span the quadratics of degree at most two. It preserves both bilinear and Hermitian products by $N(q)\cdot N(r)=-2(q-r)^2$ and $\overline{N(q)}\cdot N(r)=2(1+\bar q r)^2$. Hence it is real orthogonal, and has positive determinant by continuity from $\alpha=0$. In the infinite case $q^2N(-1/q)=\operatorname{diag}(-1,1,-1)N(q)$. The multipliers are holomorphic and nonzero on the annulus because $h$ is finite there and $\tilde h=c z^d$ with $c\ne0$. Rotate $X$, multiply $g$ by the same scalar as $N(h)$ and rescale the root by a fixed $d$-th root of $c$. The equation now has normal $N(z^d)$ in the new variable. Simplicity and the field are preserved. [X145 §6](../vacuum.md#6-extension-to-a-finite-covering-of-the-root-angle) leaves only $d=1$ and a translated centre. Undoing the transformation gives the asserted form of $g$.

For a small test take $h=1+z$. Then $yR=\rho y^2+(2+\rho^2)y+\rho$, with discriminant $4+\rho^4$. The inside pole moves even though this normal is a Möbius map. [rational.py](rational.py) checks the local identities and this denominator. The continuation argument and classification still need review. A fresh referee should check in particular the finite singular sets for translated germs, joint removability in §3 and the passage through exceptional radial values. Arbitrary annular $h,g$ could have natural boundaries before a moving pole is reached. The proof gives no conclusion for that case.
