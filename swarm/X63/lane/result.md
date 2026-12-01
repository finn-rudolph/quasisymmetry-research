# A velocity-area obstruction at nonzero $W$

**Level 3 already breaks the proposed hierarchy.** Fix all level-2 and level-3 constants, with $W_0=4c\ne0$. On the curve of metrics, the level-3 equation contains a work term whose curvature on each velocity plane is exactly $c$ times its Euclidean area form, in the reflected upper-half-plane coordinates below. For every choice of the constants, every smooth local first integral of finite differential order of level 3 is locally constant on its regular equation manifold. This holds even with explicit arclength dependence and even if the position and Frenet frame of the space curve are retained. In particular the X59 energy-rate law with a free constant Killing moment has no such continuation to nonzero $W$.

A separate comparison does survive. Remove the Killing drift from the metric curve to obtain its development $Z$ in $H^2$. If $Z$ is regular and its absolute geodesic curvature is at most one, a closed axis has $h_F\ge0$ at every $W_0\ne0$. Strict inequality in the curvature bound somewhere gives $h_F>0$. The criterion has a direct expression in the normal quadrupole, (10).

## The finite-$W$ balance

Use the fixed isometry $\zeta=m+iu=-\bar z$, so $u=\kappa^{-2}$. Write $h=h_F$, $p+iq=c\zeta$, and $e=k/\kappa$, $j=Je$ in the oriented normal plane. Then $Dk=\kappa(pe+qj)$, $q=cu\ne0$. Write $Me=\ell e+n j$ and $\sigma=\ell+in$. Thus $M^2=R\,\mathrm{Id}$, $R=|\sigma|^2$. Put $x=\kappa'/\kappa$. The kinematics of level 2 are
$$
 x=p-\ell,\qquad \tau=q-n,\qquad
 p'=h-p^2+q^2-2qn,\qquad q'=-2q(p-\ell).                     \tag{1}
