# A primitive flat to all orders

**CLAIM, written proof, internally checked.** In the hypotheses of the
[brief](BRIEF.md), including formal agreement with the rotation,
suppose $\Psi-\Psi_0$ is flat on the core. Then $K=R$ near the core.
The other files of this proof, in reading order, are

1. [flat_orbit.md](flat_orbit.md), using the fitted rotation and
   cylindrical equations of [cylindrical.md §1](cylindrical.md),
2. [flat_record.md](flat_record.md),
3. [flat_frame.md](flat_frame.md), using (2)–(7) of
   [continuation.md](continuation.md),
4. [flat_dispersion.md](flat_dispersion.md),
5. [flat_modes.md](flat_modes.md).

This last step uses a second spatial derivative of the same integer
frequency relation. It rules out a stationary frequency at a nearly
scalar transverse Hessian.

## Selecting the circles

Normalize as in flat_orbit.md. Suppose no rotational shell has been
obtained close to the core, where $A\ne0$. In particular no zero-speed
interval occurs by [Q5 §5c–d](../../rounds/R22/strategy/REVIEW.md#L111).
Use (42) of flat_record.md, taking the smooth arcs there with relaxed
constants. Use the notation of flat_frame.md, so $d=|\nabla\Psi|$,
$s=d+|\nabla^2\Psi|$, $J$ the scalar averaged current of (43)
and $J_1$ its slope in $x=(1/F-1)/2$ along each leaf.
At our points
$$
       g=0,\qquad 0<d=o(s),\qquad
       |\nabla J|/s\longrightarrow\infty,\qquad
       |J_1|=o(|\nabla J|).                                 \tag{72}
$$
Indeed (45) gives $|J|\le C s$ and (42) bounds
$|J_1|\le 4j_i/r_i$. All these estimates hold with the same asymptotic
properties on sufficiently short open arcs.

For the fixed order $p$ of flat_modes.md we may select a circle
on each arc with $\mathcal Y_p$ nonzero somewhere. Otherwise the
fitted $R_*$ has zero difference from $K$ in all jets through order
$p$ on its own circle, by §1 of that file and (49). On a connected
piece of the lifted arc the rotations must be the same. In fact
$\nabla K$ is constant there since the ambient second derivatives
of $K$ vanish, and $K$ minus this linear part is constant as well.
Use the Cauchy argument of [S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L560)
on the resulting smooth surface with this fixed rotation. The argument
uses only transversality of $L$ to the surface, verified at the end
of flat_record.md. More explicitly, the normalized fields in S6
equations (normalized), (ulap) can be obtained from (2), (4) by
taking $Z_1=DU$. Extend $U,Z_1,u$ by zero on one side of the
surface. Their indicated derivatives have no jumps through the
orders used in the estimates since all those jets vanished on the
surface. They obey the same linear equations with the original
smooth coefficients and the same weighted estimates, by ordinary
compactly supported approximation through order two. This gives
$U=0$ near the point on the other side. Use the other choice of
side as well and compactness around the circle. Divergence and least
periods now give $K=R_*$ on a patch of whole circles. This would
give a rotational shell by magnetic transversality and magnetic-time
analyticity as in Q5 §5c. The contradiction justifies the selection.

We will also use nearby points satisfying case II of flat_modes.md.
There $a,k,\lambda$ of flat_frame.md are nonzero, so (55), (57),
(59) give a smooth local estimate $|\mathcal Y_{p+1}|\le C|\mathcal Y_p|$
with a possibly point-dependent neighborhood and constant.
Consequently vanishing of $\mathcal Y_p$ on such a circle implies
actual equality on a neighborhood by integrating the full jet along
short segments, using (49) to recover all ambient derivatives.
Again this leads to a rotational shell: if necessary choose a nonzero
leaf in the patch by density. Thus the nonvanishing condition for
(64) is automatic there.

## Transverse derivative facts

Set $e=N+iL$, and use the Euclidean complex bilinear extension in
contractions. All norms are positive coefficient norms with ordinary
complex absolute values. At any of the points under consideration
$$
 P=-i e\Psi/b,\qquad
 \lambda=i\mu\nabla^2\Psi(e,e)+O(d)+O(s^a),\qquad
                         \mu=(K\cdot T)/|K|^2                \tag{73}
$$
for arbitrary fixed $a$. The first identity is just
$\nabla\Psi=b(g L-h N)$. The second follows by differentiating
$B=(AK+K\times\nabla\Psi)/|K|^2$ in the $e$ direction. Use (39)
on $e\cdot\nabla_e K$ and the fact that $K$ has transverse part of
size $d/b$. The latter also multiplies any longitudinal component
of the Hessian in the cross product. All smooth coefficients have
bounded fixed derivatives. In particular differentiation of this
calculation and (44) gives
$$
\begin{split}
 \nabla\lambda &= i\mu\nabla^3\Psi(e,e,\cdot)+O(s),\\
 \nabla^2\lambda &= i\mu\nabla^4\Psi(e,e,\cdot,\cdot)
                                   +O(s+|\nabla^3\Psi|),\\
 A\nabla J &=\nabla\Delta\Psi+O(s),\qquad
 A\nabla^2 J =\nabla^2\Delta\Psi+O(s+|\nabla^3\Psi|),\\
 |\nabla P|&\le C s,\qquad |\nabla^2P|\le C(s+|\nabla^3\Psi|).
                                                               \tag{74}
\end{split}
$$
For example in (44) the curl term can be expanded using the formula
for $B$ above. Its first part contains $K\cdot\operatorname{curl}K$,
which has all those derivatives bounded by arbitrary powers in (39),
and its second part has a factor $\nabla\Psi$. Differentiations
of $n$ have the bounds (39). In the pressure term use the actual
smooth $\nabla p$ and the squeeze, never a derivative of $p'$.
Longitudinal slots in $\nabla^j\Psi$ are bounded by lower derivatives
by $B\Psi=0$.

Put $E=|\nabla\lambda|$. On real transverse symmetric cubics
contraction in two slots with $e,e$ is injective: its two imaginary
parts give both mixed entries, then the real parts give the other
two entries. Therefore
$$
 |\nabla J|\le C(s+|\nabla^3\Psi|)\le C'(s+E),\qquad
                           E/s\longrightarrow\infty         \tag{75}
$$
at the selected points, by (72).

## First derivative of the frequency

Whenever (64) holds, conjugate if necessary, replacing $n$ by $-n$,
to use the $+$ quantities. Write $A_*,B_*$ for the smooth coefficients
in the resulting equation. They tend to $1/2,-1/4$ and have bounded
derivatives through order two. Thus the value and two derivatives of
$$
                     i n\lambda^2-A_*\lambda-B_* P
$$
are $O(s^{100})$ at this point. If $E/s\to\infty$ and
$|\lambda|\gtrsim s^{12}$, differentiation and (74) give
$$
     C_*:=2i n\lambda-A_*=O(s/E)=o(1),\qquad
     C_*\lambda=A_*\lambda+2B_*P+O(s^{100}).                 \tag{76}
$$
In particular $P/\lambda\to1$. As $d=o(s)$ this is impossible if
$|\lambda|\gtrsim s$, the case I of flat_modes.md.
Consequently along the remaining sequence $|\lambda|=o(s)$.
By (73) the transverse Hessian is a scalar matrix up to $o(s)$,
$$
             \nabla^2_{\perp}\Psi=\ell I+o(s),\qquad
                       |\ell|\asymp s .                       \tag{77}
$$
Then $|k|\gtrsim s$. Indeed the transverse block of $\nabla B$
is $\mu$ times the quarter-turn applied to the transverse Hessian
modulo $O(d)+O(s^a)$, by the same differentiation as in (73).
Here the transverse block of $\nabla K$ is $O(d)+O(s^a)$ since
the fitted rotation maps the meridional plane into the azimuthal
direction and the frame is within that error of its circular frame.
Also $b\tau=O(d)+O(s^a)$. To see the latter, the frame in rotating
slots is invariant under $K$ up to (39), $N$ differs from $-e_\rho$
by the stated error and $qD=K-gX-hY$. Taking the $L$ component of
$D N$ gives the assertion.

## A possible zero or very small shear

If $|\lambda|<s^{12}$ at a subsequence of the critical points, move
in a unit Cartesian direction $v_0$ realizing
$|\partial_{v_0}\lambda|\ge E/\sqrt3$. Test the two points displaced
by $s^{10}v_0$ and $2s^{10}v_0$. All fixed derivatives of the background
are bounded. At either point the new size is $s(1+o(1))$, $E$ changes
by $o(E)$, $|k|\gtrsim s$, $d=o(s)$, $|g|\le C s^{11}$, and
$P$ differs from its starting value by at most $C s^{11}$ by (74).
The two new shears are respectively
$s^{10}\partial_{v_0}\lambda+o(s^{10} E)$ and
$2s^{10}\partial_{v_0}\lambda+o(s^{10} E)$. They have size much
larger than $s^{11}$. Both points therefore satisfy II and (76)
applies to both. The ratio $P/\lambda$ cannot tend to one at both,
a contradiction. This argument does not require the displaced points
to remain in the original leaves or even in the original nonzero-speed
interval.

## The stationary value

It remains to apply II and (76) **at** the original critical points
where $|\lambda|\ge s^{12}$ and (77) holds. We have $|\lambda|\asymp d$,
$|n|\asymp1/d$. The differentiated relation, using (73), gives
$$
 C_*\nabla\lambda = B_*\nabla P +o(s)
                   = -i B_*\ell e/b+o(s).
$$
In particular $|C_*|\asymp s/E$, and $\nabla\lambda$ is a complex
multiple of $e$ of size comparable to $E$, up to $o(E)$.
A second differentiation now yields
$$
 C_*\nabla^2\lambda
    = -2i n\nabla\lambda\otimes\nabla\lambda +O(E+s).
$$
The leading term has size comparable to $E^2/d\gg E+s$. Consequently
for $D_*=E^3/(d s)$,
$$
 |\nabla^2\lambda|\asymp D_*,\qquad
 \operatorname{tr}_\perp\nabla^2\lambda=o(D_*),\qquad
 |\nabla^2\lambda(\bar e,\bar e)|\asymp D_* .                 \tag{78}
$$
This uses $e\cdot e=0$ and $e\cdot\bar e=2$.

By (74) the transverse trace in (78) equals
$i\mu A\nabla^2 J(e,e)+O(E+s)$, and the last contraction equals
$i\mu A\operatorname{tr}_\perp\nabla^2 J+O(E+s)$.
Indeed $\nabla^4\Psi$ is symmetric, an $e,\bar e$ contraction takes
its transverse trace, and any longitudinal slot costs only $O(E+s)$.
Since $J$ is real its transverse Hessian is therefore scalar up to
$o(D_*)$ with trace of size comparable to $D_*$. In particular
$|\nabla^2J(L,L)|\gtrsim D_*$.

But (43) at the critical points gives exactly
$$
 \nabla^2J(L,L)=J_1\nabla^2x(L,L)+
     \frac{\partial_x J-J_1}{\partial_x\Psi}\nabla^2\Psi(L,L).
$$
Indeed $dx,d\Psi$ and the regular label differential are proportional
there, $L$ annihilates them, and the ordinary chain rule leaves only
the displayed terms. By (72), (75) this is $O(E+E s/d)=o(D_*)$.
The contradiction finishes the flat-primitive case.

We have obtained a rotational shell near the core. By
[Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L111) equality extends
along the regular interval with $A\ne0$. The common first jet on
the axis identifies the rotation with the original $R$. This last
step includes intervening rational plateaus.
