# An affine line symmetry tangent to one angular torus

**CLAIM.** With arbitrary pressure in [Theorem E](lines.md), its conclusion holds for an affine line symmetry if it is tangent to one selected angular QS torus. In particular it holds if any line in the filling is nonclosed, whether the selected torus itself is rational or irrational.

## 1. Tangencies

Every affine vector field has a point of tangency with every smooth embedded torus bounding a solid torus. Otherwise choose the sign pointing strictly inward. The positive-time affine flow strictly maps the compact solid into its interior for every positive time by the boundary crossing direction. A fixed positive time gives a map $x\mapsto Lx+c$ whose iterates have bounded linear parts by taking differences of points in the solid, which has interior. More strongly all eigenvalues of $L$ have modulus less than one. Indeed choose a complex left eigenvector and project along it onto its image in $\mathbb C$ (a line or plane). The projected compact set with interior in its image is strictly mapped into its relative interior by the induced similarity. Diameters decrease strictly since two interior points cannot realize a positive diameter. Thus the modulus is less than one. Hence all iterates converge uniformly to the fixed point, which lies in the interior. An iterate would map the solid inside a ball in the solid and kill its fundamental group. But the time map is homotopic to the identity in the solid, a contradiction.

For an affine $K$ with (1) of lines.md, $Ks$ is invariant along magnetic lines for a supplied regular label $s$. Thus on any irrational torus it is constant, and zero by the preceding argument. If any trajectory is nonclosed the irrational tori are dense by [M180 Lemma 3.2](../M180/proof.md). Then $K$ preserves every supplied torus. For the rest of the proof only tangency on one selected torus $S$ will be used.

## 2. Tangential force equations

Write $K=Mx+a$. The complete affine flow preserves $S$ since it is tangent there. The convex hull of $S$ has interior, and the affine flow group is bounded by taking differences and then the image of one point. As in [affine §2](affine.md), $M$ is conjugate to a skew matrix. A nonzero translation is impossible. After an affine change of coordinates the action is ordinary rotation about the vertical axis, with the original Euclidean metric given by a constant positive definite matrix $G$. Indeed the translation along the axis must vanish and the transverse translation can be absorbed by shifting the center. In these coordinates the torus is a surface of revolution disjoint from the axis. For example, an axis intersection would have horizontal tangent plane and locally give an endpoint of the meridional quotient. The quotient is a compact connected one-manifold, so with an endpoint it would be an interval with two ends, giving a sphere on rotation.

First suppose the span of the values of $B$ on $S$ is three-dimensional. Write the rotation matrices as $R_t$, put $H_t=R_t^T G R_t$ and let $\varphi_t^*B=f B$. Since the pressure pulls back to a constant on $S$, the calculation of [affine (1)](affine.md) holds for the **tangential** one-forms,
$$
      (i_B d\alpha_{H_t})|_{TS}=(B^T H_t B)\,d_S\log f .
$$
Here $\alpha_{H_t}$ means the covector given by the matrix $H_t$ applied to the coordinate vector of $B$. The same coprimality argument along a line applies on $S$, using just the rotation Laurent parameter. Thus $d_S\log f$ is Laurent polynomial in rotation time at every point.

A small refinement covers $S$ only smooth. We show for a generic point of $S$ that the highest positive degree of $B^T H_t B$ equals that of $H_t$, if the latter has positive degree. At degree two the coefficient, when present, is a nonzero constant times $(B_1+i B_2)^2$ or its conjugate. At degree one it is a nonzero constant times $(B_1+i B_2)B_3$ or its conjugate. No open subset of $S$ can have $B_1=B_2=0$, since time analyticity would give a bounded complete line of purely vertical velocity. To treat $B_3=0$ on an open subset, first note that the vanishing is invariant under the rotation group by line symmetry. If it holds on an open band, every magnetic trajectory there stays at fixed height wherever it starts there, by time analyticity. For any one of these trajectories its projection to the meridional circle is an orbit of a one-dimensional autonomous direction field, up to positive time change. This follows by scaling $B$ to be unit in the auxiliary rotation-invariant Euclidean metric of the new coordinates. That unit direction commutes with the rotations, so projects to a vector field on the circle. A nonstationary projected trajectory must traverse this circle by recurrence, and so its height cannot be fixed. Thus $B$ would be azimuthal on the band. The projected vector field would have a zero and therefore, by recurrence of every trajectory, be identically zero. This contradicts full span.

Consequently comparison of the highest and lowest exponents forces $d_S\log f$ constant in the rotation parameter at the generic points, as in affine §1. It is zero at the identity, hence zero everywhere by continuity. The scalar $f$ is constant over $S$ at each time, so it is one by periodicity and the group law. In particular $B$ itself on $S$ is rotationally invariant in these coordinates.

Use cylindrical meridional parameter $s$ on $S$ (now unrelated to the supplied label), notation $r=r(s),z=z(s),\phi$, and write $B=u_r e_r+u_\phi e_\phi+w e_z$ with invariant components. Each coefficient of $\alpha_{H_t}|_{TS}$ is closed in its Fourier expansion in $t$, since its exterior derivative kills the nonvanishing tangent $B$. If there is horizontal anisotropy the second harmonic gives closedness of
$$
     (u_r+i u_\phi)e^{i\phi}\,d(r e^{i\phi})
$$
up to a nonzero scalar or conjugation. This says $(u_r+i u_\phi)/r$ is constant in $s$. At a radius extremum $u_r=0$, so $u_r=0$ everywhere. The projected velocity must then vanish on an arc where $r'\ne0$, hence everywhere by recurrence as above, contrary to full span.

If there are mixed vertical and horizontal terms, the first harmonic gives closedness of
$$
             w\,d(r e^{i\phi})+(u_r+i u_\phi)e^{i\phi}\,dz .
$$
Hence $r w'=(u_r+i u_\phi)z'$. Taking real parts and differentiating along the magnetic flow gives $r B(w)=u_r w=w B(r)$. Thus $w/r$ is constant along each line. Since $r>0$, any nonzero value would make height strictly monotone, contradicting recurrence. This contradicts full span. Consequently $G$ is rotation invariant and $K$ is Killing in the original metric.

## 3. Proper span on the selected torus

The span of the velocities on $S$ is a nonzero invariant subspace of the rotation matrices. A one-dimensional span would give straight trajectories. The only invariant real plane is horizontal. In that case the projection argument above gives purely azimuthal lines. A transverse angular QS torus with such orbits is impossible by [X169 turning §3](../X169/turning.md). In the original Euclidean metric the individual curves are planar with parallel planes; the section height has a stationary point. That argument only needs the family on the selected torus.

For resonance, write $E=(\cos\phi,\sin\phi,0)$ and $T=E_\phi$. Then $B=c(s)T/\sqrt{G(T,T)}$ by constant speed on each orbit. The closed form $\alpha|_{TS}$ has components
$$
      c(s)r\sqrt{G(T,T)},\qquad
      c(s)\big(r'G(T,E)+z'G(T,e_z)\big)/\sqrt{G(T,T)}
$$
in the $\phi,s$ directions respectively. Integrating the first in $\phi$ gives $cr$ constant. The second component must therefore be independent of $\phi$. Its numerator has zero angular mean, so it vanishes. The two harmonics are distinct, and $r'$ and $z'$ are each nonzero somewhere. Both horizontal anisotropy and mixed terms vanish.

We have obtained a physical Killing field in all cases. The end of [lines.md](lines.md) proves the symmetry conclusion.
