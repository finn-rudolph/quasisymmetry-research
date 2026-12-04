# The transverse strain at an elliptic axis

**Question B has an affirmative answer.** The proof is local at the axis and applies with arbitrary flat holonomy.

**Question A remains open in general.** I found no counterexample, either in a Euclidean domain or on a flat tube with holonomy. The following results narrow the question.

* **A finite test.** The area condition holds near the axis if and only if the full 5-jet of $u(|u|^2)$ vanishes at one axis point. Equivalently, its transverse quadratic term must vanish all along the axis.
* **Sufficient conditions on the axis.** Write $\nu=1/(C\kappa^2)$ and $\sigma=\langle\nabla F,\nabla G\rangle/|\nabla F|^2$ in the normalization of (7). A holds if $\nu,\sigma$ are algebraically dependent, or if any nonzero real linear combination of them satisfies a first-order autonomous algebraic equation in arclength. It also holds if the two entries of the normal Hessian of the magnetic potential in the Frenet frame satisfy any nontrivial real affine linear relation. The torsion results include constant torsion, polynomial torsion in the curvature, and every affine torsion law in the inverse squared curvature.
* **Dimension and reconstruction.** A non-Killing orbit must have Zariski-closure dimension two, three or four. All its axial data are algebraic over its four instantaneous invariants $\nu,\sigma,\alpha,\beta$, and also over the derivatives of orders zero through three of any nonzero real linear projection of $(\nu,\sigma)$. On a variable-curvature arc the value and first two derivatives of the graph $\sigma=f(\nu)$, together with $\nu$, suffice.

**Verification.** Run `python3 check.py` in this directory with Singular on the path. The checker rejects diagnostic output even if Singular exits successfully. The proof of B and the propagation of zero strain from the axis are analytic. The further results use exact coefficient calculations and the accepted theorems identified in their proofs, in particular the level-5 algebraic-orbit theorem from the brief.

## A normal-plane compatibility equation

Write $S=\tfrac12\mathcal L_u g$ as a symmetric bilinear form, and set $n=\operatorname{grad}\psi$ and $v=u-B/F$. In an oriented flat chart with its Euclidean cross product, $n=B\times u$ and $v=(n\times B)/F$. Since $\mathcal L_u B^\flat=d(g(u,B))+\iota_u dB^\flat=0$ and $[u,B]=0$, we have $S(B,\cdot)=0$. Also $\operatorname{tr} S=\operatorname{div}u=0$. Thus off the axis the two directions $n,v$ are orthogonal in $B^\perp$, and the hypothesis of Question B says $S(n,v)=0$.

Fix any axis point $p$ and a local Euclidean chart there. Use Cartesian coordinates with $p$ at the origin and $B(p)$ in the positive third direction. We examine the **fixed plane** $z=0$ through $p$. The Hessian of $\psi$ at $p$ kills the tangent to the axis, by differentiation of $d\psi=0$ along the axis. Choose orthonormal principal axes $x,y$ in the fixed plane. With $r=(x^2+y^2)^{1/2}$, the expansions on the plane are
\[
 n=(a x,b y,0)+O(r^2),\qquad v=|B(p)|^{-1}(b y,-a x,0)+O(r^2),\]
where $ab>0$. An oriented choice of the two principal axes is understood. Denote by $S_{ij}$ the Cartesian components. Flatness and the definition of strain give the exact identity on the plane
\[
 \partial_{yy} S_{11}+\partial_{xx} S_{22}-2\partial_{xy} S_{12}=0.\tag{1}
\]
Indeed $2S_{ij}=\partial_i u_j+\partial_j u_i$, so the third derivatives cancel. No derivatives in $z$ enter (1).

Suppose the restriction of $S$ to the plane as a full tensor has a nonzero Taylor series. Let $k$ be the smallest degree occurring in any component. Since $S(B,\cdot)=0$ and $B_3(p)\ne0$, all $S_{3i}$ have zero degree-$k$ term. The degree-$k$ transverse block therefore has the form
\[
 \begin{pmatrix}P&Q\\Q&-P\end{pmatrix},
\]
where $P,Q$ are real homogeneous polynomials of degree $k$, at least one nonzero. The degree-$(k+2)$ part of $S(n,v)=0$ gives
\[
 2abxy P=(a^2x^2-b^2y^2)Q.
\]
The polynomials $2abxy$ and $a^2x^2-b^2y^2$ are coprime. Hence $k\ge 2$ and for a real homogeneous polynomial $q$ of degree $d=k-2$,
\[
 P=(a^2x^2-b^2y^2)q,\qquad Q=2abxyq.
\]
The first possible degree in (1) now gives
\[
 (\partial_{xx}-\partial_{yy})\big((a^2x^2-b^2y^2)q\big)+4ab\,\partial_{xy}(xyq)=0.\tag{2}
\]

## Polynomial lemma

For $ab>0$, the operator on the left of (2) has trivial kernel on homogeneous polynomials of every degree $d\ge0$. To see this, let $c_i$ be the coefficient of $x^iy^{d-i}$ in $q$, extended by zero outside $0\le i\le d$. In row $i$, set $j=d-i$, $I=(i+1)(i+2)$ and $J=(j+1)(j+2)$. Comparing coefficients in (2) gives
\[
 \big(a^2I+b^2J+4ab(i+1)(j+1)\big)c_i
 =a^2J c_{i-2}+b^2 I c_{i+2}.
\]
Use weights $w_i=(a/b)^i>0$. If some coefficient is nonzero, choose $i$ maximizing $|c_i|/w_i$. The absolute value of the right side is at most $(b^2J+a^2 I)|c_i|$, since $w_{i\pm2}/w_i=(a/b)^{\pm2}$. The strictly positive term $4ab(i+1)(j+1)$ contradicts the equation. This proves the lemma and excludes the first nonzero Taylor term.

Thus every transverse Taylor coefficient of every component of $S$ vanishes at each axis point. In analytic tubular coordinates obtained by taking normal planes along a short arc of the axis, these coefficients vanish identically as functions of the arc parameter. Analyticity gives $S=0$ in a neighbourhood of each such arc, and hence near $\Gamma$. This concludes Question B. The argument uses neither global closure of the fibres nor the rank-two condition.


## A reduction for Question A (proved)

In a flat QS vacuum tube as in the brief, the following are equivalent.

1. The area condition holds near the axis.
2. The transverse quadratic Taylor term of $u(|u|^2)$ vanishes at every axis point.
3. $S=0$ at every axis point.
4. $u$ is Killing near the axis.

In particular, any counterexample to A must already violate the area condition at quadratic order in a normal plane. The implication from area preservation to a Killing field is identified in the brief as known (Section 2, [6628b8e7]). The strengthening here is the test at quadratic order. There is an analogous strengthening of B: vanishing just the transverse quadratic term of $S(n,u)$ along the axis suffices.

Indeed $u(|u|^2)=2S(u,u)=2S(v,v)$. On the plane used above the linear part of $v$ maps the plane isomorphically to itself. Thus the transverse quadratic term tests the full quadratic form $S(p)$ on $B(p)^\perp$. Together with $S(B,\cdot)=0$, this proves $2\Leftrightarrow3$. For $S(n,u)=S(n,v)$ the quadratic term tests $S(p)(w,Jw)$ for every transverse $w$, with $J$ a quarter turn and an inessential nonzero scalar factor. Its vanishing makes the transverse block scalar, and its trace is zero. It remains to prove $3\Rightarrow4$.

### Propagation from the axis

The following proof uses the full Euclidean compatibility equations, including derivatives tangent to the axis. Rescale $B,u$ by reciprocal constants so that $B=u=T$ on the axis with $T$ the positive unit tangent. This is possible since $F$ is constant there by $u(F)=0$ and $g(u,B)=1$. Write $s$ for arclength, $N,L$ for Frenet normal and binormal, and $\kappa,\tau$ for curvature and torsion. The vacuum identity $\operatorname{grad}F=2\nabla_B B$ gives $\operatorname{grad}F=2\kappa N$ on the axis, where $W\ne0$ requires $\kappa>0$. Let
\[
 \beta=g(\nabla_N B,L)\big|_\Gamma.
\]
The normal Hessian of the vacuum potential is symmetric. The $L$-component of $\operatorname{grad}G$ on the axis, using $G=B(F)$, is
\[
 g(\nabla_T\operatorname{grad}F,L)+g(\nabla_L B,\operatorname{grad}F)
 = 2\kappa(\tau+\beta).
\]
Consequently
\[
 W=4\kappa^2(\tau+\beta)\ne0.\tag{3}
\]

There is also a direct link between ellipticity and rank. Since $u(F)=0$ and $B-Fu=B\times n$, one has $G=\langle n,\operatorname{grad}F\times B\rangle$. Differentiating at $n=0$ yields
\[
 W=-\operatorname{Hess}\psi(\operatorname{grad}F\times B,\operatorname{grad}F\times B)
 \quad\text{on }\Gamma .
\]
Thus on a curved elliptic axis the rank assumption is automatic wherever $\kappa>0$. The covector $dF$ is invariant under $u$, whose orbit is the whole axis, so if nonzero at one axis point it is nonzero at all of them. In an ordinary Euclidean domain a closed embedded axis cannot be straight everywhere.

Take a flat chart around an axis arc and write its points as $\gamma(s)+xN(s)+yL(s)$. Set $e_1=N(s), e_2=L(s), e_3=T(s)$ throughout this coordinate neighbourhood. These orthonormal frames are constant in the $x,y$ directions. On scalar functions $e_1=\partial_x$, $e_2=\partial_y$, and
\[
 e_3=(1-\kappa x)^{-1}(\partial_s+\tau y\partial_x-\tau x\partial_y).
 \tag{4}
\]
For frame vectors, $\nabla_{e_3} e_j=(1-\kappa x)^{-1}e'_j(s)$, with prime the ordinary Euclidean derivative. In particular differentiation in the $e_3$ direction preserves transverse vanishing order, including for tensor components in this frame.

Suppose $S$ vanishes along the axis but has a nonzero transverse Taylor coefficient on the arc. Let $k\ge1$ be the least degree with any coefficient not identically zero in $s$. Use $C_{ij}$ for the degree-$k$ terms of $S_{ij}$, and write $O(r^m)$ for terms of transverse order at least $m$, with coefficients depending analytically on $s$. Since $B_1,B_2=O(r)$ and $B_3=1+O(r)$, the identity $S(B,\cdot)=0$ gives $S_{3i}=O(r^{k+1})$ and $S_{33}=O(r^{k+2})$. Write $C_{11}=P$, $C_{12}=Q$, $C_{22}=-P$ by the trace condition.

In the expressions that follow, $D_{ij}S_{lm}$ denotes the components of the covariant Hessian of $S$, with derivative slots $i,j$ and tensor slots $l,m$. The Euclidean compatibility equations hold in any frame since they are tensor identities: in a parallel frame they are exactly the cancellation of third derivatives of $u$. For $i,j\le2$, use
\[
 D_{33}S_{ij}+D_{ij}S_{33}-D_{i3}S_{3j}-D_{j3}S_{3i}=0.\tag{5}
\]
Here $D_{33}S_{ij}=-\kappa\partial_x C_{ij}+O(r^k)$: the two successive covariant derivatives along the frame field $e_3$ preserve order, while the correction $-\nabla_{\nabla_{e_3}e_3}S$ differentiates in direction $-\kappa(1-\kappa x)^{-1}e_1$. Also $D_{ij}S_{33}=O(r^k)$. For $D_{i3}S_{3j}$ the frames are parallel along $e_i$, so one differentiates $(\nabla_{e_3} S)_{3j}$ in $x$ or $y$. Its degree-$k$ term is $-\kappa C_{1j}$, from differentiation of the $e_3$ tensor slot. Equation (5) now gives
\[
 -\partial_x C_{ij}+\partial_i C_{1j}+\partial_j C_{1i}=0.
\]
For $ij=11,12,22$ this says $P_x=P_y=0$ and $P_x+2Q_y=0$. By homogeneity $P=0$ and $Q=c(s)x^k$.

Finally use the mixed compatibility equation
\[
 D_{12}S_{23}+D_{23}S_{12}-D_{22}S_{13}-D_{13}S_{22}=0.\tag{6}
\]
Put $\alpha=g(\nabla_N B,N)|_\Gamma$. The transverse components of $B$ are $B_1=\alpha x+\beta y+O(r^2)$ and $B_2=\beta x-\alpha y+O(r^2)$, by symmetry and zero trace of the transverse block of $\nabla B$ (the tangential diagonal entry vanishes). From $S(B,\cdot)=0$ we get
\[
 S_{23}=-(\alpha x+\beta y)c x^k+O(r^{k+2}),\qquad
 S_{13}=-(\beta x-\alpha y)c x^k+O(r^{k+2}).
\]
Hence $D_{12}S_{23}=-\beta k c x^{k-1}+O(r^k)$ and $D_{22}S_{13}=O(r^k)$. By (4) and the Frenet equations the leading degree-$k$ terms of $(\nabla_{e_3}S)_{12}$ and $(\nabla_{e_3}S)_{22}$ are respectively
\[
 c' x^k+\tau k c y x^{k-1},\qquad 2\tau c x^k .
\]
Taking the $e_2$ and $e_1$ derivatives, (6) gives $-k(\beta+\tau)c x^{k-1}=0$. By (3), $c$ vanishes identically. This contradicts the choice of $k$. Analyticity now gives $S=0$ near the axis, proving the reduction.


## Axis data used in the partial results on A

In the differential-field statements, axial data mean the curvature, torsion, normal Hessian of the magnetic potential, their arclength derivatives, and the finite magnetic-field jets expressed in the Frenet frame based at the axis point. Transcendence degrees refer to fields of analytic germs over complex constants. For arguments using reality, the generators and their implicit derivatives can be taken as real meromorphic germs on a shorter real arc.

The brief gives $B(G)=h(F,G)$, $W=w(F,G)$ and $h_F(1,0)<0$ after the normalization $B=u=T$ on the axis. In coordinates $(F,G,\chi)$ the volume density is $1/|W|$ and $B$ has components $(G,h,F)$. Its divergence gives
\[
 h_G=G(\log |w|)_F+h(\log |w|)_G .
\]
In particular $h_G(1,0)=0$. We use length units making $h_F(1,0)=-1$. Explicitly, replace a local Euclidean position $x$ by $m x$ and its harmonic potential by $m\chi(x)$, for $m=\sqrt{-h_F(1,0)}$. Field components at corresponding points then agree, $G$ scales by $1/m$ and $B(G)$ by $1/m^2$. All the geometric conditions below are invariant under this constant rescaling.

Use the Frenet coordinates of (4) and define
\[
 U=F-1,\quad
 \nu=\tau+\beta,\quad C=1/(\kappa^2\nu),\quad
 \sigma=\frac{\langle\operatorname{grad}F,\operatorname{grad}G\rangle}{|\operatorname{grad}F|^2}\bigg|_\Gamma,\quad
 e_0=\kappa'/\kappa .\tag{7}
\]
By (3) and the constancy of $W$ on the axis, $C$ is a nonzero constant. On a normal plane use $X=\kappa x$, $Y=\kappa\nu y$, and put $Z=\sigma X+Y$. The degree-one transverse parts of $U,G$ are $2X,2Z$, respectively, by the gradient formulas on the axis. From (4) and the first-order transverse components $\alpha x+\beta y,\ \beta x-\alpha y$ of $B$, the degree-preserving part of $B$ acts on $X,Y$ by $X\mapsto(e_0+\alpha)X+Y$, $Y\mapsto b_0 X-(e_0+\alpha)Y$, where $b_0=\nu(\beta-\tau)$. Comparing $B(U)=G$ and $B(G)=-U+O(r^2)$ at degree one gives
\[
 \alpha=\sigma-e_0,\quad \nu'=-2e_0\nu,\quad
 \sigma'=-\sigma^2-1-b_0=-\sigma^2-1-\nu^2+2\nu\tau.\tag{8}
\]
In these variables write
\[
 \begin{split}
 D&=(1-X)e_3=\partial_s+(e_0 X+\tau Y/\nu)\partial_X+(-\tau\nu X-e_0Y)\partial_Y,\\
 \mathcal D&=\partial_s+(\sigma X+Y)\partial_X+(b_0 X-\sigma Y)\partial_Y,\\
 [f,g]_\perp&=(f_Xg_X/\nu+\nu f_Y g_Y)/C .
 \end{split}
\]
Here $\mathcal D$ is the degree-preserving part of $B$, and the bracket in the last line is the Euclidean inner product of normal-plane gradients. Set $q=\chi-s=q_2+q_3+\cdots$, where subscripts denote homogeneous parts in $X,Y$ and a constant in $\chi$ has been fixed. The term $q_2$ is $C\nu(\alpha X^2+2\beta XY/\nu-\alpha Y^2/\nu^2)/2$. Taking the Euclidean inner product and the determinant of gradients gives three exact identities,
\[
 F=\frac{(1+Dq)^2}{(1-X)^2}+[q,q]_\perp,\qquad
 B(f)=\frac{1+Dq}{(1-X)^2}Df+[q,f]_\perp,\tag{9}
\]
\[
 C(1-X)W=\{U,G\}(1+Dq)
 +(U_Yq_X-U_Xq_Y)DG+(G_Xq_Y-G_Yq_X)DU,\tag{10}
\]
where $\{a,b\}=a_Xb_Y-a_Yb_X$. In particular $D+[q_2,\cdot]_\perp=\mathcal D$.

