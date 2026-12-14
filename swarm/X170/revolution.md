# Resonant QS on a surface of revolution forces rotation

**CLAIM, internal proof.** Suppose a connected real analytic Euclidean MHD field as in the [brief](BRIEF.md) has a resonant angular QS torus which, just as a subset of space, is a surface of revolution. Then the rotation of that torus preserves the field throughout its connected domain, in the sense of vanishing Lie bracket. Thus this case is impossible in the brief, with **arbitrary** shear, pressure and current. No invariance of the scalar strength or magnetic trace under the rotation is assumed. No surrounding QS interval is used.

The first part is intrinsic and smooth. It also answers the resonant subcase of [68692fe3](../../knowledge/graph/68692fe3.md). For arbitrary smooth angular **intervals**, once the torus and strength are rotational, the accepted [adc439ff](../../knowledge/graph/adc439ff.md) applies. The second part uses analytic continuation of the field, not the interval theorem.

## 1. An intrinsic lemma

Let a smooth Riemannian torus have metric
$$
 ds^2+\rho(s)^2\,d\phi^2,\qquad s\bmod L,\qquad \phi\bmod 2\pi,\qquad \rho>0.
$$
Let $B$ be a smooth nowhere zero tangent vector field whose intrinsic dual $\beta$ is closed. Suppose its orbits are a smooth circle fibration (as for a rational straight-line flow), and $b=|B|$ is constant on each orbit but nonconstant on the torus. Then
$$
 B=G\rho(s)^{-2}\partial_\phi
$$
for some nonzero constant $G$.

**Geodesic extremes.** Write $T=B/b$ for the unit tangent. Since $d\beta=0$, $\nabla_B B=\nabla(b^2/2)$ intrinsically. Hence
$$
 \nabla_T T=\nabla\log b.                                             \tag{1}
$$
All the oriented orbits have the same primitive homology and the same action $A=\oint\beta>0$, since they are homologous. An orbit at either extreme of $b$ is geodesic, and its length is $A/b$. The two extreme lengths are distinct.

If the common meridian winding is nonzero, all geodesics in that class have the same length. Indeed with arclength dots, $c=\rho^2\dot\phi$ is conserved and $\dot s^2=1-c^2/\rho^2$. A geodesic traversing every $s$ must have $|c|<\min\rho$, since equality gives a parallel geodesic at a minimum by uniqueness. The azimuthal advance per absolute meridian turn is
$$
 \int_0^L \frac{c\,ds}{\rho^2\sqrt{1-c^2/\rho^2}} .
$$
It increases strictly with $c$ and is prescribed by the class, hence so is the length. This contradicts the two extreme orbits. We are left with winding $(0,1)$, reversing the azimuthal coordinate if necessary.

A maximum-strength orbit minimizes length in its class. Every competing loop has $A=\oint\beta\le(\max b)\,\mathrm{length}$, with equality on that orbit. A parallel at a global minimum of $\rho$ has length $2\pi\min\rho$, a lower bound for any such loop by the total azimuthal variation. Thus the maximum-strength orbit is itself a parallel, since equality in the length bound requires $\dot s=0$.

**Two envelopes.** Choose coordinates $(a,t)$ on the torus, both of period $2\pi$, with $a$ the orbit label and $t$ increasing along the orbit. This is possible in the application by an integral change of the straight-line angles, or by trivializing the oriented circle fibration over a circle. Take lifts $(s(a,t),\phi(a,t))$ with positive Jacobian. The changes in $s$ under $t\mapsto t+2\pi$ and $a\mapsto a+2\pi$ are respectively 0 and $L$. Let
$$
 m(a)=\min_t s(a,t),\qquad M(a)=\max_t s(a,t).
$$
At any such extremum, $s_t=0$ and $\phi_t>0$. To see the sign even when the azimuth turns back elsewhere, map the lifted cylinder to the punctured plane by $e^{s+i\phi}$. Each lifted orbit is a simple positive Jordan loop about the origin. At the closest and farthest points to the origin the tangent points in increasing azimuth, since the inside is on the left and the inward radial direction is on the inside at either extremum. Positive Jacobian now implies $s_a>0$ at all these points, with a uniform lower bound by compactness.

Both envelopes are locally Lipschitz. At a point where the relevant one is differentiable its derivative is $s_a$ at **every** realizing extremum, by comparison with the smooth function for that fixed $t$. Thus the two envelopes increase strictly, are homeomorphisms of the real line, and acquire $L$ under one label period.

