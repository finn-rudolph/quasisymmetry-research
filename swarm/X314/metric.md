# The affine problem with variable magnetic time

Here and in the related files the target is to remove the restrictions on $M$ in [Theorems E–G](lines.md). We give reductions for the as yet untreated case, all as **CLAIM** for review.

## 1. Standing assumptions and two equations for the metric

Use the hypotheses of [Theorem E](lines.md) with $K=Mx+a$ affine, $[K,B]=u B$, $Du=0$ for $D=B\cdot\nabla$. Assume a single nonconstant angular QS torus. By the reductions already proved, we study only the following case.

* All lines close, pressure is nonconstant, $u$ nonconstant and $DF\not\equiv0$ for $F=|B|^2$. Both $B$ and $g=D B=\nabla Q$, $Q=p+F/2$, have values spanning space. Indeed a constant direction orthogonal to the accelerations is also orthogonal to the velocities by boundedness.
* $M$ is outside the uniaxial case of [axial-scale (1)](axial-scale.md). The variable-$u$ part there uses only one angular torus.

Use linear Cartesian coordinates, possibly oblique, with constant metric matrix $G$. Continue to use the **vector** of acceleration components $g$, so $dQ=G g$ in column notation. Put $N=dg$ for its derivative matrix. With $\varphi_t$ the affine flow,
$$
  L_t=e^{tM},\quad H_t=L_t^T G L_t,\quad C_t=H_t^{-1},\quad
  \varphi_t^*B=f_t B,\quad A_t=d\log f_t .
$$
Here $D f_t=0$ by divergence. Newton's equation gives
$$
      K g=M g+2u g,\qquad d(Q\circ\varphi_t)=f_t^2 H_t g .
$$
Consequently
$$
 d(H_t g)+2 A_t\wedge H_t g=0,\qquad
           \sum_{ij}(C_t)_{ij}\,(g\times\partial_j g)_i=0 .        \tag{1}
$$
In the second formula use the usual three-component alternating symbol on the coordinate columns. Indeed take the wedge with $H_t g$ and use $(H_t g)\times(H_t\partial_jg)=\det(H_t) H_t^{-1}(g\times\partial_j g)$. The second identity is linear in $C_t$, and unaffected by any pointwise rescaling of $g$. Let $\mathcal W$ denote the real span of all $C_t$.

As in [axial-scale §2](axial-scale.md), pulling back force balance and operating by $\mathcal L_B$ gives
$$
        D(B^T H_t B) A_t = \mathcal L_B(i_B d(H_t B)).              \tag{2}
$$
These are local identities at small times. After eliminating $A_t$ by (2), they and the identities $d A_t=0,\ A_t(B)=0$ hold as rational functions of the entries of $H_t$ for all times where defined. More precisely, clear denominators and use the analytic identity theorem in time. Complex times are allowed for these polynomial identities. There is no assumption that the field or affine comparisons themselves exist at those times.

## 2. A rank-one limit

Suppose a projective limit of $H_t$ is $v v^T$ for a constant covector column $v$, possibly complex. This means some complex scalar multiples tend to that matrix. Write $y=v^Tx$, $B_y=D y$, $g_y=D^2y$. On any open set where $B_y g_y\ne0$ take the limit in (2), whose denominator after rescaling tends to $2B_y g_y$. The resulting $A_*$ is closed and annihilates $B$. The first equation of (1) gives
$$
    2 A_*=-\frac{d g_y}{g_y}+c\,dy,\qquad
    c=\frac{Dg_y}{B_y g_y},\qquad dc\wedge dy=0 .                  \tag{3}
$$
If $K y=m y+b$ for constants $m,b$, then $K c=-m c$, by $K B_y=(m+u)B_y$, $K g_y=(m+2u)g_y$, $Du=0$. Hence if $m\ne0$ and the origin of $y$ is shifted to absorb $b$,
$$
                    y\,Dg_y=n B_y g_y                              \tag{4}
$$
for a constant $n$. Indeed $d(yc)=0$, since it is proportional to $dy$ and annihilates $K$. Continue (4) from any such open set by analyticity. If $m=0$ and $b\ne0$, $c$ is constant by the same reasoning.

