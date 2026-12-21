# A flat substitution in an analytic family of equilibria

**CLAIM. Written proof, internally checked.** This rules out a different mechanism from the [time-harmonic theorem](finite_time.md). It permits field lines of arbitrary complexity, shear, a change of the Euler potential and a separate free rescaling.

**Theorem.** On a fixed collar let $B_\lambda,p_\lambda,S_\lambda$ depend jointly real analytically on position and one scalar parameter near $\lambda=0$. Each fixed parameter gives an MHS equilibrium foliated by regular compact tori of $S_\lambda$, with pressure constant on the tori. Let $B_0$ be nowhere zero, and let $B_0,S_0$ be rotational. Write $s=S_0$, the joining torus being $s=0$. Take any smooth $h$ zero on the negative side, and near zero define
$$
 \sigma(x)=S_{h(\sigma(x))}(x),\qquad
 \widetilde B(x)=g(\sigma(x)) B_{h(\sigma(x))}(x)
$$
with any smooth nonzero $g$. If $\widetilde B$ is solenoidal and in equilibrium for **some** leafwise pressure $\widetilde p(\sigma)$, then $\widetilde B$ is rotational near zero. In fact unless all the $B_\lambda$ are spatially constant multiples of $B_0$, if $h$ is nonzero arbitrarily close to zero then the entire family $B_\lambda,S_\lambda$ is rotational as a germ.

Thus varying a stretch, shape parameter or phase of an exact analytic family this way cannot give an example, even if the activation and the rescaling are chosen together. An analytic parametrization of the tori with invertible coordinate map can equally be used, by local inversion. The hypothesis that each frozen parameter is an equilibrium matters.

## 1. Two identities throughout the family

