# Finite order of the angular polynomial on a closed meridian

**CLAIM.** This completes the angular polynomial lemma of [continuation.md §4](continuation.md#4-high-modes-and-finite-order), with the coefficient computed in [determinant.md §§2–4](determinant.md#2-leading-terms-in-a-formal-parameter). All derivatives here are taken in the joining jets, where the rotational reference agrees with the actual solution to all orders. The calculation will show that some flux coefficient of order at most ten of $a_{21}$ is not identically zero on the meridian. At an individual point it may be necessary to take additional tangential derivatives.

## 1. The analytic data needed on a single meridian

Use the notation of [the meridional equations](continuation.md#2-meridional-equations). In particular $T$ is the unit plane tangent, $N=T\times E$, $X=\ell N$ differentiates with $X\psi=1$, and $k$ is signed. Write $\xi=\psi-\psi_0$, $s_\rho=T\rho$, $n_\rho=N\rho$. At every Taylor order at the join
$$
 \begin{gathered}
 g=T\log b=-q-t,\qquad N\log b=k-\Pi,\qquad
 \Pi=\left(\mathcal P'+\frac{AA'}{\rho^2}\right)\frac{\rho}{b},\\
 Nk=Tq+k^2+q^2,\qquad [N,T]=kT+qN .                               \tag{22}
 \end{gathered}
$$
For the force identity take the $N$ component of $\nabla_B B=\nabla(p+|B|^2/2)$ for $B=bT+(A/\rho)E$. The equal centrifugal terms $-A^2 z/\rho^2$ cancel. The curvature formula follows by applying the bracket to the angle of the plane tangent. Also
$$
 T n_\rho=-k s_\rho,\quad T s_\rho=k n_\rho,\qquad N n_\rho=-q s_\rho .
$$

By [S6's magnetic-time lemma](../../rounds/R22/strategy/strategy.tex#L622), [Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129), the closed joining trajectories and their velocities are analytic in magnetic time even though the profiles are smooth. Here they are the meridians, with nonvanishing speed, so the joining curve, $T,N,b,k$ are analytic in arclength. Its $k$ is not identically zero, and $b$ is nonconstant by the angular hypothesis and rotational invariance. All finite flux jets of the coefficients used in the determinant are analytic **along the join**. Indeed $X\rho=\ell n_\rho$, $X T$ as a plane vector derivative equals $\ell qN$, and (22) gives $Xb,Xk$. Replace $q$ by $-T\log b-t$ and use $[X,T]=\ell kT$ recursively. Derivatives of profiles at $\psi_0$ are constants. This gives the assertion by induction, including for (16) of the determinant calculation, whose construction has no division by $k$.

In expansions below we can therefore use analytic tangential coefficients, or their meromorphic ratios where $k$ occurs in a denominator. A relation of such ratios on any open arc extends meromorphically around the meridian by clearing denominators. All finite radial expansions retain their indicated orders under $T$.

## 2. First factor. Shear and magnetic pitch

We show that $m,\widehat S$ in [equation (18)](determinant.md#3-the-first-factor) cannot both vanish through flux order two along the entire joining meridian. Suppose they did. Then
$$
 m=I'A'+(XI'-\ell k I')A,\qquad I'=1/(b\rho^2)>0
$$
forces $A=O(\xi^4)$ by $A(\psi_0)=0$. Hence $\eta=O(\xi^8)$ and
$$
 S=q-t=-T\log(b\rho^2)=O(\xi^3).
$$
Integrating over meridians of bounded length, or taking flux jets using $[X,T]=\ell kT$, gives a smooth flux function $C>0$ with $b\rho^2=C(\psi)+O(\xi^3)$. One can take the value along a fixed transverse curve. By smoothness this is a Taylor statement, so one transverse derivative costs at most one order.

On any arc with $s_\rho\ne0$ use $(\psi,\rho)$ as plane coordinates. Such an arc exists on the closed curve. By (22),
$$
 \rho k+2 n_\rho=C'+\mathcal P'\rho^4/C+O(\xi^2),\qquad
 k=-\partial_\rho n_\rho .
$$
Indeed $N\log(b\rho^2)=C'/\rho+O(\xi^2)$. Solving the first-order equation in $\rho$ for the first two Taylor coefficients gives
$$
 n_\rho=a_0(\psi)+a_2(\psi)\rho^2+a_4(\psi)\rho^4+O(\xi^2).
$$
On the other hand $N n_\rho=-q s_\rho$, $q=t+O(\xi^3)$ and $N\psi=b\rho$ imply
$$
 C\,\partial_\psi n_\rho=n_\rho^2-1-\rho n_\rho\partial_\rho n_\rho+O(\xi^3).
$$
At $\xi=0$ the left is a polynomial of degree at most four. The coefficient of $\rho^8$ on the right is $-3a_4(\psi_0)^2$. Hence $a_4(\psi_0)=0$ and $k$ is a constant multiple of $\rho$ on the arc, thus on the whole meridian by analyticity. This is impossible. The integral of $kN$ in arclength is zero by closure of the tangent, while the integral of $\rho N$ has radial plane component equal up to sign to the nonzero area enclosed by the simple meridian, by the planar divergence theorem. The zero multiple would give a straight curve.

Thus on a dense open set of the meridian where $k\ne0$ one of $m,\widehat S$ has order at most two in flux. By the four-row cyclicity in [§3 of the calculation](determinant.md#3-the-first-factor), the first determinant has flux order at most eight there.

## 3. Second factor. A periodic ratio and inflections

Use $\dot{}=T/I'$ along the meridian, so $I$ increases by a positive period. On $k\ne0$ the ratio from [equation (19)](determinant.md#4-the-second-factor) is
$$
 F_*=\frac{\rho(g-\eta t)}{(1+\eta)(k-\eta z)}
     =\frac{\rho g}{k}+O(\xi^2).
$$
Let $F_0=F_*|_{\psi_0}$ and $F_1=XF_*|_{\psi_0}$, both periodic meromorphic functions of arclength. We first show:

**If $F_0$ is constant, then $F_1$ is nonconstant.** Suppose $F_0=C_0$, $F_1=C_1$ are constants. Here $C_0\ne0$, since otherwise $g=0$ everywhere on the join contrary to varying strength. Put $D_0=C_0/\rho$. On the join
$$
 g=D_0 k,\qquad
 Ng=D_0 Nk-D_0 z k+b C_1 k.                                      \tag{23}
$$
These identities first hold where $k\ne0$ by differentiating the ratio, and then everywhere by continuity. From (22), at $A=0$,
$$
 \begin{aligned}
 Ng&=T(k-\Pi)+k g+q(k-\Pi)=Tk-tk+2g\Pi,\\
 Nk&=-D_0 Tk+D_0 t k-kz+t^2+k^2+(D_0 k+t)^2 .
 \end{aligned}
$$
Here $T\Pi=(t-g)\Pi$ and $Tt=kz-t^2$. Inserting in (23) gives
$$
 (1+D_0^2)Tk=
 \left((1+3D_0^2)t-2D_0 z+b C_1-2D_0\Pi\right)k
 +D_0(1+D_0^2)k^2+2D_0 t^2 .                                     \tag{24}
$$
Every zero of $k$ with $t\ne0$ is a simple crossing of the same sign. A simultaneous zero $k=t=0$ is impossible. Equations (24) and $Tt=k z-t^2$ form a smooth ODE for $(k,t)$, taking the other known coefficient functions of arclength as given, for which the zero pair is a solution. Uniqueness would give a straight curve. A periodic function cannot have all its zeros simple crossings of the same sign, so $k$ has no zero. Then $g=C_0 k/\rho$ has strict fixed sign, impossible for the derivative of the periodic $\log b$. This proves the assertion, including for meridians with inflections.

For $\mathcal G$ in (20) take the first of the following cases that applies:
$$
 \begin{array}{lll}
 F_0\text{ nonconstant}:& j=0,& G=\dot F_0,\\
 F_0\text{ constant}:& j=1,& G=\dot F_1+A'(\psi_0)^2 F_0^2 .
 \end{array}
$$
Then $\mathcal G=\xi^j G+O(\xi^{j+1})$ on arcs with $k\ne0$. In the second line use $m|_{\psi_0}=A'(\psi_0)I'$ and $[X,T]F_*=\ell k T F_*$, zero at this order on the join. In both cases $G$ is a **nonconstant periodic meromorphic** function of $I$. A constant derivative of a periodic meromorphic function would preclude poles and force the derivative to vanish.

Finally $3(\dot G)^2-2G\ddot G$ cannot vanish identically. On a real interval where $G$ is finite and nonzero the vanishing would make $|G|^{-1/2}$ affine in $I$. Hence $G$ would be constant or a constant times the inverse square of a nonconstant affine function. Meromorphic continuation on the real cover and periodicity exclude the latter and nonconstancy excludes the former. By (21) the second determinant therefore has flux order at most two on a dense open set.

## 4. From the two open sets to every point

Intersect the two dense open sets. At such points $\beta=k\ne0$ on the join and the degree-21 coefficient from [§2 of the calculation](determinant.md#2-leading-terms-in-a-formal-parameter) has flux order at most ten. In particular for some $a\le10$ the restriction of $X^a a_{21}$ to the joining curve is not identically zero. This restriction is analytic on the entire connected meridian by §1. At every point some finite tangential derivative of it is nonzero. Thus the smooth coefficient $a_{21}$ has a nonzero finite-order derivative at every joining point, which is exactly what [the high-mode estimate](continuation.md#4-high-modes-and-finite-order) uses.
