# Rotation from momentum constant on a single angular torus

**CLAIM. Theorem N.** Let $R$ be a rotation preserving total pressure $Q=p+|B|^2/2$ on any open subset of the connected analytic filling of [the brief](BRIEF.md). Let $S$ be a nonconstant angular QS torus. If any one of the following holds, $[R,B]=0$ throughout the connected solid.

* Some magnetic line is nonclosed.
* $S$ is resonant.
* $L=B\cdot R$ is constant on $S$.

There are **no restrictions on transform**, shear, pressure or current in this statement. In particular with one nonclosed trajectory the conclusion is unconditional under the scalar symmetry. In an all-closed filling, momentum need only be constant on the selection, with no hypothesis on its normal derivative. The rotation preserves each selected angular QS torus by [E §§1, 5](lines.md), and the supplied filling if some line is nonclosed by [A §6](rotation.md) or pressure is nonconstant by E. In the linewise constant-strength alternative the rotation has the same axis as the azimuthal field since it preserves $Q$. No general preservation of freely chosen other tori in a constant-pressure closed filling is asserted.

For the pair question this leaves under the scalar symmetry only two **transverse, all-closed** selections with momentum varying on **both**. The hypothesis on $Q$ is independent of these dynamical and trace hypotheses. There is no derivation here of that scalar symmetry from the two selections.

## 1. Previously treated cases and replacements for density

In the first case [Theorem M](active-fold.md) and [Proposition 12](meridian.md) suffice. In fact $L$ is automatically a flux function by the dense set of irrational tori, and the zero-momentum case is Proposition 12. For all lines closed, [Theorem K](closed-resonance.md) settles resonance and Proposition 12 settles zero momentum. Thus suppose all lines close and the selection is transverse with constant nonzero momentum $\ell$, normalized to one. Write $D=[R,B]$ and suppose it does not vanish identically.

We will use the argument of [Proposition 3](rational-rotation.md) with two replacements.

1. For a collapsed phase circle use [Lemma 2 §4](point-fold.md), allowing the coefficient $L_1$ in $dL=L_1 ds$ to vary with the orbit.
2. When [A §2](rotation.md) gives extra symmetries of $Q$, these too suffice in the closed case. If $Q$ depends only on $r$ or only on $z$, at least one Cartesian component of acceleration is zero so the velocity component vanishes by boundedness. This is impossible for a transverse angular torus by [X169 turning](../X169/turning.md). If $Q$ is spherically symmetric locally, its infinitesimal rotations about the center preserve it globally. The magnetic curves are then planar through that center by conservation of the full angular momentum vector. A line with zero full angular momentum would be straight and is impossible. The trajectories on the selected torus are congruent after alignment in magnetic time. Indeed at regular strength times the common $Q$ forces the distance from the center to be constant along the phase circle, since $dQ$ there is a nonzero radial covector. Continuity gives the same at all times. Speed and radial velocity determine the magnitude of the angular momentum vector. In each orbit plane the radius history and this magnitude determine the curve up to an orthogonal motion about the center. [Theorem D](planar.md) therefore gives a rotation preserving the field and the torus. It has axis through the same center since it preserves the nonconstant $Q$. The conserved angular momentum vectors on $S$ cannot all be parallel to this rotation axis, since the torus would be planar. Thus they include a nontrivial latitude circle around its direction. Their dot product with the direction of $R$ is constant, forcing that direction parallel to the axis of the symmetry just found. Hence $D=0$, a contradiction.

With these replacements Proposition 3 §1 gives an orbit with $D=0$, and any tangency with $D\ne0$ is simple in time and at a critical time. Indeed its local fold argument only requires $L$ constant on $S$; the normality at a tangency uses closedness of the covector on $S$. We have on this torus
$$
       dL=L_1 ds,\quad J=c B-h_*p'Y,\quad
       D=L_1\nabla s+c B\times R-h_*p'Y\times R ,                  \tag{1}
$$
where $c,L_1$ are constant on each orbit, by commutation and invariance. Use the other notation of [Proposition 11 §1](active-regular.md). If $D=0$ on $S$ and $R$ is tangent throughout, the trace is rotational and both velocity components are nonzero. A, Lemma 1 gives the conclusion. In particular if $p'\ne0$ any zero of $D$ has $Rs=0$ by pairing (1) with $B$. The same implication holds if $p'=0$ and $c\ne0$ by pairing with $Y$.

## 2. A reversal when $p'\ne0$ or $c$ is nowhere zero

