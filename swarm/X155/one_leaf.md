# A single leaf can supply the initial symmetry

**Additional CLAIM, internally checked.** In the angular setting of the [brief](BRIEF.md), it suffices that **one** regular torus and its scalar strength $|B|$ be invariant under all rotations about a fixed line. Then the same rotations preserve the field and the given tori throughout the filling. We still assume angular QS with the same marking on the whole regular interval. This is an implication for Question 1, with no assertion of continuation when QS itself holds on only one torus.

The main case below is $A=0$. Even one point where $B\cdot R=0$ suffices there on a torus of revolution. The nonzero case at the end uses S6's estimate. This file strengthens the starting condition of [the regular continuation theorem](continuation.md), and is not needed when symmetry is given on an open shell.

## 1. Meridional flow at zero pairing

Let the regular torus be a surface of revolution about the line of $R$, a generator of least period $2\pi$. It avoids the line. In fact a compact connected embedded torus of revolution has a closed plane meridian off the axis. If it met the line the orbit space would instead be an interval, capped by a disk at either end, giving a sphere. Locally at a fixed point the invariant tangent plane is perpendicular to the rotation line and the surface is a rotational graph.

At $A=0$, $B/|B|$ on this surface is a geodesic field. Its intrinsic acceleration is perpendicular to itself and has zero component along the perpendicular tangent $K$, by $\nabla_B B=\nabla(p+|B|^2/2)$ and $K|B|=0$. Thus $B\cdot R/|B|$ is conserved on its trajectories by the Killing equation of $R$. If this quantity vanishes anywhere, one whole meridian is a trajectory. Every trajectory with nonzero value would have azimuthal speed in arclength equal to the value divided by $\rho^2$. It would have to cross that meridian, impossible by uniqueness. Hence all trajectories are meridians.

Either of the following ensures the required zero.

* If $R|B|=0$ on the leaf then $K$ is parallel to $R$ wherever $d_S|B|\ne0$. Such a point exists.
* If the primitive $K$ circles have the homology class of the rotation circles up to sign, the metric dual on the surface of the unit geodesic field is closed. Evaluate its exterior derivative on the field and the unit perpendicular tangent to see this. Its period on $K$ is zero by orthogonality, hence so is its period on each rotation circle.

## 2. The speed of the generator on this torus

We now have $B=bT$ on the torus with $T$ the unit meridional tangent. Orthogonality gives $K=fR$, with $f>0$ by choosing the orientation of $R$. Since $K|B|=0$ and $[K,B]=0$, $b$ is independent of $\phi$ and $Tf=0$. Write $D=\partial_\phi$. Work with the actual primitive $\nabla\Psi=B\times K$, shifted to be zero on the leaf, and the rotational coordinate
$$
 x=\frac{\langle\Psi\rangle_D}{\langle f\rangle_D}.
