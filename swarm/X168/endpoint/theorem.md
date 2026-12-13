# Local rotation at a zero-Hessian core from six derivatives

**CLAIM, written proof, internally checked.** Use the full [angular filling hypotheses and regularity convention of X165](../../X165/REVIEW.md#scope-and-evidence). In particular the Euclidean field is nonvanishing and solenoidal, satisfies scalar force balance, and the regular nested magnetic tori fill the complement of one closed magnetic core. Pressure is leafwise constant. On **every** torus the strength is nonconstant in a primitive phase of joint covariant and contravariant Boozer angles. Write $K$ for the canonical primitive translation of period $2\pi$, $A=B\cdot K$, $d\Psi=(B\times K)^\flat$.

**Theorem.** Suppose $B$ and the regular punctured label are $C^6$, and the transverse Hessian of $\Psi$ vanishes at the core. Then the core is a circle and $K$ is its Euclidean unit rotation $R$ on a neighborhood. The same equality holds throughout the adjoining regular component where $A\ne0$. No condition on the first later term, pressure slope, shear or angular defect is imposed.

The pressure equations leave one complex cubic harmonic of the departure from a fitted rotation. Periodicity controls both real components, and a loss of one derivative gains the square of the actual shear. The pressure equations then determine the gradient of the harmonic. Its two signs are almost orthogonal around a period. Crossing its gradient equations controls the shear derivative when the shear is large and a corrected trace derivative even when the shear is tiny. In the latter case a short critical curve would reach zero slope with a full-rank Hessian.

The proof replaces (39) and (60)–(71) of X154. It retains the pressure identities, the support selection, and the elementary geometry of (73)–(75). It works equally for a quartic first term, any later first term and a flat primitive. For a linear reading use §§1–2 here, [the period input](orbits.md#1-period-input), [the low-mode lemma](kernel.md), [the remaining orbit estimates](orbits.md#2-targets-on-a-critical-orbit), [the cubic calculation](gradient.md), then §§3–4 here. Earlier higher-order variants in this lane are separate proofs.

## 1. Core input

By [X165 fields §§1–2](../../X165/fields.md) the action and pairing are $C^4$ through the core and $C^5$ off it, $\Psi\in C^5$, $p\in C^6$, and $A$ is nonzero near the core. Use the zero-Hessian circle argument of [X165 singular §1](../../X165/singular.md#1-circles-at-singular-ranks), including [X162's pressure-free reading](../../X162/force_free.md). More explicitly, the opposite rays, secants and linear return use through three derivatives of $\Psi$ and the first derivative of the averaged current. In [X156 (1)–(8)](../../X156/moments.md#geometric-inputs-and-conventions) the frame uses through two derivatives of $B$, the trace and its transverse derivative use through four including the third derivatives of $T\log |B|$, and the two energy derivatives followed by (8) use at most five on $B$. Four derivatives of $\Psi$ give its quartic, five allow its transport along the core. After this, curvature and torsion are analytic in arclength by magnetic-time analyticity, the core current is constant and the moment primitive is analytic by its scalar equation. Thus [the periodic rigidity theorem](../../X156/rigidity.md#1-statement) is a smooth one-dimensional input. This gives the circle. One may also start directly with the assumed circle of the brief.

Use [regular continuation at $C^6$](../../M184/REVIEW.md#4-regular-continuation), which is independent of rank. In a small saturated tube with $A\ne0$, a rotational shell would give the conclusion already, with its rotation identified by the values on the core. An open zero-speed interval gives such a shell. Otherwise suppose there is no rotational shell in this tube, so $d\Psi\ne0$ on a dense set. Orient and scale to unit circle radius and field strength with $B$ directed along $K$ on the core.

For finite agreement of $K$ with $R$ use [X154 (80)–(83)](../../X154/circle.md) through two, requiring at most $C^4$ action, $C^5$ fields by [X165 singular §2](../../X165/singular.md#2-the-zero-hessian-proof-to-use). For degrees three and four use weak angular derivatives. The opposite-ray argument gives $d=|\nabla\Psi|=O(r_\perp^3)$ for distance $r_\perp$. The squeeze gives $|dA|+|dp|\le C d$, and the meridional ratios of $B$ are $O(r_\perp^3)$ now. The centered current defect $n_0$ is $O(d^2)$ by the first recurrence of [X154 flat orbit](../../X154/flat_orbit.md#conventions-and-defect), where the orbit norms through degree $i$ satisfy $a_0\le C d a_1$, $a_1\le C(d a_2+a_0)$ after absorption, and $a_2$ is bounded.

For a putative degree $j=3,4$ of $K-R$, the two right sides in (81) are $O(r_\perp^{j+2})$. Their degree $j-1$ equations first kill the azimuthal term, then the azimuthal strain row at degree $j$ kills the radial one, interpreting angular derivatives in distributions. Divergence leaves $f(\phi)(\rho-1)^j$ vertically. Rescale (82) transversely by $\epsilon$ and divide by $\epsilon^{j-1}$. One transverse derivative costs at most $\epsilon^{-1}$ on the rescaled test function, so the right side vanishes in the limit. Thus $f'=0$ in distributions. The vertical return kills the constant. All these operations use four spatial jets of the action. Also $[R,B]=[B,K-R]$ vanishes through four, using the same angular distribution argument at the last degree and tangency of $B$ on the core. These are exactly the core inputs for [the low-mode lemma](kernel.md).

## 2. The derivative ledger for the new estimates

All unlettered equations are those of [X154 (2)–(7)](../../X154/continuation.md#1-the-two-variations), [(48)–(59)](../../X154/flat_frame.md), with the [zero-Hessian coefficient check](../../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). In particular $F=|B|^2$, $H=p+F/2$, $D=B\cdot\nabla$, $T=B/b$, $b=|B|$, $N,L$ are the field normal and binormal, $X=N$, $Y=L$, $C=\nabla H=DB$, $c=|C-(TH)T|$. Put
$$
   K=qB+gN+hL,\quad q=A/F,\quad e=N+iL,\quad P=g+ih,\quad
     \lambda=e\cdot\nabla_e B,\quad k=N\cdot\nabla_L B+b\tau
$$
with $\tau$ the Frenet torsion. Contractions here are complex bilinear and norms are positive. We use $s=d+|\nabla^2\Psi|$ only for the size, unrelated to the regular label. Along one $K$ orbit both $s,d$ are comparable to their initial values by invariance of $\Psi$ and bounded flow derivatives through two, including for the inverse.

Fit a unit rotation $R_*$ by killing both real first harmonics of each of the radial and vertical components of $W=K-R_*$ in $K$ time. The four-variable implicit function theorem of [X154 cylindrical](../../X154/cylindrical.md#the-defect-and-the-reference-rotation) gives this fit by displacing and tilting the line. Freeze it before any spatial differentiation. The unknowns
$$
 U=(B\cdot R_*/A)K-R_*,\quad V=[R_*,B],\qquad
     (u,z,v,w)=(UH,U\cdot L,V\cdot N,V\cdot L)
$$
are at least $C^4$, and $C^5$ off core. The scalar $u=-R_*H$ and $v,w$ are $C^5$ even through the core. Write $\mathcal Y_j$ for the array of ordered transverse derivatives of $(u,z,v,w)$ through $j$, and $M_j=\|\mathcal Y_j\|_2$ using normalized measure over one $K$ period. Its pointwise norm is equivalent to the full ambient jet through $j$ of $U,V$ by (49), since $D$ on $u,z$ is order zero and on $v,w$ it adds a derivative only on $u$. The same argument allows rectangular Taylor polynomials in the transverse plane. We use $M_4=o(1)$ from the preceding agreement and $R_*\to R$.

Here are bounded coefficient counts, including the coefficients on undifferentiated variations, after reducing the equations **before** prolongation.

| equation | order | coefficient derivatives available | used at degree five or degree four plus one derivative |
|---|---:|---:|---:|
| (49) and both divergences | 1 | 4 | 4 |
| (4) | 2 | 3 | 3 |
| (5) | 2 | 3 | 3 |
| (6), giving (52) | 2 | 3 | 3 |
| (7), giving (53) | 3 | 2 | 2 |

For the count apply [M184 review §3](../../M184/REVIEW.md#L82) on the material derivatives and trace. Specifically $\Delta H=\operatorname{tr}((\nabla B)^2)$, $DC\in C^{5,\alpha}_{\rm loc}$ for $0<\alpha<1$ by the div–curl induction, and
$$
 G_1=\nabla DH\in C^5,\qquad
 G_2=\nabla D^2H\in C^4,\qquad \Delta G_2\in C^3 .
$$
For the last gain expand $\Delta D^2H=D^2\Delta H+D[\Delta,D]H+[\Delta,D]DH$. Here $D\Delta B=\nabla\Delta H-[\Delta,D]B\in C^4$ and $D\nabla C\in C^4$, so the scalar expression is $C^4$. The Cartesian pressure equations (4)–(6) follow by two successive material derivatives of (4) with the substitution $\nabla\Delta u=-2\nabla\operatorname{tr}(\nabla B\nabla V)$ in (6). The only second derivatives on $G_2$ there are traced. The remaining coefficient derivatives have the counts above by the product rules in the cited ledgers. Use (E1) to keep both divergences at $C^4$. In applying $D$ once more to (6) for (7), the two spatial slots on $K/A$ in $DU$ leave $C^2$, just enough. The algebraic conversions from the scalar variables to $U,V$ use $C^5$ coefficients and at most two derivatives on them, since third order occurs on $u$ alone. Eliminating longitudinal slots by (49) takes at most one derivative of its coefficients at order two and two at order three. This proves the table.

For the top trace in (E6) [orbits §3](orbits.md#3-the-fifth-trace-without-a-sixth-action-derivative) uses differentiated Cartesian identities with $B\in C^6$ and the traced coefficient $\Delta C\in C^4$. Possible unbounded fifth jets of $K$ off core occur multiplied by low variations and are absorbed in the weighted estimate. The proof never requires a uniform fifth derivative of $K$ or a sixth derivative of a variation. The separate scalar cylindrical reduction in [kernel §3](kernel.md#3-a-pressure-calculation-in-scalar-cylindrical-components) includes its original derivative count. The angular coefficient comparisons are counted in [gradient §5](gradient.md#5-coefficient-ledger). The cubic amplitude is $C^2$ off the core. Thus the new calculation costs $r=6$.

## 3. Critical selection and a nonzero variation

Use the corrected support selection of [X154 flat record](../../X154/flat_record.md), [zero Hessian §2](../../X154/zero_hessian.md#2-selection-of-critical-points) and [X165 singular §5](../../X165/singular.md#5-critical-arcs-and-the-transverse-sheet). Its fitted input is just $\Delta\Psi=A J+O(d+s^2)$ for $J=\langle(\operatorname{curl}B)\cdot B/F\rangle_K$ by (44), where the term involving $K\cdot\operatorname{curl}K$ is $O(s^2)$ by [orbits §1](orbits.md#1-period-input). The argument uses $J=O(r_\perp^2)$, the fourth-power bound on the ray and two derivatives for the support tests. It gives critical arcs approaching the core with
$$
                 DH=0,\qquad 0<d=o(s),\qquad
                                 |\nabla J|/s\longrightarrow\infty .
                                                               \tag{Z1}
$$
Magnetic time and the first spatial variation of the flow are analytic in time by [X165](../../X165/disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1), so only one label derivative is needed to obtain $C^1$ arcs with the relaxed strict estimates, regardless of critical multiplicities.

Choose an orbit with $M_4>0$ on each lifted arc. Otherwise (E0) implies that the fitted unit rotation agrees with $K$ through two derivatives along each orbit in a connected piece of the sheet. Its affine part is then fixed on the whole piece by differentiating $\nabla K$ and the affine intercept. This gives $U=V=0$ for one rotation on a sheet transverse to $B$. By the magnetic-time induction in [X165 singular §5](../../X165/singular.md#5-critical-arcs-and-the-transverse-sheet), their values vanish along the magnetic paths. Indeed $DU$ in (2) gives one more vanishing time coefficient of $U$ and hence $u$, the two tangential derivatives of $u$ give the corresponding gradient coefficients by transversality, and $DV$ in (2) then gives the next coefficient of $V$. The tangential differentiation is justified in distributions of the sheet parameters using the uniform analytic time bounds. Thus $K=R_*$ along the paths and a rotational shell results, contrary to our assumption. This argument applies to every such transverse sheet near the core.

## 4. The contradiction

Put $e=N+iL$, $\lambda=e\cdot\nabla_e B$, $\mu=(K\cdot T)/|K|^2$. Criticality is $g=K\cdot N=0$ since $cg=-q DH$ with $q=A/F$. On every sequence of critical orbits satisfying $0<d=o(s)$ and $M_4>0$, [gradient.md](gradient.md) gives (G1). Thus $|e\lambda|\le Cs$, and at $|\lambda|\ge c_0 s$ the entire gradient costs $C_{c_0}s$. By (73)–(75), which use just the first spatial derivatives of the shear and current here,
$$
                      |\nabla J|\le C(s+|\nabla\lambda|).
$$
The sequence (Z1) must have $|\lambda|=o(s)$.

We use a corrected trace. The real symmetric transverse cubic of $\Psi$ has entries $t_1,t_2,t_3,t_4$ in order $NNN,NNL,NLL,LLL$. By (74), $e\lambda=O(s)$ gives $t_1-3t_3=O(s)$, $3t_2-t_4=O(s)$. Also $YJ=0$ at our critical points, since $Y\Psi=YH=0$ there and $J$ is affine in $x=(1/F-1)/2$ along each leaf. Thus $t_2+t_4=O(s)$. These relations give
$$
          Q=A J-2\operatorname{Im}\lambda/\mu,\qquad
                                  |XQ|+|YQ|\le Cs .           \tag{Z2}
$$
In these formulas and for (73) the fitted errors through two derivatives of $W$ and through one of the centered defect are $O(s^2)$, available on every orbit by (E2). Longitudinal slots reduce by $B\Psi=0$. No derivative of a flux quotient is used.

At critical points with $0<d$ and $d+|\lambda|\le\delta s$ for sufficiently small fixed $\delta$, (73) gives a nearly scalar transverse Hessian and $|k|\gtrsim s$. Indeed the traceless part costs $O(\delta s+s^2)$ and the longitudinal Hessian slots cost $O(d)$. The transverse block of $\nabla B$ is $\mu$ times the quarter turn on this Hessian up to $O(d+s^2)$ and $b\tau=O(d+s^2)$ by the fitted comparison as after (77). Thus $Y(DH)=ck\ne0$, and $X(DH)=O(s)$. This critical surface is transverse to $B$ since $q D(DH)=-hY(DH)$ and $h\ne0$. Points with $M_4>0$ are dense there by the sheet argument of §3. Shifting time on an orbit preserves the four zero first harmonics defining its fit. Consequently (G1), (Z2) hold along sequences with $d/s\to0$ in this region by approximation.

At the initial points $P_i$ of (Z1), let $s_i,d_i$ be their sizes and $\ell_i=Q(P_i)/2$. By (44), (73) and $d_i+|\lambda_i|=o(s_i)$ the transverse Hessian is $\ell_i I+o(s_i)$, $|\ell_i|\asymp s_i$. Follow the bounded field
$$
                   X-\frac{X(DH)}{Y(DH)}Y
$$
on this surface in either time direction, while $s_i/2<s<2s_i$, $d>0$, $d+|\lambda|<\delta s$. For time at most $C_0 d_i/s_i=o(1)$, with $C_0$ fixed, $d=O(d_i)$ by the Hessian bound, and $Q=2\ell_i+o(s_i)$ by (Z2). Also $|\lambda|=o(s_i)$ throughout. For any sufficiently small fixed $\epsilon>0$, a rise from $\epsilon s_i$ to $2\epsilon s_i$ takes time bounded away from zero by the large-shear part of (G1) on that segment. The estimates apply uniformly by testing hypothetical violating sequences.

Thus the transverse Hessian remains $\ell_i I+o(s_i)$, with longitudinal slots $o(s_i)$, so $s/s_i\to1$. At a first exit even $d=0$ is impossible. The Hessian is zero at the core and has rank at most one at any other zero of the gradient, since there $\Psi$ is locally a function of a regular submersion. Ordinary continuation gives the full time in both directions. Yet $|X\Psi|=d$ and the derivative of $X\Psi$ along this field is $\ell_i+o(s_i)$ by that same Hessian estimate. For $C_0$ larger than twice an upper bound for $s_i/|\ell_i|$, one direction must reach zero slope. This contradiction gives a shell, and regular continuation finishes the theorem.

The proof uses no count chosen after observing a vanishing order. With the other reviewed ranks of [X165 singular §1](../../X165/singular.md#1-circles-at-singular-ranks) one common sufficient order for all cores is $64$. With the [regular joins of X165](../../X165/rotation.md#4-the-a0-join-using-only-bounded-radial-order) one common global order allowing arbitrary pairing zeros is $520$. These are sufficient counts, with no optimality assertion.
