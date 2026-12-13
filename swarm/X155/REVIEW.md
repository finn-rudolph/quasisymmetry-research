# X155 referee report · 13 December 2026

**ACCEPTED.** A primitive rotation on an open shell continues through every regular torus, including arbitrary zeros of the pairing. One regular torus of revolution with rotationally invariant strength already suffices. With [X154](../X154/REVIEW.md#L526), a circular magnetic axis therefore implies the full global symmetry in Question 1 in every Hessian rank. **Forcing the circle remains open.**

I reviewed the repository lane at `29da6e3`, including the [brief](BRIEF.md), [brief notes](BRIEF_NOTES.md), [pilot](brief/pilot.md), [notes](NOTES.md), [result](result.md), all four proofs and the [checks](checks.md). There is no independent-lane dictionary. I used the actual angular problem in [Question 1](../../OPEN_QUESTIONS.md#L25).

## Verdicts

Assume real smooth Euclidean data, $B\ne0$, $\operatorname{div}B=0$, $(\operatorname{curl}B)\times B=\nabla p$, nested compact embedded regular tori of a smooth first integral $s$, $p=P(s)$, and nonconstant Boozer strength of **one fixed primitive helicity on every torus** of the connected regular interval. Use one marking. Write $K$ for its primitive generator of least period $2\pi$, $B\cdot K=A(s)$ and $B\times K=w(s)\nabla s$. Orient a unit angular speed rotation $R$ as needed. For conclusions about the axis assume the solid filling around the single closed magnetic axis of the brief. The round assumes globally nonconstant pressure. No local test needs $P'\ne0$.

| Result and scope | Grade and evidence |
|---|---|
| At a regular $A=0$ leaf with all jets of $K-R$ zero, the rotational replacement costs quadratic errors in every fixed norm up to arbitrarily small exponent loss. The mean and each fixed nonzero mode are $o(\sup\lVert K-R\rVert)$ on shrinking one-sided collars with positive supremum. | **ACCEPTED** · [continuation.md, 26–131](continuation.md#L26), §§1–2 below |
| For the rotational reference with arbitrary smooth pitch and transported defect, (12)–(16) close on eight variables. A polynomial in physical azimuthal differentiation of degree at most 21 annihilates them modulo the differentiated errors. Its top coefficient factors as in (17)–(21) on $\beta\ne0$. | **ACCEPTED** · [determinant.md](determinant.md), §§2–3, [independent calculation](review/frame.py) |
| For the actual joining jets the top coefficient has flux order at most ten on a dense open set and some finite mixed derivative is nonzero at **each** point. | **ACCEPTED** · [geometry.md](geometry.md), §4. No uniform order ten at the exceptional points is claimed. |
| The summable high-mode estimate (11) and the preceding ingredients give $K=R$ on a two-sided collar from flat agreement on the torus. This includes a known side, flat zeros, accumulating zeros and zero intervals, even allowing a transported defect. | **ACCEPTED** · [continuation.md, 133–167](continuation.md#L133), §5 |
| The same rotation extends throughout the connected angular interval from any open shell of equality. Both the field and the given tori are preserved. A circular axis in the filling suffices. | **ACCEPTED** · [continuation.md, 169–171](continuation.md#L169), [result.md, 3–5](result.md#L3), §6 with Q5 and X154 |
| On a torus of revolution with $A=0$, one zero of $B\cdot R$ forces meridional lines. The zero follows from rotational strength or longitude homology $[K]=\pm[R]$ of the primitive circles. Meridional lines give the correct generator speed and every normal jet. | **ACCEPTED** · [one_leaf.md, 7–87](one_leaf.md#L7), §7 |
| A torus of revolution and rotational strength suffice also at $A\ne0$, including $w=0$. Thus a single such leaf implies the same global symmetry under the surrounding angular hypotheses. | **ACCEPTED** · [one_leaf.md, 89–100](one_leaf.md#L89), §7 |
| Pilot simple-zero continuation on the stated curved patch, defect exclusion at finite-order zeros with a known side, and linear poloidal mode uniqueness with the pressure example. | **ACCEPTED** · [pilot](brief/pilot.md), §8. The linear estimate alone is per mode. |
| Free row identities, the two single-leaf expansions and six local rational determinant controls at both caps. | **ACCEPTED, exact** for those checks · [checks.md](checks.md), reproduction below |

These results have complete evidence within the indicated scope. The structural interpretation in [result.md, 29](result.md#L29) is heuristic. Dropping strength invariance **and** the Clairaut zero in the zero-pairing case is a separate **CLAIM** of this referee, with a [proposed proof](review/revolution.md). It needs independent review and supplies no premise of any verdict above.

## Independent checks of the proofs

### 1. From the angular condition to small errors

I checked [S6, 55–83](../../rounds/R22/strategy/strategy.tex#L55) and [Q5 §1](../../rounds/R22/strategy/REVIEW.md#L24) against [X145](../X145/surface.md). The leaf forms $B^\flat$ and $\iota_B(dA_S/|\nabla s|)$ are closed by tangency of the current and solenoidality. Their normalized periods give the translations, including on rational leaves. Hence $A,w$ are smooth flux functions and $K$ preserves the volume density and commutes with $B$. Where $A=0$, independence of the coframe and freeness give $w\ne0$. Use $d\Psi=w\,ds$. In $J=-\mathcal P' K-D_0 B$, divergence gives $BD_0=0$ and contraction of $dB^\flat$ gives $\mathcal L_K B^\flat=(A'-D_0)d\Psi$. The pullback integral over one period gives zero mean for $h=D_0-A'$. This establishes the strain and transport used here even on a rational plateau.

On the join $K=R$ gives a free circle on the leaf, so a simple embedded meridian disjoint from the rotation line. A product collar of its rotated copies exists on both sides. Angular averaging there gives $\psi=\langle\Psi\rangle_R$ with the same jets as $\Psi$ by $R\Psi=-v\Psi$, $v=K-R$. Solving the cross product and pairing recovers $B$ with denominator $|K|^2$, bounded from zero. The reconstructed $B_*$ is solenoidal since $R/\rho^2=\nabla\phi$ locally and $A(\psi)$ is rotational. Its force equation holds through jets at the join. No force equation for the average away from the join is needed.

With $F=\sup|v|>0$ on the $\psi$ slab of width $\epsilon$, flatness gives $F^{1/m}=o(\epsilon)$ for any fixed $m$. A tensor grid with that mesh pointing toward the longer side of the slab bounds the derivatives through order $j<m$ by $O(F^{1-j/m})$ using the Taylor remainder of order $m$. This works at both ends. In this rotation-invariant domain the periodic primitive of $-v\Psi$ with zero azimuthal mean controls $\Psi-\psi$ with the same bounds. So do the cross product formula for $B-B_*$ and the normal contraction of the strain for $h$, taking one more derivative as needed. Each residual in (3) contains two such small quantities. Thus after any fixed number of differentiations it is $O(F^{2-\tau})$ for every fixed $\tau>0$.

For the mean, the derivative of $\operatorname{Rot}_{-t}x_t$ on the true $K$ flow is the rotated-back $v(x_t)$. Its integral vanishes. The two flows differ by $O(F)$ for one period by the Lipschitz bound on a fixed larger collar, using the source on the rotation orbit. Taylor expansion about that orbit costs $O(F^{2-\tau})$ by the small first derivative there and the bounded second derivative on the larger collar. This checks the mean argument even when the $K$ orbit leaves the thin slab.

### 2. A second derivation of the closed system and the low modes

I used the nonorthogonal frame $(P,X,D)$ directly. In the notation of the proof, its Gram matrix, volume up to sign, components of $v$ and only independent nonzero bracket are
$$
 G=\begin{pmatrix}1+\eta&0&L\\0&\ell^2&0\\L&0&\rho^2\end{pmatrix},
 \quad \ell\rho,\qquad V=(a,d/\ell,u-\omega a)^t,\qquad
 [X,P]=\ell kP+mD.
$$
Indeed $T\ell=q\ell$ follows from $\operatorname{div}(bT)=0$, giving $[\ell N,T]=\ell kT$. If $E$ has columns $[v,P],[v,X],[v,D]$ in this frame, strain is $vG-E^tG-GE$ and divergence is $v\log(\ell\rho)-\operatorname{tr}E$. Solving the first column times $b$ with source $(0,-h,0)^t$ and divergence for $(Py,Pu,Xy,Xd)$ gives (5)–(6). The squared determinant is $4b^6\rho^4/\ell^2$.

I implemented that solve and the subsequent differential consequences in [frame.py](review/frame.py) with [output](review/frame.txt). It imports no lane equations. I assigned $Pd=e$, $Xu=s+\ell Dd/\rho^2$ and applied $XP-PX-\ell kP-mD$ to $y,d,u$ to solve for $Pe,Xe,Ps$. In particular the $s_0=Xu$ and $h$ coefficients in $Pe$ are $AH,H$ with $H=\rho(g-\eta t)$. The $s_0$ coefficient in $Ps_0$ is $2\eta t$. In the differentiated rows I kept $Xs,Xh$ as independent symbols. Their coefficients in $Pw$ are $A p_u$ and $p_u+A(\partial_h(Ps)-2At\ell^2)$, in $Pr$ both zero, and in the last constraint $AH,H$. They therefore factor through $w=Xh+A Xs$ and $r=A Xh$ **as identities also at zero**. Here $w$ denotes the local state in (14). The script checks the leading and next constraint terms, the leading matrix and needed lower block, the entire first differentiated row's leading fast part, and the cancellation on the kernel.

For the low modes, before setting $A=0$ retain $U=A s_0$ independently. In $T s_0$ its coefficient is $2\omega t/b-i n I'$. At the join $m=A'I'$ and the other $Du$ coefficient is $-2A'I'$. In $Pe$ the undifferentiated $u$ term from $X(A\chi)$ cancels $T(XL)$ there. Thus, with $y,d,e$ zero, the two surviving expressions are
$$
 Pe=i n k u+\rho g(h+U),\qquad
 T s_0\ \text{right side}= i n I'(h-U-2A'u).
$$
The closed six-component system after multiplying the $Ps_0$ row by $A$ has bounded coefficients for fixed $n$. Integrating the two transverse rows from the join gives $y,d=o(M)$ if $M\ge c_0 F$ as in §3 of the proof. Rescaling arclength on a maximizing meridian gives equicontinuity after division by $M$. The limiting norm is nonzero by compactness, $Pd=e$ kills $e$, and $u,h,U$ are constant. The integral of the **unmultiplied** row divided by $M$ is zero on each meridian. Its right side has the stated limit, so $h-U=2A'u$. This never takes a limit of $s_0/M$.

The transport multiplier over a turn is $\exp(i n A\oint I'\,dl)$, whose distance from one is at least $c_n |A|$ for fixed $n\ne0$ near the join. Consequently the unscaled product $\sup|h|\sup|U|$ on that meridian is bounded by $C_n F^{3-2\tau}$ using the derivative bound on $s_0$. At $A=0$ the product is zero already. Division by $M^2$ gives $hU=0$ for $\tau<1/2$. Thus $h+U=\pm2A'u$, impossible in the first row at any $k\ne0$ unless $u=0$, by reality of the geometric coefficients. This also kills $h,U$. The argument allows arbitrary returns of the actual, unaveraged field.

### 3. Determinant and degree

The rows in (16) are differential consequences since $D$ commutes with $P$ and the coefficients. The adjugate uses just the commutative polynomial ring in $D$. All substitutions back into the errors use a finite number of derivatives. In particular no matrix inverse at an actual frequency is being assumed.

Here is a shorter check of the highest-degree product. Under $D=\lambda^2$ with the stated weights, divide each constraint row by $\lambda^5$ after scaling the columns. The first row is $(Js+Hw)+O(\lambda^{-1})$ and its derivative has no positive power. On $\beta\ne0$, split off the kernel as in (17) using the displayed $d_*,u_*$. The matrix then has blocks
$$
 \begin{pmatrix}F_b&G_b\\H_b&S_b\end{pmatrix},
 \quad F_b=\lambda M_f+O(1),\quad G_b,H_b=O(1),\quad S_b=M_s+O(\lambda^{-1}).
$$
Only a change of the last four columns is necessary. Graph them over the kernel by a formal matrix $Q=O(\lambda^{-1})$ satisfying
$$
 TQ=F_b Q+G_b-Q(H_b Q+S_b).
$$
The coefficient of $\lambda^{-j}$ determines $Q_{j+1}$ by $M_f$ since $\det M_f=-B_0\Delta\ne0$. This triangular change has determinant one and makes the upper-right block zero to arbitrary order. Derivative terms of the change are included by $TQ$. The last four entries of every scaled row now stay bounded, with constant parts given by the $M_s$ recursion. The first block starts at order at most $-1$. At rows $i=1,\ldots,7$ its coefficient at order $i-1$ is $L_f M_f^{i-1}$, since feeding in the bounded block costs order zero. Thus the maximum determinant exponent is $3+4+5+6=18$, using the last four rows on those columns. Undoing the scaling adds $40-16=24$. This gives degree 21 and exactly the claimed two factors up to sign. Higher coefficients vanish across $\beta=0$ by continuity since some finite tangential derivative of $\beta$ is nonzero near each joining point.

For the first factor the row obtained in the new calculation is (18). The two forms in $d,u$ have determinant $\Delta>0$. The restriction of $M_f^2$ to that pair has discriminant $4\beta B_0 J<0$, so any nonzero real row there and its second iterate span. The odd iterates span the other pair. Removing a common transverse power $a$ of $m,\widehat S$ therefore gives order $4a$ in this determinant.

For the other factor, (19) cancels the extra coefficient of $s$ in the derivative of $s+F_* w$. In the time $I$, differentiate the output and then use the first two rows to set $Z_0=0$, $Z_1=-\mathcal G w$. At leading transverse order $j$ the outputs of orders two and three on $(w,r)$ are $(\dot G,2G)$ and $(\ddot G,3\dot G)$ times $\xi^j$. The additional coefficients in (20) are $O(\xi)$ and can feed back into the output only with $\mathcal G$ or one of its derivatives. This also checks the $j=1$ case. The changes of observation and time are triangular with nonvanishing diagonal factors. The determinant at order $2j$ is therefore a unit times $3\dot G^2-2G\ddot G$.

### 4. Why the leading coefficient has finite order

I used [Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129) and checked [S6, 622–646](../../rounds/R22/strategy/strategy.tex#L622). The magnetic-time assertion is interior and covers the smooth problem. In particular the div–curl radius loss is paid by $a_n=(Da_{n-1})B/n$, and the skew and volume identities involve only positive lower degrees at orders $n\ge2$. This gives analyticity of the trajectories and their first variations. At the join the positive speed converts time analytically to arclength. Force balance in the $N$ direction cancels the terms $-A^2 z/\rho^2$ on both sides and gives (22). The bracket on the plane tangent angle gives $Nk=Tq+k^2+q^2$. Thus $X$ derivatives of the geometry reduce recursively to tangential derivatives and profile constants using $q=-g-t$, $[X,T]=\ell kT$. This proves tangential analyticity of each required flux jet, including the original smooth determinant at inflections. It does not require analyticity of any profile in flux.

**Shear and pitch.** If both $m,\widehat S$ vanished through order two everywhere, the positive multiplier $I'$ of $A'$ in $m$ would force $A=O(\xi^4)$. Hence $b\rho^2=C(\psi)+O(\xi^3)$ by the shear identity. Taking one transverse derivative gives, on a monotone-radius arc,
$$
 (2-\rho\partial_\rho)n_\rho=C'+\mathcal P'\rho^4/C+O(\xi^2).
$$
This gives powers $0,2,4$ only, including the free homogeneous term at power two, through first order in flux at fixed $\rho$. The other normal equation is $C\partial_\psi n_\rho=n_\rho^2-1-\rho n_\rho\partial_\rho n_\rho+O(\xi^3)$. At the join its degree-eight term is $-3a_4^2$ against a left side of degree at most four. Thus $k=-\partial_\rho n_\rho$ is a constant multiple of $\rho$ on the arc and then everywhere. This contradicts $\oint kN\,dl=0$ since $\oint\rho n_\rho\,dl$ is signed enclosed area and the zero multiple would give a line. This proves the first factor's bound of eight on a dense open set.

**Curvature ratio.** If $F_0=C_0$ is constant it is nonzero by strength variation. Assuming $F_1=C_1$ constant too gives $Ng=(C_0/\rho)(Nk-zk)+b C_1 k$ even at zeros of $k$, by clearing denominators. Computing $Ng$ independently from $[N,T]\log b$ gives $Tk-tk+2g\Pi$ at the join. Substitution gives (24), also verified in [frame.py](review/frame.py). In particular at $k=0$,
$$
 (1+(C_0/\rho)^2)Tk=2(C_0/\rho)t^2 .
$$
If $t$ vanishes there as well, uniqueness in the coupled equations for $(k,t)$ forces both zero identically. Otherwise all crossings are simple with the same sign, impossible for a periodic function with a zero. With no zeros the integral of $g=C_0 k/\rho$ cannot vanish. This rules out both constants.

The first nontrivial $G$ is $\dot F_0$ or $\dot F_1+(A')^2 F_0^2$ as in [geometry.md, 82–91](geometry.md#L82). The extra term comes from $A m/I'$. In either case a constant $G$ would force the underlying periodic meromorphic function to have constant derivative, hence no poles and no variation. Zero of $3\dot G^2-2G\ddot G$ on an arc would make $|G|^{-1/2}$ affine where finite and nonzero. The inverse square of a nonconstant affine function cannot have a positive period, even with poles allowed. Clearing denominators continues the identity around the meridian. This proves the second factor's bound of two on a dense open set. Intersecting gives order at most ten there. One nontrivial analytic function $X^a a_{21}$ on the join now suffices, since it has finite vanishing order in arclength at each zero.

**Optional sharpening by the referee · CLAIM.** The same proof gives eight on a dense open set. If the first factor needs positive transverse order generically, then $q=t$ identically on the join. Consequently $F_0=-2(T\rho)/k$ cannot be constant. A nonzero constant would give $T n_\rho=2(T\rho)^2/F_0$ with nonzero integral, while zero would force constant radius. Thus the second factor already has order zero generically. This small refinement is separate from X155's accepted bound.

### 5. Uniform high frequencies

The coefficients are real. Choose a meridional direction with nonzero radial component in which the first nonzero Taylor form of $a_{21}$ is nonzero. Compactness gives finitely many such neighborhoods and an order bound $J_0$. The real part of $(i n)^{-21}\mathcal D(i n)$ tends to $a_{21}$ in $C^{J_0}$ uniformly there. For each point choose the sign of the direction toward the longer side. The entire difference stencil of step $F^\delta$ fits in the slab by flatness and in the chosen larger neighborhood by shrinking the cover. Integrating the sign-definite derivative gives a lower bound at one node of at least $c F^{\delta J_0}$, including the case of derivative order zero. No exchange of a frequency limit with a shrinking-domain lower bound is required.

Two angular derivatives give $|n|^{-2}$ on both the error and the meridional gradient of the unknown mode. Moving back from the good node gives exactly (11). With $\delta=1/(4(J_0+1))$ and $\tau=\delta/2$ the exponents are $2-\delta(J_0+1/2)>1$ and $1+\delta/2>1$. Summation plus the finitely many fixed modes and the mean contradicts the positive supremum. Each side is independent. This is a nonlinear result for smooth fields.

### 6. The interval and the axis

At any interior endpoint of the maximal interval of equality the smooth difference vanishes to infinite order on the endpoint torus. Use §5 at $A=0$ and [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122) at $A\ne0$. In the latter proof the normalized system uses $s$ and the transported coefficient of $ds$, so a zero of $w$ causes no singularity. [Q5 §3b](../../rounds/R22/strategy/REVIEW.md#L50) covers the interior of any zero-speed interval. This argument requires no decomposition of the zero set of $A$. Tangency to each leaf and $[K,B]=0$ give the two invariances. They extend to the core by smoothness and continuity of the label.

[X154's accepted statement, items 1–3](../X154/REVIEW.md#L515) supplies exactly this open shell for a circular axis. The hypotheses and primitive normalization agree, also at zero Hessian. Conversely, the invariant core is a circle since it contains an off-axis point whose rotation orbit is already a full closed one-dimensional submanifold of that connected curve. This makes circularity equivalent to the desired conclusion in this setting. The argument uses no unproved implication from an approximate or merely formal shell.

### 7. Recovering the initial data on one leaf

A torus of revolution avoids the rotation line by the local disk description at fixed points and the interval quotient that would give a sphere. At $A=0$ the two tangent directions $B,K$ are perpendicular. The intrinsic acceleration of $B/|B|$ vanishes by force balance and $K|B|=0$. A zero of its Clairaut integral gives a complete meridian trajectory. A nonzero value on another trajectory would give a fixed sign of azimuthal speed bounded away from zero and force intersection. Rotational strength gives the zero at a regular strength point by collinearity of $R,K$. For the homology condition, the dual of the geodesic unit field is closed since its exterior derivative with that field in one slot vanishes. Its zero period along $K$ thus forces a zero on a rotation circle.

For the speed and jets I recomputed with coordinates $(x,\theta,\phi)$ carried by $X$, metric $\operatorname{diag}(\ell^2,a_*^2,\rho^2)$, $a_{*,x}=-\ell k a_*$ and $T=a_*^{-1}\partial_\theta$. The $x$ component of a vector with normal component $d$ is $d/\ell$. With $K=fR$ on the leaf, commutation gives $Tf=0$ and $b$ is independent of $\phi$. The averaged label divided by the arithmetic mean of $f$ gives $\Psi=fx+O(x^2)$ and $\nabla x=b\rho N$ there. Tangency and pairing yield $K^x=-x Df+O(x^2)$, $B^x=O(x^2)$, $\rho^2 B^\phi=x(A_1-C/f)+O(x^2)$, where $C=b a_1$. The $x$ strain slot gives $C=-h_0 f$ and transport gives $TC=0$. The $\theta,\phi$ slots at degree one reduce to
$$
 g C=k Df/\rho,\qquad b\rho^2 T u_1 + DC+(2A_1-3C/f) Df=0 .
$$
The third copy of $C/f$ comes from the source $h_0 D\Psi$. The positive integral of $1/(b\rho^2)$ gives (25). At a point $k\ne0$, $Df$ is a fixed real multiple of $C$. If that multiple is nonzero, an extremum of $f$ gives the equilibrium initial value $C=0$ of the two-scalar ODE. Thus $f$ is constant in all cases and the primitive period fixes it to one after orientation.

For $v=O(x^j)$, divergence first kills $d_j$. The tangencies and zero-mean definition of $x$ then give $\Psi-x,B^x=O(x^{j+1})$. Even with $h=O(x^{j-1})$, the tangential slots at degree $j$ are $Ta_j=0$ and $\rho^2 T u_j+D a_j=0$. Meridian integration and the zero net changes in both lifted angles relative to $R$ kill $a_j$ and leave $u_j=u_j(\phi)$ of mean zero. In this integration $K^x=O(x^{j+1})$, so the change in $x^j$ is $O(x^{2j})$ over a turn. Divergence now gives $K^x=-x^{j+1}D u_j/(j+1)+O(x^{j+2})$. Consequently the first correction to $\Psi$ is $x^{j+1}u_j/(j+1)$ and $B^x=O(x^{j+2})$.

The normal equation at degree $j$ gives $h_j=-(j+1)b a_{j+1}-j A_1 u_j$ with earlier defect coefficients zero. Hence $C=b a_{j+1}$ is meridionally constant. In the angular equation both $B^x\partial_x u$ and $h D\Psi$ are now $O(x^{2j+1})$, higher than $j+1$ also for $j=1$. The two tangential slots give the last pair in [one_leaf.md, 75–85](one_leaf.md#L75) after integration. At fixed $k\ne0$ the scalar $C$ solves a real constant-coefficient first-order homogeneous ODE. Periodicity gives $D u_j=0$ and its mean gives $u_j=0$. This proves flatness and activates §5.

At $A\ne0$, on a whole band with $d_S|B|\ne0$ the direction of $K$ is fixed by the strength. The meridional part of $[fR,B]=0$ and nonvanishing azimuthal component give $R(B\cdot R)=0$, hence $Rf=0$. Period gives $K=R$ on the band with a consistent sign. I checked [S6, 556–620](../../rounds/R22/strategy/strategy.tex#L556) for the change of initial data. If $U=O(x^j)$ then $B$ preserves this order and the normalized equations imply $\nabla(U\mathcal H),\operatorname{div}U=O(x^j)$. Their leading normal terms say that $U_j$ is tangent and annihilates $\mathcal H$. It lies in $\mathbb R K\cap B^\perp=0$. Thus the extension by zero on either side is smooth. It retains $U\perp B$, $u=U\mathcal H$ and both homogeneous normalized equations, all the weighted argument needs. On the band the nonzero tangential derivative perpendicular to $B$ implies positive magnetic curvature and a transverse binormal. A finite cover of a full circle recovers $U=0$ on a saturated patch. Divergence fixes the factor along each orbit and least periods remove it. Magnetic-time analyticity propagates along lines for $w\ne0$. On an open interval of $w=0$ the rotation of Q5 §3b agrees on an open set, hence is the same affine field. The remaining leaves follow by continuity.

### 8. Pilot

With one rotational side, the return angle in [pilot, 23–37](brief/pilot.md#L23) has the first nonzero Taylor coefficient of $A$ times a positive period. For any finite-order zero its derivative has no other nearby zero on either punctured side. Irrational returns are dense and kill the transported zero-mean defect. On the Frenet patch the normal component of $[T,K]=0$ gives the stated $\gamma/A$ factor without using this vanishing. At a simple zero the imaginary part of the transverse shear has magnitude $|A'|$ by the normal derivative of $A/(b\rho)$. With curvature everywhere positive, vanishing of the ratio derivative everywhere would force the periodic $\log b$ to be constant. On a guarded patch [X79, (7)–(10)](../X79/type/two_step.md) with $m=4$ gives the three quadratic columns in the pilot. [Q5 §5a](../../rounds/R22/strategy/REVIEW.md#L113) supplies a bounded projection through degree five. The longitudinal pair is bounded before solving for the real stream, so there is only one reciprocal $|\gamma|$ loss. Flatness beats the resulting power from Grönwall. For higher orders that particular estimate would be insufficient.

For the poloidal linear test I get (1) directly at $A\equiv0$ and (2) by commuting $X,T$, using $Nk-Tq=k^2+q^2$. Integrating $T(XW)$ bounds the constant $h$ by $\sup(|a|+|d|)$ after one integration by parts. Testing the other equation against $k$ controls the $k^2$ mean of $W$. Its oscillation and then $Td$ cost at most $C(1+n^2)$ times the same supremum. This proves uniqueness by normal transport for each $n\ne0$ from zero $a,d$ on a meridian. The enlarged system does allow $v=f(\Psi)R$. In the example $\Delta^*\Psi=10\rho^2$ gives $J=10R$, $J\times B=-10\nabla\Psi$. The two strength squares are $16\Psi$ and $4\Psi+4\Psi^2$. The field vanishes on the central circle, so it is a collar control only.

## Reproduction and provenance

All 17 lane files including programs and transcripts are tracked at `29da6e3`. I checked the cited evidence with `git ls-files`, including S6, Q5, X154's review, X79's calculation and the linked graph records. The later correction at S6 line 909 concerns a different quartic coefficient. It changes no regular continuation input. The cited results used here are in the checkout. The review and its new files are left uncommitted per the referee rules.

I ran the following from the root on copies. The elapsed times from `/usr/bin/time` include the wrapper. I removed the duplicate copies and transcripts after byte comparison.

~~~sh
set -eu
export SW_CORES=4-7 SW_MEM_GB=2 SW_THREADS=1
root=swarm/X155
dir=$root/review
for name in check_rows check_leaf check_det; do
    git show 29da6e3:$root/$name.py > "$dir/$name.py"
    swarm/sw run X155 "$dir/$name.py" > "$dir/$name.txt"
    if [ "$name" = check_det ]; then
        swarm/sw run X155 "$dir/$name.py" --extra 2 >> "$dir/$name.txt"
    fi
    cmp "$dir/$name.txt" "$root/$name.txt"
done
swarm/sw run X155 "$dir/frame.py" > "$dir/frame.txt"
swarm/sw run X155 "$dir/second.py" > "$dir/second.txt"
~~~

| Run | Seconds | Scope |
|---|---:|---|
| [check_rows.py](check_rows.py) | 3.74 | [Identical](check_rows.txt). Free coefficient identities. The temporary inverses in the code cancel, and §2 checks the original derivative symbols directly. |
| [check_leaf.py](check_leaf.py) | 1.59 | [Identical](check_leaf.txt). Base speed and symbolic $j\ge1$. The normalized denominators are independent of $x,x^j$. The proof supplies the orders of the omitted terms. |
| [check_det.py](check_det.py) | 10.12 and 22.00 | [Identical](check_det.txt) with caps $(8,20)$ and $(10,24)$ including all hashes. |
| [frame.py](review/frame.py) | 11.17 | [Passed](review/frame.txt). Independent derivation for §§2–4. |
| [second.py](review/second.py) | 1.15 | [Passed](review/second.txt). Internal algebra only for [the new referee proposal](review/revolution.md), outside the verdict. |

For the six controls I checked the orthogonal coordinate construction, commutations, exact polynomial division and exterior-product signs. The flux orders read through four allow the three earlier transverse derivatives, and the meridional precision covers the geometric recursion and seven final differentiations. The column change from coordinate states to the main states has determinant $1/a$ in the scale notation of [checks.md, 23](checks.md#L23). The remaining commutator acquires $a^{-2}$, and subsequent rows another $a^{-1}$ each modulo earlier rows. Thus the comparison power is $\sum_{j=0}^7(2+j)-1=43$. Four ordinary cases reach degree 21, the shear case gives $19,19,19,19,21$, and the local ratio case gives the zero polynomial, then degrees 19 and 21. The top coefficients and the indicated rigid-motion divisibilities reproduce exactly. The tests are evidence about these local jets. The proof of coverage is §§1–5.

During development of the referee check I initially used the wrong power of $\ell$ in a new assertion about the four-equation determinant. The divergence pivot is $1/\ell$ and the normal row uses the $X$ slot. The corrected squared determinant in §2 passes. No lane source changed. No cluster request or unfinished computation.

## Errors and overstatements

I found no substantive error in the submitted theorem or proof. Keep these scope qualifications in the merge.

* [result.md, 7](result.md#L7) and [one_leaf.md, 13–16](one_leaf.md#L13) use the homology alternative **at $A=0$**. The general single-leaf criterion assumes that the same rotations preserve the surface and its strength. In all cases angular QS already holds throughout the interval.
* [result.md, 34](result.md#L34) and [checks.md, 21–25](checks.md#L21) exhibit total polynomial degeneration at a point of a local, nonperiodic strength germ. This establishes a failure of an unconditional local coefficient test. It does not exhibit that behavior on a complete periodic equilibrium.
* [NOTES.md, 7–9](NOTES.md#L7) records an earlier tentative state and an all-orders coefficient comparison. Use the shifted $s$ in (14) and the signed-area argument in [geometry.md, 49](geometry.md#L49). Comparing degree eight at the join eliminates $a_4$ there. In the all-orders version the same comparison holds as a formal series, so $a_4$ and all its derivatives vanish and degree four then kills $a_2$. The finite-order proof only needs $a_4(\psi_0)=0$.

## Relation to the graph

The following is proposed text for the merge. The common hypotheses are those under **Verdicts** above. Items 1–3 concern a regular angular interval and item 4 the actual filling. The evidence is proved, **ACCEPTED**, except for the explicitly separate referee proposal.

1. **Smooth rotation through a purely poloidal regular torus. New.** If $A=B\cdot K=0$ on a regular leaf and the primitive $K$ agrees to infinite order along it with a fixed rotation $R$ of least period $2\pi$, then $K=R$ on a two-sided neighborhood. No restriction on the other zeros of $A$, the pressure derivative or the rational plateaus. Evidence X155 [continuation.md §§1–4](continuation.md), [determinant.md](determinant.md), [geometry.md](geometry.md), this review §§1–5 and [frame.py](review/frame.py). Inputs are [caa0259d], Q5 §§1a and 5d. The eight-variable polynomial of degree at most 21, finite mixed order at every point, low-mode periods and high-mode estimate (11) are new proof ingredients. The pilot gives a special case and an independent linear estimate. The exact controls are supporting evidence at their specified jets. This differs from the guarded homogeneous finite-type result [936d52e4].
2. **Propagation on the whole connected angular interval. New extension of Q5 §5c.** If $K=R$ on any actual open shell, then $K=R$ throughout the connected regular interval with that angular hypothesis. The same rotation preserves $B$ and every given leaf, including across locally constant pressure and through $w=0$. Evidence item 1, [continuation.md §5](continuation.md#L169), Q5 §§3b,5c–d, this review §6. An open interval of $w=0$ itself supplies such a shell by Q5 §3b. The finite pure-shell gluing result [88a3983a] has different assumptions. No finite decomposition or prior symmetry of the other shells is used here.
3. **One rotational leaf and strength. New.** In that interval one regular torus invariant, together with its scalar strength, under all rotations about a line suffices for the conclusion of item 2 about that line. At $A=0$ on a torus of revolution one point with $B\cdot R=0$ suffices, in particular if the primitive circles and rotation circles agree in homology up to sign. Evidence [one_leaf.md](one_leaf.md), items 1–2, Q5 §§3b,5c–d and this review §7. This uses transverse equations beyond [caa0259d]. It requires no area preservation hypothesis of [6628b8e7].
4. **Circular axis criterion for Question 1. New global consequence.** In the smooth Euclidean angular solid filling of Question 1, a circular magnetic axis is necessary and sufficient for axisymmetry of the field and the given tori. All Hessian ranks, globally nonconstant pressure with arbitrary local plateaus, and possible transported defects are covered. Evidence [X154 review, items 1–3](../X154/REVIEW.md#L515), item 2 and this review §6. Thus X154's zero-Hessian test $c_4=d_4=e_4=0$ in S6's conserved coordinates and its definite-label, nonzero-phase contact test $\kappa',\sigma'=O(l^6)$ at one point each give the global conclusion under their own hypotheses. This extends the applicable smooth consequences around [256043c4] and [f169f79b]. It gives no new least contact order.

No contradiction with an accepted graph fact. [5c4e1065] remains open in general. On the circular subclass $K$ is Killing and therefore preserves area wherever [6628b8e7] applies. Conversely, an open shell on which the full-profile area theorem gives a Killing generator suffices under the ambient angular hypotheses. This proves neither [5120c321] for [190c9e49] nor general near-symmetry rigidity [0b1d2410]. The pilot pressure control is an illustration, with no separate construction claim for the graph.

## What it answers

The premise was appropriate. At $A=0$ the Q5 normalization divides by a vanishing quantity and the field-line binormal can be tangent. The new proof allows the full defect instead of assuming a current profile. It answers the first-frontier question of the [brief](BRIEF.md), [Q5](../../rounds/R22/strategy/REVIEW.md#L351) and [X154](../X154/REVIEW.md#L619), in either direction. It supplies no reason for an arbitrary axis to be circular. Any counterexample in this filling must have a noncircular axis, no open interval with $w=0$ and no leaf satisfying item 3. On a proper angular subinterval continuation stops at its boundary of hypotheses. Question 2.a [3899a3d5] and the one-surface construction problem have different quantifiers.

## Tools and techniques

* Closing the differentiated defect through $Xh+A Xs$ and $A Xh$ keeps polynomial coefficients at zero pairing. A weighted leading matrix and the first nonzero differentiated constraint suffice to compute the top degree without expanding the full determinant.
* With quadratic errors in fixed smooth norms and a flat departure, a displacement of size $F^\delta$ can avoid frequency-dependent polynomial zeros. A nonzero finite mixed derivative of the leading coefficient suffices. This may transfer to other smooth continuation problems with a compact angular direction.

## Open questions and next steps

1. Can one remove the Clairaut-zero hypothesis at $A=0$ on a torus of revolution? I obtain a candidate affirmative proof in [review/revolution.md](review/revolution.md), **CLAIM**. The commuting geodesic frame makes the Clairaut integral constant. If nonzero, the first normal variation forces constant $\kappa/q$. The second variation then gives a degree-five polynomial contradiction after averaging over the two signs of a meridional derivative. [second.py](review/second.py) checks the algebra internally. A separate reader should verify the normal coordinate derivatives (a)–(f) and the last elimination before any upgrade.
2. With $A\ne0$, can a single surface of revolution in a surrounding angular region have nonrotational strength? Try the differentiated pairing and transport in the normal flow gauge of that note. The unit field need no longer be intrinsically geodesic. Keep the extra geodesic curvature term and test first at a critical strength circle.
3. For the round, prioritize circularity on noncircular candidates. In particular test moving rank-one cores, the remaining quartic at rank zero and the low-denominator angular plateaus against the real closed-axis conditions. A proof of circularity now suffices without further continuation work.

## Important

**Close the regular $A=0$ continuation question.** Combine the accepted open-shell theorem with X154 to remove the connected $A\ne0$ restriction from its global consequences for the angular filling. Keep the general pressure question open pending circularity. No accepted fact needs retraction. Keep the extra referee proposal separate until independently checked.
