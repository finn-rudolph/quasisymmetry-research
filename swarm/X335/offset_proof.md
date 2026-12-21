# Verification of the sheared-core formula

**CLAIM, internally checked.** This proves [offset.md](offset.md) for all sufficiently small positive $\delta$. It uses the common surface identities and the constant Green inverse for the fourth-order prescription. It requires no numerical choice of convergence radius. Computations at a fixed thickness are a separate matter.

## 1. Why the extra term in the field works

Fix $\rho>0$ for the cylindrical radius and $z_{\rm phys}$ for physical height. On $r\le-\delta$ put
$$
     \psi=\frac{(|x|-1)^2+z_{\rm phys}^2}{2},\qquad
     B=-\nabla\psi\times\nabla\phi+I\nabla\phi,\qquad
     I=\sqrt{1-4\psi+C(-\delta)} .                                 \tag{3}
$$
This agrees with the formula from $X_K$, since $\psi=e^2/2=s+1/8$ and $1/M=\sqrt{1-4\psi}$ on that family. The constant shift in $I^2$ leaves $I I_\psi=-2$. Since $\Delta^*\psi=2$, the field is solenoidal with $\operatorname{curl} B=2B/I$. Formula (3) extends analytically through the circular axis with nonzero speed there. The coordinate map and unit determinant are the [Kepler calculation](series_proof.md#2-a-nonvanishing-analytic-fill-with-d0) at a different radius. Without the constant shift, $X_K'=G(X_K)$ and $D(X_K)=0$.

The rotational reference retains the **auxiliary** unit winding parametrization of the meridians. Applying [shear §1](shear.md#1-interpretation-of-the-pulse) with
$$
                Y=C/b^2,\qquad Y'+2\beta Y=\sigma
$$
gives exactly the field in [offset](offset.md) and both equilibrium equations. Here all primes are physical $r$ derivatives except $\chi'$ in the recipe. For clarity the proof there uses the actual squared azimuthal momentum $I^2=b^2/M^2+C$. In the Grad–Shafranov equation its contribution beyond the unit-winding value of $I I'/b^2$ is $C'/(2b^2)=\sigma/2$. This gives the time-density change $H$ and the correction $-\sigma\overline{|n|^2}/(2\Theta)$ to $\beta$. The tangential constraint is preserved by $G+\zeta A+\sigma H$ as proved there, including before using any equilibrium equation for the meridians. No independent equation for $Y$ needs to be solved. The actual field has azimuthal advance in turns $\sqrt{1+M^2 C/b^2}$. In the whole force-free core this is
$$
                 \sqrt{1+C(-\delta)/(1-4\psi)}.
$$
Since $C(-\delta)<0$ the transform magnitude is strictly increasing with $\psi$ on the regular part of this core. The derivative persists over a pressure interval just after the entrance by smoothness. The correction $C$ vanishes from $r=-\delta/4$ onwards.

## 2. Analytic coefficients and pressure sign

Use a star for evaluation at $X_K(0)$ and write
$$
       h_*=(HD/AD)_*,\qquad
       L_*=\big((HD/AD)A(GD)-H(GD)\big)_*,\qquad Z=[G,A].
$$
The [interval log](offset_signs.txt) certifies
$$
 \begin{gathered}
  -1.19<(AD)_*<-1.18,\quad 0.096<h_*<0.097,\quad
  2.51<L_*<2.52,\quad -2.13<\zeta_*:=L_* /(AD)_*<-2.12,\\
  -6.29<(ZD)_*<-6.27,\qquad 7.11<(r_2)_*<7.12.                       \tag{4}
 \end{gathered}
$$
Here $r_2$ is the scalar in [constants (6)](constants.md#2-coefficient-of-the-square-of-the-frequency). The [script](offset_signs.py) applies the strip enclosure and mixed jets of [constants §3](constants.md#3-ball-certificate) at $e=1/2,k_0=1$, with the time-density column of [shear §2](shear.md#2-a-sign-estimate-uniform-through-the-flat-entrance). The code prints the stronger ball inclusions above and tests the needed signs. From repository root run

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/offset_signs.py

On $-1\le v\le2$ the forcing is smooth, $\sigma=O(1)$ and $\partial_r F=O(\delta^2(\chi+\chi'))$. The divisor $AD$ stays away from zero. The [angular estimates](series_proof.md#3-analytic-angular-estimates) apply to all terms since the new column $H$ uses only means, products and a primitive of first-order quantities. The integral contraction of [series §4](series_proof.md#4-prescribing-a-cubic-zero-with-a-pressure-pulse) with prefactor $\delta$ proves holomorphy in a disk about zero and the coefficient recursion in (1). All equalities are smooth up to the endpoints. Flatness of $\chi$ at $-1$ gives matching jets with the core, including the constant $C$ and the two profiles. The scalar prescription sets $D(X_0)=F$ by differentiation, since they agree at the entrance. The reference differs by $O(\delta)$ from the Kepler map, with one angular derivative. The profiles satisfy $b=1+O(\delta)$, $p=1+O(\delta)$, $C=O(\delta)$. Hence the roots and reciprocals are regular. For $v\ge-1/4$ the reference and profiles are analytic also in a fixed complex neighbourhood in $v$, on a smaller angular strip. This follows by the same contraction on segments starting where $\chi=1$, extending the polynomial forcing. Only the extension from the right is intended at $-1/4$.

We justify the pressure sign even through the flat entrance. Write $\Delta X=X_0(r)-X_K(r)$. Then
$$
 \begin{split}
 \Delta X&=\delta\chi(v)(H-h_* A)_*+O(\delta^2\chi(v)),\\
 (AD)\zeta&=-\chi'(v)(HD)_*+\delta\chi(v)L_*
                  +O(\delta\chi'(v)+\delta^2\chi(v)) .               \tag{5}
 \end{split}
$$
Indeed subtract the Kepler velocity from (1). At $\Delta X=0$ the difference is
$\chi'(H-(HD/AD)A)(X_K(r))+(\partial_r F)A/(AD)$ there. Integrating gives the first line at that input. On the norm with weight $\chi(v)$ the difference from inserting $\Delta X$ in the right side is bounded by $C|\delta|$ times the weighted norm of $\Delta X$, since $\chi$ is nondecreasing. This is precisely the weighted contraction calculation in [shear §2](shear.md#2-a-sign-estimate-uniform-through-the-flat-entrance), now with no second derivative of $\chi$ in the velocity. This proves the first line, also with any fixed finite number of angular derivatives in smaller strips. Since $GD(X_K)=0$, the first variation gives $GD(X_0)=-\delta\chi L_*+O(\delta^2\chi)$, proving the second line. Thus pressure decreases strictly on the entire active interval. On the exterior
$$
       \zeta(\delta v)=\delta\,Z_0(v,\delta),\qquad
                   Z_0(v,\delta)=\zeta_*+O(\delta) .                 \tag{6}
$$
The estimates on $0\le v\le1$ hold in a fixed larger complex neighbourhood by the analytic continuation just described.


## 3. Exterior, convergence and non-QS

Here we give the precise changes to [the quartic proof](quartic_proof.md). In that calculation set $c=16,\ m=4,\ A_b=96$. In place of $\zeta=\delta^3 Z_0,\ F=c\delta^5 v^4$ on the exterior, use (6) and $F=c\delta^3 v^4$. Keep $s=\delta v+\delta^3u$ and change the embedding by
$$
                 y=\delta^3\zeta A\,u+\delta^5 z .
$$
Thus the volume equations [(V)](volume.md) at fixed volume coordinate $r$ are exactly $u_v=h,\ z_v=\Phi,\ \Psi=0$. The determinant in $r,t,\alpha$ is one. The bracket transport in that proof applies since the initial surface is constrained.

For specificity take $L_0=d_X(G+\zeta A)$ on $X_0$ with $\zeta$ held fixed and $C_{\rm vol}$ as in [quartic §2](quartic_proof.md#2-two-cancellations). The exact linear terms of (2) are now
$$
 \begin{split}
 \Phi_{\rm lin}&=\delta L_0 z+\delta^{-1} C_{\rm vol}u,\\
 \Psi_{\rm lin}&=(dD+\zeta dQ)z-16(4v^3u+v^4h)
                                         +16\delta^2 v^4 Z_0 Q u .
 \end{split}
$$
This follows by the same two identities. The differentiated coefficient $\zeta'$ in $P_v$ cancels the velocity shift from evaluating $\zeta$ at $s$, and $AD-GQ=DQ$ cancels the scalar shift to one extra order. Thus $\mathcal L=dD_*$ and $\mathcal C$ is exactly (5) there at our new seed and $\zeta_*$. The simultaneous angle reversal and horizontal half-turn still hold. All other terms are analytic and $O(\delta)$ after division. Indeed in the velocity bracket the outside factor is $\delta$, each shift of the profile argument $v$ and each $h$ costs $\delta^2$, $\zeta$ costs $\delta$, and the embedding and shift multiplier of $\gamma$ each cost $\delta^4$. In the scalar bracket use the exact form (6) there. The term $F(s)$ costs $\delta^3$ before shifts. The first shift in $Q_0(s)$ costs $\delta^3$ since $\partial_v Q_0=O(\delta)$, so an extra factor of $\delta^2 h$ or a further profile shift costs at least $\delta^6$ with the outside $\zeta$. The last mean vanishes at the reference and the first perturbation of $\gamma$ costs at least $\delta^3$. These estimates also show that a monomial of degree $l\ge2$ in the inputs costs at least $\delta^{l-1}$ after division, hence only modes $|k|\le4(j+1)$ occur at order $j$ in the rotating frame.

The rates obey
$$
           (\mathcal L\mathcal C)_k=-\zeta_*(ZD+r_2 k^2)_*.
$$
This is (8) of [the quartic proof](quartic_proof.md), using $C_{\rm vol}/\delta$ at zero instead of $C_{\rm vol}/\delta^3$. The interval bounds (4) give exactly the sign and separation hypotheses there, with the zero harmonic imaginary and all nonzero harmonic rates real. In particular $\lambda_4^2$ is between 14 and 15. Sections 3–5 of that proof now apply verbatim through the estimate (15). To summarize, subtracting the constant linear terms gives $O(\delta)$ sources in the same angular norms, including their first differences, because the column change costs one angular derivative and the scalar row at the reference just $O(1+|k|)$ after the time average. The inverse uses a two-dimensional constant matrix for each harmonic and a radial integral to recover $z$. Its bound is independent of $\delta$. This proves holomorphy in a disk about zero, the coefficient extraction and smooth flatness. The positive projection of the selected harmonic obeys the uniform lower bound (15) there, which dominates every fixed inverse power times the quadratic weight. Thus even exponentially small terms are controlled relatively.

On a true leaf $s$ putting $v=s/\delta$, formula (16) there reads
$$
      X_{\rm leaf}=X_0(s)-\delta^3 G(X_0(s)) u(v,\alpha)
               +\delta^5 z(v,t,\alpha)+O(\delta^5 v^{-q}W_0^2).
$$
The order change is harmless since the linear $z$ contribution divided by $\delta^3 v^{-3}a_+$ is $O(\delta^2)$, with $a_+$ the positive coefficient at frequency four. The derivative along $G$ at the seed of the time average of $|X_t|^4$ is $4/(1-e^2)^{3/2}>0$, and $|X_t|$ differs at $0,\pi$. Hence the fourth harmonic of the average of $|B|^4$ is nonzero on **every** exterior leaf while strength is nonconstant along each line. These properties exclude all Boozer helicities by [the waveform criterion](quartic_proof.md#5-a-nonzero-harmonic-even-at-exponentially-small-scales).


## 4. A filled torus and no continuous symmetry

The meridional map in the Kepler part traces
$$
      (|x|-1,z_{\rm phys})=(e\cos\theta,-e\sin\theta).
$$
This is a filled disk in these two coordinates, with $\rho>0$ and positive Jacobian for $(\rho,z_{\rm phys})\mapsto(|x|-1,z_{\rm phys})$. The toroidal angle at fixed $r,\theta$ is an additive translate of $\alpha$. Thus off the circular axis this is a regular family of nested tori. Both field projections are nonvanishing there because $\nabla\psi\ne0$ and $I>0$.

For the collar $-\delta\le r\le\delta$, all embeddings at fixed $r$ are $O(\delta)$ close in angular $C^1$ to $X_K(0)$ by §§2–3. One should allow order-one changes of the **tangential** radial velocity in the transition. Use a fixed tubular neighbourhood of $X_K(0)$ with signed normal distance increasing outwards. The footpoint projection from each parametrized surface, followed by the inverse of $X_K(0)$, is close to the identity in $C^1$, hence a degree-one diffeomorphism. The surfaces are therefore normal graphs. At fixed footpoint the derivative of graph height in $r$ is strictly positive. In fact changing angular coordinates with $r$ adds only a tangent to $X_r$, and $X_r\cdot(X_t\times X_\alpha)=1$. The cross product points outwards at the Kepler surface and keeps positive dot product with its tubular normal throughout the collar. Thus the collar embeds and extends the Kepler solid without crossings. The transform correction changes the field by $O(\delta)$ in that collar, so both nonzero projections persist by compactness.

Finally $s_r=1+\delta^2 h>1/2$ on the exterior, $s$ is independent of $t$, and its value at $r=\delta$ exceeds $9\delta/10$ uniformly for small $\delta$. Hence the indicated true leaves foliate the extended solid off its axis. They match all jets at the join and the field is tangent to them. The rotational leaves are QA, since the axial rotation preserves both Boozer forms on each leaf. This uses the field and the label, and does not require irrational transform.

Suppose a Euclidean Killing field $R$ commutes locally with $B$ throughout the solid. It preserves $\operatorname{curl} B$, hence the multiplier $2/I$ on the open Kepler part. By (3) this gives $R\psi=0$ there. Its flow therefore preserves the entire axis circle, forcing $R$ to be an infinitesimal rotation about the vertical axis or zero. Force balance gives $d(Rp)=0$ throughout, hence $Rp=0$ by the inner part. Strict pressure decrease then forces $R$ to preserve every exterior torus. A nonzero $R$ would make these tori QA, contrary to §3. This rules out even a field-only infinitesimal Euclidean symmetry.