For **real** $v$, there is an open patch of a plane $y=\mathrm{constant}$ with $g_y=0$. Choose a line with nonconstant $y$ and a maximum of its positive velocity $B_y$. There $g_y=0$ and $B_y\ne0$. Use $y$ and two line labels as coordinates near the point. In these coordinates (3) means $\partial_y\log|g_y|$ depends just on $y$ wherever defined. Thus $g_y=h(y)\sigma$ with $\sigma$ constant on lines. To see the conclusion through a zero, choose a nearby value where $g_y$ is nonzero on the reference line and an open label patch. The ratio to the reference profile is locally independent of $y$ there and the resulting equality continues to the original point by analyticity. This proves the patch assertion. In particular $m=0,\ b\ne0$ is impossible for a real rank-one limit, since constant $c$ would give only exponential profiles without zeros.

For $m\ne0$ real the patch must have $y=0$ by (4). The vanishing order there is $n$, a positive integer. On any nonconstant $y$ trajectory one has
$$
                       D^2y=-\sigma y^n                            \tag{5}
$$
for a nonzero constant $\sigma$ on that line by (4) and time analyticity. Periodicity forces $n$ odd, $\sigma>0$ and both signs of $y$. If $n=1$, the coefficient is locally a flux function wherever a nonconstant line is considered, since $\sqrt{\sigma}\,T$ is a positive integral multiple of $2\pi$ and $T$ is a flux function. The ratio $-g_y/y$ continues analytically over the whole solid in this case. Indeed on a component of the plane section, if $B_y$ is not identically zero, (4) gives $g_y=0$ there by density. If $B_y$ is identically zero, the plane patch is invariant and again $g_y=0$. Divide the analytic function by $y$. Hence $\sigma$ is a flux function everywhere on the regular part by continuity and density. In particular $d\sigma=0$ along the axis by [the two-ray argument](lines.md).

Two useful consequences follow.

* If the **direction** of $g$ is independent of one real coordinate $x_i$ on an open set, and $y=x_i$ gives a real rank-one limit with $K y=m y+b$, then the metric dual of $dy$ is a right eigenvector of $M$. Indeed $g\times\partial_i g=0$ continues. On the plane patch just obtained all components of $g$ vanish. Otherwise movement in $x_i$ near a nonzero point preserves the zero component $g_i$ on a volume. At a generic point of this patch the first nonzero normal term of $dQ$ is proportional to $dy$, by a Taylor expansion of $Q$ from its constant value there. The first equation of (1) at leading order, one power lower, makes $H_t G^{-1}dy$ parallel to $dy$ for all small $t$. Differentiation at zero and $M^T dy=m\,dy$ give the assertion. This argument also shows directly that a plane of zeros of $g$ normal to a left eigenvector requires that eigenvector's metric dual to be a right eigenvector.
* Suppose in **orthogonal** coordinates $g_h=\mu(x)(x_h-o)$ on an open set, with $h$ the two horizontal coordinates. This radial relation continues, and off the center line $\mu$ is analytic and invariant under local horizontal rotations by $dQ=Gg$. If some real horizontal $y$ through $o$ is a rank-one limit with $K y=m y$, $m\ne0$, then $n=1$. Indeed $g_y=\mu y$ and the higher-order alternative would force $\mu=0$ on an open plane through the center line by (5), using the transverse crossings in the patch argument. Rotation then gives an open volume of zeros. Thus $D\mu=0$. If moreover $g=\mu\nabla U$ locally for some potential $U$, then $\mu$ is constant. In fact $d\mu\wedge dU=0$ and $D U\ne0$ generically by $DF\not\equiv0$.

## 3. A pencil of planes and a central force

No angular torus as above is possible if $x_1 B_2-x_2 B_1=0$ in some orthogonal coordinates. Indeed the identity continues. The solid avoids the line $x_1=x_2=0$, since differentiating there gives $B_1=B_2=0$, making it an invariant straight line, impossible for a complete bounded nonvanishing trajectory. The angle about the line therefore lifts to a real function on the solid. It has zero winding along a closed magnetic orbit, which represents a nonzero multiple of the longitude by [finite §1](finite.md), hence zero winding on a generator of the solid. Its lift is a submersion with planar level sheets, constant on magnetic lines. Apply [X169 turning](../X169/turning.md) and the span hypothesis.

