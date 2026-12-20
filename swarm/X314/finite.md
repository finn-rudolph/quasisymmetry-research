# Closed magnetic lines with finitely many time harmonics

**CLAIM, complete argument for review.** In this file and [two.md](two.md) the hypotheses on the analytic equilibrium, solid and smooth filling are those of [the brief](BRIEF.md), allowing a symmetric field. Time means **magnetic flow time** $dX/dt=B(X)$ in Cartesian coordinates. A positive harmonic refers to a positive frequency of the position vector as a whole. A constant offset and conjugate negative frequencies cost nothing.

**Theorem B.** Suppose on some nonempty open set the trajectories are periodic trigonometric polynomials in magnetic time with at most two positive harmonics per trajectory. The frequencies and coefficients may depend on the trajectory. Then a single regular angular QS torus with nonconstant strength forces an ambient rotation commuting with the field on the connected analytic domain.

* In resonance the field is $c\nabla\phi$, $c\ne0$, and preserves every supplied torus.
* In the transverse case the trace is rotational about the same line, with nonzero azimuthal and meridional speeds. The trajectory frequencies are in ratio $1:2$. In fact the field is the axisymmetric oscillator in §5 of [two.md](two.md), up to a change of time scale and rigid frame, with nonconstant pressure and rotational transform of magnitude two. The rotation preserves every supplied torus.

Thus both pair versions fail in this entire class. The theorem assumes no symmetry of total pressure, planarity, common orbit center, ansatz for the dependence on either line label, or parameter limit. It does assume a geometric restriction on trajectories. This is different from specifying Fourier support of the scalar strength in Boozer coordinates.

**Theorem C.** The same conclusion, with only the resonant alternative possible, holds if there are finitely many positive harmonics per orbit and either

1. the orbits are planar on some open set, or
2. on the initial open set each orbit's positive support is sum-free, meaning there are no $i,j,k$ in it with $i+j=k$, allowing $i=j$.

No common cutoff is required. The proof of C and a separate continuation lemma with *unrestricted* finite support are here. The proof of B is completed in [two.md](two.md).

## 1. Common coordinates and Fourier equations

A periodicity hypothesis on an open set implies that all lines close and the transform is one rational constant. Indeed at each point of that set off the axis the straight-line direction on its torus is rational, so an interval of tori has constant rational transform by continuity. Apply [M180, Lemma 3.2](../M180/proof.md). The common primitive curve class has nonzero longitude degree because the field on small tori near the embedded axis makes strict progress along the tube. Thus the closed magnetic lines on every regular torus are nonmeridional.

On the regular part the primitive period $2\pi/\omega$ is smooth. For instance the two closed coframe forms on each torus give smooth straight directions of fixed primitive class, so the period is the integral of a smooth positive time change over a period of that class. It is analytic locally by solving for the nearby return to a transverse analytic disk, since the smooth primitive period selects that return. Consequently $\omega>0$ is an analytic first integral there. The normalized flow $\Phi_\theta$ of $B/\omega$ has period $2\pi$ and is volume preserving. Its Cartesian Fourier coefficients are analytic functions of the initial point, by analytic dependence and compactness of the time interval. A countable union of closed sets of prescribed finite support covers the initial open set (here each support can be read as an upper bound). By Baire one such support works on an open set, and by analyticity it works throughout the connected regular part. This gives a common finite list with the stipulated restrictions for B or C. Planarity also continues, by the analytic determinant of the first three trajectory derivatives and time analyticity as in [X169, §1](../X169/planar.md).

One can even allow an arbitrary sum of at most two real-frequency sinusoids plus a constant in Theorem B. With two incommensurable frequencies the resulting trajectory is dense in the image of the sum map from the two angle circles. The map intertwines linear translation with the magnetic flow by continuity, so its rank is invariant along every translation trajectory. Each nonempty open set of rank at least a given value therefore contains every point by minimality. Rank two everywhere is impossible. The two planar ellipses have some parallel tangents since their planes meet in a direction, or a degenerate summand has a zero derivative. Rank at most one everywhere is impossible for a trajectory dense on a regular torus by smoothness and dimension. A closed trajectory already has commensurable nonzero frequencies by uniqueness of the exponential coefficients.

Use a local section with labels $y,s$ for the orbits and write
$$
 X=c+\sum_{k>0}(a_k e^{ik\theta}+\bar a_k e^{-ik\theta}),\qquad
 V=X_\theta,\qquad F=V\cdot V,\qquad h=d\log\omega.
$$
Here $d$ differentiates the two labels, and dot products are bilinear on complex coefficients. The volume and force equations are
$$
 \begin{split}
 \det(V,X_y,X_s)&=H(y,s)\ne0,\\
 V_\theta\cdot dX - V\cdot dV &= dp/\omega^2 + F h.                 \tag{1}
 \end{split}
$$
Indeed $B=\omega V$, $\nabla_B B=\omega^2 V_\theta$ and $\nabla_B B=\nabla(p+|B|^2/2)$. With $a_0=c$, $a_{-k}=\bar a_k$, the nonzero mode $n$ on the second line says
$$
 \sum_{i+j=n} i(j-i) a_i\cdot da_j
      =-h\sum_{i+j=n}ij\,a_i\cdot a_j .                              \tag{2}