At either extremum (1), in its meridian component, reads
$$
 \frac{s_{tt}}{|X_t|^2}-\frac{\rho'}{\rho}
     =\frac{1}{s_a}\frac{d\log b}{da},
$$
where $|X_t|$ is the speed in the intrinsic metric. Indeed $\partial_s a=1/s_a$ there. Multiplying by $s_a$ and using the signs of the second derivatives gives almost everywhere
$$
 \frac{d}{da}\log\rho(M(a))\ \le\ -\frac{d}{da}\log b(a) \le\ \frac{d}{da}\log\rho(m(a)).                                   \tag{2}
$$
The difference of the outer expressions' primitives is periodic and absolutely continuous. It is therefore constant, and zero by the parallel already found.

Consequently the increasing homeomorphism $P=M\circ m^{-1}$ satisfies $P\ge\mathrm{id}$, $P(x+L)=P(x)+L$, and $\rho\circ P=\rho$. It has a fixed point. Every component of $\{P>\mathrm{id}\}$ is a bounded interval with fixed endpoints. Iteration toward the right endpoint shows that $\rho$ is constant on that entire interval. If an orbit had $M>m$, then $[m,M]$ would lie in one such component. At its extreme points the same meridian equation with $\rho'=0$ gives $d\log b/da=0$ by the two signs, even if an envelope has a corner. The whole orbit is then geodesic by (1) in a constant-radius band. Its $s$ coordinate is affine in arclength and periodic, hence constant, a contradiction. Thus all orbits are parallels. Closedness of $\beta$ and constancy of strength along each give the asserted common coefficient $G$.

## 2. From a single azimuthal trace to the analytic field

On an embedded torus of revolution in Euclidean space the above metric is obtained by arclength of the closed meridian. The torus misses the rotation axis, as a connected compact embedded rotational surface meeting that axis has interval orbit space with two disk caps and is a sphere. The intrinsic dual is closed because $J=\operatorname{curl}B$ is tangent by force balance with leafwise pressure. Resonance gives the circle fibration and linewise strength. Section 1 therefore supplies the azimuthal trace.

In fact for the next step it suffices to know $B=\Omega(s)\partial_\phi$ with $\Omega\ne0$ on an open band of complete parallels of a regular rotational torus and $J$ tangent there. Write $(r,s,\phi)$ for oriented normal distance, meridian and azimuth using the parallel surfaces. Put $K=\partial_\phi$, $b_1=[K,B]$, $j_1=[K,J]$. These brackets are just azimuthal derivatives of coordinate components. As $K$ is Killing and $[B,J]=0$ by the MHD equations,
$$
 \operatorname{div}b_1=0,\qquad \operatorname{curl}b_1=j_1,
 \qquad [B,j_1]+[b_1,J]=0.                                         \tag{3}
$$
The volume density is independent of $\phi$, so $B^r=O(r^2)$ by divergence and $J^r=O(r)$ by tangency.

Initially $b_1=O(r)$. Suppose $b_1=O(r^k)$, $k\ge1$. Its radial component is $O(r^{k+1})$ by divergence. Then
$$
 j_1=r^{k-1}V+O(r^k),\qquad V=k\,\nabla r\times (r^{-k} b_1)|_{r=0}.
$$
The vector $V$ is tangent and each coordinate component has zero azimuthal mean. At order $r^{k-1}$ in (3), only
$[\Omega(s)\partial_\phi,V]=0$ survives. Indeed normal differentiation of $j_1$ is multiplied by $B^r=O(r^2)$, and normal differentiation of $b_1$ by $J^r=O(r)$. The meridian equation gives $\partial_\phi V^s=0$, hence $V^s=0$. Now the same is true of $V^\phi$. Thus $V=0$. The leading coefficient of $b_1$ was tangent and its normal cross product zero, so it vanishes. This proves the induction.

All derivatives of $[K,B]$ vanish at every point of the band. This conclusion in smooth tubular coordinates implies the same in Cartesian coordinates. Analyticity in Cartesian space and connectedness give $[K,B]=0$ throughout, without any analytic assumption on the defining label or the surface. In particular the enclosed solid, invariant as a set under these rotations, has a rotational field. With the no-rotation convention of the brief this is excluded.

The single-leaf step above only uses resonance. On a general nonrotational torus a maximum-strength orbit still minimizes length in its class, but the rotational metric and the envelopes in (2) are absent. A transverse phase need not have constant strength on the orbits and (1) no longer holds.
