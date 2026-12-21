# A rotational poloidal join cannot have elliptic meridian jets

**CLAIM. Written proof, internally checked.** This handles the purely poloidal case of the [ellipse theorem](ellipse.md), including flat pressure profiles. An ellipse includes the circular case.

Near a rotational joining torus with nonzero meridional velocity, take the meridional flux $s$ as label on the rotational side. Write $x=\rho>0$. The usual rotational equations are
$$
 B=\nabla s\times\nabla\phi+I(s)\nabla\phi,
 \qquad \Delta^* s=s_{xx}+s_{zz}-s_x/x=-x^2p'(s)-I I'.
$$
These follow by divergence, angular momentum conservation and force balance. Smooth extension of the label as a function of the given common flux is harmless. If $I(0)=0$ and all exterior lines close, the exterior winding is $(1,0)$. The return azimuth over one meridian traversal has zero jets at zero. On the rotational side it is $I$ times a smooth nowhere-zero integral, so $I$ has zero jets.

We prove that the formal meridional curves cannot all be ellipses, even if $p'$ also has zero jets. Use Taylor series at the joining value, allowing division by nonzero series. All orders and inequalities for units refer to their leading real coefficients. For instance a nonzero positive unit has the formal square root with positive constant term. Algebraic extensions by square roots used below allow half powers if necessary, with the usual derivative. A series with zero derivative is constant.

## 1. Intersection with the complex axis

Write the formal ellipse as
$$
 x=x_0+r\cos\theta,\qquad z=z_0+u\cos\theta+v\sin\theta,
 \qquad x_0>r>0,\quad v\ne0.
$$
This parametrization follows by a phase choice on any affine image of a circle. Put $D=x_s z_\theta-x_\theta z_s$, a trigonometric polynomial with no real zero on the joining meridian. The inverse coordinate derivatives are $s_x=z_\theta/D$, $s_z=-x_\theta/D$. Multiply the Grad–Shafranov equation by $x D^3$. At the two complex roots of $x=0$ it forces $z_\theta D^2=0$. There $\cos\theta=-x_0/r$ and $\sin\theta$ is nonzero and purely imaginary, so $z_\theta\ne0$. Thus $D=0$ at both roots. Along each such root the total derivative of $z$ with respect to the label is $-D/x_\theta=0$. The two intersections are fixed complex conjugates. Translate vertically and scale both coordinates by constants to make them $z=\pm i$.

On the formal pure poloidal flow the inverse angular velocity is $xD$ up to sign and constant scale. In fact $\dot x=-s_z/x$, $\dot z=s_x/x$. Thus the top degree of the inverse speed is at least two, since $D$ has the two zeros just found. For an ellipse with inverse speed $W$, force balance along a label $s$ gives
$$
 p' W^3=W(X_{\theta\theta}\cdot X_s-X_\theta\cdot X_{\theta s})
     -W_\theta X_\theta\cdot X_s+|X_\theta|^2 W_s .
$$
If the top degree of $W$ is $d\ge2$, the right side has degree at most $d+2<3d$. Hence $p'=0$ formally. We are left with $\Delta^*s=0$.

## 2. A restriction on the conics

The conic can be normalized to
$$
 Q=z^2+a x^2+b xz+c x+1=0,\qquad
 L=a'x+b'z+c',\quad M=a''x+b''z+c'' .
$$
The quadratic part is positive definite, and $c<0$ since there are real points at positive $x$. Implicitly differentiate $Q/x=0$, whose label derivative is $L$. Put $U=2ax+bz+c$, $V=2z+bx$. Multiplying $\Delta^*s=0$ by the denominators and restricting to $Q=0$ gives
$$
 [(2-4a)x-3(bz+c)]L^2-2xL(a'U+b'V)+M(U^2+V^2)=0.          \tag{1}
$$
This is a homogeneous cubic identity on the projective conic after homogenization. It holds by the parametrization, including at the complex points. The line $L$ does not meet the real ellipse. Indeed its value there is nonzero at the join by regularity and implicit differentiation. It therefore cuts the conic in two distinct conjugate points, possibly at infinity.

We show that $b,c$ are affine in a common scalar parameter and either all of $a,b,c$ are affine in it or $a$ is quadratic.

