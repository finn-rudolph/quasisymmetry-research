# Rational transverse phases and finite generator bandwidth

**CLAIM, internal proof.** This extends [orbits.md](orbits.md) to many more rational transforms. No shear or pressure hypothesis is needed for the first theorem.

Use a single transverse angular QS torus of the [brief](BRIEF.md), finite transform $p_0/q_0$ in lowest terms, nonconstant strength, $J=|M p_0-N q_0|>0$. Let $n$ be the largest Cartesian Fourier harmonic of the embedding in generator time $u$ as in [orbits.md](orbits.md). Assume $n<\infty$. The coefficients may have unrestricted dependence on magnetic time. The following is a condition on the **actual** highest harmonic:
$$
         J\nmid n \quad\text{or}\quad n<2J
                 \quad\text{or}\quad n<J+3.                       \tag{1}
$$

**Theorem 1.** If (1) holds and $J>1$, the generator is physical rotation. In particular **transverse QH is impossible**, at any pressure or shear, and QA is subject to [indicial.md](indicial.md). The same conclusion holds for any $J>1$ if the highest harmonic varies along the magnetic flow in the coordinates of [orbits.md, (1)](orbits.md). Thus, for example, a rational $J>1$ QH trace of finite bandwidth needs a *static*, $J$-divisible top harmonic at least $\max(2J,J+3)$.

**Theorem 2.** If $J=1$ and (1) holds (so $n\le3$), or the highest harmonic varies along the flow, the only additional possibility is a family of congruent planar magnetic lines of the following precise form:
$$
 X(t,u)=Z(u)+\operatorname{Rot}_{a}(k u)\,R_0 r(t),
 \qquad Z'=v(u)\operatorname{Rot}_{a}(k u)\,R_0 e_3.                \tag{2}
$$
Here $r(t)$ is a closed planar curve in the $e_1,e_2$ plane, strictly star-shaped about the origin, $R_0$ is a fixed rotation, $a$ a unit vector with $0<|a\cdot R_0 e_3|<1$, $k$ a nonzero integer and $v$ a nonconstant real trigonometric polynomial of mean zero. In particular nonplanar lines exclude this alternative. The further shear test in [caustic.md](caustic.md) excludes (2) at nonzero shear for **strictly convex profiles with exactly two simple radius extrema**, including arbitrary circles. It also restricts general profiles.

## 1. The metric or the full Gram kernel

Use
$$
 X(t,u+2\pi)=X(t,u),\quad X(t+L,u)=X(t,u+\eta),\quad
 |X_t|=b(t),\quad X_t\cdot X_u=A .
$$
Here $e^{i\eta}$ has order $J$, and $t$-loops have primitive period $J L$. All coefficient functions are analytic in $t$ by the magnetic flow. Set $T=X_t/b,\ W=X_u$. Let $m$ be the largest harmonic of $T$ and $h=n-m\ge0$. If $m=0$ the embedding is a sum of a curve of $t$ and a curve of $u$. The mixed equality integrated in $u$ forces $A=0$, so the tangents of the latter curve are orthogonal to the span of the former tangents, of dimension at least two by closure. A closed regular curve in a line is impossible. Hence $m>0$.

Use generic real Cartesian axes and the quantities $p,z,r,\sigma,\Delta,a$ of [orbits.md, §2](orbits.md), with $P_1=W_1+iW_2$. In this section only, $a=A/b$ and $r=P_1/p$. Then $\deg p=m,\ \deg P_1=n,\ \deg r=h,\ \deg\sigma\le0$. The identities needed are
$$
 W^2=\Delta^2+2ar-r^2,\qquad p\sigma_t\Delta=a'-(p_t/p)(a-r),
 \qquad \Delta_t=b p\sigma_u-P_1\sigma_t .                          \tag{3}
$$
For convenience degrees are at infinity in $\zeta=e^{iu}$. They use meromorphic coefficients of $t$, and all quantities extend on the real torus when the division is removed.

Put $c=m+\deg\sigma_t$, allowing $-\infty$. If $c\le0$, the full Gram kernel $T(t,u)\cdot T(s,u)$ is independent of $u$. In fact for generic $t,s$ the ratio $p(t)/p(s)$ and its inverse are bounded at infinity, and $\sigma(t)-\sigma(s)$ has degree at most $-m$, since all higher terms are constant in magnetic time. Now use
$$
 2T(t)\cdot T(s)=p(t)/p(s)+p(s)/p(t)-p(t)p(s)(\sigma(t)-\sigma(s))^2 .
$$
The left side is a real Laurent polynomial. It is constant in $u$, and continuity removes the generic restriction.

If $c>0$, (3) gives $\deg\Delta\le h-c$. For $h=0$ the metric is invariant, giving physical rotation by [orbits.md, §3](orbits.md). For $h>0$ the last equation in (3) forces
$$
               \deg (b p\sigma_u)=h+c,\qquad j=m-h-c>0
