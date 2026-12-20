# A first jet on an exceptional orbit of constant speed

**CLAIM.** Assume an analytic force-free filling $J=\lambda B$ with all lines closed and with rotational strength, $R F=0$, $F=|B|^2$. The unit angular speed generator $R$ will be oriented as convenient. Assume $D=[R,B]$ is not identically zero. By [Proposition 4](zero-current.md) $\lambda$ has no zero. Let $\Gamma_*$ be a regular orbit on which $F$ is constant and $D=0$. In this lemma a regular orbit means on a regular torus.

**Lemma 9.** If $\Gamma_*$ is not a rotation circle, $R$ and $B$ are independent along it and $\ell=R\cdot B$ is nonzero. The derivative $\nabla D$ has rank two on the orbit, with the following normal form. Normalize units and orientation so that $F=1$, $\ell=1$ on this orbit, take $R=e_z\times x$ about the $z$-axis and use ordinary magnetic time. In a parallel orthonormal frame of the plane normal to $e=B$ we have
$$
     A=(\nabla B)_\perp=\begin{pmatrix}a(t)&-b\\d&-a(t)\end{pmatrix},
      \qquad M=(\nabla D)_\perp=\begin{pmatrix}0&l-c\\l+c&0\end{pmatrix}
                                                                    \tag{1}
$$
where $b,d,l,c$ are constants, $bd>0$, $l\ne0$. The projection $K=R-B$ to this plane has components $(x,y)$ solving
$$
            \dot x=a x-b y,\qquad \dot y=d x-a y .
$$
It crosses $y=0$. Here and below the normal frame is parallel for the normal connection, so its frame vectors have derivative tangent to the orbit.

## 1. Normal variations

In unscaled variables write $e=B/\sqrt F$. The normalized field $E=B/F$ generates a periodic flow with a common return time on a full neighborhood of this orbit, by constancy of action as in [Proposition 4](zero-current.md). The projection of an infinitesimal variation of that flow to the normal plane satisfies
$$
                         \dot v=A v
$$
in magnetic time in any parallel normal frame. In fact differentiating the flow equation gives the variational equation of $B$ plus a term parallel to $B$ when rescaled in time along the orbit. The tangential part of the variation contributes nothing to the projected equation, since $\nabla_B e$ is the projection of $\nabla_e B$. Its return matrix in this parallel frame is a rotation, the inverse normal holonomy, because the full time map of $E$ is identity. Along $\Gamma_*$ the matrix $A$ has trace zero by divergence and constant speed, and its lower-left minus upper-right entry in a positive frame is the nonzero constant $\Lambda=\lambda\sqrt F$.

The rotation field is itself a variational solution since $D=0$ on this orbit. Its normal projection is either nowhere zero or identically zero. In the latter case the fields are proportional with constant factor there, giving a rotation circle (if $R$ were zero along the orbit the curve would lie in a line). If $\ell=0$ the orbit lies in a fixed plane through the rotation line by angular momentum and time analyticity. Its rotation projection now equals $R$, never zero and pointing in a fixed direction, normal to that plane. Use this parallel vector as the first frame vector. Then $A$ is triangular with constant nonzero off-diagonal entry. Its fundamental matrix has nonzero off-diagonal entry over any positive time by the integrating factor formula. This is inconsistent with orthogonal return. We have proved the first assertions. Choose the stated units of length and field strength and the sign of the rotation.

## 2. A nonzero leading derivative is parallel

In Cartesian coordinates put $A_3=\nabla B$, $M_3=\nabla D$, where matrices act on the differentiation vector. We have
$$
 D\cdot B=0,\quad\operatorname{div}D=0,\quad
 \nabla_B D=-A_3D,\qquad
 \nabla_B M_3+M_3 A_3+A_3 M_3=-(\nabla_{(\cdot)}A_3)D .               \tag{2}
$$
The third equation is A (1), and the last follows by differentiation. Let $j\ge1$ be the first degree at which $D$ does not vanish at an orbit point. This order is finite by analyticity and fixed along the orbit since (2) transports $D$ by invertible matrices along a local flow of diffeomorphisms. The leading homogeneous vector polynomial $V$ depends only on the two normal coordinates by the third equation (its leading tangent derivative vanishes). It takes values in the normal plane and is divergence free by the first two equations.