In either case just indicated any orbit with $D=0$ has $Y=\beta R$ there with constant $\beta\ne0$. Indeed $R$ is tangent and annihilates $Q$, so use the regular strength times and then continuity. The orbit has everywhere positive meridional speed by immersion.

When $p$ is nonconstant in the solid, $S$ is analytic as in J §1. When $p$ is constant, $S$ need not be analytic a priori. We supply the stop-isolation argument also in that case. Near an orbit with $D=0$ use [L (2)](stationary.md), choosing a regular time with nonzero meridional tangential velocity along the $Q$-contour as in L §2. The stopped parameter $\alpha(y)$ has derivative zero exactly where $D=0$. Even without analyticity of $\alpha(y)$, the analytic Newton launch gives an analytic family in the two free variables $y,\alpha$, with azimuth $\beta y+\Psi(\alpha)$ at launch and velocity determined analytically in the rotating frame. Equality of this velocity with the analytic physical $B$ imposes analytic equations in $(y,\alpha)$ on that graph. At least one such equation is nontrivial near the point. Otherwise the Newton launches match $B$ over an open set by time evolution and the nonsingular $(t,y,\alpha)$ parametrization at launch, giving $D=0$ there by rotation.

If zeros of $\alpha_y$ accumulate at this point, then $\alpha-\alpha_0$ is flat there by repeated Rolle's theorem. Divide the nontrivial analytic equation by the largest power of $\alpha-\alpha_0$ as an independent coordinate factor. Its restriction to the constant graph $\alpha=\alpha_0$ now has finite order in $y$. Flatness precludes zeros of the divided equation on the actual graph at any other sufficiently close point. Thus $\alpha$ is constant on a neighborhood. This proves that either the exceptional orbits are finite or they fill the whole torus, since a boundary of an open family of them would be an accumulation point. The latter case has already been excluded.

Use a common regular time $t_0$ for the remaining finitely many stops as in L §2. Form equations (1) of Proposition 11 with $j=h_* L_1+\Gamma/F$, $\Gamma=h_*p'$, and $w=(c+h_* L_1\beta)/k$. The limit of $D/k$ at an exceptional orbit is nonzero at $t_0$ by pairing with $B$ if $p'\ne0$ or with $Y$ if $c\ne0$. The finite limit of $w$ follows from the volume equation as before. Thus all zeros of $U$ are again simple and common over the regularized parameter circle, if any occur.

Some stop must be a reversal. Otherwise remove the stops by meridional arclength at $t_0$ as in L §2. A zero of the regularized determinant would give the closed-fold comparison there, using the replacements in §1 above. Without any zero we would have an immersion of a compact torus in the meridional plane. Indeed take $t$ modulo a full return period and the regularized circle parameter, so both meridional position and velocity return. This is impossible.

## 3. Comparing two passes with variable normal derivative

Near the reversal take the two passes, continue to use $G,C,S_*,U$ of Proposition 11, and put $j_i=h_* L_{1,i}+\Gamma/F$. Equations (1) of [active-fold.md](active-fold.md) remain true in the form
$$
   jG+b C+e S_*=0,\qquad
   \dot U/F=(\beta j+\lambda_0)C+\lambda_1 S_*,
$$
where $\Delta k=k_1-k_2$ and
$$
\begin{aligned}
   j&=(k_1j_1-k_2j_2)/\Delta k=j_0+\Gamma/F,\\
   b&=(\beta(j_1-j_2)+k_1 w_1-k_2 w_2)/\Delta k,\qquad
   e=\beta(w_1-w_2)/\Delta k,\\
   \lambda_0&=\beta(j_i-j)+k_i(w_i-b),\qquad \lambda_1=\beta w_i-k_i e .
\end{aligned}
$$
The only difference in the coefficients is from $L_{1,i}$, and all coefficients other than $j$ are still independent of time. These formulas follow by subtracting the two volume equations and then eliminating $G$.

If $\Gamma\ne0$ and there is a critical-time fold, apply §§2–7 of active-fold.md. Section 7 deals with the last cancellation without any limit for $b$ or any sign restriction at another fold. To check the required nonzero $m=C/S_*$ at a fold, we work on a small interval away from the stop, where $S_*>0$ since this holds on the whole exceptional orbit. If $W=0$ along a whole arc of that fold, [Lemma 2 §4](point-fold.md) rules out the collapsed arc with $D\ne0$. Thus use a smaller arc where $W\ne0$ and normalize $m$ to one as in M. The result $Q=Q(r)$ is impossible by §1.