$$
because $\deg (P_1\sigma_t)=h+c$ and $u$ differentiation lowers degree strictly below zero for a function of nonpositive degree. The coefficient of degree $-j$ in $\sigma$ is nonzero and independent of $t$, because $\deg\sigma_t=c-m<-j$. The twist law applies to $\sigma$, hence $J\mid j$. The top coefficient of $X$ is static by $h>0$, so $J\mid n$ as well. But $n=j+2h+c>J$, and $n\ge J+3$. This case is precisely one of those left open in the statement.

## 2. Congruence and nonplanar loops

An invariant Gram kernel means
$$
                 X(t,u)=Z(u)+R(u)r(t),\qquad R(u)\in SO(3),        \tag{4}
$$
with $R,Z$ trigonometric polynomials. Indeed map two independent unit tangents of the reference loop to those at $u$, and send their cross product to its corresponding cross product. This determines a polynomial rotation, identity at the reference. All other tangents are transported by it by Gram equality, using continuity of orientation also when the span is three-dimensional. Integration in $t$ gives (4).

Let $V=R^{-1}Z'$, and let $\Omega$ be the axial vector of $R^{-1}R'$. Then
$$
                      (V+\Omega\times r)\cdot r'=A .              \tag{5}
$$
Consider first a nonplanar loop. The real vector space of Euclidean Killing fields orthogonal to its tangent everywhere has dimension at most one. Indeed there is no nonzero translation, and no pure rotation, the latter because vanishing angular velocity about a line forces the curve to lie in a plane through that line by analyticity. If there are two independent fields, choose two orthonormal angular parts and use them for the first two axes. Every nonzero combination has nonzero pitch. Translating the origin first removes both vertical translation components, then the skew part of the horizontal translation matrix by a vertical shift. A rotation and a matching change of basis diagonalize the remaining symmetric matrix, definite by the pitch condition. Thus the fields are
$$
                (d_1,-z,y),\qquad(z,d_2,-x),\qquad d_1d_2>0 .
$$
At a height extremum orthogonality forces zero tangent, impossible.

By (5) the variation of $\Omega$ is therefore along at most one real line. If nonconstant its top positive Fourier coefficient would be non-null. Yet the top coefficient of $R'=R[\Omega]_\times$ forces every row of the nonzero highest coefficient of $R$ to be parallel to this vector. Each such row is null by $R R^{\mathsf T}=I$, a contradiction. Hence $\Omega$ is constant and $V$ is constant too since no translation is orthogonal to the loop. Constant body velocity gives a one-parameter Euclidean motion, periodic by (4) and its construction. It must be a rotation.

## 3. A planar loop

Choose $r$ in the $e_1,e_2$ plane. The horizontal part of $V$ and the third component of $\Omega$ are constant by (5), because no nonzero planar Killing field is everywhere normal to a simple closed planar curve. Write $n_0(u)=R(u)e_3$ for the oriented plane normal.

If $A=0$, both these constants vanish by the same argument. The velocity across the planes is purely normal and its normal component is affine in the planar point, nonzero all around the boundary by immersion. Thus it has strict sign on the entire planar disk bounded by $r$. The disks sweep an immersed solid torus with the given embedded boundary traversed once. More explicitly use base interval $0\le u\le 2\pi/J$ with the end disks identified by the oriented rigid matching of their boundary curves. The matching follows from the twist and extends uniquely from the boundary to the entire disk. This also gives smooth matching in an open overlap. The derivative has fixed nonzero determinant throughout. The degree of this map is zero outside the bounded solid and of absolute value one inside, by its embedded boundary, for example by integrating the radial sphere area form about the test point. All local degrees have the same sign, so this is the actual solid and the disk boundaries are meridians. This contradicts finite transform.

Thus $A\ne0$. The constant angular component $\omega=\Omega_3$ cannot vanish, since the integral of a planar translation paired with $dr$ is zero. Change the fixed planar origin in (4) to the center of this planar rotation. Then
$$
 Z'=v n_0,\qquad \omega (e_3\times r)\cdot r'=A\ne0 .
$$
In particular the origin is inside and the loop is strictly star-shaped by strict angular motion and simplicity. Its radius is nonconstant, since a centered circle would have constant speed by this same equality. The plane normals are not constant. Otherwise the normal velocity is just $v$, with zero mean by closure, and at a zero of $v$ and a radius extremum the tangent and generator would be dependent.

## 4. A short classification of the frame

A trigonometric rotation $R$ with constant third body angular component has the form
$$
      R(u)=\operatorname{Rot}_{a}(k u)R_0\operatorname{Rot}_{e_3}(l u)
                                                                    \tag{6}
$$
with integer $k,l$. Here is a proof. Lift $R$ to the unit quaternion cover, using a double cover of the parameter circle if needed. All pairwise products of the four real quaternion coordinates are Laurent polynomials in $\zeta$ by the rotation formula (the trace gives the scalar square, the skew part the mixed scalar products and the symmetric part the other products). Every zero in $\mathbb C^*$ of a nontrivial coordinate square has even order, by multiplying by one of the squares nonzero there and using the square of the corresponding mixed product. The squares sum to one, so this always works. It follows that the lift has finite spectrum in $\zeta^{1/2}$ by taking square roots and matching signs.

