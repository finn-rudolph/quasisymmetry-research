# Rational functions of the affine motion and the magnetic period

**CLAIM.** These reductions for [the standing case](metric.md) use the closed pressure filling in an essential way. They apply to the following metric dependence on affine time $k$, for a real constant $a$,
$$
                     H_k=e^{2ak}H(z(k)) .
$$
Here $z=k$ and $H$ is polynomial, or $z=e^{i\omega k}$ with $\omega\ne0$ and $H$ is Laurent polynomial. Its values are invertible at finite $k$, including complex $k$. We use only cases where $A_k$ of [metric (2)](metric.md) is bounded at the polynomial parameter infinity or at both Laurent endpoints $0,\infty$ at generic spatial points. A rank-one limit suffices there. We show that $a\ne0$ is impossible. At $a=0$ we give a test producing two parameter values with the same linewise constant squared speed.

## 1. Scalar rational functions

With $T$ the primitive magnetic period, let $V=T B$ and $I=\overline{V^T G V}$ where the bar denotes magnetic time average on a line. As in [axial-scale §1](axial-scale.md), $I,T$ are analytic flux functions on the regular part. Set
$$
      J(k,x)=\overline{V^T H_k V}=e^{2ak}P(z,x),\qquad
     \mathcal A(k,x)=d_x\log T-A_k,\qquad
                p_1(k,x)=\mathcal A(k,x)(K).
$$
For small real times $J=I\circ\varphi_k$, $\mathcal A=d_x\log(T\circ\varphi_k)$ and $p_1=\partial_k\log(T\circ\varphi_k)=-u\circ\varphi_k$. The time change of the velocity cancels that of the period on multiplying them. Both $\mathcal A,p_1$ are rational in $z$ by [metric (2)](metric.md). In that formula the exponential factor cancels. In particular
$$
         \partial_k\mathcal A=d_x p_1,\qquad
                        J_k\,\mathcal A=p_1\,d_x J .              \tag{1}
$$
In this file a subscript $k$ on $J$ denotes a time derivative. For the second equation use that $I,T$ are both functions of the regular level label. The identities hold rationally after cancelling the exponential factor. Define $L=\partial_k$ acting on rational functions of $z$, thus $L=\partial_z$ or $L=i\omega z\partial_z$.

At generic spatial points $p_1$ is nonconstant in $z$. Otherwise $\mathcal A=d_x\log T-k\,d u$ by (1), impossible for a periodic rational dependence in the Laurent case or boundedness at infinity in the polynomial case unless $u$ is constant. Thus $p_1$ has a pole at some finite parameter (different from zero in the Laurent case). Here and below generic statements involving poles, zeros and multiplicities can be used on open sets. Work with the rational representations over the field of meromorphic spatial germs. After cancellation and square-free factorization, exclude the zeros of the finitely many denominators, leading coefficients, discriminants and nonzero resultants in use. The distinct roots then vary locally analytically with constant multiplicities, by the implicit function theorem. Only local variation on such patches is needed.

At every pole, the following equality holds on the whole magnetic trajectory,
$$
                         V^T H(z) V=P(z,x).                       \tag{2}
$$
Indeed $p_1$ is a first integral at every parameter by analytic continuation of the small-time identity. At the pole, [metric (2)](metric.md) contracted with $K$ therefore gives $D(B^T H(z) B)=0$ all along that line. Average using $T$ constant along it. Further,
$$
                            P(z,x)\ne0
$$
there, by the nonsingular complex conic argument of [affine §1](affine.md).

If such a pole occurs at real time $k_*$ on a line where $g$ never vanishes, then $J_k(k_*,x)\ne0$ at a generic base point. To prove this, the full covector $\mathcal A$ has exactly the pole order of its contraction $p_1$, since $d_x p_1$ can increase the order by at most one, and use (1). Thus its leading coefficient pairs nontrivially with $K$. This holds around the whole line since $\mathcal A$ is transported by the magnetic flow, and $p_1$ constant on it. By [metric (1)](metric.md), $H_{k_*}g$ is proportional to that leading covector everywhere on the line. It is nonzero, so $g^T H_{k_*}K$ has strict sign. But
$$
             \overline{g^T H_{k_*}K}
                   =-\overline{B^T H_{k_*}M B}
                   =-J_k(k_*,x)/(2T^2)
$$
by integrating a time derivative. This proves the assertion. Also, at any pole, $J_k=0$ would force $d_x J=0$ by the pole order comparison in (1), even at a complex parameter.

We will use the observation that
$$
             K I\not\equiv0 \quad\Longrightarrow\quad
                      dI\wedge d(K I)\not\equiv0 .                 \tag{3}
$$
Otherwise $K I$ is constant on every regular level where $dI\ne0$. Indeed $I$ is constant on each torus and its label derivative there is a scalar. On each torus some point has $K$ tangent by [tangent §1](tangent.md). Thus $K I$ would vanish on a band and everywhere by analyticity.

## 2. A nonzero common expansion

Let $a\ne0$. Then $K I\not\equiv0$, since a constant positive $J(k,x)$ cannot be an exponential of this rate times the finite polynomial or periodic factor. If $P$ were independent of time on an open set we would have $K I=2a I$, also impossible. Work near a generic point with $K I\ne0$ and $P$ nonconstant. The rational function
$$
               \psi=\frac{p_1 J}{J_k}=\frac{p_1 P}{2a P+LP}
$$
is locally a function just of $J$ in the joint variables $(k,x)$. Indeed $T$ is locally an analytic function of $I$, and $\psi$ is the logarithmic derivative. Thus $d\psi\wedge dJ=0$ with the differential in all variables, continued analytically after clearing denominators. If $\psi$ is constant, it must be nonzero and $p_1$ has poles at all zeros of $P$. There is such a finite zero at an allowed parameter. For Laurent polynomials use the conjugate symmetry of coefficients. This contradicts (2). Therefore $\psi$ is nonconstant rational in $z$ at a generic point.

