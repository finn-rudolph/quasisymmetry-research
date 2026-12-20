# Rotation at an angular torus of stationary pressure

**CLAIM. Theorem L.** Suppose a nonzero rotation $R$ preserves total pressure $Q=p+|B|^2/2$ on any open subset of an analytic filling in [the brief](BRIEF.md). Assume **some line is nonclosed**. If one regular angular QS torus $S$ of finite transform and nonconstant strength has $dp=0$ on it, then $[R,B]=0$ on the whole connected solid and the rotation preserves the entire supplied filling. No hypothesis on shear or on the current along $S$ is imposed. As in [Proposition 3](rational-rotation.md), one can replace finite transform with $\ell=B\cdot R\ne0$ on $S$.

Together with [J](resonance-rotation.md), [K](closed-resonance.md) and [A](rotation.md) this leaves, under the scalar symmetry and finite transforms, the two transverse possibilities of all lines closed or a rational selection with active pressure gradient and some nonclosed line elsewhere. This theorem handles a pressure stationary on the selection even when the pressure profile is otherwise arbitrary.

## 1. Notation and the full turn

By A, [I](force-rotation.md) and J we can suppose that $p$ is nonconstant in the solid, that $S$ is rational transverse, and that $D=[R,B]$ does not vanish identically in the solid. The surface $S$ is analytic as in J §1. Use the notation of [Lemma 2](point-fold.md) on $S$. We have
$$
 L=B\cdot R=L(s),\quad F=B^2,\quad J=\lambda B,\quad
 D=L'\nabla s+\lambda B\times R,\qquad
 \nabla s=h_* B\times Y,\quad B\cdot Y=A_* ,
                                                                    \tag{1}
$$
where $s$ is the torus label, $h_*,A_*$ constants, $h_*\ne0$, and $Y=\partial_y$ is the angular generator. Use ordinary magnetic time $t$ with $B=\partial_t$, and $q=(r,z)$, $v=\dot q$ in the meridional plane as in A. All orbits on $S$ close with a common period. $F$ depends just on $t$ there. Normalize $\ell=1$ by rescaling the field and the orientation of $R$, retaining angular speed one. Put $\beta=A_*/\ell$. The constants in (1) are in these units. The scalar $\lambda$ is constant along each orbit by $[J,B]=0$.

If the shear is nonzero then $\lambda$ is constant on $S$ by [X144, shear §1](../X144/shear.md). Indeed the radial compatibility equation there works in any integral basis giving direction $(0,1)$ at this leaf. Differentiate its equation (1) there. The pressure derivative and the nonconstant part of the mean Jacobian both vanish at the leaf, the latter by transversality. Thus the nonconstant part of the mean toroidal current component times the Jacobian vanishes, and this mean is exactly $\lambda$ in that basis. If the constant is nonzero apply I §1.

When the shear vanishes, $E=B/F$ has identity linearized return on the quotient by its direction. In straight angles the return translation has zero derivative in the label, and the difference between return to a section and return after a fixed time is tangent to the orbit to first order. If $\lambda\ne0$ on a line and $D$ is nonzero there, the covector $D^\flat$ pulled back by $E$ turns strictly through at least $2\pi$ on its initial plane of covectors annihilating the line, as in [Proposition 4 §2](zero-current.md). Indeed $\nabla_B D=-(\nabla B)D$, $D\perp B$ and $J=\lambda B$ are needed only **on that line**. The covector returns by identity on the quotient. In particular its pairing with the transported $Y$ has simple zeros and both signs since $[E,Y]=0$ on $S$. Also the angular rate is bounded by a uniform constant times $|\lambda|$ on $S$ by compactness.

If $\lambda$ vanishes somewhere, $L'=0$ by Proposition 4 §1. Conversely when $L'=0$ some orbit has $\lambda=0$. Otherwise by Proposition 3 an orbit with $D=0$ would have $R$ parallel to $B$ throughout, contradicting transversality. In this case $\lambda=0$ on the whole torus. This follows for nonzero shear by constancy. For zero shear any sufficiently small nonzero $\lambda$ would preclude a full turn and give $D=0$ and again an azimuthal orbit. Thus no such value occurs. We treat this case in §5.

## 2. A reversal of the projected family