We can also exclude a central force $g=\mu(x)(x-O)$ on any open set in the standing case. Continue the radial relation and put $X=x-O$ in orthonormal coordinates. Every line has constant nonzero angular momentum $X\times B$. Vanishing on a trajectory would make it locally straight wherever $X\ne0$, impossible by time analyticity and boundedness. Thus $\mu$ is analytic throughout and a local function of $|X|^2$. The equation $K g=M g+2u g$ forces $K(O)=0$ and $K\mu=2u\mu$.

The unit plane normal $n=(X\times B)/|X\times B|$ has rank two as a map to the sphere. Indeed its differential has the same image along any magnetic trajectory by flow invariance, and
$$
                  X\cdot dn(Y)=-n\cdot Y
$$
for every spatial vector $Y$. An image of dimension at most one is impossible since the direction of $X$ sweeps the whole circle in the plane during the orbit. Its angular speed is $|X\times B|/|X|^2>0$.

Choose an open family of lines with $u\ne0$. At a maximum of $|X|^2$, $\mu<0$ by the second derivative, and its derivative with respect to $|X|^2$ is nonzero since $K\mu=2u\mu$. There $D\mu=0$, hence $D(\mu\circ\varphi_t)=0$ for all small $t$ by $\mu\circ\varphi_t=f_t^2\mu$. It follows that $B^T H_t X=0$ there. Thus all the symmetric forms $H_t$ restricted to that orbit plane have a common orthogonal eigenbasis. The same holds for $S=(M+M^T)/2$ by differentiation.

For fixed $t$ the commutator of the restrictions of $S,H_t$ vanishes for an open family of planes, hence all planes by analyticity in their normals. Therefore $H_t$ lies in the span of $I,S$ when $S$ is nonscalar. For detail, coordinate eigenplanes of $S$ eliminate cross terms between distinct eigenspaces. If one eigenvalue is double, rotate within its plane to diagonalize $H_t$ too. In a common eigenbasis compress to the plane perpendicular to $(1,1,1)$, where commutation says the determinant with rows $(1,1,1)$ and the two lists of diagonal entries is zero. This proves the assertion. Two differentiations at zero give $4S^2+2[S,W]$ in the same span, $W=(M-M^T)/2$. Its off-diagonal entries force $[S,W]=0$ and its diagonal entries force at most two eigenvalues. This is the excluded uniaxial form.

## 4. Inverse span of dimension at least five

This case always reduces to the central force. In orthonormal coordinates $N$ is symmetric. By (1),
$$
              A=\operatorname{sym}([g]_\times N)\ \perp\ \mathcal W ,
$$
where $[g]_\times v=g\times v$. If $A$ is ever nonzero it is locally proportional to a fixed nonzero symmetric matrix $P$. Then $g^T P g=0$ and $N P g=0$. Take a point with $P g\ne0$, since otherwise the acceleration values have proper span. In a frame with $g$ along the third axis and $Pg$ along the first, $N$ has first row and column zero. The only possible entries of $A$ are then in positions $12,13$ and their transposes. Hence $P$ has rank two. Its quadratic zero set is a union of two planes. Analyticity forces a fixed linear relation on $g$, impossible.

Thus $A=0$, so $N$ is a scalar matrix plus a multiple of $gg^T$ where $g\ne0$, by commutation with $[g]_\times$. For $n=g/|g|$ this gives
$$
                        dn=h(I-n n^T).
$$
Equality of mixed derivatives implies $\nabla h=-h^2 n$. Indeed use two distinct tangential directions to obtain zero tangential derivatives, and a tangential direction with $n$ for the remaining derivative. Constant direction is excluded by span, so on an open set $h\ne0$ and $d(x-n/h)=0$. This gives the forbidden central acceleration, completing this reduction.
