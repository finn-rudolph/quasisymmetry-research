# Matching to a regular axis at a forced crossing

**CLAIM, internally checked.** In the bent-cylinder problem of [X144](../X144/bending-series.md), one can put the mixed harmonic at a simple crossing on the selected torus and solve the **entire second order** in bend on the disk and an exterior collar, with a nonzero first wave. The cylindrical shear is fixed and nonzero while expanding in bend. The leading pressure decreases strictly for $0<r\le a$ and through some collar. The design crossing has negative indicial parameter, so even a single resonant homogeneous solution is unavailable there. Matching the forced mode to the axis is a genuine extra condition. In an analytic one-parameter variation of these cylinders subject to the first-order stress constraint, only the tuned member locally can match, even with an arbitrary nonzero first-wave amplitude.

I allow the axial field profile $f$ to adjust. This is a different family from the prescribed $f=(1+r^2 b^2)^{-1}$ at nonzero shear in [the brief notes](BRIEF_NOTES.md). The conclusion concerns bending jets. It gives no exact curved equilibrium.

## 1. Units and first variations

Use units in which the selected pitch is 1. Equivalently divide the lengths of the brief by two, so its cell has length $\pi$ and the axial frequencies are even. Use the metric
\[
 dx_1^2+dx_2^2+(1+\delta x_1)^2dt^2
\]
with $x=(x_1,x_2)$ the variable section embedding and $\delta$ the bend. Let
\[
 J=(1+\delta x_1)\det(x_r,x_\theta)/r,\quad
 H=J/f,\quad V=DX,\quad D=\partial_t+b\partial_\theta,
 \quad B=V/H,\quad \psi'=rf .
\]
Here $X$ includes the physical bending map. Use $U,Z,W$ from [value.md](value.md), and $S=|B|^2/2$. At zero bend the section is $r e_r$ and the equilibrium pressure satisfies
\[
 p'=-ff'-2rb^2f^2-r^2bf(bf)' .
\]
We seek analytic Cartesian section coefficients equivariant under simultaneous reversal of the angles with reflection of the section. A planar displacement of harmonic $(j,n)$ has amplitudes $(x,iz)$ in the polar orthonormal frame, now using scalar $x$ for its radial part. Use complex amplitudes and retain conjugates in the real solution. Write $y=rx$.