$$

For sum-free positive support the equation at each present positive frequency $k$ gives $a_k\cdot dc=0$, since neither a sum nor a difference of two present nonzero frequencies can supply $k$. On a nonplanar orbit the real and imaginary parts span three dimensions, so $dc=0$ at that label. But the zero Fourier coefficient of the determinant in (1) then vanishes, as no three signed nonzero frequencies sum to zero. This contradiction proves planarity in case C2.

## 2. On the transverse torus

Take $y$ as the time of the primitive angular QS generator $K$. In the transverse case, $K$ commutes with $B$ and preserves the strength. It acts transitively on the circle of magnetic orbits because it is transverse there. Thus $\omega$ is constant on the torus. Flow an initial $K$-circle along $B/\omega$ to get the coordinates $(\theta,y)$ on a possibly multiple cover. Then
$$
               F=F(\theta),\qquad V\cdot X_y=A                       \tag{3}
$$
with $A$ constant, since $B^\flat(K)$ is constant. These labels extend locally as in (1). In particular $F$ is nonconstant.

If every trajectory on the torus is planar, they are all congruent as time-parametrized curves. Choose oriented planes and orthonormal frames locally, writing the plane velocity as a complex Laurent polynomial $v$. Its product with its conjugate on the unit circle equals the fixed $F$. After clearing powers of the variable, factorization gives only finitely many choices of $v$ up to a constant phase. Indeed the zeros off zero are among the finite zeros of the fixed product, with bounded multiplicities, the exponent range is fixed, and the magnitude of the scalar is fixed. Continuity fixes this choice on each interval. Integrating shows congruence up to rigid motion and translation. The rigid motion transporting the reference centered curve is unique as a proper rotation, by mapping two independent vectors and their cross product. Thus this frame can also be used smoothly around the full $y$-circle.

In such a moving frame the in-plane part of $X_y$ is $v_0+\sigma Jq$ with $q$ the planar position of the profile and $J$ rotation through a right angle. Equation (3) gives
$$
                     (v_0+\sigma Jq)\cdot q'=A.