$$
The brackets are physical azimuthal averages. On the leaf $\nabla x=b\rho N$, $N=T\times(R/\rho)$, and $\Psi=f(\phi)x+O(x^2)$. Use the frame and notation of [continuation.md §2](continuation.md#2-meridional-equations) with $\psi=x$, extending plane coordinates by $X=\ell N$, $Xx=1$. Coefficients in powers of $x$ are taken at fixed plane parameter and $\phi$. The notation $T$ on a coefficient at the leaf means the unit plane tangent there. In particular $T$ annihilates functions of $\phi$ throughout the collar.

Write $B=B_T T+B_N N+B_R R$ in this frame, and set
$$
 K=x a_1T+x d_1 N+(f+x u_1)R+O(x^2),\qquad A_1=A'(0)
$$
with the derivative in the actual primitive. Then $T\Psi=O(x^2)$, $D\Psi=x D f+O(x^2)$. By $K\Psi=B\Psi=0$, $B\cdot K=A(\Psi)$ and $B_R=O(x)$,
$$
 d_1=-\ell D f,\qquad B_N=O(x^2),\qquad
 B_R=\frac{x}{\rho^2}\left(A_1-\frac{b a_1}{f}\right)+O(x^2).
$$
Use $2S(B,\cdot)=-h\,d\Psi$, $S=\frac12\mathcal L_K g_{\rm Eucl}$, in the frame components listed after (5) in the main proof. The normal slot at order zero gives
$$
 b a_1=-h_0 f=:C(\phi),
$$
since $B h=0$. The tangent slots $T,R$ at order one give
$$
 T a_1=k d_1,\qquad
 b\rho^2 T u_1+D C+2(A_1-C/f)D f=(C/f)D f .
$$
In the second equation the right side is the defect term $-h_0 D f$. Integrating that equation after division by $b\rho^2$ over the closed meridian, and using the first one, gives
$$
 D C=(-2 A_1+3C/f)D f,\qquad
 g C=k D f/\rho,\qquad g=T\log b .                                  \tag{25}
$$
Fix a meridional position where $k\ne0$. Then $D f$ is a fixed real multiple of $C$. If the multiple is zero, $f$ is constant. Otherwise at an extremum of $f$ one has $C=0$, and smooth ODE uniqueness in (25) forces $f$ constant. Its positive sign and the least period give $f=1$. In particular $K=R$ on the single torus, and $x=\langle\Psi\rangle_D$.

## 3. Recovering all normal derivatives

Write $v=K-R=aT+dN+uR$. Suppose $v=O(x^j)$, $j\ge1$. All order statements below refer to smooth Taylor remainders. Our goal is to raise $j$ by one. The divergence equation gives $d=O(x^{j+1})$ since only $Nd$ can lower the order. Then
$$
 D\Psi=-\frac{a T\Psi+d N\Psi}{1+u}=O(x^{j+1}),\qquad
 \Psi-x=O(x^{j+1}),\qquad B_N=O(x^{j+1}).
$$
Here we used $T\Psi=O(x)$ first, then the zero average of $\Psi-x$, then $B\Psi=0$. Also $B_R=O(x)$, $B_T=b+O(x)$ and $h=O(x^{j-1})$ from the strain equation.

In the tangential strain slots, errors from the normal field and the defect are $O(x^{2j})$. At degree $j$ this gives
$$
 T a_j=0,\qquad \rho^2 T u_j+D a_j=0 .
$$
The subscripts denote Taylor coefficients. Integration over a meridian gives $D a_j=0$ and $T u_j=0$. The period of $K$ gives zero azimuthal means of $a_j,u_j$. Indeed in coordinates $(x,\theta,\phi)$ with $T=\gamma(x,\theta)\partial_\theta$, $\gamma>0$, the changes during one $K$ circuit are $O(x^{j+1})$ in $x$ and $O(x^j)$ in $\theta,\phi-\text{time}$. The leading changes of the latter two are $x^j$ times the integrals of $\gamma(0,\theta)a_j,u_j$ on the initial azimuthal circle, since $x$ changes by only a relative $O(x^j)$. The changes are zero in a lift by periodicity and continuity from $x=0$. Thus $a_j=0$, $u_j=u_j(\phi)$ has zero mean.

At the next order it is important to keep the normal field small even for $j=1$. The divergence and $K\Psi=0$ now give
$$
 d_{j+1}=-\ell D u_j/(j+1),\qquad
 \Psi=x+x^{j+1}u_j/(j+1)+O(x^{j+2}).
$$
The second formula uses the zero mean above. Consequently $T\Psi=O(x^{j+2})$ and $B_N=O(x^{j+2})$ by tangency. The pairing gives $B_R=A_1 x/\rho^2+O(x^2)$. In the normal strain slot the $T,N$ entry is $O(x^j)$ and the $R,N$ entry is $O(x^{j-1})$, multiplied by $B_R=O(x)$. Hence $h=O(x^j)$ and $T h_j=0$ by transport. The order-$j$ normal equation reads
$$
 (j+1)b a_{j+1}+j A_1 u_j=-h_j.
$$
It follows that $C=b a_{j+1}$ depends only on $\phi$. The $T,R$ equations at order $j+1$ are
$$
 T a_{j+1}=k d_{j+1},\qquad b\rho^2 T u_{j+1}+D C+2 A_1 D u_j=0 .
$$
For the $R$ slot both $hD\Psi$ and the product of $B_N$ with the $R,N$ strain are $O(x^{2j+1})$, strictly beyond the degree used. There is no contribution from the variation of $T$ on $u_j(\phi)$.

We obtain
$$
 D C=-2 A_1 D u_j,\qquad g C=k D u_j/((j+1)\rho) .
$$
Again fix any position with $k\ne0$. The equations are a constant real system with $D u_j$ a real multiple of $C$ and $D C$ a real multiple of $D u_j$. Its periodic solutions have $D u_j=0$, and the zero mean gives $u_j=0$. This completes the induction.

We have proved infinite-order agreement on the torus. Apply [the flat agreement result](continuation.md) on both sides to obtain an actual shell, then the interval conclusion there.

## 4. The nonzero-pairing case

Suppose $A\ne0$ on the torus and $R|B|=0$ there. On an open band of whole rotation circles with $d_S|B|\ne0$ write $K=fR$. In meridional arclength and azimuth the meridional component of $[K,B]=0$ shows that of $B$ is independent of $\phi$. Since $|B|$ is invariant and $B\cdot R=A/f\ne0$, the azimuthal component is independent of $\phi$ as well. Thus $f$ is constant around each circle and the least periods give $K=R$ on a band after a possible change of sign of $R$.

We explain why the one-sided proof in [S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L553), [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122) works from this band. Write $v=K-R$, $U=v-(B\cdot v/A)K$, $\mathcal H=p+|B|^2/2$, $u=U\mathcal H$. With Cartesian derivatives on components that proof gives
$$
 \operatorname{div}U=\ell_1 BU+\ell_0 U,\qquad
 B^2 U=-\nabla u+M_1 BU+M_0 U
$$
with smooth coefficients also when the phase speed vanishes. On the band $U=0$. For a regular defining function $x$ of the leaf with $Bx=0$, if $U=O(x^j)$ then $BU,B^2U=O(x^j)$, so $\nabla u=O(x^j)$ and $\operatorname{div}U=O(x^j)$. Thus the degree-$j$ coefficient of $U$ is tangent to the leaf and kills $\mathcal H$, since $u=O(x^{j+1})$. It is parallel to $K$ by strength variation, and perpendicular to $B$ by definition, hence zero. This proves flatness.

Extend $U,u$ by zero across the band from either side. These extensions are smooth and satisfy the same normalized equations. S6's weighted estimate starting at the normalized equations therefore gives $U=0$ locally, since on the band the field-line curvature is nonzero and its binormal is transverse by $A\ne0$ and $d_S|B|\ne0$. Apply it on the two sides. The rest is exactly S6's patch-to-shell argument. Around a full $K$ circle the primitive periods remove the factor between $K$ and $R$ where $U=0$. Magnetic-time analyticity extends equality when the phase speed is nonzero. On an open interval of zero phase speed the rotation from S6 Appendix B agrees on the patch. The other leaves follow by continuity. This gives the initial shell and completes the stated implication in both pairing cases.