Use $F=|B|^2$, $Q=p+F/2$ for the frozen family and a dot for its derivative in $\lambda$ at fixed spatial point. Write $R=\partial_\phi$ for the rotation. The root near zero is unique and smooth after shrinking, since $h'(0)=0$. Its gradient is $\nabla S/(1-h'\dot S)$, so the modulated field is tangent. For every $\sigma$ with $h'\ne0$, its divergence forces $\dot B\cdot\nabla S=0$ on $S=\sigma$, evaluated at the frozen parameter $\lambda=h(\sigma)$. Its tension is $g^2\nabla_x Q$, using a gradient at fixed parameter. Writing the right side of the modulated tension equation as the full spatial gradient of $g^2 Q+\widetilde p-g^2 p$, the last two pressure terms together are a function of $\sigma$. Thus $h'\dot Q+2(g'/g)Q$ is constant over the leaf. The two necessary identities there are
$$
 \dot B\cdot\nabla S=0,\qquad
 (\nabla S\times\nabla F)\cdot\nabla\dot Q=0 .              \tag{1}
$$

Assume $h$ is not identically zero near zero, since otherwise the result is immediate. There is a sequence $\sigma\downarrow0$ with $hh'\ne0$, by the mean value theorem and continuity. In analytic charts with $S_\lambda=\sigma$ the left sides in (1) are analytic functions of $\sigma,\lambda$ and the chart angles. If such a function vanishes on this sequence with $\lambda=h(\sigma)$, its coefficient at $\lambda^0$ vanishes identically as a germ in $\sigma$, by flatness of $h$ and the finite order of a nonzero analytic function. Divide by $\lambda$ and repeat. The argument applies at each fixed angle, so (1) holds throughout a smaller product collar by analyticity. This use of flatness avoids dividing by the size of the activation or making any estimate on $g'$.

## 2. Two leaf calculations

Here and below the nonrotational part is the difference from the average by the rotation action, using the induced action on vector fields. On a rotational slab with nonzero meridional velocity use coordinates $s,t,a$ from the rotational field lines, with one meridian traversal in time angle $2\pi$. In these coordinates
$$
 B_0=b(s) T,\qquad T=X_t,\quad A=X_a=R,\qquad
 H=\det(X_s,T,A)=H(s).
$$
Indeed the meridional velocity is a flux multiple of the rotated meridian gradient divided by $\rho$ by divergence. Its coefficient is nowhere zero on such a slab. The volume statement follows by divergence and rotation, and $I=B_0\cdot R$ is a flux function by the azimuthal tension equation. The coordinates have a twist by the azimuthal advance per meridian turn, as in [X167, winding §1](../X167/winding.md#1-magnetic-time-coordinates-with-a-twist). The Gram matrix $G$ of $T,A$ is independent of $a$ and periodic in $t$.

**Leaf calculation 1.** Suppose $v$ is nonrotational in the sense of having zero rotational average, tangent to the leaves and solenoidal, and
$$
 \nabla_{B_0}v+\nabla_v B_0=0.                              \tag{2}
$$
Then $v=0$. Indeed the restricted one-form $\xi=v^\flat|_{S_s}$ satisfies $\mathcal L_{B_0}\xi=0$. The difference from the tangential part of (2) is the restricted contraction of $dB_0^\flat$ with $v$, zero since the equilibrium current is tangent. Thus the covariant components of $v$ are independent of $t$. For any nonzero Fourier frequency $k$ in $a$, let the pair of their coefficients be $w$. The contravariant pair is $V=G^{-1} w$. Solenoidality reads
$$
 (V^t)_t+ik V^a=0 .
$$
Averaging in $t$ gives $\overline{G^{-1}}^{aj}w_j=0$. The row is nonzero and real, so $w$ is a complex multiple of a real vector. Taking real and imaginary parts after removing that scalar gives $V^a=0$ and $V^t$ constant. Each such mode is a multiple of $B_0$ with coefficient constant along the field. Equation (2) forces it to vanish, since an entire nonzero straight constant-velocity orbit cannot stay in a compact leaf. Equivalently a line with nonzero coefficient would have zero acceleration at every point. If the base is purely azimuthal on a slab instead, write $B_0=\omega(\theta)\partial_\phi$ on each torus. The $\phi$ and then the $\theta$ component of $\mathcal L_{B_0}\xi=0$ show the nonzero azimuthal modes vanish there too.

**Leaf calculation 2.** On a nonazimuthal slab suppose the rotational, tangent, solenoidal vector $W$ satisfies
$$
 \nabla_{B_0}W+\nabla_W B_0=\nabla Q_*,
 \qquad RQ_*=0 .
$$
Then
$$
 W=\gamma(s)B_0+C(s)\rho^{-2}R.                             \tag{3}
$$
Indeed $W^t$ is constant on the torus by divergence. Contracting with the Killing field $R$ gives $B_0(W\cdot R)+W(I)=0$, so $W\cdot R$ is a flux function as well. If $C=0$, then $d Q_*=2\gamma\,d Q_0$. Thus $\gamma$ is constant on a slab where $F_0$ varies on each torus, by taking the exterior derivative.

## 3. Elimination of the first nonsymmetric coefficient

Expand in $\lambda$, using subscripts for series coefficients in this proof. First exclude the exceptional family of spatially constant multiples, treated in §4. By dividing $B_\lambda$ by a nonzero analytic scalar of $\lambda$ and $p_\lambda$ by its square, we may suppose that the first change in the field is $\lambda^m B_m$, where $B_m$ is not a constant multiple of $B_0$. For instance normalize at one fixed point by one nonzero component. This only changes $g$ in our ansatz. Subtract pressure constants so that $Q_j=0$ for $0<j<m$, using the frozen tension equation.

Let $n\ge m$ be the first index with a nonrotational $B_n$, and $K\ge1$ the first index with a nonrotational $S_K$. Use infinity for a missing index. For $j<n$, $Q_j$ is rotational since its gradient is rotational by equilibrium and an additive change along a full circle must be zero.

It suffices to work on any open rotational slab, by analyticity in space. If the base has a nonzero meridional component somewhere, take a slab where this holds everywhere. If it has an open slab with varying or constant irrational advance, irrational tori are dense on some such slab. Indeed a varying smooth advance has a subinterval with derivative nonzero. We deal with this case first. If $K<n$, the coefficient of order $K$ in $B\cdot\nabla S=0$ gives that the nonrotational part of $S_K$ is constant along $B_0$, impossible by density. If $n\le K$ is finite, the nonrotational part $v$ of $B_n$ is tangent by (1) at degree $n-1$, and is solenoidal. The nonrotational part of $p_n$ is likewise constant along $B_0$ by the frozen pressure equation, using tangency of $v$, so is zero. Tangential force balance at degree $n$ gives $d_{S_s}v^\flat=0$ since $\operatorname{curl} B_0$ is tangent and $B_0\ne0$. This one-form is exact since rotation acts trivially on periods and its rotational average is zero. Write it as $df$ on the torus. The integral of $v f=|v|^2$ vanishes in the invariant leaf density from solenoidality and tangency. This contradicts the choice of $n$.

There remain a nonazimuthal slab with constant rational advance and the purely azimuthal case. In each we may work where $F_0$ varies on every torus. For the rational case this follows from the accepted [isodynamic return derivative](../M186/REVIEW.md#relation-to-the-graph), which excludes isodynamicity on an open rational slab. For the azimuthal case $B_0^\flat|_{S_s}=I(s)d\phi$ by closedness and $\rho$ varies on every torus.

We claim that $n<m+K$ is impossible. Otherwise (1) at degree $n-1$ gives for the nonrotational part $v$ of $B_n$
$$
 v\cdot\nabla s=0,\qquad
 (\nabla s\times\nabla F_0)\cdot\nabla(Q_n)_{\rm nonrot}=0 .
$$
In fact the first possible contribution from a nonrotational label is at degree $m-1+K$. All earlier terms built from rotational data are rotational. The last displayed vector multiplying the gradient is azimuthal and nonzero on an open set. Hence $Q_n$ is rotational by analyticity. Taking the nonrotational part of the frozen tension equation at order $n$ gives (2), a contradiction by leaf calculation 1.

If $K$ is infinite we have finished. Otherwise $n\ge m+K$ and $K<n$. The azimuthal case is already impossible by $B_0(S_K)_{\rm nonrot}=0$. On the rational slab, compare coefficients of $B\cdot\nabla S=0$ and $\dot B\cdot\nabla S=0$. For all $j<m+K$ they give
$$
 B_j\cdot\nabla s=0,\qquad B_0\cdot\nabla S_j=0.
$$
This follows by induction. At degree $j-1$ of the dotted equation, the terms with $0<i<j$ involve $B_i\cdot\nabla S_{j-i}$. Either $i<m$ or $j-i<K$ so every relevant earlier label is rotational and line-constant, hence a flux function. The undotted equation then gives the second assertion. At degree $m+K$ the only additional term has $i=m$. Eliminating $B_{m+K}\cdot\nabla s$ gives
$$
 B_0\cdot\nabla S_{m+K}
     +\frac{K}{m+K} B_m\cdot\nabla S_K=0 .                   \tag{4}
$$
Now $B_m$ satisfies (3) by the frozen tension equation at order $m$. Its $C$ cannot vanish on an open subslab by the normalization and leaf calculation 2. Averaging (4) along a whole closed line gives
$$
 C(s)\,\overline{\rho^{-2}}\,\partial_a S_K=0,
$$
since $S_K$ is line-constant. Thus $S_K$ is rotational on an open subslab and hence throughout the analytic collar, a contradiction. This proves rotationality of all coefficients and of the analytic family.

## 4. Constant multiples and limits of the result

In the exceptional case the modulated field is $f(\sigma)B_0$. Its force equation is
$$
 d\widetilde p=f^2 dp_0-f f' F_0\,d\sigma .
$$
If $p_0$ is nonconstant, $d\sigma$ is parallel to $dp_0$ wherever the latter is nonzero, a dense set by analyticity. Thus $R\sigma=0$. If $p_0$ is constant, then on $f'\ne0$ the function $F_0$ is a function of $\sigma$ alone. The gradient of $F_0$ is nonzero on a dense set since otherwise by analyticity $Q_0$ would be constant on the collar and its nonzero orbits straight with constant velocity. It follows that $R(f(\sigma))=0$ everywhere in this case too. This proves the claimed symmetry of the field.

The theorem concerns a single flat scalar substituted in a jointly analytic family of **frozen equilibria**, with an optional independent scalar rescaling. It does not cover a construction whose force errors at frozen parameter are canceled by its profile derivatives, several coupled shape functions, or singular dependence of the frozen family at the joining label. Those are distinct possibilities.
