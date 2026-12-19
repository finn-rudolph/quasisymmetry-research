# Does the transverse kernel actually require periodicity?

**X312, CLAIM.** Assume the accepted X157 arguments through the global pole descriptions, including the constant-curvature test. Then in [13](../../lean-pressure/statements/TransverseKernelRigidity.md) the six identities on **any nonempty connected open interval** imply constant $k,\tau$. This changes the assessment of what is *forced*. The proof by periodicity in 13 is still a very cheap way to finish. The stronger statement here requires **additional work** and is not recommended as a mandatory intermediate result.

The nonperiodic control in the actual statement of 13 has $R_{30}=2/K$, and only $R_{20}=R_{32}=0$. It proves no need for periodicity in a theorem using all six rows. I initially tried to extend that example by varying all profiles. The following calculation instead rules out that entire family and the other terminal alternatives. It is an internal check with the same disk generator as X157. Independent review is needed.

## Inputs used

Use the constants and gauge **V** of [12](../../lean-pressure/statements/RankOneDisk.md), $K=k^2$, $X=-s$, $P_0=D\log k$, $p=P_0+X$, $T=\tau-I+1/K$, $G=p^2+T^2$. The letter $P$ denotes the pressure derivative in 12. Suppose $k$ moves and restrict to an interval where $Dk\ne0$, either $G=0$ identically or $G>0$ throughout. This needs only continuity and the mean value theorem.