Here are details of the general cylinder calculation to fix normalizations. Take $j\ne0$, $k=-n/j$, $\lambda=b-k$, $A_k=1+r^2 k^2$, $D_k=1+r^2bk$, and let $l$ be the coefficient of the bend metric factor $1+\delta x_1$. The first variations satisfy
\[
 \begin{split}
 J_1&=x'+(x-jz)/r+l,\\
 W_1/f&=2rb(bx-j\lambda z)+2l-(1+r^2b^2)J_1,\\
 U_1/f&=r(2bx-j(\lambda+b)z)-r^2b J_1,\\
 Z_1/(if)&=j\lambda x-bz+rb z'.
 \end{split}                                                       \tag{3}
\]
Eliminate $z$ by $W_1=\lambda U_1$. This gives
\[
         z=\frac{D_k y'-2r^2bk x+r(D_k-2)l}{j A_k}.
\]
In particular the elimination has no denominator $\lambda$. With $l=0$, the radial force residual $f\lambda(ij Z_1-U_1')-p' J_1$ and the trace response are
\[
 \begin{split}
  \mathcal L y&=(F y')'-V_j y,\qquad F=rf^2\lambda^2/A_k,\\
  V_j/f^2&=\frac{j^2\lambda^2}r
  +\frac{2(\lambda-r^2bk^2)b'}{A_k}
  -\frac{4rb\lambda k^2}{A_k^2}-\frac{4rb^2 k^2}{A_k}
  +2b(2\lambda/A_k-b)f'/f,\\
  S_1&=-F y'+(2b\lambda/A_k-b^2) f^2 y .
 \end{split}                                                       \tag{4}
\]
These identities also follow by differentiating the exact equations (1) of value.md. See [cylinder.py](cylinder.py) for an exact check. In particular $V_j=2b^2p'/A_k$ at a crossing.

Use a bend $(1,0)$ of unit complex amplitude in $\cos\theta$ so $l=r$. For a genuine cosine this mode will be multiplied by $1/2$. Its radial displacement $X_b$ satisfies
\[
 S_b=-r^2 b^2 f^2 X_b'-rf^2(1+r^2 b^2)=E(r)/r,
 \qquad E(r)=\int_0^r s f(s)^2(s^2 b(s)^2-2)\,ds.               \tag{5}
\]
Indeed $(rS_b)'=E'-r\mathcal E_r$, by (3). Take $X_b(0)=0$ to remove the translation. This solution is regular since $X_b'$ is odd analytic at zero. Require $E(a)=0$.

Take the other first mode to be $(1,-2)$ of unit radial amplitude at the core. Its radial displacement $Y$ solves (4) homogeneously with $y=rY$. For the limiting profiles
\[
 b=1,\quad A=1+r^2,\quad f_0=1/A,\quad u=r^2,\quad B_4=1+4u
\]
we have
\[
 E_0=(\log A+3/A-3)/2,\qquad
 F=rf_0^2/B_4,\qquad
 r V_1/f_0^2=\frac{1+u+4u^2}{A B_4}+\frac{16u}{B_4^2}.
\]
The positive zero $a_0$ of $E_0$ is simple since $E_0'=r(u-2)/A^2$ and $E_0$ tends to infinity. The regular wave has $Y=1+7u/2+O(u^2)$ by substitution. Positivity of $F,V_1$ implies $rY,(rY)'>0$ by integration. Thus $S_1$ in (4) is strictly negative on the design torus. The nonzero wave response persists under small profile changes as this mode has no crossing. All first variations here and below are real analytic functions of the radius and our finite parameters by the regular-singular series at the axis and ordinary continuation. We give details about the series below.

## 2. The quadratic source in the small-shear limit

The mixed row is $(2,-2)$, i.e. $k=1$. It is the product of the two positive-$j$ first modes. Record the coefficient of their product for the unit amplitudes above. This is the sum of both cross terms, without a factor $1/2$. The actual first-wave amplitude and actual bend coefficient multiply the whole equation.

First evaluate the known data at the limiting profiles $b=1,f=f_0$. At every radius $\lambda=0$. As a convenient particular displacement, set both $J_m=W_m=0$ for the mixed row. This can be done by (3) since at $\lambda=0$, $W_1/f=2rx-A J_1$. The purpose of this choice is to isolate a forcing independent of the first pressure perturbation. Define
\[
 \begin{gathered}
 z_b=X_b+rX_b'-u,\quad z_w=((1+2u)(Y+rY')-4uY)/B_4,\\
 P=X_b-z_b,\quad T=Y+z_w,\quad R=Y-z_w,\qquad
 J_b=2r,\quad J_w=Y'+R/r .
 \end{gathered}
\]
Write $\widetilde U=U/f_0$, $\widetilde W=W/f_0$, $\widetilde Z=Z/(if_0)$ for Fourier amplitudes. Directly from (3),
\[
 \begin{array}{ll}
 \widetilde W_b=\widetilde U_b=2rP-u J_b,&
 \widetilde W_w=-\widetilde U_w=2rT-A J_w,\\
 \widetilde Z_b=P+r z_b',&
 \widetilde Z_w=-T+r z_w'.
 \end{array}
\]
The required mixed displacement $(x_0,i z_0)$ is
\[
 \begin{split}
 x_0&=(-2R-4PT+\widetilde W_b J_w+\widetilde W_w J_b)/(2r),\\
 J_*&=R+r J_w+[(X_b'+z_b')R+P(Y'+z_w')]/r,\\
 z_0&=(r x_0'+x_0+r J_*)/2.
 \end{split}                                                       \tag{6}
\]
In fact $J_*$ is the product contribution in the determinant times the metric factor. In $|DX|^2$ the cross term of the two planar velocities $(iP,P),(-iT,T)$ gives $4PT$, and the mixed change of the squared metric factor gives $2R$. The remaining covector amplitudes are
\[
 \begin{split}
 \widetilde U_m&=r(2x_0-2z_0)+2PT-\widetilde U_b J_w-\widetilde U_w J_b,\\
 \widetilde Z_m&=-z_0+r z_0'+P(Y'+z_w')+T(z_b'-X_b')
                  -\widetilde Z_b J_w-\widetilde Z_w J_b .
 \end{split}
\]
These follow by taking dot products with $X_\theta,X_r$ and multiplying by $J^{-1}$. All displacements are regular Cartesian fields. In (6), $P,R=O(r^2)$ give $x_0=O(r)$, and $J_*=O(r^2)$ gives $z_0-x_0=O(r^3)$ with odd analytic series.

The key source left in (1) is
\[
 \begin{split}
 C(r)&=2i Z_m-U_m'=-2f_0\widetilde Z_m-(f_0\widetilde U_m)'\\
 &=\frac{4[u(6u+1)Y'-4r(2u^2+7u+2)Y]}{A^2 B_4}
  +\frac{4E_0[(3u-1)Y'-4A(u+2)Y/r]}{A B_4}.
 \end{split}                                                       \tag{7}
\]
To verify the simplification substitute $X_b'=-A/r-E_0 A^2/r^3$, $E_0'=r(u-2)/A^2$ and $(F(rY)')'=V_1 rY$ before collecting $Y,Y'$. The exact operations are in [source.py](source.py). This is odd analytic and $O(r^3)$ at zero, using $E_0=-u+5u^2/4+O(u^3)$.

**Strict sign.** We need only $C(a_0)<0$. Take $y_+=r B_4^2 e^{u/2}$. At the limiting wave coefficients
\[
 \mathcal L y_+/y_+=r(4u^3+13u^2-3u+40)/(A^3 B_4^2)>0 .
\]
The Wronskian $F[(rY)y_+'-(rY)'y_+]$ vanishes at zero and has positive derivative. Hence $Y'/Y< r+16r/B_4$. Now
\[
 4 B_4(2u^2+7u+2)-u(6u+1)(B_4+16)
 =8u^3+14u^2+43u+8>0 .
\]
This proves strict negativity of the first fraction in (7) and the second vanishes at $a_0$.

## 3. Prescribing the radial potential

Let $a$ vary near $a_0$, $s=r^2-a^2$ and
\[
               b=1+\epsilon s,\qquad 0<\epsilon\ll1.
\]
Keep this shear fixed in the bending expansion. Write $\mathcal P$ for a function of $r,a$ and a scalar parameter $t_0$ to be specified. Require
\[
                V_2/f^2=\epsilon^2\mathcal P
                   \qquad (k=1).                               \tag{8}
\]
This determines $f$ by (4) and $f(0)=1$. Indeed the coefficient of $f'/f$ is $2b(2\epsilon s/A-b)$, near $-2$. We will have $\mathcal P=4s^2/r+$ an odd analytic function. The pole thus cancels in this equation, giving $f$ positive, even analytic on the full disk and a collar, and analytically dependent on the parameters. At $\epsilon=0$ this gives $f_0$. Use the cylinder pressure equation in §1. In particular
\[
 p'= 2\epsilon r f_0^2 s/A+O(\epsilon^2 r).
                                                                    \tag{9}
\]
For example, to verify (9), put $f'/f=-2r/A+\epsilon d+O(\epsilon^2 r)$ in (4). The coefficient at order one must vanish in (8), giving $d=-r^2 s'/A-6rs/A^2$. Substitution in $p'/f^2=-(1+r^2 b^2)f'/f-2rb^2-r^2 b b'$ gives (9). At $a$ itself
\[
               p'(a)=\epsilon^2 A(a) f(a)^2\mathcal P(a)/2.    \tag{10}
\]

For nonzero $\epsilon$ take the particular radial mixed displacement **still** equal to $x_0$ of (6), using the limiting data at $r$. For this fixed radial part solve the tangential mixed equation exactly with the new first modes and profiles. This uses the nonzero coefficient $f j A_k/r$ of $z$ in $W_1-\lambda U_1$. The result at zero shear is $z_0$. It stays Cartesian regular at the axis. In detail, the polar force input at $(j,n)=(2,-2)$ has radial and tangential components $r c+O(r^3)$ and $i r c+O(r^3)$ by smooth Cartesian regularity, with odd analytic series. Correcting its tangential component costs a tangential displacement $O(r^3)$ by (1) of [X144](../X144/bending-series.md) with $f>0$. Its radial effect cancels the radial force term of degree one. Equivalently the resulting force is still a regular Cartesian covector and its tangential component vanishes, forcing its radial component to start at degree three. The prescribed radial part $x_0$ may first be paired with $z_0$ to apply this argument.

Denote the remaining mixed radial residual by $\mathcal R$. By (1) of value.md, after the tangential equation has been solved it equals
\[
 \mathcal R=f\epsilon s(2i Z_m-U_m')-p'J_m ,
\]
where the coefficients now use the new profiles and particular displacement. Since $J_m=0$ at zero shear and $p'=O(\epsilon)$, $\mathcal R/\epsilon$ is analytic at zero with limit $f_0 s C$. By the preceding regularity it is $O(r^3)$ there and for nearby parameters with odd parity. Set the **additional** mixed radial displacement equal to $v/(\epsilon r)$, with its tangential partner from (3), $l=0$. Equation (4) gives the exact second-order scalar problem
\[
   (F_* v')'-f^2\mathcal P v=-\mathcal R/\epsilon,
          \qquad F_*=rf^2s^2/A.                                 \tag{11}
\]
There is no small-shear approximation in (11) at $\epsilon\ne0$. Growth like $1/\epsilon$ of the actual second-order coefficient is allowed.

At $\epsilon=0$ choose an explicit solution $v_0=c r^2 s$ of (11) by setting
\[
 \begin{split}
 K&=a s'(a)^2/A(a),\qquad c=-\frac{C(a)}{3K f_0(a)a^2}>0,\\
 \mathcal P_0&=\frac{[(r f_0^2 s^2/A)v_0']'+f_0 s C}{f_0^2 v_0},
 \qquad \mathcal P=\mathcal P_0+t_0 Q .
 \end{split}                                                       \tag{12}
\]
Here $Q=Q(r,a)$ will be an odd polynomial in $r$ vanishing at $a$. The apparent pole at $a$ cancels exactly. The derivative term gives $2K$ at $a$ and the source gives $-3K$, so $\mathcal P(a)=-K$. At zero the derivative term gives $4s^2/r+O(r)$ and $C=O(r^3)$ gives $O(r)$, proving the required regularity. This is an analytic prescription, including dependence on $a$.

The crossing has indicial ratio
\[
      \frac{f(a)^2\mathcal P(a)}{\lim_{r\to a} F_*/(r-a)^2}
       =-1 .
\]
In particular the pressure sign in (10) is strictly negative. In fact (9) gives strict negativity throughout $0<r<a$ for small $\epsilon>0$. To see uniformity close to $a$, write $p'/r$ as its first term plus $\epsilon^2$ times a continuous function. By (10) the latter is strictly negative on some fixed neighborhood of $a$ at small $\epsilon$. Elsewhere on $[0,a]$ the first term divided by $\epsilon$ is bounded above by a negative constant. The pressure sign persists through some collar for each fixed small positive $\epsilon$. The nonzero slope $b'(a)=2a\epsilon$ is independent of this pressure argument.

## 4. Matching and exclusion

Solve the analytic scalar equation $E(a)=0$ of (5) first, taking $a=a(\epsilon,t_0)$. Its derivative in $a$ at $\epsilon=0$ is $E_0'(a_0)>0$ since the profiles at zero do not depend on $a,t_0$. Thus $a(0,t_0)=a_0$.

For (11) at the axis there is an analytic even solution $v_i$ starting at $r^2$ with any specified leading coefficient, unique with that coefficient. Take the leading coefficient of $v_0$. Write $w$ for the regular homogeneous solution normalized by $w/r^2\to1$. At the crossing there is a unique analytic solution $v_o$ on both sides.

Here are the regularity and dependence details. At zero divide by $F_*/r^2$ to obtain the Euler polynomial $d^2-4$ on each monomial $r^d$, with corrections vanishing to degree two and multiplying at most one Euler derivative. The right side starts at degree four. At $a$ put $z=r-a$, divide by $F_*/z^2$ and obtain $d(d+1)+1$ with corrections of degree at least one. All denominators in the analytic recursions after the stated free leading datum are positive and grow quadratically. On a common small parameter neighborhood the Taylor coefficients of all corrections and right sides have bounds $C^{n+1}$ in their degree $n$. Induction bounds the solution coefficients by $M D^n$ for large $D$ since, after division by the indicial polynomial, the earlier terms cost at most $C_1(1+n)^{-1}\sum_{l=1}^n C^{l+1}M D^{n-l}$. This also proves analytic dependence by complexifying the parameters. The same argument at zero with Euler polynomial $d^2-j^2$ applies to noncrossing harmonics with $j>0$, stepping by two above $d=j$. Smooth solutions have the same Taylor recursions. A flat homogeneous solution vanishes by writing the equation for $(v,z v')$ as $z U'=A(z)U$ with bounded $A$ and integrating from arbitrarily small $|z|$ on each side. This also applies at zero with $z=r$. Continue to a common interior point $r_c$ by regular ODEs. There are no other positive crossings in (11).

At $r_c$ form the analytic scalar
\[
  M(\epsilon,t_0)=
       F_*\,[w(v_o'-v_i')-w'(v_o-v_i)] .
\]
It vanishes exactly when a regular solution reaches the crossing. Indeed $w,w'$ cannot vanish together there and a multiple of $w$ is the full regular freedom. At $(0,0)$ the solutions agree with $v_0$. Write $w_0$ for $w$ at that pair. Differentiating gives
\[
           M_{t_0}(0,0)=-\int_0^{a_0} w_0 f_0^2 Q v_0\,dr .   \tag{13}
\]
In fact $a$ is constant at $\epsilon=0$, the limiting forcing is independent of $t_0$, and both derivatives solve the limiting equation with right side $f_0^2 Q v_0$. The Lagrange identity gives (13), with zero boundary terms at zero and $a_0$. At $a_0$, $w_0=O(|z|^{-1/2})$, $w_0'=O(|z|^{-3/2})$. These bounds follow from the two distinct complex indicial roots $(-1\pm i\sqrt3)/2$, by the same series construction after factoring out the corresponding powers. Their distinct leading exponents give independent solutions by the Wronskian. The derivative of $v_o$ is analytic there.

Take $Q=r(1-r^2/a^2)^L$ for any sufficiently large positive integer $L$. The integrand in (13) apart from the cutoff has a fixed nonzero sign and order $r^5$ near zero, whereas on any interval bounded away from zero its integral is exponentially small as $L$ grows. For instance the part from $0$ to $a_0/\sqrt{2L}$ is bounded below in magnitude by a positive multiple of $L^{-3}$. Thus $M_{t_0}\ne0$. The implicit function theorem now gives $t_0=t_0(\epsilon)$ through zero solving $M=0$. For **every sufficiently small fixed positive** $\epsilon$ the other nearby members have $M\ne0$ and no smooth solution of the forced mixed problem reaching the axis.

This failure is an obstruction for fixed leading profiles and the indicated first modes. Varying the nonzero wave amplitude or phase multiplies the mixed condition by a nonzero factor. The first-order translation of the section, set to zero above, is harmless. Translating the section in $x_1$ by an amount of order $\delta$ changes the factor $1+\delta x_1$ only at order two in its mean, and a translation in $x_2$ leaves it unchanged. No mixed row changes. First-order means and changes of flux profiles at positive bending orders also cannot supply this mixed harmonic. Additional modes at first order are outside this exclusion.

## 5. Completing the jet

Use the tuned profiles. In the mixed row $p'(a)\ne0$, so (1) and (2) of [value.md](value.md) give the desired Boozer trace through order two, including the change of the wave's angle. No extra boundary condition is imposed there. The bulk mixed solution extends analytically through the crossing. The remaining quadratic harmonics and their conjugates besides the mean are $(2,0),(2,-4),(0,-2)$. There is no $(1,0)$ at second order. Keep the radius fixed. The required trace through this order is a free mean plus the first-order wave in Boozer angles with no second-order change to its profile. Its pullback is prescribed by $S_2=(F_1^{\rm prim}/A_0)D S_1+$ mean, where $F_1^{\rm prim}$ denotes the first tangential primitive of value.md and $A_0$ there denotes the period combination. It has just the quadratic support already listed including the solved mixed mode.

Use the regular forced solves of [X144 §2](../X144/bending-series.md) for the remaining harmonics. To recall why they work here, a Cartesian force input of positive index $j$ has polar components $r^{j-1}(c,ic)+O(r^{j+1})$. The tangential particular solve is algebraic with multiplier $-f^2(j^2/r^2+n^2)$ on the unit tangential displacement. Subtraction leaves radial forcing $O(r^{j+1})$ by Cartesian regularity, so the divided Euler recursion in §4 starts with a free $r^j$. For $j=0,n\ne0$ take $F=f^2/r$ and $V=(n^2 f^2-2bf(r(bf)'+2bf))/r$ from the same elimination. For the mean let the tangential displacement vanish by reflection and use $F=f^2(1+r^2 b^2)/r$, $V=2bf(bf)'$. In both cases the input is odd $O(r)$, division by $F/r^2$ gives forcing $O(r^4)$, and the indicial polynomial is $d(d-2)$ with the regular choice starting at $r^2$. No condition is required on the trace mean.

All three nonconstant responses are nonzero. For $(2,0)$ the regular homogeneous $x$ with positive leading term satisfies $(r^3 b^2 f^2 x')'=3r b^2 f^2 x$, so $x'>0$ and the response is $-r^2 b^2 f^2 x'$. At zero shear the potential for $(2,-4)$ equals the first-wave potential plus $3f_0^2/r$ by (4). For $(0,-2)$ it equals $4 f_0^2(1-1/A)/r$. Both are positive, giving $y,y'>0$ for the positive regular solutions and strictly negative trace responses by (4), with the $2b\lambda/A_k$ term zero for $j=0$. By continuity these responses persist. Thus all required rows can be fitted.

At fixed $\epsilon$ we may take a common exterior collar and then sufficiently small $\delta$. For $R_0=2/\delta$ integral the cells close. The marked physical angles are $\vartheta_B=\theta_B$, $\varphi_B=\delta t_B$ to the jet order. Indeed each section is Cartesian close to the identity, and a constant section-angle cycle is isotopic to the zero-linking product longitude. The positively linking meridian increases $\theta$. Thus
\[
 (M,N)=(1,R_0),\qquad \iota(a)=1/\delta,\qquad
 M\iota-N=-1/\delta,\qquad
 \frac{d\iota}{d\psi}(a)=\frac{2\epsilon}{\delta f(a)}.
\]
The actual push-forward by the truncated maps is exactly solenoidal and nested through the regular axis, with these exact slopes. Its strength is QH only through second order and its force residual is $O(\delta^3)$ in fixed local smooth norms. The first wave has nonzero Eulerian radial field component $i f(b-2)Y$ somewhere, so it breaks vertical rotation. The discrete rotation symmetry and the nonzero vertical derivative somewhere of the azimuthally averaged strength square, by convergence to $f^2(1+r^2 b^2)$, then exclude every rotation for the truncated fields by the conjugation and bracket argument of [X144 §5](../X144/bending-series.md). All conclusions on curved fields in this section have the stated truncation limitation.