At the initial point evaluate the leading Jacobian of $V$ at an arbitrary normal displacement $v$. Follow its transport in (2), that is, start nearby orbits at displacement $\epsilon v$ and extract the coefficient of $\epsilon^{j-1}$ in $M_3$ along them. The right side in (2) is of order $j$. At each time this coefficient kills the tangent and has image normal, by the properties of $V$, so its normal matrix $M_v$ satisfies
$$
             \dot M_v=-(A M_v+M_v A)
                       =-\operatorname{tr}(A M_v)\,I_2 .
$$
Projection to the parallel frame introduces no extra terms because its derivatives are tangent. Both matrices are traceless and the last equality is the elementary two-by-two identity. Consequently $M_v$ is constant and $\operatorname{tr}(A M_v)=0$ throughout the orbit.

Take any nonzero such matrix. Rotate the parallel frame to give the symmetric traceless part zero diagonal. Thus $M_v$ has the form of $M$ in (1). Write $A$ as in (1), initially with variable $b,d$. Then
$$
         b+d=\Lambda,\qquad d(l-c)=b(l+c).
$$
Hence $l\ne0$ and $b,d$ are constant. If $bd=0$ the triangular contradiction of §1 applies. If $bd<0$, the off-diagonal entries have a common strict sign. After changing one coordinate sign if needed the fundamental matrix has strictly positive entries over any positive time by the integrating factor formula and positivity from each basis vector. This is again inconsistent with orthogonal return. Thus $bd>0$, $l^2>c^2$ and $M_v$ is invertible.

## 3. Excluding a higher order

If $j>1$, the initial matrices $M_v$ span at least two dimensions. Otherwise the Jacobian of $V$ everywhere is a scalar times one invertible matrix. Multiply $V$ by the inverse of that matrix and use mixed derivatives to see that the scalar is constant, impossible for a nonzero homogeneous derivative of positive degree. Two independent constraints $\operatorname{tr}(A M_v)=0$ on the traceless matrices in dimension two put $A$ in a fixed line by nondegeneracy of the trace pairing. The fixed nonzero skew coefficient $\Lambda$ would make $A$ constant in the parallel frame.

Here is why this is impossible. Use $r$ for cylindrical radius and define
$$
    K=R-B,\quad N=|K|^2=r^2-1,\quad k=K/\sqrt N,\quad n=e\times k,
       \qquad \nabla Q=H n,\quad Q=p+F/2 .
$$
The force is normal to $e,k$ by constancy along the orbit and rotation, and $H$ is a signed scalar. The projected variation $K$ obeys $\dot K=A K$ in the parallel frame. Writing $\det$ in that frame one has
$$
 \begin{split}
      W=\det(K,\dot K)&=\dot z-H\sqrt N,\\
      \ddot z&=H(\sqrt N)^{\displaystyle\cdot},\qquad
                        \dot W=-\sqrt N\dot H,\\
      \dot N^2/4+(1+N)\dot z^2&=N .                               \tag{3}
 \end{split}
$$
Indeed $n_r=-r\dot z/\sqrt N$, $n_z=r\dot r/\sqrt N$ and $\nabla_B R=e_z\times B$ has component $\dot z/\sqrt N$ along $n$. The last equation is $F=\ell=1$ on the orbit.

If $A$ were constant, $\ddot K=A^2 K$ in the parallel frame with scalar $A^2$. Thus $W$ and $H$ would be constant. Both are nonzero, since $H=0$ would make the orbit straight and $W=0$ would make $z$ strictly monotone. The function $N$ cannot be constant, by (3) and periodicity. The solution $K$ stays bounded for all time, so $A^2$ must be a negative multiple of the identity. Then $N$ is a constant plus one sinusoid, and $\dot N^2$ is a quadratic polynomial in $N$. But (3) gives
$$
             \dot N^2/4=N-(1+N)(W+H\sqrt N)^2 ,
$$
which has nonzero odd powers of $\sqrt N$ for a continuum of values. This excludes $j>1$.

## 4. A crossing

We now have (1) with $M$ the actual derivative of $D$. As a nonzero traceless matrix with nonzero symmetric part, parallel along a full circuit, it forces the normal holonomy to commute with it. The holonomy is therefore $\pm I_2$. The normal return for $\dot v=A v$ in this parallel frame is likewise $\pm I_2$. Both components of its solution $K$ cannot vanish at the same time. In fact the second component $y$ has a zero. Otherwise the sign of $y$ forces positive return, and $y$ is periodic and never zero. All solutions of
$$
                  \ddot y=(a^2-\dot a-bd)y
$$
are second components of the system, since $d\ne0$. The solution $y(t)\int_0^t y(s)^{-2} ds$ would fail to return, impossible. At a zero $\dot y=d x\ne0$. This completes the proof.
