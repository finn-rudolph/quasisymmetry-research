# The compact nonaffine case in vacuum

**CLAIM. Completion of [Theorem P](projective.md).** Use §5 there, so $g_s=e^{sT}$ is bounded on the full real line, $c\ne0$, the values of $(B,x\times B)$ span six-space on every patch, and
$$
      \varphi_s^*B=P_s^4 B,\qquad d_x\alpha_s=0 .
$$
Here the first identity is local in time, and the second applies also on the closure of the group by polynomiality in the matrix entries. We will derive a contradiction. The arguments here require only vacuum and bounded recurrence on the filling, in addition to those reductions.

## 1. Restricting to a moving plane

Write $g_s(x,1)=(Z,P)$ as column vectors, $A=d_x Z$, $p_s$ the last row of $g_s$ and $n_s$ its spatial part, so $d_x P=n_s$. Use $q=Z\cdot Z$ with bilinear pairing, also at complex arguments. With $d=d_x$ and covectors identified with vectors, we have
$$
 \alpha=P^2 A^T A B-P[(A^T Z)BP+(Z\cdot BZ)dP]+q (BP)dP .
$$
Consequently at $P=0$,
$$
            0=d\alpha=(q\,d(BP)+\tfrac32(BP)dq)\wedge dP.              \tag{1}
$$
In particular $(BP)^2 q^3$ has zero derivative in every direction along this plane. We have used no division by $q$.

Suppose first that the closure contains a pencil of last rows
$$
             p(s)=p_0\cos s+p_*\sin s,\qquad p_0=(0,0,0,1)
$$
with $p_*$ having nonzero spatial part $n_*$. At each real $x$ choose $s$ smoothly locally with $P=0$. Then $\sin s\ne0$ and $q>0$ by invertibility. From (1) the spatial derivatives of $v=n_*\cdot B$ tangent to the constant planes of $n_*$ are smooth multiples of $v$ (differentiate at fixed $s$). The remaining component of $B$ perpendicular to these planes is itself proportional to $v$. Hence $Bv=a(x)v$ with smooth local coefficients. Thus $v$ has constant strict sign on any line on which it is nonzero. This is impossible by recurrence since $v$ is the line derivative of $n_*\cdot x$. This contradicts full span.

This covers a last-row span of dimension two. Indeed the action on that span is a nontrivial continuous bounded one-parameter subgroup, a rotation in suitable real coordinates after rescaling time. Dimension one is impossible as $c\ne0$. It also covers nonperiodic $g_s$. In this case after a fixed real conjugacy there are two rotation blocks with incommensurable frequencies, and the closure contains simultaneous equal rotations in both. The corresponding complex structure squares to minus identity, so the real row $p_0$ and its image are independent.

## 2. The roots in the periodic case

It remains to consider a periodic group with last-row span of dimension $d_*\ge3$. Rescale $s$ so the period is $2\pi$, also rescaling the generator. Write $z=e^{is}$. Use $g(z),p(z),n(z),P(z,x),Z(z,x),q(z,x)$ for the Laurent expressions. We have $g(zw)=g(z)g(w)$ and $g(1)=I$. Write $E$ for the real span of the spatial parts of the rows for real time. Its dimension is $d_*-1$ because the row span contains $p_0$. We use its complexification below.

For generic complex $x$, $P(z,x)$ has both outer terms of degrees $-m,m$ for some $m>0$ and $2m$ distinct roots in $\mathbb C^*$. Indeed its coefficients at opposite exponents are conjugate as functions on real space. The row is primitive by homogeneous invertibility. Its affine-linear expression in $x$ is irreducible in the Laurent polynomial ring with $x$ adjoined. It stays irreducible on inverting spatial polynomials, as it is not associated to a spatial polynomial by evaluation at $z=1$ and variation of the last row. Thus its nonzero roots are generically simple in characteristic zero.

At these roots the normals $n(z_i)$ span $E$ over the complex numbers. In fact any column annihilated by all $p(z_i)$ gives a Laurent polynomial with the same degree bounds vanishing at all the roots, hence a multiple of $P(z,x)$ by a scalar. This says the root rows span a subspace of codimension one in the last-row span. They annihilate $(x,1)$, so spatial projection on their span is injective.