**Use of the algebraic-orbit theorem.** Suppose $\kappa,\tau,\alpha,\beta$ belong to a field of algebraic functions of one parameter that is closed under arclength differentiation. Then so does every coefficient of the magnetic potential of transverse degree at least two. For the induction work in $x,y$ on the physical normal planes, using that the change to $X,Y$ has algebraic coefficients. Suppose the coefficients through $q_{j-1}$ are known for $j\ge3$. The degree-$(j-2)$ term of $\Delta\chi=0$ specifies $(\partial_{xx}+\partial_{yy})q_j$ from earlier coefficients since $\Delta=\partial_{xx}+\partial_{yy}-\kappa(1-X)^{-1}\partial_x+e_3 e_3$. By (9), $q_j$ first can enter $U$ at degree $j$, and $G$ at degree $j-1$ through $2\kappa\partial_x q_j$. Consequently the only new term from $q_j$ in degree $j-2$ of (10) is a nonzero multiple of $\partial_{xy} q_j$, on the determinant side. Its prescribed side uses earlier coefficients. The simultaneous linear map given by the transverse Laplacian and $\partial_{xy}$ is injective on homogeneous degree $j\ge3$. A polynomial killed by $\partial_{xy}$ is a sum of pure powers, whose Laplacians are independent. This proves the induction.

It follows that every finite jet of the curve and of the magnetic field has algebraic components relative to the Frenet frame with origin the axis point, by the Frenet derivative formulas. Taking the frame quotient thus gives coordinates of transcendence degree at most one. A nonconstant orbit has algebraic-curve closure. By the exact level-5 algebraic-orbit theorem in Section 3 of the brief [c398917b], such a real orbit cannot have variable curvature. We use this implication below. The constant-curvature level-5 theorem [90f798f4] gives Killing axis data when $\kappa$ is constant on an arc, including constant $\sigma$. To pass from these data to the full field, observe that $u$ preserves $dF,dG$. Differentiating $|\operatorname{grad}F|^2=4\kappa^2$ and $\langle\operatorname{grad}F,\operatorname{grad}G\rangle=4\sigma\kappa^2$ along the axis gives
\[
 S_{11}=-e_0,\qquad S_{12}=-\sigma'/(2\nu)\quad\text{there}
\]
in the $N,L$ frame. Here $\operatorname{grad}G=2\kappa(\sigma N+\nu L)$. Thus constant $\kappa,\sigma$ give $S=0$ on the arc, and the propagation argument and analyticity give a Killing field near $\Gamma$.

## The quadratic and cubic coefficient equations