For now let $L'\ne0$. Then $\lambda$ is nowhere zero and we can suppose the shear is zero by §1. Proposition 3 gives an exceptional orbit $D=0$, with $Y=\beta R$ on it and $\beta\ne0$. If all orbits were exceptional, A, Lemma 1 would conclude. Thus there are finitely many exceptional orbits by analyticity of $D$ on $S$ and analytic transverse sections.

Choose a common regular time $t_0$ when $v$ also has a nonzero component tangent to its $Q$-contour on every exceptional orbit. Such times are dense by [I §1](force-rotation.md), since $v$ never vanishes on an exceptional orbit. At this time parametrize $q(t_0,y)$ near each exceptional point by arclength $\alpha(y)$ on its regular contour. The projected position there determines the meridional velocity smoothly and analytically because its magnitude and normal component are prescribed and its tangent component is nonzero. As in I §1 we can write, near this orbit for a whole period,
$$
  \mathcal X(t,y)=\operatorname{Rot}_{\beta y}\widetilde{\mathcal X}(t,\alpha(y)),
  \qquad Y=\beta R+kW,\quad k=\alpha_y,\quad
  W=\operatorname{Rot}_{\beta y}\partial_\alpha\widetilde{\mathcal X},
  \qquad B\cdot W=0 .                                                \tag{2}
$$
The dependence on $\alpha$ is smooth even through a stopped value using Newton evolution from the regular $t_0$ data, with analyticity in the initial contour coordinate. The rotations used to compare nearby physical points are local. Equality through a whole period follows by time analyticity. The angular gauge at $t_0$ is fixed by integrating $-v\cdot dq/\ell$. For $k\ne0$ the last relation follows from $B\cdot Y=A_*$, and then by continuity. The zeros of $k$ at this time are exactly the exceptional points locally. A zero is a tangency and regular-time tangencies are exceptional by Proposition 3. The converse follows from $Y=\beta R$.

Write
$$
 K=R-B/F,\quad C=R\cdot W,\quad G=|W|^2,\quad U=-\det(B,W,R),\quad
 j=h_* L',\qquad w=(\lambda+j\beta)/k .
$$
Here $K^2>0$ throughout a small band about the exceptional orbit, $U(t_0)\ne0$, and $\delta=\det(B,Y,R)=-k U$. Equation (1) and Lemma 2 (1) give
$$
 \frac{D}{k}=j B\times W+w B\times R,\qquad
 \dot U/F=j(\beta C+k G)+w(\beta K^2+k C).                          \tag{3}
$$
Thus $w$ has a common finite limit at $k=0$ by the second equation at $t_0$. The limit of $D/k$ is nonzero there by the first, since $U(t_0)\ne0$, and is transported like $D$ on the exceptional orbit. By §1 and $(D/k)\cdot Y=\lambda U$, $U$ has simple zeros of both crossing directions along this exceptional orbit and on its neighbors. All the zeros are at critical times by Proposition 3 and continuity (at a simple zero take its nearby continuations). Away from the exceptional orbits the same applies to $-\delta$.

We claim that $k$ must change sign at **some** exceptional point. Otherwise at $t_0$ use the arclength of the parametrized meridional curve in increasing $y$ as a new circle parameter. On the regular pieces this is ordinary reparametrization. Near the exceptional points it equals $\pm\alpha$ plus a constant because $k$ does not reverse there. It therefore makes the meridional data $q,v$ smooth for the whole period by (2), even though its inverse in $y$ need not be smooth. In this parameter $\gamma$ the zeros of $\det(v,q_\gamma)$ are all simple in $t$, at a finite list of critical times. Thus any one such zero propagates around the whole circle at that same time. There is one by the full turn.

For clarity, the rest is the closed-curve fold argument of Proposition 3 §1. If $q_\gamma$ ever vanishes on this critical circle, $v$ is nonzero there by simplicity of the determinant zero. Where $q_\gamma=h_0 v\ne0$ nearby, A (4) makes the logarithmic derivative of the positive root gradient bounded. The gradient would tend to zero by the second identity of A (4) if $h_0$ went to zero. Thus $q_\gamma=0$ would hold on a full arc and then the whole circle, impossible by Lemma 2 applied to the original angular parametrization. The projected critical circle is therefore immersed. Nearby equal levels on opposite sides have equal circulations of $v\cdot dq$ because these equal the original circulations under an increasing reparametrization. The normal strip and strict circulation comparison of Proposition 3 now gives A §2 on an open patch. This contradicts the existence of a nonclosed line. This proves the claim of a sign change.