For fixed $z$ with $P(z,x)=0$ possible, $Z$ on that plane ranges over the affine plane of $u$ for which the last coordinate of $g(z)^{-1}(u,0)$ is one. On this plane $q=0$ is smooth. A null $u$ orthogonal to the plane directions would have to be proportional to its normal, contradicting the plane equation evaluated on $u$. In particular generic $x$ has $q(z_i,x)\ne0$ at all roots, since imposing also $q=0$ on the three-dimensional incidence $P=0$ gives dimension two. Equivalently use the resultant as in [P §2](projective.md).

Take such a generic real point in our domain and a small holomorphic neighborhood with simple root branches $z_i(x)$. On each branch
$$
        (n(z_i)\cdot B)^2 q(z_i,x)^3=a_i^2                             \tag{2}
$$
for a **constant** $a_i$. To see this, at fixed $z_i$ use (1), which holds for all Laurent parameters by continuation. For a transverse derivative, take $w=e^{is}$ close to one and move by $x\mapsto \varphi_s x$, changing the parameter to $z_i/w$. This indeed moves along the same root branch since
$$
  P(z_i/w,\varphi_s x)=P(z_i,x)/P(w,x).
$$
Differentiating in $x$ at fixed $z_i$ on the plane, using the pullback of $B$, gives
$$
   (BP)(z_i/w,\varphi_s x)=P(w,x)^3(BP)(z_i,x).
$$
Also $q$ changes by the factor $P(w,x)^{-2}$. The change in $z_i$ is nonzero to first order, which together with the fixed-plane derivatives proves (2). All these steps use only local real-time identities extended to the holomorphic patch.

Since the velocity values span three-space and the normals span $E$, some $a_i\ne0$. Choose such a root, called $z_1$. Each component of the orthogonal projection $B_E$ onto $E$ is determined by the equations
$$
                   n(z_i)\cdot B_E = a_i q(z_i,x)^{-3/2},                \tag{3}
$$
choosing the signs locally. It is an algebraic germ in $x$ and is harmonic by the vacuum equations.

## 3. Continuing just the algebraic germ

We need information at a generic incidence point with $q=0$. We first check that all parameter roots are still simple and both outer coefficients of $P$ are nonzero there. In projective coordinates such points are
$$
        (x,1)\ \sim\ g(z)^{-1}(u,0),\qquad u\cdot u=0,\quad u\ne0 .
$$
For generic $z$ and isotropic direction $[u]$ this is finite by the nonzero spatial part of the last row of the generic inverse. By the group law the polynomial of roots is proportional to $n(w/z)\cdot u$ as a Laurent polynomial in $w$. The extreme vector coefficients of $n$ are nonzero since the corresponding nonzero-frequency coefficients of $p$ are eigenrows of the generator, and $p_0$ is not an eigenrow. Thus generic $u$ avoids cancellation.

A multiple root of $n(w)\cdot u$ requires
$$
               n(w)\cdot u=(w\partial_w n(w))\cdot u=0.
$$
The squared bilinear norm of the cross product of those two row vectors is not identically zero. On the unit circle the rows $n$ and $i w\partial_w n$ are real and independent at some time since the real span has dimension at least two and the curve is analytic. Hence only finitely many $w$ have null cross product. At each of these at least one of the vectors is nonzero, since whenever $n(w)=0$ the last row is a nonzero multiple of $p_0$ and its time derivative has spatial part a nonzero multiple of $c$. Each such $w$ excludes only finitely many isotropic directions. This proves the check.

Here is why we can follow **the chosen nonzero branch** to a generic point of this latter incidence. Over the Zariski open set in $x$ where both outer coefficients are nonzero, all roots are simple and all their $q$ values are nonzero, the incidence $\{(x,z):P(z,x)=0\}$ is path connected. Indeed before these exclusions it is an affine plane bundle over the $z$ for which $n(z)\ne0$. Over the charts where a given component of $n$ is nonzero, solve the plane equation for the corresponding spatial coordinate. The open part in each such chart is a nonempty Zariski open subset of complex three-space, connected by paths on complex lines avoiding finitely many points. Nonempty charts overlap on open subsets. Thus the distinguished root can be followed to the punctured neighborhood of any generic incidence point just described. All other roots and the required square roots in (3) can be followed along the same path. The reconstructed projection continues holomorphically using any full-rank minor available, since consistency of all equations and harmonicity persist by analytic continuation. We are continuing only algebraic expressions determined on the original patch. This imposes no continuation hypothesis on the physical solid or its field.