$$
If $A=0$, integration over a period gives $\sigma=0$ by nonzero signed area of a simple closed plane curve. Then $v_0=0$ as well. This is impossible by the next paragraph. If $A\ne0$, the same integration gives $\sigma\ne0$. Absorb $v_0$ by a choice of pivot, so $\det(q,q')$ about that pivot is a nonzero constant. The pivot and $\sigma$ are unique by the zero-pairing calculation.

**Why purely normal displacement fails.** When the in-plane part vanishes, $X_y$ has normal component affine in planar position, nonzero around the whole curve by immersion. It has strict sign throughout the bounded disk. Over the actual circle of magnetic orbits take the bundle of these disks, identified by the rigid motions of the plane curves. This uses one copy of each orbit, even when the initial phase circle covers the orbit labels several times. Local frame or phase changes on overlaps give the same physical disk and preserve its orientation by the oriented boundary. The map of this compact bundle to space is an immersion everywhere by the strict sign, also at the boundary, and maps its boundary diffeomorphically to the original torus. By oriented degree its interior covers the bounded side once and the exterior zero times. Indeed the degree is the winding number of the embedded oriented boundary about a test point and each preimage has the same sign. No interior point can map to the boundary by openness. This would make the orbits meridians, excluded in §1. This is the disk argument of [X170, §3](../X170/rational.md).

The pivot equation implies $q''=g q$ with $g$ a Laurent polynomial. In fact $\det(q,q'')=0$ and $g=\det(q'',q')/\det(q,q')$. Comparison of largest and smallest exponents in either nontrivial component forces $g$ constant, negative by periodicity. The primitive period is $2\pi$. Hence in fixed planar coordinates, after a shift of the common time origin,
$$
                   q=(a\cos\theta,b\sin\theta),\qquad
                   a,b>0,\qquad a\ne b.                            \tag{4}
$$
An orientation of the frame with this representation is understood. Equality of the two axes would give constant $F$. The center in (4) is the time mean, and $\sigma=A/(ab)$ is constant.

## 3. Exclusion when nearby orbits are planar

Use the frame in (4), with normal $n$. On the torus write
$$
      X_y=\sigma Jq+\lambda n,\qquad
      \lambda=v+p_1\cos\theta+p_2\sin\theta,\qquad X_s=U+w n
$$
with $U$ planar. Nearby planarity implies that $w$ has degree at most one by differentiating the plane equation, since at the trace the position in the plane has only the fundamental frequency. The determinant in (1) gives
$$
        H=\sigma (V\cdot q)w-\lambda\det(V,U).                     \tag{5}
$$
Here $V\cdot q=(b^2-a^2)\sin\theta\cos\theta$. In particular $\lambda$ cannot vanish at the four axis endpoints.

Suppose $\lambda$ has degree one at this label. Then (5) gives $\deg\det(V,U)\le2$ by taking Laurent degrees. If $U$ has degree $m\ge2$, the coefficient of order $m+1$ makes its top vector parallel to $q_1=(a,-i b)/2$. The force equation (1) at the same order makes it perpendicular to $q_1$, since the multiplier there is $m-1\ne0$ and the right side has degree at most two. This is impossible because $q_1^2\ne0$. Thus $U$ has degree at most one. At frequency one (1) now makes its constant vector perpendicular to $q_1$, hence zero. Therefore $\det(V,U)$ has period $\pi$. Evaluate (5) at opposite axis endpoints. Since $H\ne0$, this gives $\lambda(0)=\lambda(\pi)$ and $\lambda(\pi/2)=\lambda(3\pi/2)$, forcing $p_1=p_2=0$, a contradiction.

So $p_1=p_2=0$ everywhere. The planes have fixed normal, since its derivative pairs trivially with both axes by these two vanishing coefficients. The center velocity $v n$ is then along a fixed line with $v$ nowhere zero, incompatible with periodicity in $y$. This excludes a transverse torus for all finite planar motion, using just the first variation in the neighboring family. It also recovers the Fourier-parametrized part of [X169's ellipse theorem](../X169/ellipse.md) directly. For resonance the accepted [X169 planar result](../../knowledge/graph/f8a0624e.md) applies, giving $B=c\nabla\phi$. This proves Theorem C.

## 4. A continuation lemma for arbitrary finite support

**Lemma 2.** Suppose the Cartesian trajectories have finite magnetic-time support as in §1, without a bound of two. Suppose one invariant regular torus is rotational and carries a rotational trace with both azimuthal and meridional speeds nonzero. Then the physical rotation $R$ commutes with $B$ throughout the connected analytic domain. This requires no symmetry of $Q$.

First consider the trace orbits. Take the rotation line as vertical and the same coordinates $r,\phi,z$ as in [rotation.md](rotation.md). By closedness of $B^\flat$ on the torus the physical angular momentum $B\cdot R=\ell$ is a nonzero constant. The normalized horizontal position $q=(X_1,X_2)$ thus has $\det(q,q')=\ell/\omega\ne0$, with prime denoting $\theta$ derivative and $\omega$ constant along an orbit. The Laurent argument leading to (4) gives
$$
             q=P\cos k\theta+Q_*\sin k\theta
$$
for independent fixed horizontal vectors $P,Q_*$ and integer $k>0$. Hence $r^2$ has degree $2k$ and period $\pi/k$, since constant $r$ on a meridionally traversing orbit is impossible. The height $z$ has the same period, possibly a smaller one. Indeed $z(\theta+\pi/k)-z(\theta)$ has zero integral and vanishes somewhere. Uniqueness for the rotational meridional velocity at that match gives equality for all time. Thus $k=1$ by primitivity and $z$ has degree $m\ge2$. The squared speed $F_B=|B|^2$ has degree exactly $2m$ because the vertical velocity has degree $m$ and the horizontal one has degree one.

Now put $D=[R,B]$. We will need that $D$ along normalized time is Laurent, and likewise its first nonzero transverse coefficient. Indeed the normalized flow map $\Phi_\theta(x)$ and its spatial derivatives are Laurent with common finite bounds by §1. So is $B(\Phi_\theta x)=\omega(x)\partial_\theta\Phi_\theta(x)$. The spatial derivative matrix of the flow has determinant one, hence Laurent inverse. By the chain rule $(\nabla B)(\Phi_\theta x)$ and then $D(\Phi_\theta x)$ are Laurent. Coefficients in a spatial Taylor expansion retain finite support.

As in [rotation.md, §1](rotation.md), take a defining coordinate $x$ with $Bx=O(x^2)$ and write $D=x^j D_0+O(x^{j+1})$ at its first nonzero degree $j\ge1$. Here $x$ is scalar, locally replacing the initial-point notation. Then $D_0$ is tangent by divergence. Its values along a trace orbit are Laurent since the flow of $B/\omega$ preserves $x$ to first order, so this is precisely the leading coefficient of $D$ composed with that flow. For $Q=p+F_B/2$ one has
$$
             \nabla(RQ)=\nabla_B D+\nabla_D B=O(x^j).
$$
The trace of $RQ$ is zero, so $RQ=O(x^{j+1})$ and the leading right side has zero tangential projection. The two tangential equations of Lemma 1 in [rotation.md](rotation.md) still hold. Thus $I=D_0\cdot B$ and $C=D_0\cdot R$ are constant on the orbit. By resolving the meridional component along that of $B$ one obtains
$$
           (r^2 F_B-\ell^2)(D_0)_z=(I r^2-\ell C) B_z.             \tag{6}
$$
The factor on the left has Laurent degree $2+2m$, while the right has degree at most $2+m$. A nonzero real Laurent polynomial has nonnegative degree, so $(D_0)_z$ vanishes. Then $I=C=0$ since $r^2$ varies and $B_z$ is nontrivial. This kills $D_0$ on every orbit. With no first nonzero degree, analyticity gives the result.
