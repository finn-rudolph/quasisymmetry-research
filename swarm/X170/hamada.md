# A sheared collar cannot have a finite Fourier Hamada embedding

**CLAIM, internally checked.** Consider a smooth regular Euclidean MHD collar with the hypotheses of the [brief](BRIEF.md) on the regular tori, allowing arbitrary pressure, topology of the enclosed region, and rotational symmetry. Suppose it has smooth angles $y=(y_1,y_2)$ and a regular radial parameter $s$ in which
$$
             B=D=\omega(s)\cdot\partial_y,\qquad
             dV=H(s)\,ds\,dy_1\,dy_2,\qquad H\ne0 .               \tag{1}
$$
If the physical Cartesian embedding $X(s,y)$ is a trigonometric polynomial in the two angles on every leaf, then
$$
                             \det(\omega,\omega')=0.
$$
In particular the shear vanishes. There is **no** assumption of a common bandwidth, arithmetic type of the selected torus, analyticity, a QS interval, or a nonconstant strength. The same conclusion holds if the polynomial requirement holds on a residual set of leaves. This is a restriction on a family of embeddings at fixed shear. It is not a general impossibility proof, since a smooth or analytic embedding need not have finite bandwidth.

Compared with the Boozer result [embedding.md, §1](embedding.md), even a rotating equilibrium in the present chart is excluded at nonzero shear, the pressure need not vary, and the proof must deal with an apparent isochronous exception. The **two horizontal components balanced at an intermediate supporting direction** remove that exception in §4.

## 1. Setup and equations

Suppose there is shear somewhere. Shrink to an interval where $\omega,\omega'$ are independent. There is a subinterval with a common cutoff by Baire's theorem: for each integer cutoff the set of leaves satisfying it is closed, and the union contains a residual set. Shrink again to have constant actual support by removing the boundaries of the zero sets of the finitely many coefficients. Choose one irrational leaf here, meaning $\omega\cdot v\ne0$ for every nonzero integer vector $v$. This is possible because of shear. All degree comparisons below are on this leaf. The support of $X_s$ is contained in that of $X$.

The magnetic one-form is $\beta=DX\cdot dX$. Its exterior derivative has vanishing two-angle component since $J=\operatorname{curl}B$ is tangent to each torus. Its radial-angle components on our leaf are constant in $y$: $[B,J]=0$ by force balance, hence $D$ annihilates each angular component of $J$ in (1) by tangency, and (1) makes $\iota_J dV$ constant in angles. In particular
$$
 \det(X_s,X_{y_1},X_{y_2})=H,\qquad d_y\beta_{\rm tan}=0,\qquad
              (d\beta)_{s i}=J_i(s),\quad i=1,2,                 \tag{2}
$$
where $J_i$ in this proof names the components of the two-form. The tangential identity holds on the interval and may be differentiated in $s$.

We work in complex Laurent polynomials with the bilinear dot product. Frequencies are points of $\mathbb Z^2$ and the degree in a direction is the largest scalar product with that direction, extended additively to rational quotients. The convex hull of the support of $X$ is a centrally symmetric polygon with zero in its interior by reality and immersion. In a direction normal to an edge, all the terms on that edge are retained in the leading part. Products of scalar leading parts are nonzero even in a tie.

## 2. The edge equations

Take an edge with first vertex $k$ and primitive step $e$ toward the other endpoint. They are independent by the interior condition. Write its leading part as $e^{ik\cdot y}P(z)$, with $z=e^{ie\cdot y}$ and $P$ a vector polynomial. Put
$$
 L=z\partial_z,\qquad a=\omega\cdot k,\qquad b=\omega\cdot e,\qquad
 U=aP+bLP,\qquad Q=P\cdot P .
$$
Here $b\ne0$. In the linear angles $k\cdot y,e\cdot y$ the leading derivatives are $iP,iLP$ after removing the common monomial. The top angular components of $\beta$ at the doubled edge are $-U\cdot P,-U\cdot LP$ and the radial one is $i U\cdot P_s$. The top volume term at the tripled edge is zero. Consequently (2) gives
$$
 \begin{split}
        (LP)^2&=P\cdot L^2P,\\
        \det(P,LP,P_s)&=0,\\
        b\big((LP)\cdot P_s-P\cdot LP_s\big)
                    &=a'Q+b'(LQ)/2 .                             \tag{3}
 \end{split}
$$
Indeed $2U\cdot LP=L(U\cdot P)$ gives the first equation, and $2U\cdot P_s=(U\cdot P)_s$ the last. The first equation holds on a neighbourhood since $b$ stays nonzero. Primes denote radial derivatives.

**Edge lemma.** Either $Q=0$ with the entire edge on a single complex null line, or $Q$ is a monomial and all coefficients except a single non-null coefficient lie on a common null line perpendicular to that coefficient.

If $Q=0$, the first equation gives $(LP)^2=0$ and $P\cdot LP=0$ by differentiation. Orthogonal null vectors in dimension three are dependent, so the projective direction of $P$ is constant. If $Q\ne0$ and $P,LP$ were dependent, $P$ would be a scalar polynomial times a constant non-null vector. The first equation would make the logarithmic derivative of the scalar constant, forcing a monomial, impossible for an edge.

Thus for $Q\ne0$ write $P_s=\alpha P+\gamma LP$ with rational functions of $z$ by the determinant equation. The last relation in (3) and the radial derivative of the first give, respectively,
$$
 (a'+bL\alpha)Q+(b'+bL\gamma)(LQ)/2=0,\qquad
 (L^2\alpha)Q+(L^2\gamma)(LQ)/2=0 .                              \tag{4}
$$
In the second calculation terms proportional to $\gamma$ vanish by applying $L$ to the first relation of (3). Differentiating the first relation of (4) by $L$ and subtracting $b$ times the second gives the same linear equation in $a'+bL\alpha,b'+bL\gamma$ with $Q,LQ$ replaced by $LQ,L^2Q$. If $Q L^2 Q-(LQ)^2\ne0$ identically as a rational function, both coefficients must vanish. But $L$ on rational functions cannot yield a nonzero constant, by its constant Laurent coefficient at zero. This forces $a'=b'=0$, impossible. Therefore $Q$ is a monomial $c z^j$.

Put $Y=z^{-j/2}P$, using a double cover if necessary. Then $Y^2=c\ne0,\ (LY)^2=0$ by (3). The nonzero null vector $LY$ is perpendicular to $Y$, and $L^2 Y$ is perpendicular to both. Hence $L^2Y$ is proportional to $LY$. Its direction is constant and $Y$ runs on an affine null line. Its constant coefficient must exist and be non-null, perpendicular to the varying null direction, as otherwise $Y^2$ could not be the nonzero constant $c$. All other coefficients are on that null line. This proves the lemma.

## 3. A non-null vertex and its two sides

If every vertex were null, the edge lemma would identify a common null direction all around the polygon, even when some edges have a non-null *interior* coefficient. Opposite vertices are conjugate, so this is impossible: $v\cdot\bar v>0$ for a nonzero vector. Thus some vertex $k$ has $X_k^2\ne0$. By the constant coefficient in (3) for an edge starting there,
$$
                              \omega'\cdot k=0 .
$$
All non-null vertices are thus collinear, so they are exactly $k,-k$. Along each of the two polygonal chains between them the null vertex coefficients have one common direction by the lemma. Both chains contain at least one other vertex, by central symmetry and nonempty interior. The directions are conjugate by reality, and $X_k$ is perpendicular to both by the adjacent edges. In particular $X_k$ is a complex multiple of a real vector.

Choose fixed real Cartesian axes on this leaf with this vector vertical. Write $X=(X_1,X_2,Z)$ and $P_+=X_1+iX_2,\ P_-=X_1-iX_2$. At one edge issuing from $k$ all the other terms are present only in $P_+$, at the other only in $P_-$. Indeed the only horizontal null lines are the two coordinate lines in this representation. Let $x,u$ be an integral unimodular pair of angles for which $k=(k_0,0)$, $k_0>0$. Write $D=\nu\partial_x+q\partial_u$, so $\nu'=0$ and $q'\ne0$ at the chosen leaf. Signs of the density can be adjusted to this order of angles.

## 4. Balancing the two sides

Take supporting directions $(1,t)$ in the **open** normal cone of $k$. This is an interval between the normals of the two adjacent edges, normalized to first coordinate one since their value on $k$ is positive. The degree of $X$ is $d=k_0>0$, attained uniquely by the vertical coefficient at $k$. Define
$$
                 r_\pm(t)=\deg_{(1,t)}\partial_u P_\pm .
$$
Both are finite continuous piecewise linear functions. At one boundary of the interval the plus degree is $d$ and the minus degree strictly smaller, and at the other the reverse holds, by §3. Hence at an interior direction
$$
                          r_+=r_-=r<d .
$$
Moreover $r\ge0$ by reality: the frequencies of the minus derivative are precisely the negatives of those of the plus derivative.

At this direction $\deg Z_u<r$. Otherwise take an off-$x$ leading frequency $l$ of $Z$ with $l_u\ne0$ and degree $w\ge r$. In the angular equation
$$
                  X_x\cdot D X_u-X_u\cdot D X_x=0
$$
the frequency $k+l$ of degree $d+w$ has a nonzero vertical cross term proportional to $k_0 l_u\,\omega\cdot(l-k)\, Z_k Z_l$, using $\omega$ in the current basis. No other vertical pair can contribute, since the pure top term is unique and one index must have nonzero $u$ entry. Horizontal pairs have degree strictly less, since one has degree at most $r$ and the other strictly less than $d$. Irrationality gives a contradiction.

Put $V=X_x,\ U_1=X_u,\ g=V^2,\ F=V\cdot U_1,\ \rho=F/g,\ Y=U_1-\rho V,\ L_1=Y^2$. Then
$$
 \deg g=2d,\qquad \deg F<d+r,\qquad
 \deg U_1^2=2r,\qquad \deg L_1=2r,\qquad\deg Y\le r .               \tag{5}
$$
In fact the horizontal product $(\partial_u P_+)(\partial_u P_-)$ is the top of $U_1^2$, since the vertical derivative has strictly smaller degree. In particular $\deg\rho<0$.

**Excluding $r>0$.** Let $N_*=V\times U_1$ and decompose
$$
        X_s=\alpha_1 V+\gamma_1 U_1+\frac{H}{g L_1} N_* .
$$
The coefficients are rational Laurent functions, with $g L_1=N_*^2$. Substitute into the radial equations in (2) and subtract $\rho$ times the $x$ equation from the $u$ equation. The result is
$$
       (q'+D\gamma_1)L_1=J_u-\rho J_x+
                              2H\,\frac{N_*\cdot D Y}{g L_1}.     \tag{6}
$$
For verification, the $i$ equation is $(DX_s+\nu' V+q' U_1)\cdot X_i-X_s\cdot D X_i=J_i$. Undifferentiated tangential coefficients cancel by angular closedness. Differentiating $N_*\cdot X_i=0$ gives the factor two. The term with $D\rho$ in $D Y$ drops out against $N_*$.

By (5), the last quotient has degree at most $(d+r)+r-(2d+2r)=-d$. Thus if $r>0$, (6) forces $\deg(q'+D\gamma_1)<0$. This is impossible for $q'\ne0$. For example perturb the supporting direction arbitrarily slightly to have rationally independent components, keeping the strict negative degree (degrees of nonzero rational functions are continuous). Then the leading quotient of any rational $\gamma_1$ is a single monomial. A positive-degree term survives under $D$ since the field direction is irrational, a negative-degree term cannot cancel $q'$, and a degree-zero term is constant with strictly lower remainder. The identically zero cases cause no change to this argument.

**Excluding $r=0$.** All off-$x$ frequencies of the horizontal coordinates must then lie on the same line through zero, perpendicular to the chosen direction, by reality. The vertical coordinate has none since $\deg Z_u<0$. Thus in independent linear angles $x,w$ the embedding is
$$
                         X=(C(x)+P_0(w),\, Z(x))
$$
with planar vectors $C,P_0$. Angular closedness forces every nonconstant coefficient of $C$ perpendicular to every nonconstant coefficient of $P_0$. Indeed each such mixed frequency has just one pair of terms in the angular equation and their magnetic frequencies differ by irrationality. The real tangents of $P_0$ span the plane, since it is a closed regular curve by immersion. Hence $C$ is constant. At a height extremum $X_x=0$ in these coordinates, the final contradiction.

This proves the claim. The two-angle cutoff in (1) is essential to the argument. A finite expansion of the strength alone or a spectral truncation through a finite perturbation order is not covered.

## 5. Scope as a nonlocal test

The hypotheses include the usual constant-Jacobian uniform magnetic time chart on active pressure tori. For clarity, with $p'\ne0$, the independent commuting tangent fields $B,J$ give such angles locally in the radial variable. Use the commuting flows and their two lattice periods on each torus. The period vectors vary smoothly by the inverse function theorem on a local transverse section and remain a basis by the degree of the induced map. In those angles both fields are constant and their zero divergence makes the volume density constant on each torus. Any other straight uniform magnetic time angles on an irrational leaf differ by an affine map by density, as in [orbits.md](orbits.md). Thus a spectral ansatz can be tested directly in such angles. With flat pressure the theorem requires the stated chart, which need not exist. In particular at resonance of a nonconstant QS trace the periods themselves vary between lines, so this chart cannot extend regularly over that surface. It suffices for the theorem that it hold on a neighbouring sheared interval. No claim about generic convergence of smooth spectra follows from an obstruction to exact finite spectra.