At a generic such target use $D(x)=q(z_1(x),x)$ as defining function. Its differential is nonzero even on the fixed-parameter plane, by §2. Every other $q(z_i(x),x)$ either is nonzero there or has the same local zero hypersurface and vanishes to first order. In fact the roots are holomorphic locally, each zero locus is smooth by the same plane argument, and we omit the proper intersections of different local hypersurfaces. In a slit neighborhood (3) now gives
$$
                      B_E=D^{-3/2} U+V
$$
with $U,V$ holomorphic across the target and $U$ nonzero there by the equation for $z_1$. The leading term of the Laplacian, after multiplication by $D^{7/2}$ and restriction to the target, is $\tfrac{15}{4} U\,(\nabla D\cdot\nabla D)$. Harmonicity therefore forces
$$
                         \nabla D\cdot\nabla D=0 .                       \tag{4}
$$
This is a condition on the surface swept out by the inverse images of the isotropic conic at infinity.

## 4. A fixed center

For generic $z,u$ as above the tangent hyperplane of this surface in homogeneous coordinates has row
$$
          (u^T,h(u))g(z),\qquad h(u)=-\frac{u\cdot M u}{c\cdot u}.
$$
Indeed it annihilates all conic tangents and the parameter tangent, the latter obtained from $T(u,0)$ up to sign and reparametrization. The latter is transverse to the infinity plane at $c\cdot u\ne0$. By (4) the spatial part of this row is null, an identity in $z$ and on the isotropic conic. Multiply the row by $c\cdot u$. At either isotropic direction with $c\cdot u=0$, a nonzero numerator would then give a multiple of the last row $p(z)$ with identically null spatial part. This is impossible for real times and $c\ne0$.

Thus $h(u)=-a_*\cdot u$ for a fixed real $a_*$. In axes with $c$ along the third axis, $u\cdot M u$ vanishes at $(1,\pm i,0)$, so subtracting a scalar multiple of $u\cdot u$ leaves $(c\cdot u)(a_*\cdot u)$. Write
$$
              (v^T,k)=(u^T,-a_*\cdot u)g(z).
$$
Differentiating $v\cdot v=0$ in group time gives $v\cdot M v+(c\cdot v)k=0$. Hence $k=-a_*\cdot v$ first generically and then identically. These initial rows span the annihilator of $(a_*,1)$, which is consequently invariant. The group fixes that projective point.

Shift the origin to $a_*$. The upper linear block of the generator becomes $M-a_* c^T$, skew plus a scalar by the quadratic identity just proved. The upper right block is zero. Its bottom right entry is a real eigenvalue, hence zero by boundedness. Trace zero then removes the scalar. In the new coordinates $X$ the group has form
$$
                   (X,1)\longmapsto (O_s X,1+n_s\cdot X)
$$
with $O_s$ orthogonal. Since $n_s$ is the integral from zero to $s$ of $c^T O_t$, boundedness and $c\ne0$ imply a nontrivial rotation with $c$ in the rotating plane. This plane is exactly $E$.

## 5. The remaining vacuum projection

Use horizontal coordinates $X_h$ in $E$ and one axial coordinate. At a root the translated numerator $Z$ is unchanged by the target translation since $P=0$, so $q=|X|^2$. The parameters of the roots depend only on $X_h$ and their normals still span $E$. Thus on a real open patch away from the center, (3) gives
$$
                    B_h=\frac{v(X_h)}{|X|^3}.
$$
Harmonicity gives $|X|^2\Delta_h v-6(X_h\cdot\nabla_h v-v)=0$. Comparing axial powers makes $v$ harmonic and homogeneous of degree one locally. Hence it is linear, by the polar angle equation $f''+f=0$ on a patch off the axis. The horizontal curl equation first makes its matrix symmetric by comparison of the axial square coefficient, and then gives $X_h\wedge v=0$. Therefore
$$
                       B_h=\frac{k X_h}{|X|^3}
$$
for a scalar $k$. This identity continues throughout the punctured connected solid. If $k\ne0$, the horizontal radius is strictly monotone along a recurrent regular line starting off the axis and on a torus avoiding the center, impossible. If $k=0$, full span fails. This contradiction completes Theorem P.