Identify the lift with an $SU(2)$ matrix and denote its first unit column by $v_*(u)\in\mathbb C^2$, choosing the third axis for the diagonal subgroup. Then $v_*^*v_*'$ is constant, since it is the first diagonal entry of the body angular matrix and equals $\pm i\omega/2$. Factor out the lowest frequency and write the remaining column as $\sum_{j=0}^D v_j e^{iju}$. The exponents differ by integers since after a full turn the lift changes by a common sign. For each $s>0$ both
$$
                 \sum v_j^*v_{j+s}=0,\qquad
                 \sum j\,v_j^*v_{j+s}=0
$$
hold with indices in range. If $D>0$, the endpoint vectors are orthogonal. Taking $s=D-p$ successively for $1\le p<D$, the interior terms vanish inductively because the low-end vectors are parallel to $v_0$ and the high-end vectors to $v_D$. The two endpoint terms vanish separately, giving $v_p\parallel v_0$ and $v_{D-p}\parallel v_D$, allowing zero. All interior coefficients thus vanish. In a fixed unitary basis of determinant one the column consists of two single frequencies, or just one if $D=0$. Taking half their sum and half their difference as the two diagonal $SU(2)$ phase rates yields (6) on returning to $SO(3)$. The rates there are integral. Nonconstant normals require $k\ne0$ and $n_0$ not parallel to $a$.

## 5. Removing the inner spin

Suppose $l\ne0$. At every radius extremum of $r$ the planar generator is parallel to $r'$, so
$$
       \lambda_*(t,u)=n_0(u)\cdot X_u
                 =v(u)+ n_0(u)\cdot(k a\times R(u)r(t))
$$
is nonzero for all $u$. The last summand has mean zero in $u$ by (6) and $l\ne0$. Hence the mean of $v$ is nonzero and the sign at **all** these extrema for **all** $u$ is that mean's sign. Closure of $Z$ now forces $a\cdot n_0=0$ by taking the component along $a$.

Take $a$ vertical. The planes are vertical and $Z$ has constant height, taken as zero. Their time-oriented normals rotate horizontally with angular rate $k$. The height-zero section of the torus consists of two disjoint simple closed curves, one at either horizontal ray from the planar center in each plane. Indeed the orbits are strictly star-shaped, the normal and the uniquely determined center recur after $2\pi/J$ in $u$ by the twist, and the two rays are distinguished by $d(u)=a\times n_0(u)$ and $-d(u)$. Uniqueness of the center follows from the planar velocity of the given generator at the points of the repeated orbit. Each curve has one traversal over this base period, with form
$$
                C_\pm(u)=Z(u)+s_\pm(u)d(u),\qquad
                      s_+>0,\quad s_-<0 .
$$
Its derivative is $(v-k s_\pm)n_0+s_\pm' d$. The rays rotate in body coordinates at nonzero speed $-l$. Thus $s_\pm'=0$ only at radius extrema. There $v-k s_\pm=\lambda_*$ has the common strict sign already obtained. The two derivative vectors therefore have identical winding in fixed horizontal axes: in the moving frame both avoid the same closed half-ray from the origin and have winding zero. In fixed axes the winding is the nonzero integer $k/J$. The curves are simple and have the same orientation when parametrized by increasing $u$.

The level is transverse since the planar tangent has nonzero height derivative on the two rays, with opposite signs. As oriented boundaries of the horizontal section of the bounded solid, the two plane curves therefore have **opposite** orientations. They must be nested, since two disjoint nonnested outer components would have the same orientation. The inner one consequently bounds a disk in the exterior of the solid, meeting the torus only along its edge. Its homology is longitudinal up to sign: an exterior disk has zero linking with an interior core, and the class is primitive. A magnetic orbit meets it transversely once on the torus. Moreover the magnetic orbits are planar and nearby orbits in parallel planes have linking zero. To see the latter without a nearby parallelism assertion, choose a pair of distinct orbit labels with opposite normals, possible since $n_0$ rotates horizontally. The corresponding planes are parallel or coincident and the disjoint planar curves are unlinked. All distinct fibers have the same linking by continuation. For a primitive class $(p_0,q_0)$ in the preferred marking this linking is $\pm p_0 q_0$, by pushing one copy into the inner solid, where its class is $q_0$ times the core. Thus intersection once with the exterior-disk class gives $|p_0|=1$, while zero linking gives $q_0=0$, impossible. This rules out $l\ne0$.

Finally when $l=0$, $\omega=k\,a\cdot n_0\ne0$, so $v$ has zero mean by closure. The twist requires $n_0(u+\eta)=n_0(u)$, hence $k\eta$ a multiple of $2\pi$. Then $R(u+\eta)=R(u)$, and $Z(u+\eta)=Z(u)$ because the same bounded loop cannot be translated onto itself nontrivially. Thus $J=1$ by the primitive period of the action. If $v=0$ identically the action is physical rotation. Otherwise (2) follows. This proves both theorems.