* If $U^2+V^2$ is nonzero at those points, (1) forces $M$ to vanish at both. Thus $M$ is proportional to $L$. Dividing all first derivatives by any nonzero one shows that the ratios are constant, giving the affine case.
* If the conic is a circle as a formal family, $a=1,b=0$ and the same conclusion holds.
* Otherwise, if $U^2+V^2$ vanishes at those points, $L=0$ is one of the two directrices of the noncircular ellipse. To see this, diagonalize in centered Euclidean coordinates $X,Y$ with semiaxes $A>B>0$. Solving $X^2/A^2+Y^2/B^2=1$ and $X^2/A^4+Y^2/B^4=0$ gives the conjugate pairs with $X=\pm A^2/\sqrt{A^2-B^2}$. The diagonalization is algebraic, using an orthonormal eigenbasis of the real symmetric quadratic part. At either directrix the distance formula gives, up to scale,
$$
 Q\ \sim\ (x-r_*)^2+(z-z_*)^2-(\alpha+\beta x+\gamma z)^2
$$
with focus $(r_*,z_*)$ and linear form proportional to $L$. This follows also by expanding $(X\mp\sqrt{A^2-B^2})^2+Y^2-(A\mp X\sqrt{A^2-B^2}/A)^2$. Differentiation at fixed position gives $Q_s=xL$. Thus at the two points the focus derivative is perpendicular to both vectors from the focus, which are linearly independent over the complex numbers. The focus is fixed. The terms at $x=0$ now give $\alpha\gamma=-z_*$ and $r_*^2+z_*^2-\alpha^2=1-\gamma^2$, making $\alpha,\gamma$ constant. In particular
$$
 a=\frac{1-\beta^2}{1-\gamma^2},\qquad
 b=\frac{-2\beta\gamma}{1-\gamma^2},\qquad
 c=\frac{-2r_*-2\alpha\beta}{1-\gamma^2}.                 \tag{2}
$$
Here $1-\gamma^2>0$ since the eccentricity is less than one. Also $r_*>0$ since the focus is inside the ellipse.

## 3. Contradictions

Set $w=c+i b$. Evaluating (1) at $x=0,z=i$ gives
$$
 (w^2-4) w''=3w(w')^2.                                      \tag{3}
$$
If $w$ is nonconstant, write $w=w_0+w_1 t$ for a real nonconstant parameter $t$ as just established. Then $3 w w_1/(w^2-4)=t''/(t')^2$ is real. This is a rational-function identity in $t$, since a nonconstant formal series is transcendental over the constants. The poles $(\pm2-w_0)/w_1$ are distinct. Either they are both real, giving $b=0$, or conjugate, making $w_1$ purely imaginary and $w_0/w_1$ real, contradicting $c<0$.

If $w$ is constant with $w^2\ne4$, we have $L=a'x$, $M=a''x$ and $a'\ne0$. Divide (1) by $x$ and evaluate at $x=0,z=i$. This gives $a''=0$, then (1) requires the linear polynomial $(2-8a)x-5(bz+c)$ to vanish on the ellipse, impossible. The remaining constant case has $b=0,c^2=4$. The $x^2,x^3$ coefficients in (1) after eliminating $z^2$ give
$$
 4(a-1)a''=5(a')^2,\qquad (2-8a)(a')^2+4a(a-1)a''=0 .
$$
They would force $a=2/3$ despite $a'\ne0$.

Finally take $b=0$, $c'\ne0$. Write $a=A c^2+B c+D_0$ using §2. Let $a_c$ and $a_{cc}$ denote ordinary polynomial derivatives. The coefficient of $x$ in (1), with $z^2$ eliminated and (3) used to remove $c''$, gives
$$
 (c^2-4)[2-4a-5c a_c+(c^2-4)a_{cc}]+12(a-1)c^2=0.
$$
Its cubic coefficient is $3B$, hence $B=0$. A nondegenerate quadratic in (2) with $b=0,c'\ne0$ would have $\gamma=0$, $a=1-(c+2r_*)^2/(4\alpha^2)$, with nonzero linear term. Thus $a$ is constant. But then the $x^2$ coefficient of (1) is $4a(a-1)c''=0$, forcing $a=1$ by (3) and positivity. This contradicts the preceding polynomial. The formal ellipse family is impossible in all cases.

Algebra checks are included in [the orbit script](check_ellipse.py), with [output](check_ellipse.txt). This argument concerns a full formal family of meridional ellipses. It does not rule out a single elliptic meridian prescribed as Cauchy data for the usual rotational system.