## 3. Two opposite passes give orthogonality

Choose such a reversal and work on nearby projected data covered by two branches with $k_1,k_2$ of opposite signs. The same $W,C,G,U$ are used for both, identifying their Cartesian vectors by rotation. The common time profile, rotational dynamics and the zero pairing in (2) give this identification. Shrink the common interval of $\alpha$ as needed. Subtract the equations (3) and divide by $k_1-k_2$. With constants along each orbit
$$
 b_0=\frac{k_1w_1-k_2w_2}{k_1-k_2},\qquad
 e=\beta\frac{w_1-w_2}{k_1-k_2}
$$
we obtain
$$
       jG+b_0 C+e K^2=0,\qquad
       \dot U/F=(\beta j+k_i(w_i-b_0))C+(\beta w_i-k_i e)K^2 .     \tag{4}
$$
The quantity $b_0$ tends to the limit $w_0$ of $w$ since the $k_i$ have opposite signs. The first equation evaluated at $t_0$ then gives a limit of $e$.

At any zero of $U$, $W=m K$ for some root $m$ of $j m^2+b_0 m+e=0$. This also holds at the limiting orbit. At the limit the two crossing directions require two distinct roots by $\dot U/F=\beta(j C+w_0 K^2)$. Neither root can vanish. If $e=0$ then the other root gives $\dot U=0$, impossible. Thus on a smaller interval we have two smooth distinct nonzero real roots $m_1,m_2$, each realized at a simple zero of $U$. These times are fixed over a small interval since they are critical times of a single analytic profile.

Introduce action time $d\tau=F\,dt$ and a free rotation angle $\zeta$ for $\operatorname{Rot}_\zeta\widetilde{\mathcal X}(t,\alpha)$. In these parameters the pulled-back magnetic form is $d\tau+d\zeta=d\sigma$, by (2) and $\ell=1$. At fixed $\sigma$, varying $\zeta,\alpha$ gives vectors $K,W$. Put
$$
 du=(m_1-m_2)d\alpha,\quad b=m_1/(m_1-m_2),\quad
 a=-m_2/(m_1-m_2),\qquad
 dx=d\zeta+b\,du,\quad dy=d\zeta-a\,du .
$$
These are local coordinates with $u=x-y$ after additive constants. Here $y$ is a new coordinate. Then
$$
 d\tau=d\sigma-a\,dx-b\,dy,\qquad
 \mathcal X_\sigma=B/F,\quad
 \mathcal X_x=(W-m_2K)/(m_1-m_2),\qquad
 \mathcal X_y=(m_1 K-W)/(m_1-m_2).
$$
All three columns are pairwise orthogonal by the first equation of (4). The rotation is the sum of the three coordinate fields. Write the signed lengths $h=1/\sqrt F,X,Y$ in an oriented frame as in [Lemma 10](orthogonal.md). These are smooth even at the simple fold of each type, since one column vanishes there to first order and the other two stay independent. Choose the signs to give a positive frame on both strips. We have
$$
 K^2=X^2+Y^2,\quad C=(m_1-m_2)(b X^2-a Y^2),\qquad
                  U=-(m_1-m_2) XY/h .
$$
Thus the second equation of (4) is exactly of the form (1) of Lemma 10, with coefficients depending on $u$ only, on both strips. Indeed $\dot U/F=\partial_\tau U$. The lemma gives $r=r(\tau)$ on an open set off the folds. In these nonsingular coordinates the physical $Q=p_S+F(\tau)/2$ would depend locally only on $r$ (the coordinate $r$ has nonzero differential). By analyticity $\partial_z Q=0$ throughout, so all bounded trajectories are horizontal, contrary to a dense line on a regular torus.

This finishes the case $L'\ne0$. The other case uses the same comparison of two branches but a higher spatial derivative supplies the constraints.

## 4. Local extension on a transverse patch of $R$

Suppose $L'=0$ so $D=0$ and $J=0$ on $S$ by §1. Then $Rs$ is constant along each orbit there. If everywhere zero, A, Lemma 1 and §6 conclude. In fact the trace is rotational and a vanishing meridional speed at any point would give an azimuthal line of constant strength, impossible.