If $\Gamma\ne0$ and there is no such fold, [Proposition 11 §3](active-regular.md) simplifies. Its flat metric proof of (4) gives $e=\Gamma G(t_*)\ne0$. In the variational return formula replace $j$ by $j_i$ on pass $i$. The shear $\sigma_1$ is zero because all lines close. Subtraction gives
$$
     \left[\int_0^T
       \begin{pmatrix}G&C\\C&S_*\end{pmatrix}^{-1} dt\right]
                      \binom{-(w_1-w_2)}{j_1-j_2}=0 .
$$
The vector is constant in time and the matrix positive definite, so $w_1=w_2$, a contradiction.

If $\Gamma=0$ and $c$ is nowhere zero, apply the full turn argument of L §1 on a regular orbit, since the shear is zero. It gives simple zeros of $U$ of both crossing directions, by pairing $D^\flat$ with the transported $Y$. At the reversal $h_* L_1=-c/\beta\ne0$, so $j\ne0$ nearby by the opposite signs of the $k_i$. The two directions require two distinct real roots of $jm^2+b m+e=0$ by the volume equation. Neither realized root can vanish throughout an interval, by the collapsed-arc argument just used. Use a smaller interval so both are nonzero at the two fixed times. The construction of L §3 now applies verbatim because $j$ is constant **in time**. It again gives the impossible radial $Q$. This finishes the cases of §2.

## 4. A zero of $c$ when $p'=0$ on $S$

If $p$ is constant throughout, [Proposition 4](zero-current.md) suffices. Otherwise $S$ is analytic. The full turn estimate of L §1 precludes a nonzero $D$ on any orbit where $c$ is nonzero and sufficiently small. Hence if $c$ has both zero and nonzero values there is an open band of $D=0$ and $Rs=0$, giving both identities on the whole analytic $S$ and the contradiction in §1. Thus $c$ vanishes identically. By Proposition 4 §1 we have $D=0$ on $S$. Suppose $R$ is transverse somewhere there.

Use [L §4](stationary.md) including the sign change of $Rs$, opposite passes, and the local rotational extension $B_0$. This proof only needs $D=J=0$ on $S$. For $m\ge2$ the order of $p-p_S$ at this selection, we show that the coefficients below degree $m$ of $B-B_0$ in $s-s_0$ vanish on the transverse patch. At any first comparison degree $a\le m$, writing $B-B_0=(s-s_0)^a V+\cdots$, we have
$$
      V\in TS,\qquad
      \nabla_B V=-(\nabla B_0)V,\qquad B\cdot V=-p_a
$$
as in L §5, with $p_a=0$ below degree $m$. In particular $V^\flat$ is a transported covector since $\nabla B_0$ is symmetric.

We record the return argument. For the unperturbed field $B_0$ the time-$T$ map is identity locally along the orbit, using a local parametrization by $t,\alpha,\zeta$ as in Proposition 11 with $U$ constant nonzero. The fields are compared along this chart for the period, without requiring global injectivity. The nearby actual period is a smooth function $T(s)$ by the period and action identity in [G §1](commuting.md). At degree $a$ the actual time-$T$ displacement divided by the $a$-th power of the initial label difference is
$$
                  \int_0^T (d\Phi^0_t)^{-1} V(t)\,dt,              \tag{2}
$$
where $\Phi^0$ is the $B_0$ flow. This follows by variation of constants since the actual label is conserved, the two trajectories from the same point differ by order $a$, and the unperturbed derivative returns to identity. The displacement is parallel to $B$ at this order, since time $T(s)$ gives exact return and a local flow box first gives $T-T(s)=O((s-s_0)^a)$. For $a<m$ pair (2) with the initial $V^\flat$. Transport gives $\int_0^T |V|^2dt=0$. This proves the claimed vanishing by induction.

At degree $m$ the two passes give $V_1,V_2$ on the same rotated orbit with the same $B_0$ chart, identified by rotation. Their difference pairs to zero with $B$. Subtract (2) and use the same positivity argument for that difference. Thus $V_1=V_2$. This vector is tangent to both passes, hence parallel to $B$, since the two transverse tangent directions are $\beta K+k_i W$ with $k_1\ne k_2$ and $K,W$ independent. It must equal $-p_m B/F$. Its pairing with $R$ is constant on the orbit by transport, as $R$ is a variational vector for $B_0$. But $-p_m\ell/F$ is nonconstant. This contradiction proves the result.