These are the common inputs to the exact calculations below. Write $U_2=fX^2+dXY+eY^2$. Equation (9) gives
\[
 f=3+C\nu(\alpha'-2\tau\beta+\alpha^2+\beta^2),\quad
 d=2C(\beta'+2\tau\alpha),\quad
 e=C(-\alpha'+2\tau\beta+\alpha^2+\beta^2)/\nu.
\]
Use constants $A,B_0,H$ for the Taylor coefficients in $U,G$. The constant and linear terms of $CW$ are $4+(A+2)U+B_0 G$. The quadratic part of $h(1+U,G)$ as a function of $U,G$ is $HU^2/4-B_0 U G/4+(A+2)G^2/8$, with the last two coefficients fixed by divergence. Degree one in (10) gives
\[
 G_2=gX^2+(A+B_0\sigma-2f+\sigma d)XY+(B_0-d+2\sigma e)Y^2/2
\]
for some $g(s)$. Put $h_2=-U_2+H X^2-B_0 XZ+(A+2)Z^2/2$, the degree-two part in $X,Y$ of $B(G)$. Equation (9) specifies two derivatives of $q_3$,
\[
 P=G_2-\mathcal D U_2-4X D X=2 q_{3,X}/(C\nu),\qquad
 Q=h_2-\mathcal D G_2-4X D Z-\sigma P=2\nu q_{3,Y}/C.
\]
Thus both coefficients of $\nu^2 P_Y-Q_X$ vanish. In its $Y$ coefficient the multiplier of $g$ is $2$, and in its $X$ coefficient the multiplier of $g'$ is $2$. Solve the former for $g$, then substitute $g$ and its derivative in the latter. We call the result the quadratic equation.

For the cubic equations use $q_3=C(\nu XP+YQ/\nu)/6$ by homogeneity, and $U_3=4X^3+4X Dq_2+2\mathcal D q_3$ by (9). Degree two in (10) gives
\[
 G_{3,Y}=\tfrac12\left(w_2-\{U_2,G_2\}-4Dq_2+4q_{2,Y}DZ
                    +4(q_{2,X}-\sigma q_{2,Y})DX\right)-U_{3,X}+\sigma U_{3,Y},
\]
where $w_2=(A+2)U_2+B_0G_2+aX^2+bXZ+d_0Z^2-2X((A+2)X+B_0Z)$. Here $a,b,d_0$ are constant Taylor data. Integrate in $Y$ with free term $n(s)X^3$. For a scalar $f$ with $f_1=2Z_0$ and constant $f_0$, the known part of $B(f)_3$ from (9) is
\[
 K(f,Z_0)=\mathcal D f_3+2X D f_2+2(3X^2+Dq_2)D Z_0+[q_3,f_2]_\perp .
\]
The degree-three part $h_3$ of $B(G)$ is $-U_3+HX U_2-B_0(XG_2+ZU_2)/2+(A+2)ZG_2/2$ plus a constant-coefficient cubic in $X,Z$. Define $P_3=G_3-K(U,X)$ and $Q_3=h_3-K(G,Z)-\sigma P_3$. Then $P_3=2q_{4,X}/(C\nu)$ and $Q_3=2\nu q_{4,Y}/C$. Let $a_{20},a_{11},a_{02}$ be the three coefficients of $\nu^2P_{3,Y}-Q_{3,X}$, all zero. The $XY$ coefficient determines $n$ with multiplier $6$, and $a_{20}$ contains $3n'$. In the calculations below use
\[
 R_1=a_{02},\qquad R_2=R_1',\qquad R_3=a_{20}\big|_{n,n'\ \mathrm{substituted}},\qquad R_4=R_3'.
\]
The expressions simplify using the quadratic equation. The four $R_i$ vanish on every tube on the indicated branches. The computations only need these necessary equations.

## A finite test at one point of the axis

**Theorem (proved, with exact coefficient checks).** It suffices for the two components of the axial strain in the Frenet frame, and their first three arclength derivatives, to vanish at one point of the axis. Equivalently, A holds if and only if the axial strain has a zero of order at least four at some point. If the tube violates A, every zero of its axial strain has order at most three.

In particular, **A holds if and only if the full 5-jet of the scalar $u(|u|^2)$ vanishes at one axis point**. The same statement holds for the scalar in B. Indeed the transverse quadratic coefficient in either scalar determines the axial strain by a linear map depending analytically on the axis point and injective on trace-free normal forms, as shown above. A vanishing 5-jet makes that quadratic coefficient and its first three tangential derivatives vanish. Locally the injective map has an analytic left inverse. The reverse implication follows from $S=0$.

Here $l=e_0-\sigma=-\alpha$ and $T=\tau$. Before imposing the quadratic equation, form its left side $E$, and form $a_{02}$ from the cubic equations, using $q_3=C(\nu XP+YQ/\nu)/6$ as the homogeneous expression for the cubic potential. This expression holds along a solution and also defines an extension to unrestricted jets for which $P,Q$ need not integrate. Use raw arclength derivatives $l^{(r)},T^{(r)}$, together with $\nu,\sigma$ satisfying (8). Define
\[
 J=a_{02}-\frac{C}{6\nu}E''.
\]
The equations $E=E'=J=0$ hold for every tube. The coefficient checks below use [axis_contact.sing](axis_contact.sing). Run `Singular -q axis_contact.sing`, which prints `Single-point strain test checked.`

The equation $E$ has order at most two in $l,T$ and is affine in the second derivatives. Both $E'$ and $J$ have order at most three and are affine in the third derivatives. Their coefficient matrix on $(l''',T''')$ has determinant
\[
 128 C^3\nu^2\big(l^2+(\nu-T)^2\big).
\]
Take the point in the theorem as $s=0$. The two strain formulas give $e_0,\sigma'=O(s^4)$; consequently $\nu-\nu(0),\sigma-\sigma(0)=O(s^5)$. From (8),
\[
 l=-\nu'/(2\nu)-\sigma,\qquad
 T=(\sigma'+\sigma^2+1+\nu^2)/(2\nu).
\]
Thus $l-l(0),T-T(0)=O(s^4)$. If the determinant above is nonzero at zero, solving for $l''',T'''$ gives an autonomous analytic first-order ODE on $(\nu,\sigma,l,T,l',T',l'',T'')$. The velocity vector of this state is zero at $s=0$. The state there is an equilibrium of the ODE, so uniqueness gives constant $\nu,\sigma$.

It remains to treat $l(0)=0$, $T(0)=\nu(0)$. The strain formulas then give $\sigma(0)=0$ and $\nu(0)^2=1$. We may choose handedness so $\nu(0)=1$: reversing orientation changes the signs of the Frenet binormal, torsion, $\beta$, and $\nu$, and preserves the hypotheses and the strain test. Put $v=\nu-1$ and substitute the displayed formulas for $l,T$ into $E$ and $J$. They become analytic differential expressions in $v,\sigma$ of orders at most three and four respectively, each affine in the derivatives of its highest order. The constant terms at the zero jet vanish, since the actual functions vanish to order at least five. Their linear parts are constant-coefficient differential operators on $v,\sigma$. With $D=d/ds$, the certificate gives
\[
\begin{aligned}
 E_{\rm lin}&=-2D^2 v+\text{terms of order at most one in }v,\sigma,\\
 J_{\rm lin}&=C D^3\sigma+\text{terms of order at most two in }v,\sigma .
\end{aligned}
\]
For these calculations the variations of $l,T$ are $-v'/2-\sigma$ and $\sigma'/2$.

If either function has nonzero series, let $m\ge5$ be the smaller of their vanishing orders. For a differential expression of order $d$ that is affine in its highest derivatives, the nonlinear Taylor terms have order at least $2m-2d+1$ here: each contains at least two jet factors, at most one differentiated $d$ times, and all factors have positive order. Thus the nonlinear remainder in $E$ has order at least $2m-5>m-2$, and the one in $J$ has order at least $2m-7>m-3$. The coefficients of $s^{m-2}$ in $E$ and of $s^{m-3}$ in $J$ force the coefficients of $s^m$ in $v$ and $\sigma$, respectively, to vanish. This contradicts the choice of $m$. In both cases $\nu,\sigma$ are constant germs. The axial strain then vanishes along an arc, and the propagation result and analyticity finish the proof.

## Algebraic axis geometry

**Theorem (proved, with an exact polynomial calculation).** If there is a nonconstant parameter $z$ on an axis arc such that $dz/ds$, $\kappa$ and $\tau$ are algebraic functions of $z$, then $u$ is Killing. An arc of an algebraic space curve in a Euclidean developing chart suffices.

In the quadratic equation use (8) to replace all derivatives of $\sigma$ by polynomials in $\sigma$ with coefficients in the differential field of the geometry ($\kappa,\tau$, their arclength derivatives and constants). The result is a polynomial of degree at most three in $\sigma$, with cubic coefficient $64C\nu e_0$. These coefficient extractions and the substitution are checked by [axis_geometry.sing](axis_geometry.sing). Run `Singular -q axis_geometry.sing`. It prints `Axis-geometry cubic checked.` The computation divides only by numerical constants and powers of $\nu$. If $\kappa$ varies, this polynomial is nonzero on a smaller arc. Therefore $\sigma$, and hence $\alpha,\beta$, are algebraic over the geometry field. Under the hypothesis that field consists of algebraic functions of $z$ by the chain rule. The multipole induction and [c398917b] rule out varying curvature, and the constant-curvature result applies.

On a nonsingular arc of an algebraic space curve take a varying Cartesian component as the parameter. The other components, their derivatives, the speed and its reciprocal, curvature and torsion are algebraic by the derivative, cross product and determinant formulas. If the curve has singularities a smaller nonsingular arc suffices. In an ordinary Euclidean domain a closed axis of this class is excluded: a Euclidean Killing field with a curved closed orbit generates rotations, for which the brief gives the obstruction to a strict flux extremum (Section 3).

A second consequence concerns the field itself. If the Cartesian components of the developed vacuum field are real algebraic functions of position on an axis neighbourhood, then $u$ is Killing. Indeed $F$ and $G$ are real algebraic analytic functions there, and their common level $F=1$, $G=0$ cuts out precisely the axis locally by rank two. More explicitly, after an orthogonal change of axes one can use a varying Cartesian coordinate as a parameter on this level. The algebraic implicit function theorem for nonsingular systems of algebraic power series makes the other two coordinates algebraic in the parameter. Thus the axis-geometry theorem applies. This covers polynomial fields and rational fields regular on the axis.

## Rigidity from the curvature alone

**Theorem (proved, with exact coefficient checks).** Suppose the curvature satisfies a nontrivial autonomous first-order algebraic equation $P(\kappa,\kappa')=0$ on an arc, with constant coefficients. Then $u$ is Killing. There is no condition on torsion. More generally, for any variable-curvature tube, $\sigma,\tau$ are algebraic over the differential field generated by the curvature and constants. By the induction above, so are all transverse multipoles. Thus a counterexample to A requires $\kappa,\kappa'$ algebraically independent, even locally.

Let $\mathbb K$ be the complex field of germs generated by the curvature, its arclength derivatives of every order, and constants. It is closed under differentiation and contains $\nu$ and $e=e_0$. Work on a variable-curvature arc, so $e\ne0$ as a germ. If $\sigma$ is algebraic over $\mathbb K$, (8) makes the torsion algebraic as well. Suppose for a contradiction that $\sigma$ is transcendental. Write $y=\beta=\nu-T$, $p=y'$, and substitute $l=e-\sigma$, $T=\nu-y$ in the raw equations for the single-point test. If $y\equiv0$, then $T=\nu\in\mathbb K$ and the nonzero cubic in the axis-geometry proof already gives the contradiction. Otherwise the multiplier of $y''$ in $E_{\rm quad}$ is $16C\nu y$. Solve for $y''$, differentiate for $y'''$, and substitute into $J$ and $K=a_{20}|_{n,n'\ {\rm substituted}}+C(13\nu/6-2T)E_{\rm quad}''$. Use $J_1$ for the derivative of $J$ with these substitutions. The three resulting zero equations are Laurent polynomials in $\nu,y$ and polynomials in $\sigma,p$ and the arclength jets of $e$. In particular at each differentiation $\sigma'=-\sigma^2-1+\nu^2-2\nu y$. The certificate for the following bounds and coefficients is [axis_curvature.sing](axis_curvature.sing). Run `Singular -q axis_curvature.sing`, which prints `Curvature differential-field identities checked.`

First $y$ is algebraic over $\mathbb K(\sigma)$. Otherwise the polynomial $K$ in $p$ has degree four with nonzero leading coefficient, and we may expand its root $p$ at $y=\infty$ in Puiseux series over $\overline{\mathbb K(\sigma)}$. In increasing $p$-degree the maximal $y$-powers of $K$ are $5,3,2,-1,-2$. The upper edges allow $p\sim z y^d$ only for $d=3/2,2$, with $z\ne0$. The coefficients at the two endpoints are nonzero: the constant term at power five is $176 C^2\nu^3$ and the degree-four coefficient at power minus two is $64C^2\nu^2$. At $d=3/2$ the top part of $J$ is $-40C^2\nu^2$. At $d=2$ the top part of the differentiated equation $K_1=K'$ (after eliminating higher derivatives of $y$) is $-384C^2\nu^2 z^5$. This proves the assertion. It also makes $p$ algebraic since $\mathbb K$ is a differential field and $\sigma'$ is algebraic over $\mathbb K(\sigma)$.

Now expand $y$ at $\sigma=\infty$ in Puiseux series over $\overline{\mathbb K}$. Write $y\sim b\sigma^r$, $b\ne0$. In differentiating, apply the arclength derivation to coefficients and $\sigma'\partial_\sigma$ to powers of $\sigma$. These derivations are compatible with algebraic extensions. For $r<2$, $p/\sigma^{r+1}\to-rb$; at $r=2$ this limit is $-2b(1+2\nu b)$, and for $r>2$, $p/\sigma^{2r-1}\to-2\nu r b^2$. Some displayed limits can be zero. In the following table each entry is a coefficient after division by the maximal predicted power of $\sigma$ and by $C^2$.

| Range | From $J$ | From $K$ when needed |
|---|---|---|
| $r<1/2$ | | $256\nu^2 e^2/b^2$ |
| $r=1/2$ | $\nu(304e/b-17b)$ | $\nu^2(256 e^2/b^2+297b^2-1632e)$ |
| $1/2<r<1$ | $-8\nu b(3r^3-13r^2+28r-9)$ | |
| $r=1$ | $-72\nu b(1+b^2)$ | |
| $1<r<2$ | $-4\nu b^3(13r+5)$ | |
| $r=2$, $x=\nu b$ | $-124\nu b^3(2x+1)$ | $\nu^2 b^4(4096x^2+4336x+1108)$ |
| $r>2$ | $-8\nu^2 b^4(13r+5)$ | |

The exponents in the three open intervals $1/2<r<1$, $1<r<2$ and $r>2$ for $J$ are $4+r$, $2+3r$ and $4r$, respectively. For $K$ on $r<1/2$ the exponent is $6-2r$. The certificate checks the support bounds at each endpoint and on the infinite rays. The weight of each monomial is affine on each of these intervals, so the contributing face can be extracted at an interior point and evaluated at symbolic $r$. At $r=1/2$ the first equation forces $b^2/e=304/17$, which fails the second equation. The cubic in $r$ is positive on $(1/2,1)$ since its derivative is everywhere positive and it is positive at $1/2$. At $r=2$ the quadratic in $x$ is nonzero at $-1/2$. Thus the only remaining case is $r=1$, $b=\pm i$. Conjugation allows us to take $b=i$.

Set $t=1/\sigma$, $j=y/\sigma$, $k=p/\sigma^2$. The exact derivative relation is
\[
 k=(t j_t-j)\big(1+2\nu jt+(1-\nu^2)t^2\big)+tD_{\mathbb K}j,
\]
where $D_{\mathbb K}$ acts only on coefficients. The constant terms are $j=i,k=-i$. Put $P_1=j^2t^5 J$, $P_2=j^3t^6 J_1$, $P_3=j^2t^6K$ with the scaled arguments. These are polynomials with no negative powers. The two partial derivatives of $P_1|_{t=0}$ at the seed in $j,k$ are $-180C^2\nu,-36C^2\nu$, respectively. A correction $c t^d$ in $j$ contributes $(d-1)c t^d$ to $k$ at its first order. Its multiplier in $P_1$ is therefore $-36 C^2\nu(4+d)$, nonzero for every positive Puiseux exponent. This determines $j$ uniquely through $t^2$, and excludes fractional powers at their first occurrence since the equations have integral powers. The resulting coefficients of $t^2$ in $P_2,P_3$ are respectively
\[
 \tfrac C3(42 B_0 i\nu-8A+43),\qquad
 -\tfrac{C\nu}{6}(24B_0 i\nu-29A+364).
\]
As $\nu$ is nonconstant, the first forces $B_0=0$ and $A=43/8$. The second then cannot vanish. This proves algebraicity over $\mathbb K$.

If $P(\kappa,\kappa')=0$ with varying $\kappa$, then $\kappa'$ is algebraic over $\mathbb C(\kappa)$, as are all higher arclength derivatives by differentiating on a regular arc. Hence $\mathbb K$ has transcendence degree one. The algebraic-orbit theorem and propagation finish the proof. For example, prescribing $\kappa$ to be a trigonometric polynomial in arclength suffices, irrespective of the torsion function. More generally it suffices for $dz/ds$ and $\kappa$ to be algebraic in one parameter $z$.

## Fixed principal directions of the axial strain (proved, with an exact polynomial calculation)

**Theorem.** If $\sigma=E\nu+J$ on an axis arc for arbitrary real constants $E,J$, then $u$ is Killing. This includes constant $\sigma$, in particular orthogonal $\operatorname{grad}F,\operatorname{grad}G$ on the axis. Geometrically this includes every tube for which the principal lines of the axial strain make fixed angles with the Frenet normal and binormal along an arc where the strain is nonzero. In fact in the $N,L$ frame,
\[
 S_{11}=-\kappa'/\kappa,\qquad S_{12}=-\sigma'/(2\nu).
\]
The first equality follows by differentiating $|\operatorname{grad}F|^2$ along $u$ and the second by differentiating (7) using $\operatorname{grad}G=2\kappa(\sigma N+\nu L)$. Since $\nu'=-2\nu\kappa'/\kappa$, a fixed ratio $S_{12}/S_{11}$ gives the asserted affine relation. The case $S_{11}\equiv0$ gives constant curvature and is covered by [90f798f4] and propagation from the axis.

Suppose $\sigma=E\nu+J$. Set $M=(1+J^2)/(1+E^2)$, $\Omega=(\nu+M/\nu)/2$, $D_0=(\nu-M/\nu)/2$ and $L_0=\kappa'/\kappa-E\Omega-J$, here using $L_0$ for the shifted logarithmic derivative. From (8),
\[
 \tau=\Omega-E L_0,\qquad \beta=D_0+E L_0,\qquad \alpha=-L_0+E D_0 .
\]
Write $p=L_0'$. If $L_0\equiv0$, all data in these formulas and $\nu'$ are algebraic in $\nu$. Otherwise, on $L_0\ne0$, use the quadratic and cubic equations above with these expressions. The multiplier on $p'$ in the quadratic equation becomes $16C\nu L_0(1+E^2)$. Thus the same eliminations give $R_1,R_2,R_3$, Laurent polynomial in $\nu,L_0$ and polynomial of respective degrees at most $3,4,4$ in $p$. The allowable denominators include $1+E^2$, always positive here.

If $\nu,L_0$ were algebraically independent, the resultants in $p$ of $R_1$ with $R_2$ and with $R_3$ would both vanish identically, since the actual $p$ is a common root. Test these identities on the line $\nu=L_0=\lambda$, setting $p=\lambda^2 z$. Divide the three polynomials by $C^2$ and by $\lambda^6,\lambda^7,\lambda^8$ respectively. Their coefficientwise limits $D_1,D_2,D_3$ as $\lambda\to\infty$ lie in $\mathbb Q[E,z]$. The cubic coefficient of $D_1$ is $12(1+E^2)$. The monic gcd in $\mathbb Q[E]$ of $\operatorname{Res}_z(D_1,D_2)$ and $\operatorname{Res}_z(D_1,D_3)$ is $(1+E^2)^7$. These exact identities, including the degree bounds, are checked by [axis_angle.sing](axis_angle.sing). Run `Singular -q axis_angle.sing`, which prints `Fixed-angle axis identities checked.` The Sylvester determinants with degree bounds $3,4$ commute with the limit. Both would have to vanish, which the gcd excludes at every real $E$.

It follows that for varying $\nu$, $L_0$ is algebraic in $\nu$. So is $\nu'=-2\nu(L_0+E\Omega+J)$ and hence all derivatives and multipoles. As above [c398917b] rules out this case. Constant $\nu$ gives constant $\kappa,\sigma$ and therefore zero axial strain, proving the claim.


The same argument allows a curved algebraic relation between the two axial invariants.

**Extension.** Suppose $\sigma=f(\nu)$ on a variable-curvature arc, with $f$ algebraic over $\mathbb C(\nu)$. If some branch above infinity has $f(\nu)/\nu\to E$ finite and $1+E^2\ne0$, such an arc cannot occur. For example this permits $\sigma$ to be any polynomial in $\kappa$ plus a real multiple of $1/\kappa^2$.

Write $a_1=f'(\nu)$, $O=(1+\nu^2+f^2)/(2\nu)$, $b_1=\nu-O$. Equations (8) give $T=\tau=O-a_1 e_0$. Set
\[
 L_0=e_0-\frac{f-a_1 b_1}{1+a_1^2},\qquad p=L_0'.
\]
Then $l=e_0-f$ and $T$ are affine in $L_0$ over the profile field. If $L_0\equiv0$, $\nu'$ and all the axis data are already algebraic in $\nu$. Otherwise the multiplier of $p'$ in the quadratic equation $E_{\rm quad}=0$ is $16C\nu(l+a_1(\nu-T))=16C\nu(1+a_1^2)L_0$. This uses the coefficients $16C\nu l,-16C\nu(\nu-T)$ on $l'',T''$. Solving gives $p'$ polynomial of degree at most two in $p$: the equation has jet weight at most two, giving $l^{(h)},T^{(h)}$ weight $h$, and $l',T'$ are affine in $p$. Induction under differentiation now makes $l^{(h)},T^{(h)}$ polynomials of degree at most $h$ in $p$ for $h\ge1$. Differentiation of profile coefficients uses $\nu'=-2\nu e_0$.

For the residuals use the three raw equations $J$, $J'$ and $K=a_{20}|_{n,n'\ {\rm substituted}}+C(13\nu/6-2T)E_{\rm quad}''$, in the unrestricted jets used for the single-point theorem. On imposing $E_{\rm quad}=0$ these coincide with $R_1,R_2,R_3$. Their jet weights are at most $3,4,4$ respectively, giving these same degree bounds in $p$. Giving $\nu,\sigma,l,T$ weight one and $l^{(h)},T^{(h)}$ weight $h+1$, their weights are at most $6,7,8$ and the quadratic equation has weight at most five. These universal bounds and the two multipliers are verified by `axis_contact.sing`.

To compute the scaled limits in the affine proof, regard $f_h=\nu^{h-1} f^{(h)}$ for $h\ge0$ as weight zero. The Puiseux expansion on the chosen branch gives limits $(E,E,0,0,\ldots)$. For every $h$, $\nu\,df_h/d\nu=(h-1)f_h+f_{h+1}$ tends to zero. Give $L_0,p$ weights one and two. The expressions for $e_0,l,T$ have weight at most one with denominators involving only $\nu,1+a_1^2$. Before solving for $p'$, assign it weight three; differentiation up to this step then raises weight by at most one. The formula solving for $p'$ divides an expression of weight at most five by $16C\nu(1+a_1^2)L_0$, of weight two, so it preserves the assigned bound. This proves inductively that all jets used retain the announced bounds.

At the top weights, evaluating the profile coefficients at their limits commutes with each step: derivatives of the weight-zero $f_h$ have zero leading value after dividing by $\nu$; all denominators are powers of $C,\nu,L_0,1+a_1^2$. Thus on $\nu=L_0=\lambda$, $p=\lambda^2z$, the limits after division by $C^2\lambda^{6,7,8}$ are exactly the three affine polynomials $D_i$ with slope $E$ and intercept zero. Their resultant gcd excludes a common zero for $1+E^2\ne0$. If $L_0$ were transcendental over the profile field, the original resultants would be identities in $L_0$ over that field and could be tested on this branch. This gives the same contradiction as above. Hence $L_0$ and $\nu'$ are algebraic over $\mathbb C(\nu)$ and [c398917b] rules out variable curvature.

## Every algebraic relation between the two axial invariants

**Theorem (proved, with exact polynomial calculations).** If $\kappa$ and $\sigma$ satisfy a nonzero polynomial relation with constant coefficients on an axis arc, then $u$ is Killing. The same statement holds with $\nu$ in place of $\kappa$, by (7). In particular any counterexample to A must have $\nu,\sigma$ algebraically independent.

Take varying $\nu$ and put $\sigma=f(\nu)$, algebraic over $\mathbb C(\nu)$. Let $\mathbb L=\mathbb C(\nu,f)$ be the profile field and $\delta=\nu\,d/d\nu$. By separability $\mathbb L$ is closed under $\delta$. Write $e=e_0$, $x=df/d\nu$, $y=\delta x$, $z=\delta^2x$, $h=\delta^3x$ in this section. If $e$ is algebraic over $\mathbb L$, then so are $\nu'$, $T=(1+\nu^2+f^2)/(2\nu)-xe$ and all the axis data. The algebraic-orbit theorem excludes varying curvature. Suppose, therefore, that $e$ is transcendental over $\mathbb L$. Constant $x$ is covered by the affine theorem above. Write $n=1+x^2$, nonzero in the profile field by reality.

**The equations at $e=\infty$.** Set $t=1/e$, $p=e'/e^2$, and $D=e^{-1}d/ds$. On profile coefficients $D=-2\delta$, and $Dt=-pt$. The formulas for $l,T$ give
\[
 tl=1-ft,\qquad tT=-x+(1+f^2+\nu^2)t/(2\nu).
\]
Thus $t^{k+1}l^{(k)}$ is obtained from $tl$ by successively applying $D+jp$ for $j=1,\ldots,k$, and likewise for $T$. Regard $M=Dp$ as unknown, so that $D$ on expressions in $(t,p)$ includes $M\partial_p$. In $t^4 E_{\rm quad}$, the multiplier on $M$ at $t=0$ is $16C\nu n$. The equation is affine in $M$ because it is affine in $l'',T''$. Its full multiplier is independent of $p$, as follows also from the formula for $L_0$ in the preceding section. We can solve it for $M$ rationally in $t$ over $\mathbb L$, polynomially of degree at most two in $p$, with coefficients regular at $t=0$. Using this derivative in $J,K$, the weights established above give degree bounds three and four in $p$. [axis_slope.sing](axis_slope.sing) gives the following expansions as polynomial identities in $p$:
\[
 \begin{aligned}
 t^6 J &=t\,16C^2\nu\,U/n+O(t^2),\
 t^8 K &=t^2 C^2\nu^2 V/n^2+O(t^3),\
 M|_{t=0}&=-[3np^2-2np-10xyp+4xy+4y^2+4xz]/n.
 \end{aligned}
\]
Here $U,V\in\mathbb Q[x,y,z,h,p]$ are the polynomials given in [profile_polynomials.sing](profile_polynomials.sing) as `zJ,zK`. Their respective degrees in $p$ are two and four, with leading quartic coefficient $64 n^3$ in $V$. For reproducibility, the code constructs the scaled input expressions by giving $l^{(k)},T^{(k)}$ weight $k+1$, multiplying by the appropriate power of $t$, and taking the coefficients through $t^3$. It solves the scalar linear equation for $M$ successively in those four coefficients, differentiating in the quotient by $t^4$. This quotient is preserved by $D$ because $Dt=-pt$. All these expansions use only powers of $C,\nu,n$ and nonzero numerical constants as denominators at $t=0$.

In particular $p$ is algebraic over $\mathbb L(t)$ by the equation for $K$. Embed the extension in Puiseux series at $t=0$ over $\overline{\mathbb L}$. After division by $t^2$ the scaled $K$ has bounded coefficients and unit leading coefficient in $p$, so $p$ is bounded. Its constant term $p_*$ satisfies $U(p_*)=V(p_*)=0$, and
\[
 2n\,\delta p_*=3np_*^2-2np_*-10xy p_*+4xy+4y^2+4xz.\tag{S}
\]
Indeed $D=-2\delta-pt\partial_t$ on the Puiseux expansion, by uniqueness of the extension of derivations to algebraic fields. Taking constant terms gives (S).

**The possible slopes at infinity.** On any branch above $\nu=\infty$, the preceding finite-slope theorem handles $f/\nu\to E$ with $1+E^2\ne0$. If $f/\nu$ has a pole, $x\sim c\nu^m$ with rational $m>0$ and $c\ne0$. Put $R=\operatorname{Res}_p(U,V)$, which vanishes on the profile. Its highest ordinary homogeneous part in $(x,y,z,h)$ has degree 28. At $(1,m,m^2,m^3)$ it is a nonzero rational constant times
\[
 m^4(9216m^4+16064m^3+14581m^2+8110m+1898).
\]
This cannot vanish for $m>0$. Dividing $R$ by $x^{28}$ gives a contradiction, since $\delta^j x/x\to m^j$.

The remaining possibility is $f/\nu\to i$ or $-i$, where $i^2=-1$. Conjugation allows the first sign. Here $x\to i$, and $w=x-i\sim c\nu^m$ for nonzero $c$ and rational $m<0$, because $x$ is nonconstant. The lowest homogeneous part of $R(i+w,y,z,h)$ has degree 14. Its value at $(w,y,z,h)=(1,m,m^2,m^3)$ is a nonzero constant times $m^4(m+2)$ times the irreducible polynomial over $\mathbb Q$
\[
 252m^7+375m^6-10482m^5-56296m^4-119602m^3-77208m^2+72292m+118768.
\]
Thus $m=-2$. Both homogeneous parts and the irreducibility check are in [axis_slope_series.sing](axis_slope_series.sing).

**The branch at $x=i$.** Use $w=x-i$ as the new Puiseux variable and set $u_1=y/w$, $v_1=z/w$, $h_1=h/w$. This change is valid since all the functions, including $p_*$, are algebraic in the nonconstant $x$. The limiting values of $(u_1,v_1,h_1)$ are $(-2,4,-8)$. The two polynomials $U/w^2,V/w^3$ in the new variables have regular coefficients. The quartic leading coefficient divided by $w^3$ is a unit, so $p_*$ has a finite limit. At the limiting triple the first polynomial is $-12i(p_*+2)^2$. Thus $p_*\to-2$.

Here $\delta=w u_1\partial_w$. In particular $v_1=u_1^2+w u_1\partial_w u_1$, $h_1=u_1v_1+w u_1\partial_w v_1$. Substitute these expressions and $\delta p_*=w u_1\partial_w p_*$ into $U/w^2,V/w^3$ and (S), using the left side minus the right side of (S) divided by $w$ as the third equation. At each exponent $d>0$, suppose corrections $a w^d,b w^d$ are made to $u_1,p_*$. In that order their coefficient columns in the three equations form the matrix
\[
 i\begin{pmatrix}
 16(2d-1)(d-1)&0\\
 2048d^2-6144d-5120&7680\\
 8(d-1)&-8(d-1)
 \end{pmatrix}.
\]
This is obtained by differentiation at the limiting values. For instance the corresponding variations in $v_1,h_1$ have coefficients $-2(d+2)a$ and $4(d^2+3d+3)a$. Outside $d=1/2,1$, the first two rows uniquely fix both coefficients from earlier terms. In particular no exponents outside the half-integers can occur, by applying those rows at the first such exponent.

At $d=1/2,1$ denote the respective free coefficients in $u_1$ by $a,b$. The second row determines the coefficient of $p_*$ at both steps. The polynomial consistency conditions through $d=7/2$ imply $a^2=-4i$ and $b=3i$. The exact calculation in `axis_slope_series.sing` uses the parameter $w^{1/2}$ modulo its eighth power. At each order it cancels the first two residuals using the displayed matrix (retaining the free coefficient at the two exceptions), and appends all residual coefficients to an ideal of $\mathbb Q(i)[a,b]$. Reduction by its Gröbner basis after order seven makes both $a^2+4i$ and $b-3i$ zero. At higher orders the first two rows always determine the continuation uniquely.

There are explicit series with these data. Take $c_1^2=(1+x^2)/2$ and set
\[
 y=(1+x^2)(x+c_1),\qquad p_*=2x(x+c_1).
\]
With $\delta x=y$, $\delta c_1=xc_1(x+c_1)$, substitution gives $U=V=0$ and (S) exactly, as checked in the same certificate. Near $x=i$ the two square-root choices give $u_1=(2i+w)(i+w+c_1)$, with the two possible coefficients $a$ and the same $b$. By the uniqueness just proved the profile must agree with one of these germs. Consequently these are identities of algebraic functions, with $c_1=y/(1+x^2)-x$ real on the physical arc.

**Excluding the last branch.** The preceding identities imply
\[
 \nu=d_1(1+x/c_1),\qquad f=d_2-d_1/c_1,
\]
where $d_1\ne0,d_2$ are real constants. Indeed $\delta[\nu/(1+x/c_1)]=0$ by the two derivative formulas, and $\delta f=\nu x$ gives the second identity by differentiation. This parameterizes a conic. Its point $x=0$, $c_1=\pm1/\sqrt2$ gives real, finite $\nu=d_1\ne0$ and $f$. We evaluate the identities of algebraic functions at such a point.

Write $J_b=t^5J$, $K_b=t^6K$ as functions of $(t,p)$ after solving for $M$. At $x=0,p_*=0$, both constant terms vanish, and the derivatives at $t=0$ satisfy
\[
 \partial_p J_b=0,\qquad \partial_p K_b=224 C^2\nu^2,\qquad
 \partial_t J_b=32 C^2(1+\nu^2+f^2+2c_1\nu f).
\]
These are the final identities in `axis_slope.sing`. Because the root of $K_b$ is simple there, it is also simple over the profile field, and the Puiseux solution has $p=p_*+t p_1+O(t^2)$. Its coefficient $p_1=-(\partial_t K_b)/(\partial_p K_b)$ is regular at this point. All input coefficients are regular there since $\nu\ne0$ and $n=1$. The order-$t$ equation for $J_b$ would now give $\partial_t J_b=0$. But its displayed value equals $32C^2[1+(f+c_1\nu)^2+\nu^2/2]>0$. This contradiction eliminates the branch. Thus $e$ is algebraic over the profile field whenever $\nu$ varies, completing the proof by the algebraic-orbit theorem.

## Arclength differential fields of linear projections

**Theorem (proved, with exact coefficient checks).** Let $q$ be any nonzero real linear combination of $\nu$ and $\sigma$. All axial data are algebraic over the arclength differential field $\mathbb K=\mathbb C(q,q',q'',\ldots)$. In particular, if $q,q'$ are algebraically dependent then the tube is Killing. This also covers any one projection that is a trigonometric polynomial in arclength. For example, one can prescribe $\sigma$ to be such a function without putting a separate condition on the curvature.

The curvature theorem handles $q$ proportional to $\nu$, so after multiplying by a constant take $q=\sigma-a\nu$ with $a\in\mathbb R$. Work on a variable-curvature arc. Write $e=e_0$ and $M=1+q^2+q'$. Equations (8) give
\[
 \sigma=a\nu+q,\qquad T=\tfrac12(1+a^2)\nu+aq+M/(2\nu)-ae .
\]
If $\nu$ is already algebraic over $\mathbb K$, so are its arclength derivatives and all the data by these formulas. Suppose that $\nu$ is transcendental.

First $e$ is algebraic over $\mathbb K(\nu)$. For the fixed-angle elimination above replace the constant intercept by $q$ and use $M/(1+a^2)$ in place of the constant called $M$ in that elimination. Put $\Omega=(\nu+M/((1+a^2)\nu))/2$ and $L=e-a\Omega-q$. The same expressions for $T,\alpha,\beta$ in terms of $L$ hold by substitution. The quadratic equation still solves for $L''$ with multiplier $16C\nu L(1+a^2)$, by the coefficients on $l'',T''$. If $L=0$ as a germ, algebraicity follows immediately. Otherwise the scaled leading equations on the test ray $\nu=L=\lambda$, $L'=\lambda^2 z$, are the same $D_1,D_2,D_3$ as in the fixed-angle proof. To check this, give $\nu,L$ weight one, $L'$ weight two and coefficients in $\mathbb K$ weight zero. Arclength differentiation raises weight by at most one. Acting on $\mathbb K$ it raises weight by zero, so it has no leading contribution there. The leading terms of $e,l,T$ on this grading depend only on $a$, not on $M$ or $q$. Solving the quadratic equation divides by a weight-two monomial times the fixed nonzero constant, exactly as in the finite-slope argument. These facts propagate the same leading forms through all substitutions. The resultant gcd $(1+a^2)^7$ excludes independence of $\nu,L$ over $\mathbb K$.

We may now take a Puiseux expansion at $\nu=\infty$ over $\overline{\mathbb K}$. If $e\sim b\nu^r$ with $r>1$, then $l/e\to1$, $T/e\to-a$, and the first two derivatives of each divided by $e^2,e^3$ have limits obtained by multiplying the original limiting ratio by $-2r,8r^2$, respectively. This follows from $d/ds=D_{\mathbb K}-2e\nu\partial_\nu$. Give $l^{(k)},T^{(k)}$ weight $1+k$. The quadratic equation has at most weight four with $\nu,\sigma$ of weight zero, and at most five when they have weight one. At the simultaneous top weights specified this way, with $\sigma/\nu\to a$, its coefficient after division by $\nu e^4$ is $64C r(3r+1)(1+a^2)\ne0$. The exact computations for this proof are in [axis_projection.sing](axis_projection.sing).

Thus $j=e/\nu$ is bounded. Set $t=1/\nu$ and denote the constant term by $j_0$, including the possibility zero. The scaled arclength derivative is $tD_{\mathbb K}+2jt\partial_t$. An axial jet $g^{(k)}$ normalized by $\nu^{k+1}$ is obtained from $g/\nu$ by successively applying $tD_{\mathbb K}+2j(t\partial_t-b)$ for $b=1,\ldots,k$. Here the two initial series are
\[
 l/\nu=j-a-qt,\qquad T/\nu=(1+a^2)/2-aj+aqt+Mt^2/2 .
\]
The normalized $E_{\rm quad},J,K$ use factors $t^5,t^6,t^8$. Their constant terms are polynomials in $j_0$ and $a$ only. They all contain $Q=(2j_0-a)^2+1$. For example the first is $C(1+a^2)Q(64j_0^2-24aj_0+a^2+1)$. After dividing by $Q$, take the two resultants in $j_0$ of the first quotient with the others. Their monic gcd in $a$ is $(1+a^2)^9$. Hence $j_0=(a\pm i)/2$ for real $a$, and by conjugation we take the plus sign.

For a correction $b t^d$ to $j$, denote by $m_E,m_J,m_K$ its multipliers in the three equations at this constant term, with factors $C,C^2,C^2$ removed. The certificate obtains them by using $j=j_0+\epsilon$, $\epsilon^2=0$, $t\partial_t\epsilon=d\epsilon$ in the leading forms. The monic gcd in $a$ of $\operatorname{Res}_d(m_E,m_J)$ and $\operatorname{Res}_d(m_E,m_K)$ is $(a-i)^5(a+i)^{14}$. Therefore there is no shared resonance at any positive exponent. Also $m_E$ is nonzero at $d=1,2,3$ for every real $a$. Starting at $j_0$, the first nonintegral Puiseux exponent through order three would solve a homogeneous equation with these three multipliers, so it cannot occur.

Use the polynomial seed
\[
 j_b=(a+i)/2+qt+\frac{M}{2(a+i)}t^2 .
\]
Substitution kills order one, uniquely determining that coefficient of $j$. At order two write $r_E,r_J,r_K$ for the seed residuals and $e_E,e_J,e_K$ for the three actual multipliers (constants restored). Consistency requires $r_J e_E-e_J r_E=0$. It equals $C^2 B_0$ times a complex polynomial in $a$ whose real and imaginary parts have monic gcd $(a^2+1)^2$. Thus $B_0=0$. At this value all three seed residuals vanish at order two, so uniqueness fixes the second coefficient too.

At order three form the two combinations $r_J e_E-e_J r_E$ and $r_K e_E-e_K r_E$ with the new residuals and multipliers. Dividing by $C^2$, their real and imaginary parts are four polynomials in $a,A$. In particular $q$ and all its derivatives have canceled. The monic gcd in $a$ of the pairwise resultants in $A$ is $(a^2+1)^4$. Both combinations cannot vanish for real $a$. This is a contradiction. The certificate performs all coefficient substitutions modulo $t^4$ and $i^2+1$.

It follows that $\nu$ is algebraic over $\mathbb K$. If $q$ is nonconstant and $q,q'$ are algebraically dependent, $\mathbb K$ has transcendence degree one by implicit differentiation. If $q$ is constant it has degree zero. The algebraic-orbit theorem and propagation give the asserted rigidity.

## Recovering the arclength speed from the unparameterized axial curve

**Theorem (proved, with exact computations).** On any arc of varying curvature, use $\nu$ as the independent variable, write $\sigma=f(\nu)$ and set $\delta=\nu\,d/d\nu$, $x=df/d\nu$. No algebraicity assumption on $f$ is made. The arclength speed $\nu'$ is algebraic over the field
\[
 \mathbb F_6=\mathbb C(\nu,\sigma,x,\delta x,\ldots,\delta^6x).
\]
In particular the unparameterized axial invariants and their derivatives through order seven determine a polynomial constraint on the speed. Over the differential field generated by the full profile under $\delta$, all arclength jets and magnetic multipoles are algebraic.

Here is a finite prolongation argument. Suppose $e=-\nu'/(2\nu)$ is transcendental over $\mathbb F_6$. The preceding calculation of $t^5J,t^6K$, with $t=1/e$, still applies. Solving $t^4E_{\rm quad}=0$ for $M=Dp$ uses only $x,\delta x,\delta^2x$ besides $\nu,\sigma,t,p$, where $D=e^{-1}d/ds$ and $p=e'/e^2$. The two scaled equations use at most $\delta^3x$, since the third axial derivatives use at most one derivative of $M$. Their rational coefficients in $t$ are regular at zero. Apply $D$ up to three times to both equations, using $Dp=M$, $Dt=-pt$, and $D=-2\delta$ on profile coefficients. All results are polynomials in $p$ with rational coefficients in $t$ over $\mathbb F_6$ regular at zero. These statements also follow directly from the jet recursions above, since the denominator solving for $M$ is independent of $p$ and is a unit at $t=0$.

As $t$ is transcendental over this finitely generated field, take a Puiseux branch of the common root $p$ over $\overline{\mathbb F_6}$ at zero. The quartic equation bounds $p$ as above. At the constant term of this branch we obtain $U=V=0$ and their first three formal derivatives equal to zero, using $\delta x=y$, $\delta y=z$, $\delta z=h$ and (S) for the formal derivative of $p_*$. Indeed specializing $D$ at $t=0$ on these expressions gives $-2\delta$ with (S). Dividing out the nonzero scalar factors of $U,V$ preserves all the prolonged zero equations by the product rule. This argument only differentiates the original equations before specializing. It does not require $\mathbb F_6$ to be a differential field.

Make the following change of variables in the finite system:
\[
 n=1+x^2,\qquad Y=(\delta x)/n,\quad Z=\delta Y,\quad P=p_*-2xY .
\]
The equation $U=0$ fixes $\delta Z=H$ polynomially. In the notation of [axis_shape.sing](axis_shape.sing), $H$ is minus one fourth of the part independent of $h$ in `g1`, whose $h$ coefficient equals four. The resulting polynomial derivative on $(x,Y,Z,P)$ has components
\[
 nY,\quad Z,\quad H,\quad P(xY+3P/2-1).
\]
Substituting $H$ into the transformed $V$ gives a polynomial $F$ (the script uses `f`). The point must satisfy $F,DF,D^2F,D^3F=0$, using $D$ here for this displayed polynomial vector field. This follows by eliminating $\delta Z$ and its successive derivatives using the prolongations of $U$. The four equations have degrees at most twelve in the four state coordinates.

We describe the exact fiber test and the degree bound which turns it into a global statement. For each integer $q=0,\ldots,864$, in the ideal of those four equations after $x=q$, the code reduces the following three polynomials to zero over $\mathbb Q$:
\[
 P,\qquad 2(Y-q)^2-(1+q^2),\qquad Z-Y[1+q^2+q(Y-q)].
\]
Reflection $(x,Y,Z,P)\mapsto(-x,-Y,-Z,P)$ preserves the four equations, as also checked. This gives 1,729 distinct fibers. The two points in each are simple. In fact the three displayed polynomials have independent differentials in $(Y,Z,P)$ at either root, and both points belong to the explicitly verified circle solution $Y=x+c_1$, $2c_1^2=1+x^2$, $P=0$, $Z=Y(n+xc_1)$. Since the three polynomials are in the specialized ideal, three linear combinations of the four input differentials have rank three there. By the implicit function theorem the only local branch of the common zero set at either point is the known curve.

For completeness, an irreducible component of positive dimension of a zero set in $\mathbb A^4$ given by polynomials of degree at most twelve has degree at most $12^3=1,728$. At the generic point of a component of codimension $k\le3$, take $k$ generic linear combinations of the defining equations, cutting the components containing that point properly at each step. The component is then among those of their codimension-$k$ intersection. Iterating the projective hypersurface Bézout inequality (or its affine inequality after discarding components at infinity) bounds its degree by $12^k$. If any different component were dominant over $x$, intersect it with generic affine hyperplanes down to a curve dominant over $x$, taking an irreducible curve component. The choice can be made dominant since the original component is dominant and generic cuts meet its generic $x$-fiber. Its degree is at most 1,728. This curve has empty affine fiber at all 1,729 tested values, by the local uniqueness just shown. On its normalized projective closure the nonconstant rational function $x$ maps onto $\mathbb P^1$. Distinct missing finite values require distinct points above the hyperplane at infinity. Their total number is at most the degree of the curve, by pulling back that hyperplane divisor to the normalization. This is a contradiction. Thus every common solution with $x$ transcendental over $\mathbb C$ lies on the known circle. This use of exact fibers includes a bound for components that escape to infinity under specialization.

If $x$ is constant, $\sigma$ is affine in $\nu$. Otherwise $Y=x+c_1$ is now an identity on the actual profile. Integrating it gives the conic for $(\nu,\sigma)$ derived above. Both alternatives make $\sigma$ algebraic in $\nu$ and are excluded on a variable-curvature arc by the algebraic slope theorem. This proves the asserted algebraicity of $e$. The field of algebraic functions over the full profile differential field is closed under $\delta$ and hence under $d/ds=-2e\delta$, giving the last assertion by (8) and the multipole induction.

## Algebraic torsion profiles, including constant torsion

**Theorem (proved, with an exact polynomial calculation).** Suppose on an arc of varying curvature the torsion is an algebraic function of $1/\kappa^2$, with a complex branch at infinity on which $\tau/\nu$ has a finite limit $a_*\ne1$, where $\nu=1/(C\kappa^2)$ is the normalized quantity in (8). Such an arc cannot occur. Consequently A holds for tubes with axes of constant torsion or, more generally, with torsion given by a polynomial in curvature. The complex branch is used only to test polynomial identities; no extension of the physical tube to small curvature is assumed.

Write $T_0=\tau$ and let $T_h=(\nu\,d/d\nu)^h\tau$. Since $\nu=1/(C\kappa^2)$, work in the function field of the given algebraic torsion profile over $\mathbb C(\nu)$. Its derivatives $T_h$ belong to the same field by separability. On the chosen branch, $T_h/\nu\to a_*$ for every fixed $h$, by the Puiseux expansion of the algebraic function. Write $l=e_0-\sigma$, $p=l'$. Then (8) becomes
\[
 \alpha=-l,\quad\beta=\nu-T_0,\quad
 \nu'=-2\nu(l+\sigma),\quad \sigma'=-\sigma^2-1-\nu^2+2\nu T_0,\quad
 T_h'=-2(l+\sigma)T_{h+1}.\tag{11}
\]
In the quadratic equation the multiplier on $p'$ is $16C\nu l$. If $l\equiv0$, putting $l=p=p'=0$ in that equation gives a polynomial in $\sigma$ over the profile field. To see it is a nonzero polynomial, evaluate at the formal argument $\sigma=\eta\nu$ with an indeterminate $\eta$ and divide by $\nu^5$. The limit is $-8C(-18\eta^2+5a_*-3)(a_*-1)^2$, which is nonzero. Thus $\sigma$ is algebraic over $\mathbb C(\nu)$. So is $\nu'$ and all axis data by (11). This contradicts variable curvature by [c398917b].

Otherwise work on $l\ne0$, solving for $p'$ in the quadratic equation. The four $R_i$ are now explicit Laurent polynomials in $\nu,l$, polynomial in $p,\sigma$ and the $T_h$. The certificate is [torsion_profile.sing](torsion_profile.sing). Run `Singular -q torsion_profile.sing`. It prints `Algebraic torsion profile identities checked.` Before the eliminations the only parameter in a denominator is the nonzero $C$.

**First projection.** Put $l=\lambda$, $p=\lambda^2 z$ at fixed $\nu,\sigma,T_h$. Use $R_3$ and $R_4$, with respective $p$-degrees at most four and five. Divide by $C^2\nu^2\lambda^6$ and $C^2\nu^2\lambda^7$ respectively. Their coefficientwise limits at infinity are
\[
 L_3=64z^4-16z^3+352z-128,\qquad
 L_4=-384z^5+304z^4-32z^3+1056z^2-1472z+512 .
\]
These have gcd one. Their resultant is nonzero, so the Sylvester determinant of the two scaled polynomials in $z$ is a nonzero Laurent polynomial in $\lambda$ over the field generated by the profile and $\sigma$. It vanishes at $\lambda=l$ since $z=p/l^2$ is then a common root. Thus $l$ is algebraic over that field. This works even if $\nu,\sigma$ are already dependent: the leading polynomial test holds in their actual function field because $\nu\ne0$. Equation (11) and implicit differentiation then give algebraicity of $p$ over the same field. If $\nu,\sigma$ are dependent, the varying $\nu$ already gives curve closure of the axis data as before.

**Second projection.** Suppose instead that $\nu,\sigma$ are algebraically independent. Put $t=1/\nu$, $\eta=\sigma/\nu$, $j=l/\nu$, $k=p/\nu^2$ and $W_h=T_h/\nu$. Embed the finite algebraic extension containing $j,k$ in Puiseux series in $t$ over $\overline{\mathbb C(\eta)}$, choosing the above branch of the profile so $W_h\to a_*$. This is possible by the Newton–Puiseux theorem, first for the profile and then for the extension. Equation (11) gives
\[
 k=-2(j+\eta)j+2t(j+\eta)j_t+
       (\eta^2+2\eta j-1+2W_0-t^2)j_\eta.\tag{12}
\]
The two formal partial derivations agree with the derivations on algebraic functions by uniqueness of extension in characteristic zero. Neither $t\partial_t$ nor $\partial_\eta$ lowers the order in $t$.

Take $d_i=(6,7,8,9)$, $m_i=(2,3,2,3)$. The expressions
\[
 E_i=C^{-2}j^{m_i}t^{d_i}R_i(\nu=1/t,\ \sigma=\eta/t,\ l=j/t,\ p=k/t^2,\ T_h=W_h/t)
\]
are polynomials in $t,j,k,\eta,W_h$ by the support checks in the certificate. Write $D_i(x)=E_i|_{t=0,\,W_h=x}$, using $x$ here for an indeterminate slope. In taking limits below evaluate at $x=a_*$. Their coefficients are rational numbers independent of all the solution constants. Consider the order of $j$ in $t$.

* If $j$ has positive order, $k\to0$ by (12). At $j=k=0$, however, $D_2(x)=-(-18\eta^2+5x-3)(108\eta^2+16x^2-54x+27)(x-1)^5$, nonzero in $\eta$ at $x=a_*$.
* If $j$ has a pole, $k/j^2$ is bounded by (12); denote its limit by $z$. Give $j,k$ weights $1,2$. The weights of $E_3,E_4$ are bounded by $m_3+6,m_4+7$, respectively. Divide by these powers of $j$ and take the limit. The highest-weight terms of $D_3,D_4$ at $(j,k)=(1,z)$ are exactly $L_3,L_4$. Their coprimality excludes this case.
* Otherwise $j$ has a finite nonzero constant term $j_0$, and $k$ is bounded. The four $D_i$ have the common zero $(j_0,k_0)$ over $\overline{\mathbb C(\eta)}$. To determine $j_0$, let $r_i=\operatorname{Res}_k(D_1(x),D_i(x))/(j^4(j^2+(1-x)^2))$ for $i=2,3,4$. Each quotient is a polynomial in $x,j,\eta$. At $\eta=0,1$ the $k$-degrees of the four input polynomials and the $j$-degrees of the three quotients retain their generic values $3,4,4,5$ and $18,18,24$. For each of these two specializations take $\operatorname{Res}_j(r_2,r_3)$ and $\operatorname{Res}_j(r_2,r_4)$. The monic gcd of the four resulting polynomials in $x$ is $(x-1)^{138}$. If $j_0$ were not a root of the known denominator, then all three quotients at $x=a_*$ would vanish at $j_0$ over $\overline{\mathbb C(\eta)}$. The two Sylvester determinants eliminating $j$ would vanish identically in $\eta$ there, contradicting their gcd test. Thus $j_0=\pm i(1-a_*)$, where $i^2=-1$, and (12) gives $k_0=-2j_0(j_0+\eta)$. It suffices to test the plus sign: otherwise conjugate the equations and the branch, replacing $a_*$ by $\overline{a_*}$.

For the plus sign put $j_b=i(1-W_0)$, $k_b=-2i(j_b+\eta)(1-W_1)$. The four residuals at this pair have zero coefficients at orders zero and one in $t$, identically with the $W_h$ as independent indeterminates. For $B_0=0$ their coefficients at order two vanish identically as well. These identities allow possibly fractional orders in the actual $W_h-a_*$.

Here are the rank calculations needed to use them. At $W_h=x$ let $M$ be the $4\times2$ Jacobian of the $D_i(x)$ in $j,k$ at $j_b,k_b$. Let $b_2,b_3$ be the four-component columns of the order-two and order-three coefficients of $E_i$ on the seed $j_b,k_b$, again at $W_h=x$, setting $B_0=0$ for $b_3$. For $b_2$ factor out $B_0/C$ and for $b_3$ factor out $1/C$, writing $v_2,v_3$ for the resulting polynomial columns. The certificate checks the following monic gcds, using the specializations $\eta=0,1,2$ together.

* The gcd of the $2\times2$ minors of $M$ is $(x-1)^6$.
* The gcd of the $3\times3$ minors of $[M,v_2]$ is $(x-1)^{10}$.
* For $[M,v_3]$ take its four maximal minors at each of the three specializations. Eliminate $A$ between the first of these twelve minors and each of the other eleven. The gcd of the resulting polynomials in $x$ is $(x-1)^{20}$.

In particular $M$ at $x=a_*$ has rank two over $\mathbb C(\eta)$. Both entries of $(j-j_b,k-k_b)$ have order at least two. Indeed their constant terms vanish. If the pair had positive order less than two, the leading correction would lie in the kernel of $M$ by Taylor expansion and the seed identities. At order two the same expansion requires $b_2$ to lie in the column space of $M$; all the augmented maximal minors must vanish identically in $\eta$. Since $a_*\ne1$ the second gcd forces $B_0=0$. Now the residual on the seed starts in order at least three, so the identical kernel argument makes the correction have order at least three. At order three $b_3$ must lie in the column space of $M$, requiring all its augmented maximal minors to vanish at the same value of $A$. The last gcd excludes this for $a_*\ne1$. This rules out the last case. Therefore $\sigma$ is algebraic over $\mathbb C(\nu)$, and by the first projection and (11) so are $l,p,\nu'$ and all derivatives of the axis data. The algebraic-orbit theorem gives the contradiction. For the polynomial-in-curvature consequence, $\kappa^2=1/(C\nu)$, so $\kappa\to0$ on each branch above infinity. Constant curvature is already covered.

**Profiles depending on both axial invariants.** There is also a two-variable version. Suppose $T=\tau$ is algebraic over the field generated by the actual germs $\nu,\sigma$. If $\nu,\sigma$ are algebraically dependent, the tube is Killing. If they are independent, it suffices that on some Puiseux branch with $t=1/\nu$ and indeterminate $\eta=\sigma/\nu$, the quantity $tT(1/t,\eta/t)$ have a finite *constant* limit $a_*\ne1$. For example this covers $T$ polynomial in $\kappa$ and $\sigma/\nu$ together. Here all statements concern arcs and the constant-curvature case is covered as before.

We give the modifications to the two projections. In the dependent case with varying $\nu$, $T,\sigma$ are algebraic in $\nu$, and the first projection of the one-variable proof applies without a branch assumption. Suppose then that $\nu,\sigma$ are independent. Partial derivatives $T_\nu,T_\sigma$ and their iterates belong to the profile field by separability. At fixed $\nu,\sigma$ send $l=\lambda$ to infinity with $p=\lambda^2z$. Differentiating a profile coefficient has leading action $-2\lambda\nu\partial_\nu$, since $\sigma'$ is independent of $l$. The unchanged top polynomials in the first projection can be seen precisely as follows. In the raw equations give $l^{(h)}$ weight $1+h$, $T^{(h)}$ weight $h$, and $\nu,\sigma$ weight zero. Solving $E_{\rm quad}$ for $l''$ writes $l''=N/l$ and $l'''=M/l^2$ with respective numerator weights at most four and six. After this substitution, $l^2J,l^2K$ have weight at most six and eight respectively; these cancellations are checked in `axis_profile_weights.sing` before making any torsion-profile substitution. The highest-weight part in each $T^{(h)}$ after substitution comes from differentiating using $-2\lambda\nu\partial_\nu$ on profile coefficients and the same leading derivatives on $l,p$ as for a one-variable profile. This follows by induction: $T'$ has weight at most one, $T''$ at most two and it depends on $p$ but not $p'$. Thus the quadratic equation determines $p'$ at weight at most three, and thereafter differentiation raises weight by at most one. Dropping the term $\sigma'\partial_\sigma$ loses at least one weight. Consequently the top powers in $K,K'$ give exactly $L_3,L_4$ of the first projection, with only the pure $\nu$-derivatives of $T$ entering before cancellation. The degree bounds in $p$ follow as well from the raw jet weights $h$ used in the slope-profile proof. The same resultant makes $l$ algebraic over $\mathbb C(\nu,\sigma)$; $p$ is then algebraic by differentiation. If $l\equiv0$, these algebraicities hold directly.

Extend to Puiseux series as in the second projection. For any variable-curvature orbit define $T_h=(\mathcal E)^hT$, now using the derivative *along* the orbit, $\mathcal E=(\nu/\nu')d/ds$. Equations (11) and the residuals for logarithmic derivatives are exact with this definition. In $t,\eta$ variables,
\[
 \mathcal E=-t\partial_t-
 \frac{\eta^2+2\eta j-1+2T/\nu-t^2}{2(j+\eta)}\partial_\eta .
\]
Unless $j$ is bounded with constant term $-\eta$, the coefficient of $\partial_\eta$ is bounded even if $j$ has a pole. Then $T_h/\nu=(1+\mathcal E)^h(T/\nu)$ has the same constant term $a_*$ for every $h$, by induction. This covers $l\equiv0$ as well, when the zero-branch quadratic test applies. The rest of the second projection uses only these constant terms and the seed identities in independent $W_h$. In particular the minors are specialized in $\eta$ after taking leading coefficients, so $W_h-a_*$ may depend on $\eta$.

Finally, if $j\to-\eta$, use $\nu^{-1}d/ds$ directly. Its leading action on bounded series is $-(\eta^2+1-2a_*)\partial_\eta$ on their constant terms, since its $t\partial_t$ coefficient $2(j+\eta)$ tends to zero. Also $\nu'/\nu^2\to0$. It follows that $l/\nu\to-\eta$, $l'/\nu^2\to k_0=\eta^2+1-2a_*$, $l''/\nu^3\to-2\eta k_0$, and $l'''/\nu^4\to-k_0\partial_\eta(-2\eta k_0)$. The constants of $T^{(h)}/\nu^{h+1}$ are zero for $h\ge1$. On these jets the weight-five part of $E_{\rm quad}/(8C\nu^5)$ is
\[
 -(a_*^2+2a_*-2)\eta^2+3a_*^3+3a_*^2-6a_*+2.
\]
Its coefficients in $\eta$ have no common zero. This evaluation uses `axis_profile_weights.sing`. This contradicts the quadratic equation and completes the extension.

A consequence for an unrestricted tube can be phrased without prescribing a torsion profile. Let $\mathbb T$ be the differential field generated by the torsion, its arclength derivatives, and complex constants. All axial data are algebraic over $\mathbb T(\nu)$. Indeed, if $\nu$ is algebraic over $\mathbb T$, use the axis-geometry cubic. Otherwise suppose $\nu,\sigma$ algebraically independent over $\mathbb T$. Repeat the two-variable proof over this differential base, with $T\in\mathbb T$ and $a_*=0$. The first projection has an additional coefficient derivation $D_{\mathbb T}$ of weight zero, leaving the top terms unchanged. In the second projection $\mathcal E$ acquires the term $-t D_{\mathbb T}/(2(j+\eta))$. It preserves positive order whenever $j+\eta$ does not tend to zero. In the canceled-speed test the extra term in $\nu^{-1}d/ds$ is $tD_{\mathbb T}$, with zero leading action on bounded series. Thus the same contradiction applies. We conclude that $\sigma$ is algebraic over $\mathbb T(\nu)$. Its partial derivative $\sigma_\nu$ cannot vanish, since that would put $\sigma$ in $\overline{\mathbb T}$ and the Riccati equation would make $\nu$ algebraic there. The identity $D_{\mathbb T}\sigma+\nu'\sigma_\nu=-\sigma^2-1-\nu^2+2\nu T$ now gives $\nu'$ algebraic over $\mathbb T(\nu)$. In particular if the torsion satisfies a first-order autonomous algebraic equation, a non-Killing orbit has frame-quotient closure of dimension exactly two.

There is a further restriction when $\nu$ is transcendental over $\mathbb T$. On every branch at $\nu=\infty$ over $\overline{\mathbb T}$,
\[
 \sigma/\nu\longrightarrow i\quad\text{or}\quad-i .
\]
Here the earlier algebraicity over $\mathbb T(\nu)$ allows a Puiseux expansion. Write $\sigma\sim c\nu^r$, $c\ne0$. Since $\sigma_\nu\ne0$, the Riccati equation gives
\[
 e_0=\frac{D_{\mathbb T}\sigma+\sigma^2+1+\nu^2-2\nu T}{2\nu\sigma_\nu}.
\]
On series, arclength differentiation is $D_{\mathbb T}-2e_0\nu\partial_\nu$. In the coefficient checks below all arclength jets of $T$ belong to the base field and have zero weight.

* If $r<1$, $e_0\sim d\nu^h$ with $h>1$ and $d\ne0$. For $r=0$ use the first nonconstant power in $\sigma$ in the denominator of the displayed formula. Then $l/e_0\to1$, $l'/e_0^2\to-2h$ and $l''/e_0^3\to8h^2$. In $E_{\rm quad}$ give $l^{(a)}$ weight $1+a$, and first keep $\nu,\sigma$ of weight zero. The maximum weight is four. Giving $\nu,\sigma$ each weight one instead gives maximum five, with $1/\nu$ always of opposite weight to $\nu$. The terms of weight four and joint weight five are $16C\nu[-2l^2l'+(l')^2+ll'']$. All other terms disappear on division by $\nu e_0^4$, since $\sigma=O(\nu)$ and $e_0/\nu$ has a pole. The remaining coefficient is $16C(4h+12h^2)\ne0$.
* If $r>1$, then $l/\sigma\to b=1/(2r)-1$ and $l^{(a)}/\sigma^{a+1}\to(-1)^a a! b$. This follows by differentiating the Puiseux series with $\sigma'/\sigma^2\to-1$. Give $\sigma$ weight one in the first weight system as well. The maximum first and joint weights of $E_{\rm quad}$ are again four and five. On dividing by $\nu\sigma^4$ the remaining coefficient is $40C b^2(b+1)\ne0$.
* For $r=1$, assume $c^2+1\ne0$. Put $b=(c+1/c)/2$, $j=b-c$. Then $e_0/\nu\to b$, $l/\nu\to j$. The limits of $l',l'',l'''$ after division by $\nu^2,\nu^3,\nu^4$ are $-2bj,8b^2j,-48b^3j$. The joint-weight leading parts of $E_{\rm quad},J,K$ at these limits, with $\sigma/\nu=c$, must all vanish. After multiplication by $c^{12}$ and cancellation using $c(1/c)=1$, their monic gcd is $c^4(c^2+1)^3$. This excludes the assumed $c$.

The coefficient extractions for these three cases were run with `Singular -q torsion_large_speed.sing` and `Singular -q torsion_large_slope.sing`. Both scripts check the required weights and coefficients, including the final gcd, and are included in the verifier.

The first exponent on these branches is also restricted. On the plus branch, put $t=1/\nu$ and write
\[
 \sigma/\nu=i+t^d b(t),\qquad b(0)\ne0.
\]
The correction cannot be identically zero, since the embedding of the function field is injective and the physical invariants are real. Then
\[
 d\in\{1/2,11/12\}\ \cup\ [1,2],\qquad A=13\text{ if }d>1 .
\]
The conjugate branch has the same restrictions. Here the interval is understood to contain only rational Puiseux exponents.

For the calculation set $z=t^d$, $g=i+zb$, $j=e_0/\nu$, and $\delta=t\partial_t$. From the Riccati equation,
\[
 j=\frac{g^2+1-2tT+t^2+t zD_{\mathbb T}b}{2[i+z((1-d)b-\delta b)]}.
\]
In expressions polynomial in $z,t$ with coefficients the jets of $b$, the normalized derivative is $tD_{\mathbb T}+2j(t\partial_t+dz\partial_z+\delta_b)$, where $\delta_b$ acts only on the coefficient jets by $\delta$. The inputs $l/\nu=j-g$, $T/\nu=tT$ and their normalized derivatives follow as before, subtracting $2hj$ in differentiating a quantity normalized by $\nu^h$. The denominator in $j$ is a unit. In $t^5 E_{\rm quad}$ every monomial in $t,z$ of total degree less than three vanishes. The coefficient of $z^3$ after taking coefficient-jet limits is $-8Ci(2d-1)(12d-11)b(0)^3$. Positive $\delta$-derivatives of bounded Puiseux coefficients have zero constant term. Terms with an arclength coefficient derivative carry a factor $t$, so those derivatives of $b$ do not enter this pure coefficient. For $d<1$ it is the only possible contribution at order $3d$. For $d>1$ the coefficient of $t^3$ is $4(A-13)$, so $A=13$. For $d>2$ the pure $t^4$ coefficient at $A=13$ would have to vanish. It is $-32CT^2+16CiT'-8T-16C$. Its imaginary part forces $T'=0$ on the real arc, and constant torsion already implies Killing. The computations through total degree four, retaining arbitrary coefficient jets before taking the indicated limits, are in [axis_torsion_branch.sing](axis_torsion_branch.sing).

## Vanishing mixed normal Hessian

**Theorem (proved, with exact coefficient checks).** If $\beta=\langle\nabla_N B,L\rangle=0$ on any axis arc, the tube is Killing. Equivalently this covers the exceptional torsion law $T=\nu$ in the preceding theorem. The diagonal entry $\alpha$ of the normal Hessian can be arbitrary in the hypothesis.

Suppose the curvature varies. If $l=-\alpha$ vanishes identically, the normal Hessian is zero, so the accepted zero-quadrupole theorem [8af2d63b] applies. Otherwise the first projection in the torsion-profile proof makes $l$ algebraic over $\mathbb C(\nu,\sigma)$, since it did not use the leading slope. Algebraic dependence of $\nu,\sigma$ is already excluded. We again expand at $\nu=\infty$ over $\overline{\mathbb C(x)}$, $x=\sigma/\nu$. With $j=l/\nu$ and $k_0=l'/\nu^2$ the coprime large-$j$ forms $L_3,L_4$ still exclude a pole of $j$. For bounded $j$, (12) bounds $k_0$. At $T_h/\nu=1$ the gcd of the three resultants in $k_0$ of $D_1(1)$ with $D_2(1),D_3(1),D_4(1)$ is a nonzero constant times a power of $j$. This additional exact test is in `torsion_profile.sing`. Hence $j\to0$.

Write $l\sim u(x)\nu^\gamma$ with rational $\gamma<1$ and nonzero algebraic coefficient $u$. Put $\partial=(1+x^2)d/dx$. For any series with first term $a(x)\nu^r$, its arclength derivative has coefficient $(\partial-2rx)a$ at power $\nu^{r+1}$, allowing cancellation there. This follows from $\nu'=-2\nu(l+\sigma)$, $\sigma'=\nu^2-1-\sigma^2$. Thus the leading coefficients of $l,l',l'',l'''$ at their respective powers $\nu^{\gamma+i}$ are $u,uk,uQ,uR$, where
\[
 k=\partial u/u-2\gamma x,\qquad Q=k^2-2xk+\partial k,\qquad R=(k-4x)Q+\partial Q .
\]
Use the raw equations $E_{\rm quad},J,K$ after substituting $T=\nu$ and its arclength derivatives. Their relevant weights are $3+2\gamma,4+2\gamma,6+2\gamma$. Here $\nu,\sigma$ have weight one, $1/\nu$ has weight minus one, and $l^{(i)}$ has weight $\gamma+i$. The computation below is in [axis_equal_torsion.sing](axis_equal_torsion.sing).

There are three breakpoints $\gamma=-1/2,-1,-3/2$. For $\gamma<-1/2$, at the first breakpoint height in the quadratic equation only its part independent of $l$ and its derivatives can survive. The normalized coefficient is $(14-A)(1+x^2)$, so $A=14$. Below $-1$, with $A=14$, the corresponding coefficients in $E_{\rm quad}$ and then $J$ force $B_0=d_0=0$, from $2B_0 x$ and $d_0(1+x^2)/2$ after setting $B_0=0$. Below $-3/2$ the analogous $E_{\rm quad}$ coefficient forces $H=-10$. But the coefficient in $J$ is then $(b-3h_3)x-2C$, nonzero as $C\ne0$. These tests follow by putting $u=0$ in the endpoint forms: every term involving an $l$-jet decreases strictly in weight on moving left.

On each of the three open intervals between $1,-1/2,-1,-3/2$, use the constants just forced. The leading terms are exactly the same quadratic expressions in the $l$-jets throughout. The certificate checks the weights at both endpoints of each interval and intersects their maximizing monomials. Every weight is affine in $\gamma$, which proves the assertion on the whole interval. Substitution gives $\partial k=3xk/2-2k^2-1$ from $E_{\rm quad}$. After applying this equation to $Q,R$, the two cubic equations require
\[
 -108x^2+137xk+4k^2+78=0,\qquad
 45x^3k+20x^2k^2+32xk^3+32k^4+890x^2-661xk+46k^2-146=0 .
\]
Their resultant in $k$ is nonzero in $\mathbb Q[x]$, a contradiction.

For the endpoints write $g=-2\gamma\in\{1,2,3\}$. Divide the three endpoint forms by $Cu^2,C^2u^2,C^2u^2$, respectively. The following auxiliary variables express all their coefficients polynomially, as verified by reversing the substitutions in the script.

| $g$ | $m$ | $n$ | $o$ |
|---|---|---|---|
| 1 | $(A-14)/(Cu^2)$ | $0$ | $0$ |
| 2 | $B_0/(Cu)$ | $B_0/(Cu^2)$ | $d_0/(C^2u^2)$ |
| 3 | $(H+10)/(Cu^2)$ | $(b-3h_3)/(C^2u^2)$ | $1/(Cu^2)$ |

The first normalized equation has coefficient $16$ on $\partial k$, fixing it as a polynomial in $x,k,m,n,o$. Denote the resulting value by $K_1$. Define a polynomial derivation on these five variables by $\partial x=1+x^2$, $\partial k=K_1$, and $\partial z=-w_z(k-gx)z$ for $z=m,n,o$. Here the weights are $(2,2,2)$ except at $g=2$, where they are $(1,2,2)$. These are the actual derivatives by the definitions in the table. Substitute $K_1,\partial K_1$ for $\partial k,\partial^2 k$ in the other two normalized equations, calling the resulting polynomials $f_1,f_2$. Both and their first three $\partial$ derivatives must vanish. For each of the three endpoints the eight polynomials generate the unit ideal in $\mathbb Q(x)[k,m,n,o]$. The certificate constructs the polynomials from the raw axis equations, performs all three Gröbner basis checks over this rational function field and also checks the normalizations and open-interval tests. This excludes the last possible exponents. Constant-curvature rigidity and propagation now prove the theorem.

## Constant mixed Hessian and asymptotically affine torsion

**Theorem (proved, with exact coefficient checks).** A holds whenever the mixed normal Hessian $\beta$ is constant on an axis arc. In particular every affine torsion law $T=a_*\nu+b_*$ is covered. More generally, a variable-curvature tube cannot have an algebraic torsion profile over $\mathbb C(\nu,\sigma)$ with a branch on which $\beta=\nu-T$ tends to a finite nonzero constant as $t=1/\nu\to0$ at generic $x=\sigma/\nu$. This includes Puiseux convergence at arbitrarily small positive exponents.

First suppose $\beta=B_*\ne0$ is constant. By the same first projection and the resultant at slope one used above, $l/\nu\to0$. If $l\equiv0$ the quadratic equation already gives a contradiction: its coefficient at weight three after $\sigma=x\nu$ is $16CB_*^2$. For $l\sim u(x)\nu^\gamma$, $\gamma<1$, use $\partial,k,Q,R$ as in the preceding proof. For $0<\gamma<1$ the leading equations are the same two incompatible polynomials in $x,k$ as before. For $\gamma<0$ the coefficient of $\nu^3$ in the quadratic equation is again $16CB_*^2$. The endpoint weight tests and the following calculation are in [axis_constant_beta.sing](axis_constant_beta.sing).

This leaves $\gamma=0$. Set $m=B_*/u$ and divide the three leading forms by $Cu^2,C^2u^2,C^2u^2$ as before. The first fixes $\partial k$ with coefficient $16$. In the other two equations substitute this value and its derivative, using $\partial m=-km$. The Gröbner basis of these two equations and their derivatives through order three over $\mathbb Q(x)$ reduces both $k$ and $m^2+1$ to zero. Thus $u=\pm iB_*$ and $k=0$. The algebra below uses $u=iB_*$; replacing $i$ by $-i$ gives the same conclusions.

For the higher terms put $y=l-iB_*$, $z=l'/(\nu l)$ and $L=\nu^{-1}d/ds$. Both $y,z$ tend to zero, and
\[
 Lt=2t(x+tl),\qquad Lx=1+x^2+2txl-2B_*t-t^2,\qquad Ly=lz.
\]
The three equations multiplied by $t^3,t^4,t^6$ are regular at $t=y=z=0$ in the normalized jets. In the first equation the multiplier of $q=l''/(\nu^2 l)$ is $16Cl^2$, a unit there. Solve it for $q$ and set $Lz=q-z^2+2(x+tl)z$. Also $l'''/(\nu^3 l)=(z-4(x+tl))q+Lq$. The two scaled cubic equations now give regular functions $f_1,f_2$ in $t,x,y,z$. Take as rows $f_1,f_2,Lf_1,Lf_2$. These calculations use [beta_taylor.sing](beta_taylor.sing), called by `axis_constant_beta.sing`.

Let $M$ denote their matrix of derivatives in $y,z$ at $t=y=z=0$. Already at $x=0$ the determinant from its first two rows is $-(320\cdot182-100\cdot664)C^4 B_*^3\ne0$. Thus $M$ has rank two over $\mathbb C(x)$. The seed values at $y=z=0$ vanish at $t=0$. Consequently $(y,z)=O(t)$ on any Puiseux branch, since a correction at an earlier order would be in the kernel of $M$. At order one let $v$ be the column of the coefficients of $t$ on the seed. The minors of $[M,v]$ with row triples $(1,2,3),(1,2,4)$ at $x=0$, divided by $C^5B_*^3$, are
\[
 578880(A-14)i+599040 B_0 B_*,\qquad
 2013696(A-14)i+1825920 B_0 B_* .
\]
These must vanish, since they are specializations of polynomial identities in $x$. Their determinant in $i(A-14),B_0B_*$ is nonzero. Hence $A=14,B_0=0$. At these constants the order-one seed column vanishes identically, so $(y,z)=O(t^2)$ by the same rank argument. With $v$ now the order-two seed column, the corresponding two normalized minors are
\[
 -i(11393280C B_*+283680d_0)/C,\qquad
 -i(39348288C B_*+990672d_0)/C.
\]
Their vanishing forces $CB_*=0$, a contradiction. This proves the constant case, including complex constants in the coefficient argument. Together with the preceding theorem and the nonexceptional slopes this proves the affine-law assertion.

For the extension to $\beta\to B_*\ne0$, use the first projection for two-variable geometry. It makes $l$ algebraic over the profile field. The pole test and the resultant for the four $D_i(1)$ still show $l/\nu\to0$. For the possible canceled-speed branch $l/\nu\to-x$, use the canceled-speed quadratic test above directly at $a_*=1$; its polynomial in $x$ is nonzero. Thus there is no issue defining logarithmic derivatives on the other branches. For $l=o(\nu)$ the operator $L$ preserves Puiseux order and has leading action $(1+x^2)\partial_x$ on coefficient functions of order zero. All scaled arclength derivatives $\beta^{(r)}/\nu^r$ for $r\ge1$ tend to zero. For example the recursion for such jets is $b_{r+1}=L b_r-2r(x+tl)b_r$. Explicitly the full equations, after putting $T=\nu-\beta$, have weights at most $3,4,6$ when $l^{(r)},\beta^{(r)}$ are given weight $r$ and $\nu,\sigma$ have weight one. If the weights of all $l$-jets are increased by one these bounds increase by two. This is checked in [axis_beta_seed.sing](axis_beta_seed.sing). Interpolating the bounds for $0\le\gamma\le1$ shows that terms involving the positive-order errors in the scaled $\beta$-jets cannot change the leading tests for $\gamma\ge0$. For $\gamma<0$ use the first of the two weight systems. This proves the same limiting values $l\to iB_*$, $l'/(\nu l)\to0$ up to changing the choice of $i$.

For clarity about fractional powers, move the seed with the actual profile to $l=i\beta$. Parameterize deviations by $y=l-i\beta$, $z=L(l-i\beta)/l$. Use $L_0$ for $L$ along the seed, tangent to it before imposing the quadratic equation. On functions of $t,x$ it has the coefficients above with $l=i\beta$, $B_*$ replaced by $\beta$. In the three raw scaled equations, evaluated on this seed together with its tangent jets, the constant coefficient in explicit powers of $t$ vanishes **identically in the profile jets**. At $A=14,B_0=0$ the coefficient of $t$ also vanishes identically. To verify these identities, set $n_0=\beta$, $n_{h+1}=L_0 n_h/[2(x+ti\beta)]$. The denominator has nonzero constant term at generic $x$, and $n_h\to0$ for $h\ge1$. Then compute on the seed using $L_0 n_h=2(x+ti\beta)n_{h+1}$ and the normalized jet recursion. The script `axis_beta_seed.sing` checks both identities with the $n_h$ independent, so the actual Puiseux corrections to these jets need no rate estimate.

The same order bounds on seed residuals hold after solving the quadratic equation and prolonging. Indeed its multiplier is a unit at the limiting point. Solving changes the seed value of $Lz$ by the order of its residual. Replacing the tangent derivative by the solved derivative in any regular expression changes the result on the seed by this error times its $z$ derivative. The tangent derivative preserves order. All coefficients and their needed $x$ and $t\partial_t$ derivatives are regular in the Puiseux valuation. At order one, and at order two after the forced constants, the leading residual columns and the leading correction matrix equal those in the constant calculation. This follows either by these substitution rules or by taking the constant terms of the profile jets in the coefficient of the indicated explicit power of $t$. The normalized derivative acts on leading coefficients just as for the constant profile. In particular the coordinate change to $y,z$ has the same limiting linearization since every normalized derivative of $\beta-B_*$ has positive order. Terms of order less than one, and then less than two, in the deviations are excluded by the same rank-two test. The two pairs of minors give the same contradiction.

There is an unrestricted differential-field consequence. Write $\mathbb H=\mathbb C(\beta,\beta',\beta'',\ldots)$ for the field generated by the mixed normal Hessian in arclength. All axial data are algebraic over $\mathbb H(\nu)$. The case $\beta=0$ was already proved. If $\nu$ is algebraic over $\mathbb H$, apply the curvature differential-field theorem. Otherwise suppose $\nu,\sigma$ are independent over $\mathbb H$ and use $T=\nu-\beta$ in the preceding proof over this base. As in the corresponding torsion-field argument, the first projection acquires a weight-zero coefficient derivation, and in the expansion the normalized derivative acquires $tD_{\mathbb H}$. The latter preserves positive order and has zero action on constant terms. Here $B_*=\beta$ belongs to the coefficient field and all its positive-order normalized derivatives tend to zero. The seed calculation applies with $L_0$ including $tD_{\mathbb H}$ and again excludes independence. Thus $\sigma$ is algebraic over $\mathbb H(\nu)$. If its partial derivative in $\nu$ vanished, it would be algebraic over $\mathbb H$ and (8) would make $\nu^2-2\beta\nu$ algebraic there. Otherwise (8) solves for $\nu'$ by implicit differentiation of $\sigma$. This proves the claim.

## Vanishing diagonal entries of the normal Hessian

**Theorem (proved, with exact coefficient checks).** A holds if $\alpha=\langle\nabla_N B,N\rangle=0$ along an arc. The trace-free normal Hessian then has both diagonal entries zero. Its off-diagonal entry $\beta$ is unrestricted by the hypothesis.

As usual, suppose $\nu,\sigma$ are algebraically independent on a variable-curvature branch. The vanishing of both $\alpha$ and $\beta$ was already treated, so work on $\beta\ne0$. Set $t=1/\nu$, $x=\sigma/\nu$, $y=\beta/\nu$, $z=\beta'/\nu^2$. For $L=\nu^{-1}d/ds$ we have
\[
 Lt=2tx,\quad Lx=1+x^2-2y-t^2,\quad Ly=z+2xy,\quad Lz=q+4xz,\qquad q=\beta''/\nu^3 .
\]
In the raw equations substitute $\alpha=0,T=\nu-\beta$. Scale $E_{\rm quad},J,K$ by $t^5,t^6,t^8$. The first scaled equation solves rationally for $q$ with multiplier $16Cy$. Then use $\beta'''/\nu^4=Lq-6xq$. Take the two remaining scaled equations and their $L$ derivatives, clearing powers of $y$ and ordering them as $f_1,Lf_1,f_3,Lf_3$ before clearing. Denote the four resulting polynomials by $P_1,\ldots,P_4$.

Here are the eliminations in [axis_diagonal_hessian.sing](axis_diagonal_hessian.sing). Over $\mathbb C[t,x,y]$ the $z$-degrees of $P_1,P_2$ are two and three. Their $z^j$ coefficients have $y$-degrees at most $5-2j,7-2j$ respectively. Hence $R=\operatorname{Res}_z(P_1,P_2)$ has $y$-degree at most $3\cdot5+2\cdot7-2\cdot6=17$. Indeed the Sylvester determinant uses three coefficients of the first polynomial and two of the second, with sum of coefficient indices six in each term. At $t=0$ both $z$-degrees are retained and $R(0,x,y)$ has degree exactly seventeen in $y$. The certificate performs this check after canceling nonzero $C^2$ from each polynomial at $t=0$. It follows that $y$ is algebraic over $\mathbb C(t,x)$ on the actual orbit. Moreover every Puiseux branch of $y$ is bounded at $t=0$, since the leading coefficient of $R$ is a unit there. The derivative formula for $Ly$ now bounds $z$, since the formal action of $L$ on series in $t$ over $\overline{\mathbb C(x)}$ is $2xt\partial_t+(1+x^2-2y-t^2)\partial_x$. At $t=0$ the gcd of the three resultants in $z$ of $P_1$ with $P_2,P_3,P_4$ is a nonzero constant in $\mathbb C(x)$ times a power of $y$. Thus $y\to0$.

Write $\beta\sim u(x)\nu^\gamma$, $\gamma<1$, and use $k=\partial u/u-2\gamma x$ and $Q,R$ from the vanishing mixed Hessian proof, now for the jets of $\beta$. The initial derivative rule is identical since $y\to0$. The rest of that proof applies with $\beta$ as amplitude. Specifically, the same three breakpoints and lower constant constraints occur, the two incompatible open-interval polynomials are identical, and the same substitutions in the endpoint table lead to unit ideals in all three cases. The second endpoint has different input polynomials for these two diagonal orientations. The shared file [hessian_zero_faces.sing](hessian_zero_faces.sing) derives them from each orientation's actual equations and checks all identities and the three Gröbner bases separately on each invocation. This excludes every possible exponent, proving the theorem.

## Fixed principal directions of the normal Hessian

**Theorem (proved, with exact computations).** A holds if the principal directions of the trace-free normal Hessian of the harmonic potential are fixed relative to the Frenet frame. In components the condition is a nontrivial homogeneous real linear relation between $\alpha$ and $\beta$. This theorem concerns the Hessian of $\chi$; the earlier fixed-angle theorem concerns the strain of $u$.

The case $\alpha=0$ was proved above. Otherwise put $h=-\alpha$, $\beta=c h$ with $c\in\mathbb R$. Let $t=1/\nu$, $x=\sigma/\nu$, $y=h/\nu$, $z=h'/\nu^2$, $q=h''/\nu^3$, $L=\nu^{-1}d/ds$. Now
\[
 Lt=2t(x+y),\quad Lx=1+x^2+2xy-2cy-t^2,\quad
 Ly=z+2(x+y)y,\quad Lz=q+4(x+y)z .
\]
Normalize the equations as in the preceding proof. Solve the first for $q$ with multiplier $16C(1+c^2)y$ and use $h'''/\nu^4=Lq-6(x+y)q$. Form the four cleared equations $P_i$ in the same order. [axis_hessian_angle.sing](axis_hessian_angle.sing) checks this case using [hessian_angle_projection.sing](hessian_angle_projection.sing) and [hessian_angle_faces.sing](hessian_angle_faces.sing).

The $z$-degrees are $2,3,4,5$. The $z^j$ coefficient in row $i$ has $y$-degree at most $b_i-2j$, with $b_i=5,7,8,10$. The three Sylvester determinants $R_i=\operatorname{Res}_z(P_1,P_i)$ for $i=2,3,4$ have $y$-degrees at most $17,20,25$ by the same coefficient-index argument. At $t=0$ multiply each $P_i$ by $(1+c^2)^6/C^2$ to clear parameter denominators. For the resulting three determinants the gcd of their respective top $y$ coefficients evaluated at $x=0,1$ has only the irreducible factor $1+c^2$. Consequently at least one eliminant attains its degree bound at $t=0$ for every real $c$. It makes $y$ algebraic over $\mathbb C(t,x)$ and bounded in every Puiseux branch. Then $z=Ly-2(x+y)y$ is bounded too. At $t=0$ divide the three determinants by $y^{11},y^{12},y^{15}$ and $(1+c^2)^{35},(1+c^2)^{42},(1+c^2)^{49}$, respectively. These are exact divisions. The quotients have degrees $6,8,10$ in $y$, retained at $x=0$. At $x=0$ the gcd in $c$ of the two resultants in $y$ of the first quotient with the other two is a nonzero constant. Thus there is no common nonzero $y$ over $\overline{\mathbb C(x)}$ for any real $c$. Indeed such a root would make both resultant polynomials vanish identically in $x$ at that $c$. It follows that $h\sim u(x)\nu^\gamma$ with $\gamma<1$.

The breakpoints and open-interval argument for the vanishing mixed Hessian apply here, with the open-interval terms multiplied by $N_c=1+c^2$. The lower constant constraints are identical. At the three endpoints divide the former normalized equations by the additional factor $N_c$ and every displayed auxiliary variable in the endpoint table by $N_c$. At the middle endpoint also include $m_c=cm$ with the same derivative rule as $m$. The identity $B_0^2/(C^2u^2 N_c)=m^2+m_c^2$ there absorbs the squared angular coefficient. The certificate reverses the substitutions as polynomial identities. At the first and third endpoints the same unit-ideal calculation applies. At the middle endpoint the six equations $f_1,f_2,\partial f_1,\partial f_2,\partial^2 f_1,\partial^2 f_2$ are independent of the angle when $m_c$ is used as a variable. Their degrees in $x,k,m,m_c,n,o$ are bounded by $3,4,4,5,5,6$. On each of the 301 integer fibers $x=0,\ldots,300$ they generate the unit ideal in $\mathbb Q[k,m,m_c,n,o]$, with $m_c$ free. The reflection $(x,k,m,m_c,n,o)\mapsto(-x,-k,m,-m_c,-n,o)$ preserves their common zero set, so their fibers at 601 distinct values are empty.

To justify this last certificate, fix the actual $c$ and impose $m_c=cm$. The six equations in five variables retain the degree bounds. Every positive-dimensional irreducible component has degree at most $4\cdot5\cdot5\cdot6=600$. Here is the degree estimate with unequal degrees. At the generic point of a component of codimension $r\le4$, localize the polynomial ring there. The full ideal has height $r$ in this local ring. The first $6-r+i$ equations in order of increasing degree generate an ideal of height at least $i$, since adjoining the other $r-i$ elements can raise height by at most $r-i$ by the height theorem. Thus at step $i$ a generic linear combination of these first equations cuts properly the components through the given generic point from the previous $i-1$ steps. Bézout bounds the degree by the product of the largest $r$ degree bounds. A component dominant over $x$ would contain a curve dominant over $x$ of degree at most 600, by generic hyperplane sections. Its projective normalization has at most 600 points above the hyperplane at infinity, whereas the 601 missing finite fibers need 601 distinct such points. This is the same compactification argument as in the arclength-speed theorem. The contradiction eliminates the middle endpoint for every real angle and proves the theorem.

## Affine relations and differential fields of the normal Hessian

**Theorem (proved, with exact coefficient checks).** Let $d$ be any nonzero real linear projection of the pair $(-\alpha,\beta)$ and let $\mathbb D=\mathbb C(d,d',d'',\ldots)$. All axial data are algebraic over $\mathbb D(\nu)$. In particular **A holds if the two entries of the normal Hessian satisfy any nontrivial real affine linear relation**. If $d$ is nonconstant and satisfies a first-order autonomous algebraic equation, a non-Killing orbit has frame-quotient closure of dimension exactly two.

Choose orthogonal coordinates for the Hessian entries, so that with fixed real $a_0,b_0$ and $a_0^2+b_0^2>0$,
\[
 -\alpha=a_0 h-b_0 d,\qquad \beta=b_0 h+a_0 d .
\]
A constant rescaling of $d$ has no effect. We may use the two charts $(a_0,b_0)=(1,c)$ and $(0,1)$. If $d=0$ identically, apply the fixed-direction theorem. Suppose $\nu,\sigma$ are algebraically independent over $\mathbb D$. We first establish that $h$ is algebraic over $\mathbb D(\nu,\sigma)$ and $h=o(\nu)$ in a generic ray expansion. The certificate is [axis_hessian_field.sing](axis_hessian_field.sing). With $x=\sigma/\nu$, $t=1/\nu$, $y=h/\nu$, $z=h'/\nu^2$, put $e=x+a_0y-b_0dt$. Now $Lt=2te$, $Lx=1+x^2+2x(a_0y-b_0dt)-2(b_0y+a_0dt)-t^2$, $Ly=z+2ey$. On base coefficients $L=tD_{\mathbb D}$. Solve the first scaled equation for $q=h''/\nu^3$ with multiplier $16C(a_0^2+b_0^2)y$. Then $Lz=q+4ez$, $h'''/\nu^4=Lq-6eq$. The case $h=0$ as a germ can be treated directly: the coefficient at weight three of $E_{\rm quad}$ there is $16C(a_0^2+b_0^2)d^2\ne0$, by the rotated leading forms below.

Use the same four rows as above, this time clearing the powers $y^{2},y^{3},y^{2},y^{3}$, respectively. Their weights in $(y,z)$ with weights $(1,2)$ are at most $(6,8,8,10)$, and their $z$-degrees are at most $(3,4,4,5)$. At $t=0$ all terms involving $d$ and its derivatives drop out. These are the homogeneous-line equations from the preceding proofs up to powers of $y$ and nonzero scalar factors. On both charts rows three and four have degrees four and five in $z$ on the test grid $y=1,2,3$, $x=0,1,2$ over the generic parameter field. The gcd of their nine specialized resultants has no real zero in $c$ on the first chart and is nonzero on the second chart. More precisely the code removes only powers of $1+c^2$ before checking the gcd is constant. The exact degree checks ensure that the evaluations compute the generic Sylvester determinants. Thus the resultant of the two full rows is a nonzero polynomial in $y$ over $\mathbb D(t,x)$ for each fixed real choice. Since it must vanish on the actual orbit, $y$ is algebraic over this field.

On the Puiseux expansion in $t$ with coefficient field $\overline{\mathbb D(x)}$, if $y$ has a pole then $z/y^2$ is bounded by the equation for $Ly$. Indeed the coefficients of $t\partial_t$ and $\partial_x$ in $L$ are at most of order $y$, and $tD_{\mathbb D}$ does not decrease the exponent. Divide the four equations by $y^{6},y^{8},y^{8},y^{10}$ and pass to the limit with $z/y^2$ bounded. Only the indicated top-weight parts at $t=0$ contribute. Substitute $y=1$ in these parts. The certificate forms pairwise resultants in the remaining variable and evaluates them at $x=0,1,2$. Their gcd again has only possible factors $1+c^2$ on the first chart, and is constant on the second. Thus the four parts have no common finite root over $\overline{\mathbb D(x)}$. This excludes a pole. For bounded $y$, the derivative identity bounds $z$, so the finite nonzero $y$ tests for the homogeneous line apply. Hence $y\to0$.

Write $h\sim u(x)\nu^\gamma$ with $\gamma<1$ (the leading coefficient may now depend on the base field). The leading differentiation rule remains $\partial=(1+x^2)\partial_x$ with the weight correction $-2\gamma x$. At $\gamma=0$ the weight-$3,4,6$ parts of the raw equations are exactly $a_0^2+b_0^2$ times those for $(-\alpha,\beta)=(h,d)$ with constant $d$. The code checks these identities before substituting any leading coefficients. All positive-order arclength jets of $d$ have vanishing normalized limits. On $0<\gamma<1$ only the $h$-quadratic terms survive by the endpoint weight test, giving the same incompatible polynomials in $x,k$. For $\gamma<0$ the first equation has leading coefficient $16C(a_0^2+b_0^2)d^2$. Finally for $\gamma=0$ apply the constant mixed-Hessian leading test with $m=d/u$; it gives $u=\pm i d$. In particular $\beta\to (a_0\pm ib_0)d\ne0$. The limiting value belongs to the coefficient field. The asymptotically affine torsion obstruction already proved now applies: $\beta$ is algebraic over $\mathbb D(t,x)$, its normalized positive jets tend to zero, and $L$ has just the extra term $tD_{\mathbb D}$. The seed identities hold for arbitrary logarithmic profile jets and the two pairs of minors exclude every nonzero limiting value, including one in this coefficient field. This contradicts independence over $\mathbb D$.

If $\nu$ is algebraic over $\mathbb D$, use the curvature differential-field theorem. Otherwise $\sigma$ is algebraic over $\mathbb D(\nu)$ by what we just proved. Write $\sigma_\nu$ for its partial derivative. Substituting the component parametrization into (8) and differentiating this algebraic $\sigma$ gives a linear equation for $h$ with coefficient $2\nu(b_0-a_0\sigma_\nu)$. The other terms belong to the algebraic closure of $\mathbb D(\nu)$. If the coefficient vanished, necessarily $a_0\ne0$ and $\sigma-(b_0/a_0)\nu$ would be algebraic over $\mathbb D$. The earlier theorem for real linear projections of $(\nu,\sigma)$ would make $\nu$ algebraic over $\mathbb D$ too. Thus the coefficient is nonzero and $h$, then $\nu'$, are algebraic over $\mathbb D(\nu)$. This algebraic closure is stable under arclength differentiation by (8), giving the full field claim. For a constant projection it has transcendence degree at most one. The same rigidity follows if $d$ satisfies a first-order autonomous algebraic law and $\nu$ is algebraic over its differential field. For a first-order algebraic projection without this extra hypothesis the full field has degree at most two, and the accepted algebraic-orbit theorem excludes degree one unless the tube is Killing.

## Dimension of a possible non-Killing orbit and finite projection jets

**Theorem (proved, with exact coefficient checks).** The frame-quotient closure of a non-Killing tube has dimension between two and four. For every nonzero real linear projection $w$ of $(\nu,\sigma)$ all axial data are algebraic over the field of just four numbers as functions on the axis,
\[
 \mathbb C(w,w',w'',w''').
\]
If the actual closure dimension is $d$, the initial $d$ members $w,w',\ldots,w^{(d-1)}$ are algebraically independent and already suffice. In particular every such projection satisfies an autonomous algebraic equation of order at most four. These statements concern one particular tube, allowing its constant Taylor data in the coefficients.

Work on an arc with $l=-\alpha\ne0$, $\beta=\nu-T\ne0$, which exists for any non-Killing tube by the preceding theorems. Put $p=l'$, $q=T'$, $r=T''$, $D=d/ds$. Use the raw equations $E,J,K$. In the notation of [axis_dimension.sing](axis_dimension.sing), solve $E=0$ for $l''=Q/l$, where $Q=-E|_{l''=0}/(16C\nu)$. Differentiate to substitute for $l'''$ and multiply the resulting $J,K$ by $l^2$, denoting the polynomials by $J_c,K_c$. They are affine in $T'''$; write $j=\partial_{T'''}J_c=8C^2\nu l(l^2+\beta^2)$, $k=\partial_{T'''}K_c$, and $J_0,K_0$ for the parts independent of $T'''$. Thus $T'''=-J_0/j$. The remaining equation is
\[
 H_0=jK_0-kJ_0=0 .
\]
It is quadratic in $r$ with leading coefficient $128C^4\nu^3 l(l^2+\beta^2)^2\ne0$, independent of $p,q$. The seven coordinates $(\nu,\sigma,l,T,p,q,r)$ generate a differential field by the equations just given and (8). The curvature and multipoles are algebraic over it, by (7) and the multipole induction. Conversely these coordinates are recovered from finite axis jets in the Frenet frame. Write $H_i=(ljD)^iH_0$ after substituting the solved derivatives, for $i=1,2$.

We first show that the five functions $\nu,\sigma,l,T,p$ are algebraically dependent. For a first weight assign $p,q$ weight one and $r$ weight two, and zero to the four geometry variables and $1/\nu$. The weights of $H_0,Q,J_0$ are at most $4,2,3$. The cleared derivative $ljD$ raises weight by at most one, so $H_i$ have weights at most $4+i$. For the leading forms keep only the terms of these weights. On homogeneous terms the leading derivative is
\[
 lj(p\partial_l+q\partial_T+r\partial_q)+j Q_{\rm top}\partial_p-l(J_0)_{\rm top}\partial_r .
\]
These expressions give the highest possible $q,r$ weight for fixed $p$ by setting $p=0$ in the resulting forms. Substitute $q=1$, leaving $r$ free, and call the three resulting polynomials $a_0,a_1,a_2$. The discriminant of $a_0$ is $-262144C^8 l^4\beta^4\nu^6$. Both $a_1,a_2$ are divisible by $a_0$ over the rational geometry field; the certificate checks both pseudo-remainders. More generally the discriminant in $r$ of the first homogeneous form of $H_0$ with $p,q$ retained is
\[
 -262144 C^8 l^4\nu^6(lp-\beta q)^4. \tag{13}
\]

A pointwise consequence for real jets follows without elimination. Fix the constant Taylor data and a compact set of $(\nu,\sigma,l,T)$ on which $\nu l\ne0$. There is a uniform $K$ on that set such that
\[
 |l p-\beta q|^4\le K(1+|p|+|q|)^3 .
\]
In fact the discriminant in $r$ of $H_0$ is nonnegative on a real solution. Its degree-four part in $p,q$ is (13) by the jet-weight bound, and the lower-degree coefficients are bounded on the compact set. Thus a sequence of jets there with unbounded $(p,q)$ can have limiting velocity directions only along $l p-\beta q=0$ at a limiting geometry point. This is a restriction on real solutions even before using $H_1,H_2$.

Regard the five functions as indeterminates for the moment. The polynomials $R_i=\operatorname{Res}_r(H_0,H_i)$ in $q$ have degrees at most $8,10$ for $i=1,2$. To see the improvement over the direct weight bound, write $r=q^2v$ and send $q$ to infinity at fixed $p$ and geometry. The two roots of $H_0$ have $v=v_0+O(1/q)$ for the two simple roots of $a_0$. Along either, the $q^{4+i}$ coefficient of $H_i$ vanishes by the divisibility just checked. The product formula for a resultant now bounds its degree by $2(3+i)$, since the $r^2$ coefficient of $H_0$ is independent of $q$.

Test the resultant identities on the ray
\[
 (\nu,\sigma,l,T,p)=(\lambda,3\lambda,2\lambda,4\lambda,5\lambda^2),\qquad q=\lambda^2Y,\quad r=\lambda^3 Z.
\]
Use the geometric weights one on $\nu,\sigma,l,T$, minus one on $1/\nu$ and $1+s$ on $s$th arclength jets of $l,T$. The three $H_i$ have weights at most $14,20,26$. Indeed $lj$ has weight five and $D$ raises weight by at most one. The leading derivative uses the top parts of $Q,J_0$ in the solved formulas. In differentiating $\sigma$ its constant term $-1$ contributes only at lower weight. These rules are implemented by homogeneous extraction in the certificate. After division by the specified powers of $\lambda$ the three limits on the ray, up to nonzero powers of $C$, are explicit elements of $\mathbb Q[Y,Z]$ of $Z$-degrees $2,2,3$. The two resultants in $Z$ of the first with the other two have $Y$-degrees exactly eight and ten and gcd one. Thus their resultant in $Y$ is nonzero. All degrees retained here are the maximal degrees proved above; hence these are the limits of the corresponding Sylvester determinants of the scaled original equations. Their nonzero limit proves the iterated determinant is nonzero over the rational field of the five geometrical arguments for every allowed choice of constants. On an actual orbit $q,r$ give common roots, so this determinant vanishes there. This proves dependence of the five functions.

To pass to the dimension bound let $G=\mathbb C(\nu,\sigma,l,T)$ and recall that $r$ is algebraic over $G(p,q)$. If $G$ has transcendence degree at most two there is nothing more to show. In degree three there is an irreducible relation among the four geometry entries. It involves $l$ or $T$, since $\nu,\sigma$ are algebraically independent. At least one of its partial derivatives in $l,T$ is nonzero on the orbit by irreducibility and characteristic zero. Differentiating the relation gives a nontrivial affine linear equation for $p,q$ over $G$. Hence the full degree is at most four.

In degree four the dependence of the five functions makes $p$ algebraic over $G$. Suppose $q$ were transcendental over $G(p)$. Differentiating $p$ as an algebraic function of the four independent geometry entries makes $p'$ affine in $q$, with coefficients real on the physical arc. Since $\beta\ne0$, $E=0$ solves for $r$ with multiplier $-16C\nu\beta$. It gives a polynomial in $q$ of degree at most two, again with real meromorphic coefficients (the weight-two bound for $Q$ suffices). Substituting in $H_0$ gives an identity in $q$. Its leading test as $q\to\infty$ requires the real quadratic coefficient of that polynomial, allowing zero, to be a root of $a_0$. This is impossible by the strictly negative discriminant. Thus $q$ too is algebraic over $G$ and the bound follows.

In fact **all data are algebraic over the four instantaneous axial invariants $\nu,\sigma,l,\beta$**. We just proved this when $G$ has degree four. If $G$ has degree two then $l,T$ are algebraic over $\mathbb C(\nu,\sigma)$, and their derivatives are algebraic over $G$ since $\nu',\sigma'\in G$. It remains to prove the sharper assertion in degree three. If $l$ is algebraic over $\mathbb C(\nu,\sigma)$ then $p$ is algebraic over $G$. The same negative-discriminant argument as in degree four excludes transcendental $q$ (differentiate using a transcendence basis of $G$, here $\nu,\sigma,T$). Otherwise $\nu,\sigma,l$ are independent and $\beta$ is algebraic in them. Use subscripts for partial derivatives in these coordinates and write $\beta'=\beta_l p+v_0$ with $v_0\in\overline G$. Then $q=-\beta_l p+v_1$, $v_1\in\overline G$. Assume $p$ were transcendental over $G$.

If $l+\beta\beta_l\ne0$, express $E$ in $l,\beta$ and their jets. Its second-derivative terms are $16C\nu(ll''+\beta\beta'')$. Substitution of $\beta''=\beta_l p'+O_2(p)$ determines $p'$, and then $r$, as polynomials of degree at most two in $p$ with real coefficients algebraic over $G$. Here $O_2(p)$ denotes a polynomial of degree at most two, by differentiation of the preceding affine expression. At $p\to\infty$ the coefficient of $p^2$ in $r$ must be a root of the leading form of $H_0$ evaluated at normalized velocities $(1,-\beta_l)$. Formula (13) makes its discriminant strictly negative. This contradicts reality.

If $l+\beta\beta_l=0$, then $f=l^2+\beta^2$ is algebraic over $\mathbb C(\nu,\sigma)$, since $\partial_l f=0$. It is nonzero on the real arc. The part of $E$ containing derivatives can be written
\[
 8C\nu f''+4C\nu(\sigma-4l)f'+8C\nu^2(\beta l'-l\beta')+4l'.
\]
The difference from $E$ depends only on the instantaneous data, as verified by [axis_magnitude.sing](axis_magnitude.sing). After differentiating $f(\nu,\sigma)$ twice, the terms in $f''$ involving $p,\beta'$ are $-2\nu f_\nu p-2\nu f_\sigma\beta'$ by (8). The remaining terms are algebraic over $G$. The equation $f'/2=lp+\beta\beta'$ and this form of $E$ thus give two linear equations for $p,\beta'$. Up to sign their determinant is
\[
 4\beta+8C\nu^2(f-2\beta f_\nu+2l f_\sigma).
\]
Over $\overline{\mathbb C(\nu,\sigma)}$ the three functions $1,l,\beta$ are linearly independent: $l$ is transcendental there and $f-l^2$ is not a square in its rational function field because its two zeros are simple. The constant coefficient $8C\nu^2 f$ is nonzero, so the determinant cannot vanish. This again makes $p$ algebraic, finishing the proof in all degrees.

Finally the field of $w$ and all its arclength derivatives has the same transcendence degree as the full data by the linear-projection theorem. If the first dependence occurs at $w^{(j)}$, that derivative is algebraic over its predecessors. Implicit differentiation in characteristic zero puts every higher derivative in their algebraic closure. Thus $j$ equals the degree $d$ and gives the finite-jet assertion. The lower bound $d\ge2$ is the accepted algebraic-orbit theorem.

**A second-order reconstruction from the unparameterized curve.** On a variable-curvature arc, write $\sigma=f(\nu)$. Then all axial data, including the arclength speed, are algebraic over
\[
 \mathbb C(\nu,f,f_\nu,f_{\nu\nu}).
\]
Indeed the arclength differential field of the full axial data (or its algebraic closure) is also stable under $\delta=(\nu/\nu')d/ds$. The earlier seventh-order speed theorem makes this field algebraic over $P=\mathbb C(\nu)(f,\delta f,\delta^2f,\ldots)$. Hence $P$ has relative transcendence degree $d-1$ over $\mathbb C(\nu)$, where $2\le d\le4$. Implicit differentiation over the differential base $\mathbb C(\nu)$ shows that the first $d-1$ members $f,\ldots,\delta^{d-2}f$ are a transcendence basis, just as for the arclength projection. Since $\delta f=\nu f_\nu$ and $\delta^2f=\nu f_\nu+\nu^2 f_{\nu\nu}$, the claimed three profile quantities suffice. In degree two, already $\nu$ and $\sigma$ alone suffice.

## Independent check of the near-axis calculation

I checked the three necessary equations $E_{\rm quad}=J=K=0$ against an explicit field with nonzero normal quadrupole. In cylindrical coordinates take
\[
 \chi=\sqrt2\,z+f(r)\sin(\theta-3z)+g(r)\cos(\theta-3z).
\]
Both radial functions solve $r^2 f''+rf'-(1+9r^2)f=0$. At $r=1/3$ prescribe $f=\sqrt2/6$, $f'=\sqrt2/3$, $g=1/18$, $g'=0$. These data give an analytic harmonic field. On $r=1/3$, $\theta=3z$, its gradient is the unit tangent to the helix and agrees with the Killing field $(3\partial_\theta+\partial_z)/\sqrt2$. The Frenet normal points inward. The axis data are $\kappa=T=3/2$, $\nu=2$, $\sigma=1$, $l=-1$ and $C=2/9$. [helical_check.sing](helical_check.sing) obtains the Taylor constants of $CW$ and $B(G)$ from the field itself by formal inversion of $(U,G)$ in $(r-1/3,\tan((\theta-3z)/2))$. Substitution gives zero in all three equations. This independent check exposed a name collision in a draft Singular script that omitted the transverse determinant. The certificates used for the results above use the corrected determinant and check its value on $X,Y$.

## Remaining question and further directions

**Question A remains open**, both for domains in Euclidean space and when flat holonomy is allowed. There is no counterexample here. Question B and propagation of zero axial strain are proved analytically. The additional partial results on A are proved using the exact polynomial calculations and the accepted theorems explicitly identified above. No numerical evidence is needed for these conclusions.

A counterexample must already have nonzero quadratic area variation somewhere on the axis. Its curvature must be algebraically independent of its derivative, and also of $\sigma$. Every nonzero real linear projection of $(\nu,\sigma)$ must be algebraically independent of its own arclength derivative. The full differential field of any one such projection has the same transcendence degree as the full axial data. The curve traced by the normal Hessian entries $(\alpha,\beta)$ cannot lie in any affine line. All instantaneous geometry is already algebraic in the value, slope and second derivative of the graph $\sigma=f(\nu)$ together with $\nu$. The normal-plane compatibility argument determines what happens once the strain on the axis is zero. It leaves open whether the two independent axial functions can occur for a vacuum tube with closed fibres.

One next step is to use the full quartic and higher transverse equations on the two-dimensional projection $(\nu,\sigma)$, allowing the leading coefficient of $T/\nu$ at infinity to be a function of $\sigma/\nu$. The constant-limit minor calculation does not treat that case. On the torsion differential-field side, the two complex slopes and the exponent restrictions above leave a concrete recursion. I would first test the isolated exponents $1/2$ and $11/12$ using the cubic equations after canceling differential consequences of the quadratic equation. The repeated indicial factors prevented a direct exclusion using just the first terms. Another open calculation is the next dimension reduction: on a putative four-dimensional orbit the four instantaneous invariants must be independent. Eliminating all three velocity and acceleration variables simultaneously in one more prolongation would test that stratum; the two-variable resultant in the dimension proof does not perform this elimination. A different approach would be to integrate the compatibility equations around the actual closed core, using periodicity to constrain $\kappa'/\kappa$ and $\sigma'/\nu$. I did not find an integral identity with a sign that forces the axial strain to vanish.