Otherwise $Rs$ has both signs by zero flux. Its zeros on the analytic $S$ consist of finitely many orbits since tangency of $R$ is analytic. At a zero orbit we have $Y=\beta R$, $\beta\ne0$ by regular times and $RQ=0$, so $v$ never vanishes on it. Use (2) with the same choice of $t_0$ there. Because $Rs=-h_* k U$ is constant along the lines, $U$ is constant in time even in the limit and nonzero near the chosen orbit. A sign change of $Rs$ therefore gives opposite passes $k_1,k_2$ as before.

On the band with $k\ne0$, rotate the trace to define an auxiliary field $B_0$ in a local open patch at any point. This is possible since $\delta\ne0$. One has
$$
 \nabla B_0=\nabla B\ \text{on the trace},\qquad
 \operatorname{div}B_0=0,\quad\operatorname{curl}B_0=0,\quad
 B_0\cdot R=\ell,\quad B_0^2/2=Q-p_S
$$
in the indicated senses. The equality of first derivatives follows by tangential equality and $D=0$. The identities in the patch follow by rotation. Along the orbit use the local extension as a germ. Germs agree at overlaps along the parametrized band by uniqueness of the local rotational extension. Thus $B_0$ obeys the same Newton equation as $B$ and has symmetric derivative. There is no assumption of a global rotational extension.

## 5. The first differing spatial derivative

Let $m\ge2$ be the smaller order of $p-p_S,L-\ell$ in $s-s_0$ at $S$, finite by nonconstancy and analyticity of $p$. Write $p_m,L_m$ for their coefficients there, allowing one zero. In a sufficiently small band about the reversal, $K\cdot Y$ is bounded away from zero since at the exceptional orbit it is $\beta K^2$.

We have $B-B_0=(s-s_0)^m V+O((s-s_0)^{m+1})$ near any point on either pass. To see the order claim, take successively each degree below $m$. Divergence makes its candidate leading coefficient tangent to $S$, while comparison of squared speeds and momenta makes it orthogonal to $B,R$. This forces it to vanish since $K\cdot Y\ne0$. At degree $m$ we have
$$
   V\in TS,\qquad B\cdot V=-p_m,\quad R\cdot V=L_m,\quad
                      \dot V=-(\nabla B_0)V .
$$
The last equation follows by subtracting the two Newton equations and using $Bs=0$. In particular $t_i=Y_i\cdot V_i$ is constant along each orbit of a pass since $\nabla B_0$ is symmetric and $\dot Y_i=(\nabla B_0)Y_i$. All indices here refer to the two branches over one $\alpha$.

The normal projection of $V_i$ perpendicular to $B$ is a multiple of $\beta K+k_i W$. Taking its pairings with $R$ and $Y_i$ and eliminating that multiple gives
$$
 a_0(\beta C+k_i G)+\nu_i(\beta K^2+k_i C)=0,\qquad
 a_0=L_m+p_m\ell/F,\qquad \nu_i=(\beta L_m-t_i)/k_i .
$$
The $\nu_i$ stay bounded near the reversal by this equation at $t_0$. Subtract as in (4), using $b_0,e$ there with $w_i$ replaced by $\nu_i$. We get
$$
   a_0 G+b_0 C+e K^2=0,\qquad
   (\beta a_0+k_i(\nu_i-b_0))C+(\beta\nu_i-k_i e)K^2=0 .
$$
For fixed $\alpha$ sufficiently near the reversal, the coefficients $a_0$ and $\beta a_0+k_i(\nu_i-b_0)$ are not identically zero as functions of $F$. This uses $\beta\ne0$, the boundedness of $b_0$ and the definition of $m$. Hence $C/K^2,G/K^2$ are rational functions of $F$ with removable singularities on the whole range by boundedness. Also
$$
               U^2=F(K^2 G-C^2)
$$
is a nonzero constant. Thus $K^2,C,r^2=K^2+\ell^2/F$ are smooth functions of $F$ along this orbit. At a strength extremum $\dot r=\dot C=0$. But direct differentiation of $C=r^2\partial_\alpha\phi$ with $\dot\phi=\ell/r^2$ gives
$$
         \dot C=\frac{2F r\dot r\, C+2\ell\dot z\,U}{F r^2-\ell^2}.
$$
Indeed $v\cdot q_\alpha=-\ell C/r^2$ and $r\det(v,q_\alpha)=U$. Therefore $\dot z=0$ too, contradicting $U\ne0$. This finishes the proof.