Write $U=2aP+LP$. We claim that $d_x P$ vanishes at every root of $U$, with at least the multiplicity in $U$. At roots of $P$ this follows immediately by differentiating a moving multiple root, since the multiplicity in $U$ is one less. Consider a root where $P\ne0$. Suppose there $d_x P\ne0$. Then $J$ is a submersion in the complexified joint variables. The meromorphic function $\psi$ is a meromorphic function of $J$ there, by the wedge identity in coordinates using $J$ as a coordinate. This also follows by restricting to a generic transverse section and using independence of the other coordinates off the poles.

Fix $x$ and take two different local branches of the inverse at the critical value of $J$ in the time variable. In the $z$ coordinate this produces a nonidentity local analytic germ $w=w(z)$ fixing the critical point with $J(w)=J(z)$ and $\psi(w)=\psi(z)$. Use a local power coordinate for the nonconstant function $J$ to obtain this germ. The second identity makes $w$ algebraic over $\mathbb C(z)$. The first is impossible for such a germ. In the polynomial case it reads
$$
              e^{2a(w-z)}=P(z)/P(w).
$$
Take the logarithmic differential on the compact normalization of the algebraic curve of the germ. The exact differential $2a\,d(w-z)$ could only have poles of order at least two, the logarithmic differential only simple poles. Hence $w-z$ has no poles and is constant, zero at the fixed point. In the periodic case the identity is
$$
       (w/z)^{2a/(i\omega)}=P(z)/P(w)
$$
with a local choice of logarithm. Logarithmic differentials have integer residues before multiplication by the nonreal exponent, so $w/z$ has no zeros or poles and is constant, one at the fixed point. These arguments use only the ordinary facts that algebraic functions of one variable are meromorphic on a compact branched cover and a pole of order $m$ differentiates to order $m+1$.

Thus $d_x P=0$ at the moving critical points under consideration. A critical point of multiplicity $h$ has locally constant critical value and the expansion of $J$ from that value starts in order $h+1$. Hence its spatial derivative has order at least $h$. This establishes the claim about all roots.

The time degrees of $d_x P$ lie between the endpoint degrees of $U$, since $2a$ is real nonzero. Therefore $d_x P/U$ is independent of $z$. At time zero and after one time derivative this gives $dI\wedge d(KI)=0$ on an open set, contradicting (3). This excludes the common expansion.

## 3. Two poles at zero common expansion

Take $a=0$, assume $K I\not\equiv0$, and suppose either of the following.

* $P$ is a Laurent polynomial with highest and lowest powers $\pm d$ generically, $d>0$.
* $P$ is quadratic in the real parameter with positive leading coefficient on every regular line.

Then, at a generic spatial point where one pole of $p_1$ has $J_k\ne0$, there are **two distinct poles with the same value of $P$**. We include the argument to account for the possibility of a many-valued dependence of the period on the moment when extended to complex parameters.

Use $\psi=p_1/J_k$, a rational function of $z$ which is locally a function of $P=J$ at a regular real time as above. Consider the pair of rational functions $(P,\psi)$ of the parameter at a fixed generic base point $x_0$. First suppose it is generically one-to-one. Then there is a rational inverse $z=R(P,\psi)$. For example, take the polynomial greatest common divisor in an unknown $w$ of the two cleared equations $P(w)=P(z)$ and $\psi(w)=\psi(z)$ over the field generated by $P(z),\psi(z)$. A generic singleton fiber is simple by nonconstancy of $P$, so the monic divisor is linear.

For nearby $x$ define $\rho_x(z)=R(P(z,x),\psi(z,x))$. Then
$$
                         P(z,x)=P(\rho_x(z),x_0) .
$$
This follows first on a small real interval by the same local dependence $\psi=\psi(P)$, using a local inverse of the reference $P$, and then rationally. The degrees of $P$ are the same at generic nearby points, so $\rho_x$ is a Möbius map. It is close to the identity, as seen at three ordinary points.

In the Laurent case it preserves the poles $0,\infty$ separately and hence is $z\mapsto c_x z$ with $|c_x|=1$ by conjugate symmetry. The dependence on $x$ is locally just a shift in $k$. This makes $dI\wedge d(KI)=0$, contrary to (3). In the quadratic case $\rho_x$ is affine and preserves the critical value of the quadratic. Therefore the minimum
$$
                       I-\frac{(K I)^2}{2 K^2 I}
$$
is constant on an open set and everywhere by positivity of $K^2 I$. Tangency of $K$ at some point of each torus would make $I$ constant, again a contradiction. This also shows that in this quadratic case $d_x J$ is nonzero at the minimum at a generic point. Thus a pole cannot be at the critical point there, by (1).

The remaining possibility is a generic fiber of size at least two for $(P,\psi)$. Let $z_*$ be a pole with $J_k\ne0$. Take generic $z$ tending to $z_*$ and other preimages $w$ of the same pair. A subsequence tends to $w_*\ne z_*$ by local injectivity of $P$ at $z_*$. We have $P(w_*)=P(z_*)$ finite, hence $w_*$ is also at an allowed finite parameter. Near $z_*$, $\psi$ is meromorphic in $P$ with a pole of order at least one. The very same meromorphic expression in $P$ holds near $w_*$ by the accumulating equalities and the identity theorem. Even if $P-P(w_*)$ vanishes there with multiplicity $h$, $p_1=\psi J_k$ has a pole of order at least $h-(h-1)=1$. This proves the two-pole assertion.