$$
Indeed $Dk=\nabla k+Mk$ gives the first pair and $D(Dk)=hk$ gives the second. In particular
$$
 K(\zeta)=h/c-c\zeta^2,\qquad
 \sigma=\frac{-i}{2u}\big(\zeta'-K(\zeta)\big),\qquad
 E=R+\frac1{4u}=\frac14\big(|\zeta'-K|_{H^2}^2+\kappa^2\big).        \tag{2}
$$
Here $K$ is a Killing field, the infinitesimal real Möbius transformation with the indicated quadratic coefficient. The drift by $K$ gives an exact interpretation of the kinetic part of the energy candidate.

Define the scalar $\Lambda=2uE'+5upR$. After the sextupole has been eliminated, the entire level-3 equation is
$$
 \boxed{\quad \Lambda' +2u q\,\operatorname{Im}(\bar\sigma\sigma')=\mathcal P.\quad} \tag{3}
$$
The source is a function of position and velocity alone. Its full expression is
$$
\begin{aligned}
 U&=p^2+q^2-4qn, & V&=2hp-4pqn+4q^2\ell,\\
 \mathcal P&=h_{FF}+\omega_F U+\omega_G V\\
  &\quad -uR(-6h+15p^2-q^2-12p\ell+4qn)
         -4h-5p^2-3q^2+3p\ell+16qn.
\end{aligned} \tag{4}
$$
For example, at a fixed metric jet with $u>0$, on taking $h=O(c^2)$ and zero level-3 constants as $c\to0$, one has $K\to0$, $\mathcal P\to0$ and (3) becomes $(2uE')'=0$, with $E=(|\zeta'|_{H^2}^2+\kappa^2)/4$. This is the unforced X59 conservation law before its one integration.

**Derivation.** Use the invariant trace identity (10a) of `X60_result.md`. Denote the matrices of $F_2,G_2$ with zero level-3 constants by $S_F,S_G$. The identity gives
$$
 S_F=3k\otimes k+\nabla M+R\,\mathrm{Id},\quad
 t=\operatorname{tr}S_G=\kappa^2(2x+7p)+4R',\quad
 S_Gj=S_F(-qe+pj)-\kappa^2 q e.
$$
For a trace-free $M$, $\operatorname{tr}(M S_G)=\ell t+2\langle Mj,S_Gj\rangle$. In complex components in $e,j$, $\nabla M$ acts by conjugation followed by multiplication by $\sigma'+2i\tau\sigma$. Hence its contribution to $\langle Mj,S_Gj\rangle$ is
$$
 \operatorname{Re}\big((p-iq)\bar\sigma(\sigma'+2i\tau\sigma)\big)
 =\tfrac12pR'+q\operatorname{Im}(\bar\sigma\sigma')+2q\tau R .       \tag{5}
$$
The other contributions to this contraction sum to $-4\kappa^2qn-R(qn+p\ell)$. Substituting in the last line of (10a), using (1) and $2uE'=2uR'+x$, gives for the constant-free scalar of X60
$$
 A=(2uE')'+5upR'+2uq\operatorname{Im}(\bar\sigma\sigma')
   +uR(-h-2p\ell+4q^2-6qn)+4h+5p^2+3q^2-3p\ell-16qn.
$$
X60's equation (9) is $A=h_{FF}+\omega_F U+\omega_G V$. Moving the derivative of $5upR$ into $\Lambda'$ gives (3)–(4). In particular the angular term comes from pairing $M$ with $\nabla M$ in the area-constrained trace. It is present even when all the adjustable level-3 constants vanish.

**Exact check.** Run the following in this directory.

```sh
taskset -c 0 ~/Code/lanes/.venv/bin/python -B check.py
```

The check identifies $C_3/\kappa^4$ in `polys/C3.txt` with the left side of (3) minus $\mathcal P$, as a polynomial identity over the Gaussian rationals with $\kappa$ inverted. The check rotates a parallel frame to agree with $e,j$ at the evaluation point. The jets of $\ell,n$ through order two are independent there and spin-two parallel derivatives are evaluated by $d/ds+2i\tau$. This includes all three level-3 constants.

## The term of order $\omega_0$

Write $v=\zeta'$, identifying coordinate tangent vectors with complex numbers, and use $d_v$ for exterior differentiation within one velocity plane at fixed $\zeta$. By (2), the work one-form in (3) restricted to that plane and its exterior derivative are
$$
 \beta=2uq\,\operatorname{Im}(\bar\sigma\,d_v\sigma)
       =\frac c2\operatorname{Im}\big(\overline{v-K}\,d_v v\big),
 \qquad d_v\beta=c\,d_v v_m\wedge d_v v_u.                         \tag{6}
$$
Intrinsically, $d_v\beta$ is $cu^2$ times the oriented hyperbolic area form on $T_\zeta H^2$. In the original $z=a+iy$ coordinates the reflection gives $-c\,d_v v_a\wedge d_v v_y$. The work along an actual path in the reflected coordinates is exactly $\tfrac c2\operatorname{Im}(\overline{v-K}(v-K)')$, since differentiating the real scale $1/u$ contributes zero imaginary part. On a circle $\sigma=\sqrt R e^{i\theta}$ at fixed position it has period $4\pi u q R$. A change of the scalar $\Lambda$ by a function of position and velocity adds a vertically exact one-form and preserves (6). On the space with coordinates $(v_m,v_u,\Lambda)$ over a fixed position the form $d\Lambda+\beta$ is contact, since its wedge with its derivative is $c\,d\Lambda\wedge d_v v_m\wedge d_v v_u$. There is an exact nonlocal replacement. Set $b=v-K(\zeta)$ and adjoin the signed-area variable $\mathcal A'=\operatorname{Im}(\bar b b')/2$. Equation (3) is $(\Lambda+c\mathcal A)'=\mathcal P$. For any closed metric trajectory it gives the period identity
$$
          \oint \mathcal P\,ds=c\,\operatorname{Area}_{\rm signed}(b),
          \qquad \operatorname{Area}_{\rm signed}(b)
                 =\tfrac12\oint\operatorname{Im}(\bar b\,db).
$$
This formula includes stops and self-intersections. For $|b|\equiv d>0$ its right side is $\pi c d^2$ times the winding number of $b$. The period determines the mean contribution of $h_{FF}$, which has no prescribed sign.

## Why a different local energy cannot absorb the work

A first integral here is a smooth function on an open set of the jets of solutions, constant along **every local solution** in that set for the fixed Taylor constants. The assertion is local even on a small open arc of velocity angles. Work on $R>0$, equivalently $v\ne K$. Level 3 imposes no restriction on the two-jet of the metric curve here. It solves for the next radial derivative, with the angle of $\sigma$ freely prescribable.

More precisely, use the angle $\theta$ above and set $H=2uqR\ne0$. Equations (1) and (3) give
$$
 R'=\frac{\Lambda-x-5upR}{2u},\qquad
 \Lambda'=\mathcal P-H\theta'.                                             \tag{7}
$$
Together with the first derivatives of $p,q$ in (1), these are a regular first-order system for $p,q,R,\Lambda$ driven by an arbitrary analytic angle $\theta(s)$. Conversely, integrate the Frenet frame with the positive curvature and torsion from (1). Equations (1)–(4) then give level-2 and level-3 data, with the sextupole fixed by the area equation. In these variables any function of a finite metric jet restricts to a function of $s,p,q,R,\Lambda,\theta$ and finitely many derivatives of $\theta$. The coefficient of the highest free derivative in its total derivative removes dependence on the previous one, successively down to $\theta'$. This uses only arbitrary finite jets of analytic functions, which can be prescribed by polynomials.

For a first integral, the coefficient of $\theta'$ in (7) now requires invariance along $\partial_\theta-H\partial_\Lambda$. Thus on any angle chart it has the form $F(s,p,q,R,t)$, where
$$
                    t=\theta+\Lambda/H.
$$
Write $j_0=t-\theta$, and $B_0=-(x+5upR)/(2u)$. In these variables the drift is
$$
 R'=qR j_0+B_0,\qquad
 t'=\mathcal P/H-j_0(2q'/q+R'/R)
    =-q j_0^2-(2q'/q+B_0/R)j_0+\mathcal P/H .                            \tag{8}
$$
Here $u=q/c$. At fixed $s,p,q,R,t$, the functions $p',q',B_0,\mathcal P$ are analytic $2\pi$-periodic functions of $\theta$. In the identity
$$
             F_s+p'F_p+q'F_q+R'F_R+t'F_t=0                       \tag{9}
$$
the partial derivatives of $F$ are fixed numbers. The identity extends from the angle chart to every real $\theta$ by analyticity of its **coefficients**, even for a merely smooth $F$. Replace $\theta$ by $\theta+2\pi k$ for all integers $k$. The quadratic coefficient in $k$ gives $qF_t=0$, and then the linear coefficient gives $qRF_R=0$. Consequently $F$ depends only on $s,p,q$. In (1) the sine and cosine coefficients of (9) give $F_p=F_q=0$, since $q\sqrt R\ne0$. The constant coefficient gives $F_s=0$. This proves the first-integral assertion. The argument works for either sign of $c$ and every $h$, including $h<0$.

**The first-order failure is already local in angle.** Take $h=-c^2$ and zero level-3 constants. Use $m,u$ in place of $p,q$ so that (7) has a regular parameter limit. The limiting first integral is $\Lambda=2uE'$. Suppose it had a first-order correction $\Lambda+cI_1$ whose derivative on the equation vanished to first order in $c$. The highest-free-derivative argument removes any derivatives of $\theta$ from $I_1$. The coefficient of $c\theta'$ in (7) then requires $\partial_\theta I_1=2u^2R$. Thus $I_1=2u^2R\theta+C(s,m,u,R,\Lambda)$ on an angle chart. The remaining coefficient of $c$ is a periodic analytic function of $\theta$ plus $\theta(2u^2R)'_0$, where the subscript means the limiting drift. Indeed all the coefficients in (1)–(4), expressed using $m,u$, and their parameter derivatives are periodic in the angle. At $c=0$, $u'=2u\ell$ and $R'=(\Lambda+\ell)/(2u)$, so
$$
                (2u^2R)'_0=u\Lambda+u(1+8uR)\sqrt R\cos\theta .
$$
Comparison at $\theta$ and $\theta+2\pi$ as above would make this function vanish identically, which is impossible on $R>0$. Thus even along a scaling with $h<0$ the angular work obstructs a first-order deformation of the limiting integral.

**Including spatial force and torque variables.** One may adjoin $\gamma$ and its oriented Frenet frame to (7). Let $D_T$ translate the position in its unit tangent direction, and let $J_T,J_j$ generate rotations of the frame about its tangent and binormal, fixing position. The new drift is $D_T+\kappa J_j+(q-\sqrt R\sin\theta)J_T$. It is periodic in $\theta$, so the same quadratic and linear coefficients give $F_t=F_R=0$. The cosine and sine coefficients now give $F_q=0$ and $2qF_p+J_T F=0$. Varying $q$ in the latter gives $F_p=J_TF=0$. The remaining equation is $F_s+D_T F+\kappa J_j F=0$. Varying $q$ again, using $\kappa=\sqrt{c/q}$, gives $J_j F=0$. The two independent frame rotations and their bracket span all rotations, hence $F$ is frame-independent. Varying the unit tangent in $F_s+T\cdot\nabla_\gamma F=0$ then gives $\nabla_\gamma F=0$ and $F_s=0$. This also covers first integrals with values in a fixed vector space, by taking components.

## Consequence for Killing moments

First, the same proof classifies **prescribed rates**. Suppose a scalar $\mathcal E$ of any finite differential order satisfies $\mathcal E'=f(s,\zeta)$ on level 3. The right side of (9) becomes $f$. The quadratic and linear coefficients in $k$ still give $F_t=F_R=0$, and the sine and cosine coefficients still give $F_p=F_q=0$. Thus $\mathcal E$ depends only on arclength and $f=\mathcal E_s$. One may even let $f$ depend on velocity, provided its angular dependence extends analytically and single-valuedly around each velocity circle under consideration. In this case the same quadratic and linear coefficients leave just $\mathcal E=F(s,p,q)$, so $f=F_s+p'F_p+q'F_q$. This applies in particular to a Killing field paired linearly with velocity. A kinetic energy cannot have any of these rates.

In the X59 law the coefficients of the positional rate include an integration constant. Allow even **all three** coefficients of a linear functional of the hyperboloid position $X(\zeta)$ to be chosen separately for each solution. On the open set where $X,X',X''$ are independent, its coefficients are recovered from $\mathcal E',\mathcal E'',\mathcal E'''$ by a three-by-three linear system. Along each solution these recovered coefficients are constant, hence they are finite-jet first integrals. Each is therefore locally fixed on jet space. The open set is generic because the two-jet of $\zeta$ is free and one can choose its covariant acceleration transverse to its velocity. The prescribed-rate result now applies. A linear functional constant on an open piece of the unit hyperboloid is zero, so the energy itself must be constant in this case.

The argument also covers a change of group. Suppose the new group supplied a finite-dimensional space of analytic moment functions of position, with coefficients constant along each solution. Take a linearly independent basis $f_1,\ldots,f_N$ on the position domain. Their Wronskian with respect to differentiation along level 3 is nonzero on a dense open set of jets. Here is the short justification. On $f_1\ne0$, the product rule and row operations reduce the Wronskian to $f_1^N$ times the Wronskian of $(f_2/f_1)',\ldots,(f_N/f_1)'$. If the original determinant vanished identically, induction would give a constant linear relation among these derivatives. The same linear combination of the ratios $f_i/f_1$ is a finite-jet first integral and hence is constant, contradicting independence of the $f_i$. This argument takes place with local analytic functions of finitely many free equation variables and their total derivatives. Analyticity gives density, and a constant relation on an open jet set for the original position functions would hold on its connected position domain. On the set of invertibility the coefficients are again recovered by differentiation. The prescribed-rate result excludes a kinetic energy. A different choice of analytic positional moments cannot remove (6).

## A sign class from the developed metric curve

Suppose $M$ is nowhere zero on a closed level-2 axis. Set $r=\sqrt R$, $S=M/r$, and denote by $\|\cdot\|_{\rm op}$ the normal operator norm. Then
$$
       \|\nabla S\|_{\rm op}\le 2r \quad\hbox{everywhere}
       \quad\Longrightarrow\quad h_F\ge0.                         \tag{10}
$$
Strict inequality in the norm bound at one point implies $h_F>0$. The hypothesis says that the principal line of the quadrupole turns in the normal connection at speed at most its positive eigenvalue. It allows both the curvature of the axis and the size of the quadrupole to vary. It applies at every $W_0\ne0$ without a condition on the higher multipoles.

**Proof.** Write $g=Dk$. The tensor $g\otimes g-h k\otimes k$ is $D$-parallel, by $Dg=hk$. Pair it with the symmetric covariant form $\langle S\,\cdot,\cdot\rangle$. Differentiating this pairing uses $\nabla S-MS-SM=\nabla S-2r\,\mathrm{Id}$. Thus with $C=2r\,\mathrm{Id}-\nabla S$, periodicity gives
$$
       h\oint \langle Ck,k\rangle\,ds
         =\oint \langle Cg,g\rangle\,ds .                           \tag{11}
$$
Under (10), $C$ is positive semidefinite and has trace $4r>0$. If $\oint\langle Ck,k\rangle\,ds$ vanished, the right side of (11) would vanish too. Both $k$ and $g$ would then lie in the kernel of $C$ everywhere, contradicting their linear independence. Division gives (10). More quantitatively, $|\omega(k,g)|=|c|$ gives $|g|\ge |c|/\kappa$. Bounding the Rayleigh quotients in (11) gives
$$
 h_F\ \ge\ c^2
 \frac{\oint (2r-\|\nabla S\|_{\rm op})\,\kappa^{-2}\,ds}
      {\oint (2r+\|\nabla S\|_{\rm op})\,\kappa^2\,ds}.
$$
This proves the strict assertion as well.

**Hyperbolic interpretation.** Let $\Phi_s$ be the isometry flow of $K$ in (2), and develop the metric curve by $Z(s)=\Phi_{-s}(\zeta(s))$. Its speed is $2r$, and its signed geodesic curvature is
$$
                     k_g(Z)=\frac{\theta'+2\tau}{2r}.               \tag{12}
$$
Thus (10) is precisely $|k_g(Z)|\le1$. On these regular trajectories the level-3 balance itself reads
$$
              \Lambda'+4uqR^{3/2}k_g(Z)=\mathcal P+4uqR\tau .
$$
The developed geodesic curvature enters one level earlier than the limiting magnetic law.

To see (12), the orthonormal components of $\zeta'-K$ in the horizontal and vertical frame are $2i\sigma$. Covariant differentiation of a component along $\zeta$ adds $i m'/u$ times the component. Developing by the isometry flow also subtracts $\nabla_{\zeta'-K}K$ before applying $d\Phi_{-s}$. This follows by differentiating a vector moved by a flow of isometries, using $\nabla_K Y=\nabla_Y K$ for a transported vector field $Y$. Now $\nabla_Y K=i(-2q+\operatorname{Re}K/u)Y$ in this frame, by $K_\zeta=-2c\zeta$. The developed turning rate is therefore $\theta'+(m'-\operatorname{Re}K)/u+2q=\theta'+2\tau$ by (2). Dividing by the speed gives (12). In the Frenet frame $S$ acts by conjugation times $e^{i\theta}$, so $\|\nabla S\|_{\rm op}=|\theta'+2\tau|$.

For $h<0$ one obtains a quantitative pointwise comparison. The flow $\Phi_s$ fixes $o=i\sqrt{-h}/|c|$. The distance from $Z$ to $o$ equals the periodic distance from $\zeta$ to $o$. If its maximum is $d>0$, at a farthest point
$$
                              |k_g(Z)|\ge\coth d>1 .                \tag{13}
$$
Indeed there the unit tangent is tangent to the distance circle. The second derivative of distance in hyperbolic arclength is nonpositive, and its Hessian in that unit tangent direction is $\coth d$ by the polar metric $d\rho^2+\sinh^2\rho\,d\phi^2$. The acceleration term has absolute value at most $|k_g|$. The case $d=0$ would have $Z$ constant, precluded by $r>0$. Thus an elliptic axis needs the developed metric to turn more sharply than a horocycle somewhere. In the boundary case $h=0$ under (10), (11) forces $Cg=0$ everywhere. Hence $|k_g|=1$ everywhere. These conclusions concern the velocity relative to the Killing drift, and follow already at level 2.

## Scope and further directions

This answers the finite-$W$ continuation question negatively at level 3. The comparison (10) gives a separate all-$W$ sign class. X60's neighbourhood theorem for noncircular embedded spherical curves also continues to apply. The general sign of $h_F$ for closed QS axes remains open. The proof uses freely prescribable local level-3 jets. Additional level-4 equations, global closure, or a special subfamily can restrict those jets. Identities requiring both levels simultaneously, and identities existing only on periodic trajectories, remain possible. A force or torque balance arising for the first time in the joint system remains open.

A next test would be to put the level-4 trace on the lifted variables of (7). It could constrain the angular velocity and turn the signed-area contribution into a computable period for a restricted class of loops. A second direction is to examine a velocity path of fixed direction in the Frenet frame, where the angular work vanishes pointwise. One would still need to control the source (4) to obtain a sign.