* At $G>0$ apply [X157 transverse, step 2](../X157/transverse.md) **up to** the global descriptions of [bounded](../X157/bounded.md#global-use-of-b) and [linear](../X157/linear.md#compactness-and-periodicity). See the [referee checks](../X157/REVIEW.md#2-transverse-kernel). The proofs through these descriptions use the local equations and the compact normalization of an algebraic germ. They have not yet used periodicity. The extra $d=2$ zero in the weak finite-place input forces $G=0$ there by the regularity argument, and is already impossible. Mixed linear tilt and spin and the zero-generator case of the all-linear argument already fail in X157. The alternatives needed below are **stronger** than just the degree and root type of the polynomial for $(DK)^2$.
* At $G=0$ reality gives $p=T=0$ and $D^2k=k^{-3}$. Thus $R=(Dk)^2+1/K$ is a positive constant, $KX=-kDk$ has derivative $-R$. This is a special case of the first alternative.
* Once both moving alternatives are impossible, use X157's [constant-curvature argument](../X157/algebraic.md) on $G>0$. On an interior arc of $G=0$ both components vanish. By continuity of the derivatives from this dense open union, $\tau$ is constant throughout. Only the subsequent conclusion of *circle* still uses spatial return via [08](../../lean-pressure/statements/ClosedFrenetCircle.md).

## I. Affine $KX$

If no pole is linear, [X157 bounded](../X157/bounded.md#global-use-of-b) proves that $R=KX^2+1/K>0$ and $KXp+T$ are constant. Consequently $w=KX$ has constant derivative. Write $Dw=bR$ with real $b\ne0$. Here and below $b$ is a slope, the Hessian coefficient of 12 is **one**. Put $q=1/(1+w^2)$. Differentiation gives
$$
 K=(1+w^2)/R,\quad X=Rwq,\quad
 p=(1+b)Rwq,\qquad T=(1+b)R(2q-1)/2,\quad
 G=(1+b)^2R^2/4.
$$
This includes $G=0$ when $b=-1$. No claim that these expressions give a disk is made.

### Short projections on the actual rows

The evidence is [affine.py](affine.py), [gram.py](gram.py) and [output](affine.txt). Use the solved $R_{mi}$ of [12](../../lean-pressure/statements/RankOneDisk.md#finite-reconstruction-and-necessary-equations). In the homogeneous curl $R_m$ substitute $z=y+s x$, $s=-X$, and let $c_i$ denote the coefficients of $x^{m-1-i}y^i$ after the substitution. Use
$$
 L_{m0}=c_0+\frac{(D-2p)c_1}{m-1},\qquad L_{mi}=c_i\quad(i\ge2).
$$
All these expressions vanish on the original six equations. In particular $c_1=2sR_{42}+3s^2 R_{43}$ at degree four. Dropping $R_{43}$ in the original coordinates would not justify this test. The changed $c_1$ term avoids dependence on the choice of the free coefficient at the last step. Reduce products by $w^2q=1-q$. The resulting terms $1,w,w^2,\ldots$ and $q^a,wq^a$ for $a\ge1$ are independent on a moving real interval, by separation into parity and uniqueness of Laurent polynomials in $q$.

Write $\iota=I-(1+b)R/2$ and $V=3-2b-2e$. Here $e$ is the cubic coefficient in 12. The degree-two identity is
$$
 0=2\{2I+R(1-b^2-be-b-3e/2)-P\}
     +2Rq(1+b)(R\iota^2-V-wRj).
$$
This fixes $P$. For $b\ne-1$ it also gives $j=0$ and $R\iota^2=V$. For $b=-1$, after this pressure substitution, the $wq,wq^2,q$ coefficients of $L_{30}$ are
$$
 R^2j(2e-3),\quad 2R^2j(2e-5),\quad -2R(R\iota^2+2e-5).
$$
Thus the same conclusions hold throughout.

Use $j=0$, $\iota^2=V/R$. The $w^2$ coefficient of $L_{30}$ is $12H_{40}/R$, and the $w,w^2$ coefficients of $L_{32}$ are $6H_{13},-(e-4H_{22})/(2R)$. Hence $H_{40}=H_{13}=0$, $H_{22}=e/4$. The gauge and extremum in 12 now give $H_{50}=0$. Then $L_{32}$ is independent of $w$ with pivot $1/2$ on $P_1$, so eliminate $P_1$. Also
$$
 \begin{aligned}
 L_{30}&=8(\iota-cR)+2qR(b+1)\{3(b+e-2)^2+b(3(b+e)-2)\},\\
 -16c&=6b^2e-12b^2+6be^2-4be-16b+12e^2-36e+24 .
 \end{aligned}
$$
In $L_{4i}$ use the same substitutions, reducing by $\iota^2=V/R$ before setting $\iota=cR$. The $w^2$ coefficient of $L_{42}$ is $6H_{32}/R$. Set $H_{32}=0$.

1. For $b=-1$ the constant and $q$ coefficients of $L_{40}$, divided by $-2R/3$, are
   $$
       (e-2)(9e^2-30e+23),\qquad e(3e^2-21e+32).
   $$
   Their gcd is one.
2. Otherwise let $a=b+e$. Then $b(3a-2)=-3(a-2)^2$ by $L_{30}$. The case $3a-2=0$ is impossible. Substitute $b=-3(a-2)^2/(3a-2)$, $e=a-b$. The constant and $q$ coefficients of $L_{40}$, multiplied respectively by $(3a-2)^2/(6R)$ and $-(3a-2)/(8R(1+b))$, give
   $$
     2(a-2)(3a-4)(4a^4-35a^3+94a^2-106a+44),\quad
     3(a-2)^2(a^2-2).
   $$
   Their gcd is $a-2$, which would give $b=0$.

### Why these particular projections?

Use the first shape $E=(\mathcal X_x,\mathcal X_y)$ as frame in the **fixed** disk. In the Frenet normal plane its matrix is $M=((1/k,0),(ks,k))$ in row notation. Its Gram matrix, with determinant one, and its normal derivative are
$$
 \mathcal G=\begin{pmatrix} R&-w\\ -w&K\end{pmatrix},\qquad
 M^{-1}(DM+\tau JM)=\iota J\mathcal G+b\begin{pmatrix}0&-1\\0&0\end{pmatrix},
 \quad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
Indeed $\tau=\iota+bRq$ and $P_0=bRwq$. The tangent component of $DE$ is $-(1,0)$ and $D\mathbf T=E(K,w)^\top$. Hence no square roots enter the inner products or volume. The frame gives a short polynomial recurrence with identity first shape. In the fixed coordinates, substitution into 12's variation gives $mK[(Df-2Xf)x^{m-1}-(m-1)f x^{m-2}y]$. The projections above annihilate it because $DK/K=2(p-X)$. This is also the mechanism of the [definite conic projections](conics.md).

For verification the program starts from the original **sheared** six rows of X157, specializes on the entire affine family and forms $L_{mi}$ directly. It also recomputes in the fixed frame. Orders two and three agree before lower restrictions. At order four there is a real difference off the lower equations because the two choices of third coefficient differ by a multiple of $R_{32}$. The program checks agreement on the indicated lower substitutions, including $L_{32}=0$. No inference from mere agreement on selected profiles is used.

## II. All poles linear

The mixed-spin type and the case in which both generating coefficients vanish have already been excluded in [X157 linear](../X157/linear.md). In the remaining case use its compactness calculation through $f=g_0=0$ in that notation. Rename the coefficient of $Z/(Z^2+c)$ as $E$ to distinguish it from the disk cubic $e$. We have
$$
 K=(Z^2+c)/y,\quad X=Z+EZ/(Z^2+c),\quad
 P_0=Z+g_1 Z/(Z^2+c),\quad T=t+(A Z+B)/(Z^2+c),
 \qquad DZ=Z^2+c+g_1.
$$
All constants and $Z$ on the real arc are real. Since $c>0$ and $K>0$, only $y=5/583$ remains. The two values $Z^2=-c$ occur on the complex normalization. There $KX=J$, $Kp=J KT$ with $J^2=-1$ local. Therefore
$$
 E^2c=y^2,\quad A=0,\quad B=y(E+g_1)/E .
$$
Indeed $KX=EZ/y$ there, and comparing $(E+g_1)Z/y=(EZ/y)(A Z+B)/y$ at both values gives the last two equations. The $1/Z$ coefficient of $T$ is exactly $U_2$ in X157 by $Z=1/z+O(z)$. Thus $A=0$ implies $B_*=0$ and hence $j=0$ by the accepted lift. Riccati $DX-X^2=2T/K-1/K^2$ at orders 0 and $(Z^2+c)^{-1}$ gives $c+g_1=3E$ and $2yt=E(5c-4E)$.

The remaining order-two lift says $(I+t)(973973I+9943617t)=0$. If $I=-t$, the following substitution already contradicts $R_{20}=0$, so one need not test the original choice of generating coefficient. In the other case the very same calculation works.

Choose the **signed** square root $h=y/E$, so $h^2=c$. Put $z=Z/h$ (new coordinate), $d=E/c$, $q=1/(1+z^2)$. Then
$$
 h^3=y/d,\quad 1/K=hdq,\quad
 X/h=z(1+dq),\quad P_0/h=z(1+(3d-1)q),\quad
 T/h=(5-4d)/2+(4d-1)q,\quad
 D/h=(z^2+3d)\partial_z.
$$
This avoids any assumption on the sign of $E$. In particular $h,d$ are nonzero.

Now use $e=-6-80y$ by $2-e=8+80y$ and $I/h=-r(5-4d)/2$ for $r=1,9943617/973973$. [linear.py](linear.py) computes $1166\,d(1+z^2)R_{20}/h$ with $P/h$ free. It is $a z^4+b z^2+c_0$. The coefficient $a$ and the difference $b-c_0$ are independent of pressure. For the two ratios respectively they have degrees $(1,3)$ and $(2,4)$ in $d$, with gcd one in each case. See the [exact polynomials](linear.txt). This excludes the last moving branch.

## Reproduction

From the repository root, separately,

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/affine.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/linear.py
~~~

Both tests use the published [X157 disk engine](../X157/disk.py), exact arithmetic and checked Bézout identities. They are conditional on the previous arguments indicated above. No periodic closure or nonzero pressure hypothesis was added.

