# A return condition at a single coincidence of two force-free fields

**CLAIM. Theorem S.** Consider two distinct real analytic force-free fields $B,\widetilde B$ in a common connected neighborhood of a regular closed orbit. Assume both are solenoidal and nonvanishing, all nearby lines of both close in regular torus collars, and the fields have identical strength **in space** in the neighborhood. If they agree at one point of the orbit, they share the orbit by the Newton equation. Suppose their current factors $\lambda,\widetilde\lambda$ there have the same strict sign. Then

1. The coincidence is isolated on a transverse disk. The difference, projected onto the plane normal to the field, has strictly negative index there, the negative of its order of vanishing.
2. On the common orbit the mechanical equation $\ddot X=\nabla Q$ with $Q=|B|^2/2$ has **identity linear return on the four-dimensional fixed-energy variation space modulo the flow**. This concerns all variations of the mechanical equation in that space, including those outside the graphs of the magnetic fields.
3. In a parallel orthonormal normal frame the holonomy is $\pm I_2$, and the normal Jacobi equation separates into two scalar equations. In particular the restriction to the normal planes of the Cartesian Hessian of $1/|B|$ is diagonal in this parallel frame for the whole orbit. At contact of order greater than one it is scalar.

With just one such field $B$ and a Euclidean Killing field $R$ preserving strength, the same conclusions hold for the zeros of $D=[R,B]$ if it is not identically zero and $\lambda\ne0$ on the orbit. This extends [Lemma 9](normal-frame.md) to varying speeds, with the higher-order alternative retained.

## 1. Normalization of the mechanical equation

Write $b=|B|$, $e=B/b$, $g=\nabla Q$, $A_3=\nabla B$, $N=\nabla^2 Q$, and let $\perp$ mean orthogonal projection (on both slots for a matrix). A dot denotes magnetic time and a prime will denote arclength along the orbit. Work in a positively oriented orthonormal parallel frame of the normal plane. Its derivatives along the orbit are purely tangent. Put $A=(A_3)_\perp$. We have
$$
     A_3 B=A_3^T B=g,\qquad
     \operatorname{tr}A=-\dot b/b,\qquad A_{21}-A_{12}=\lambda b .
$$
For an equal-energy mechanical variation $Y$ along $B$, i.e.
$$
         \ddot Y=N Y,\qquad B\cdot\dot Y=g\cdot Y ,
$$
write $Y=z+\tau B$ with $z$ normal. Then
$$
         \dot\tau=2g\cdot z/b^2,\qquad
         \ddot z=\left(N_\perp-3g_\perp g_\perp^T/b^2\right)z          \tag{1}
$$
where the second equation uses normal **components**. Indeed the normal projection of the second ambient derivative of $z$ has the additional term $-g_\perp(g\cdot z)/b^2$, and the projection of $2\dot\tau\,\dot B$ contributes $4g_\perp(g\cdot z)/b^2$. The map to normal position and its component derivative identifies the four-dimensional quotient in the theorem with the Cauchy data of (1). For example there are five independent equal-energy data, and the kernel consists precisely of constant multiples of $B$. The matrix in (1) is $-b^3(\nabla^2 (1/b))_\perp$.

Magnetic variations solve $\dot Y=A_3 Y$. They have fixed energy and their normal components satisfy $\dot z=A z$. These two independent solutions return to identity geometrically, by the primitive period in the regular closed collar (differentiating its exact time return adds only a tangent term). Set
$$
     v=\sqrt b\,z,\qquad S=\frac{A+\dot b I_2/(2b)}{b}.
$$
Then $v'=S v$ on this magnetic subspace, where $\operatorname{tr} S=0$ and $S_{21}-S_{12}=\lambda$ is constant along the orbit. In the parallel frame the return matrix is orthogonal. In these units (1) becomes $v''=\mathcal N v$ with $\mathcal N$ equal to the matrix in (1) divided by $b^2$, plus a scalar matrix. This follows by the chain rule, since $d/dt=b\,d/ds$ for arclength $s$. In particular
$$
                             \mathcal N=S'+S^2                     \tag{2}
$$
by the two independent magnetic solutions.

## 2. A constant traceless matrix

The difference $D=B-\widetilde B$ obeys $\nabla_B D=-(\nabla\widetilde B)D$ and $\operatorname{div}D=0$, since the two accelerations agree in space. Also $D\cdot(B+\widetilde B)=0$. In the infinitesimal case $\nabla_B D=-A_3 D$ and $D\cdot B=0$. Take the least nonzero normal degree $j\ge1$ of $D$ at the coincidence, finite by analyticity. It persists along the orbit by invertible linear transport, as in [Lemma 9 §2](normal-frame.md). Its homogeneous term $V$ acts from the normal plane to itself with trace-free differential. In Cartesian Taylor terms the leading polynomial has no dependence on the tangent displacement, by the differential equation for $D$.

At any normal displacement take the leading matrix of $\nabla D$, propagated along nearby trajectories of $B$, and project to the parallel normal frame. Denote it by $M$. Equivalently take a variation starting at displacement $\epsilon u$, extract degree $j-1$ of the Jacobian on the varying orbit, and start with $M(0)=dV(u)$. This coefficient annihilates the tangent and has normal image by the preceding properties, and is trace-free. Differentiating the transport equation yields
$$
                  \dot M=-\widetilde A M-M A ,
$$
since the terms containing $D$ have order $j$. For $j=1$ in the finite-difference case $\widetilde A=A-M$. In every other case take $\widetilde A=A$. Thus with $A_*= (\widetilde A+A)/2$ the equation is $\dot M=-\{A_*,M\}$. By the two-dimensional anticommutator identity and $\operatorname{tr}M=0$ it follows that
$$
        \mathcal M=M/b\ \text{is constant},\qquad
             \operatorname{tr}((S+\widetilde S)\mathcal M)=0 .       \tag{3}
$$

Take a nonzero such matrix. Rotate the parallel frame to give its symmetric part zero diagonal. The common diagonal of $S,\widetilde S$ then consists of $a,-a$. Write
$$
        S=\begin{pmatrix}a&-c\\d&-a\end{pmatrix},\qquad
        \widetilde S=\begin{pmatrix}a&-\tilde c\\\tilde d&-a\end{pmatrix}.
$$
Both off-diagonal pairs are constant. In fact their sums $c+d,\tilde c+\tilde d$ are the respective constant multipliers, and the differences between fields are constant by (3). The remaining linear constraint in (3) fixes both entries of $S+\widetilde S$, since $\mathcal M$ cannot be pure skew (the two multipliers have nonzero sum). Furthermore $cd>0$. If they have opposite signs the system $v'=S v$, after possibly one sign change of coordinates, has strictly positive off-diagonal entries. Its fundamental matrix has strictly positive entries over a positive time by integrating factors, precluding orthogonal return. If their product is zero the system is triangular with one nonzero entry off the diagonal, equally impossible by direct integration. The same holds for the second field.

Thus $\det\mathcal M<0$. In the finite first-order case (3) gives $cd=\tilde c\tilde d$, so
$$
        \det\mathcal M=(c-\tilde c)(d-\tilde d)
                       =-(c-\tilde c)^2 d/\tilde c<0
$$
using the common sign condition. In the other cases, for $\mathcal M_{12}=l_1,\mathcal M_{21}=l_2$, (3) gives $d l_1=c l_2$, with the same strict determinant sign.

## 3. Holonomy, the full return, and index

The matrix $\mathcal M$ commutes with normal holonomy since the leading derivative returns as a tensor after following each initial displacement. For $j>1$ this uses the identity geometric return of normal variations of $B$ in §1. The nonzero symmetric traceless part forces that holonomy to be $\pm I_2$. Thus the first-order system $v'=S v$ has return the same sign of identity in the parallel frame. Equation (2) reads
$$
               \mathcal N=(a^2-cd)I_2+\operatorname{diag}(a',-a').
$$
Every solution of the scalar first-coordinate equation is the first coordinate of some solution of $v'=S v$, since $c\ne0$ permits arbitrary initial value and derivative. The same holds for the second coordinate since $d\ne0$. All solutions of the full normal equation therefore return with this sign, including their derivatives (the coefficients of $S$ return since holonomy is scalar). Undoing the sign and change of units gives identity geometrically, proving parts 2 and the diagonal assertion of part 3.

For $j>1$ the leading matrices span at least two dimensions, since a Jacobian everywhere proportional to one invertible matrix is constant by equality of mixed derivatives after multiplying by the inverse. The trace constraints (3) then force $S$ into a fixed line of traceless matrices and hence to be constant by its fixed nonzero skew coefficient. Thus $\mathcal N$ is scalar, as claimed. Also $S^2=-\omega^2 I$ with $\omega\ne0$, since a constant nonzero trace-free matrix with exponential $\pm I$ over a positive interval must have purely imaginary nonzero eigenvalues. In linear coordinates conjugating $S$ to a scalar multiple of a quarter turn, (3) and zero trace force all the initial $dV(u)$ to be symmetric traceless. In these coordinates $V$ is a nonzero constant times $\bar z^{\,j}$ in complex notation by the Cauchy–Riemann equations. Hence the zero is isolated on the section and has index $-j$. For $j=1$ this follows directly from the determinant sign. Conjugation of the coordinates on both planes does not change this index.

This proves Theorem S. In particular, with closed lines, constant pressure and rotational total pressure, any exceptional orbit where $[R,B]=0$ in a field without that symmetry satisfies all conclusions by [Proposition 4](zero-current.md). On a compact regular torus such orbits are finite by isolation and local flow boxes. The two-field version applies also when distinct orbits match after a small rotation through a common rotational germ, on which the two fields have the same strength. Coincidence along a trajectory alone without this spatial agreement is insufficient for the proof.
