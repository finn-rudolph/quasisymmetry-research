# A single trace determines a closed-line force-free field

**CLAIM. Theorem Q.** Let two nonvanishing analytic Euclidean MHD fields have a common embedded smooth regular torus $S$. For each field require a smooth collar of regular magnetic tori with pressure constant on each of its own tori and with **all lines closed**. No matching of any other tori, labels, shear derivatives, currents or line parametrizations is assumed.

1. If pressure is constant on each collar, the **strength as a function of the physical point of $S$ and the oriented primitive orbit class** determine the entire field. In other words, agreement of those data implies agreement on the common connected analytic domain containing $S$. Unoriented class allows a global sign. A common constant rescaling of the prescribed strength rescales the field.
2. At arbitrary pressure, the same uniqueness holds if the fields have the same spatial pressure up to an additive constant in a neighborhood, or if both have constant primitive magnetic period on their collars. In general there is a positive, explicitly computable orbitwise obstruction to any first differing jet, given in §3.
3. In particular every ambient isometry preserving $S$, the strength on it, and the oriented line class preserves a closed-line force-free field wherever the germs continue together. This includes reflections with field reversal for the reversed class. A continuous rotation preserving $S$ and this scalar trace commutes with the analytic field throughout its connected domain. For a transverse QA torus of revolution with all lines closed the scalar symmetry required here is automatic, by [X170 transverse](../X170/transverse.md). The same holds for any resonant angular torus of revolution by [X170 revolution](../X170/revolution.md).

These are one-torus statements. They do not assume any scalar symmetry away from $S$, an angular trace, or planarity of individual lines. In the filling the closed-line requirement holds as soon as the lines close on any open set, by [M180 Lemma 3.2](../M180/proof.md). This extends the trace-determination property used in vacuum in the [brief](BRIEF.md) to closed-line force-free fields with arbitrary analytic current factor. A local rotational conclusion gives preservation of every selected angular torus by [E §§1, 5](lines.md). It need not preserve all other freely chosen labels.

## 1. Recovering the tangent field

The magnetic one-forms $\alpha=B^\flat,\ \tilde\alpha=\tilde B^\flat$ are closed when restricted to $S$, since both currents are tangent. On a $B$ orbit with its positive orientation, $\int\alpha\ge\int\tilde\alpha$ by the pointwise equal norms. The reverse inequality on a $\tilde B$ orbit has the same two integrals by homology. Equality on every $B$ orbit gives $B=\tilde B$ everywhere on $S$. This argument works also at nonconstant pressure. Reversing the second field or rescaling it by a constant is harmless after changing its pressure by the square of the scale.

The primitive periods $T,\tilde T$ of both fields in ordinary magnetic time are smooth, locally analytic first integrals on the collars by [finite §1](finite.md). They agree on $S$. Subtract constants so $p=\tilde p$ there. Closedness of all nearby lines is used from this point on.

## 2. Tangent leading coefficient and a transported covector

Use a regular defining coordinate $x$ for the tori of $B$ with $S=\{x=0\}$. In particular $Bx=0$. If the fields differ, there is a least finite order
$$
                      B-\tilde B=x^k C+O(x^{k+1}),\qquad k\ge1 ,
$$
since flatness on $S$ in smooth coordinates implies flatness in Cartesian coordinates and analytic equality. Divergence makes $C$ tangent to $S$. With $Q=p+|B|^2/2$ and the corresponding $\tilde Q$ we have
$$
 \nabla(Q-\tilde Q)=x^k(\nabla_B C+\nabla_C B)+O(x^{k+1}).
$$
Indeed expand using the $B$ derivative on the difference, which avoids differentiating the power of $x$. The potentials agree on $S$, so $Q-\tilde Q=O(x^{k+1})$ and the tangential projection of the vector in parentheses vanishes on $S$. Consequently
$$
  p-\tilde p=-x^k I+O(x^{k+1}),\qquad I=B\cdot C,\qquad
                  \mathcal L_B\eta=0,\quad \eta=C^\flat|_{TS}.       \tag{1}
$$
In the last identity the term $\langle C,\nabla_{(\cdot)}B\rangle$ on the surface equals $\langle\nabla_C B,\cdot\rangle$ by closedness of $\alpha|_S$. In particular $I$ is constant along each orbit. Transport is intrinsic to $S$ and does not require $C^\flat$ to be transported on transverse vectors.

## 3. A positive return identity

Fix a point of $S$ and its period $T_0$. Write $\Phi$ for the physical flow of $B$, and let $P_t=d\Phi_t|_{TS}$ based at this point. Along this orbit one has
$$
 \begin{split}
     T-\tilde T&=x^k H_0+O(x^{k+1}),\\
       \int_0^{T_0} P_t^{-1} C(\Phi_t)\,dt&=-H_0 B,\qquad
       \int_0^{T_0}|C|^2\,dt=-I H_0 .                              \tag{2}
 \end{split}
$$
Here $H_0$ is the period difference coefficient on $S$, and the right-hand vector is at the initial point. To prove this, vary the initial point normally with coordinate $x$ and compare the two trajectories from that same point until time $T$ of the first field. Their difference stays $O(x^k)$ on a fixed time interval by smooth dependence and variation of constants, since $x$ along the first trajectory is unchanged. The coefficient of their difference at return is
$$
                   P_{T_0}\int_0^{T_0}P_t^{-1} C(\Phi_t)\,dt .
$$
For example expand the second velocity about the first trajectory. Its derivative converges to $\nabla\tilde B$ there, which agrees with $\nabla B$ on tangent variations. The leading inhomogeneous term $C$ is tangent and the variational transport preserves tangency, justifying use of $P_t$ even at $k=1$. The varying upper limit tends to $T_0$ and has no additional effect after division by $x^k$. The first trajectory returns exactly. By a local flow box for the second field the period difference must be $O(x^k)$, and the return difference coefficient is $-H_0 B$. Now $P_{T_0}B=B$, even if the full derivative of return is not identity. Apply $P_{T_0}^{-1}$, then the initial $\eta$ and use (1). This proves (2).

An orbit with $C$ nonzero therefore has $I\ne0$ and $H_0\ne0$. Already this proves parts 1 and 2, including the case of spatially identical pressures with arbitrary radial derivatives. The same proof gives flatness in the smooth category.

For more detail, at the initial point define the positive definite bilinear form on intrinsic covectors by
$$
 \mathcal H(\xi,\zeta)=
        \int_0^{T_0}\big\langle P_t^{-T}\xi,P_t^{-T}\zeta\big\rangle_{S}^{*}\,dt,
 \qquad
       \Theta=\min_{\xi(B)=1}\mathcal H(\xi,\xi) .                   \tag{3}
$$
The pairing inside is the inverse induced metric at the moving point. On every orbit with $C\ne0$,
$$
          \frac{[x^k](T-\tilde T)}{[x^k](p-\tilde p)}
                       =\Theta\ \ge\ \int_0^{T_0}\frac{dt}{F},
                    \qquad F=|B|^2.                                \tag{4}
$$
In fact the integral equation in (2) paired with any $\zeta$ gives $\mathcal H(\eta,\zeta)=-H_0\zeta(B)$. Thus $\eta/I$ is the unique minimizer, and the lower bound follows pointwise by Cauchy–Schwarz. Also $\Theta$ is constant along the orbit in this case, since $I$ is constant and $H_0$ is constant by (2). In the force-free case $T$ need not be constant on $S$ and no such constancy of $\Theta$ is needed.

## 4. A period derivative for any symmetry of the scalar trace

Let the second field be obtained by an ambient isometry preserving $S$, the strength there and the orbit class, undoing the field sign for a reversed class. This proves part 3 at constant pressure. At nonconstant pressure the primitive period and the pressure are both flux functions for the original label $x$, by [G §1](commuting.md). On a regular collar write these as $T(x),p(x)$, and write $\tilde x$ for the same label after the isometry (pull back both field and functions). Then $\tilde x/x$ has a smooth **positive** limit along $S$ since the bounded side is preserved. If the second field differs, we claim that
$$
             \lim_{x\to0}\frac{T'(x)}{p'(x)}=\Theta                 \tag{5}
$$
on an open set of orbits of $S$. Here primes are scalar label derivatives.

Indeed $p(x)-p(0)$ has some finite order $m\ge1$ by spatial analyticity and nonconstancy. At a point with $C\ne0$, $p(x)-p(\tilde x)$ has order exactly $k$ by (1). Dividing this difference by $x-\tilde x$ gives order $m-1$ with nonzero coefficient, by the positive limit of $\tilde x/x$ and the finite geometric sum. Thus $x-\tilde x$ has finite order $k-m+1$. The identical comparison in (2) gives the same order $m$ for $T(x)-T(0)$ (a flat difference would also be impossible). The ratio in (4) therefore equals the limit in (5), even when pressure is stationary. This argument also applies if the isometry takes one patch of the collar into another as long as it preserves the full $S$ and its indicated data.

Since $T$ is constant on $S$, $P_{T_0}$ here is identity on tangent vectors. Thus $\Theta$ is an orbit function and is analytic if $S$ is analytic, by (3). The latter holds automatically for nonconstant analytic pressure, as in [J §1](resonance-rotation.md). By analytic continuation (5) holds on all of $S$. In particular **any** of the following suffices for the isometry to extend to the field, with reversal when appropriate.

* The orders of variation of $p$ and $T$ differ, including $T$ constant.
* The limiting slope is below the lower bound in (4) on any orbit.
* $\Theta$ varies between orbits, or it is constant and differs from the slope.

At a transverse angular torus where $B\cdot Y=A_*$ in the phase parametrization of A §4, the minimization (3) is explicit since $B,Y$ are transported in magnetic time. For $G=Y^2$ put $M=FG-A_*^2>0$. Then
$$
       \Theta=\int_0^{T_0}\frac{G}{M}\,dt-
               \frac{(\int_0^{T_0} A_*/M\,dt)^2}{\int_0^{T_0} F/M\,dt}.
                                                                    \tag{6}
$$
This is obtained by minimizing the integral of $(G-2A_* z+F z^2)/M$ over constant $z$. The lower bound in (4) is strict when $A_*\ne0$, since equality would require $z=A_*/F$ constant. In particular at a rotational magnetic trace with nonzero meridional velocity we can use $Y=R$, $G=r^2$ and $A_*=\ell$ in (6). Compare the nonzero-shear criterion in [X170 indicial](../X170/indicial.md). Here the slope test uses all lines closed near the trace, and makes sense also at a stationary pressure, with no division by the shear.

For the pair problem the theorem supplies a single-trace uniqueness principle in a class with completely free choice of the surrounding tori. It does not imply that either QS torus has a nontrivial ambient isometry or that QS at a second level is automatic or impossible.

## 5. Resonant shape data and mirrors

**Corollary 14. CLAIM.** For closed-line analytic force-free fields, the shape of one resonant angular torus in space and its unoriented primitive orbit class determine the field up to scale and sign. There is no need to specify a strength profile. Indeed [X170 intrinsic](../X170/intrinsic.md) supplies the tangent trace up to scale using the metric of $S$ and this class. Apply Theorem Q.

If a plane reflection preserves this resonant torus and reverses the primitive orbit class, then the field is **vacuum**. More generally the same follows for any one regular torus in this class with reflection-invariant strength and reversed orbit class. Indeed by Theorem Q the field is reversed by the reflection in a neighborhood of the whole torus. The plane meets the torus by connectedness. On the piece of plane in this neighborhood $B$ is normal to the plane. Thus the normal component of $\operatorname{curl}B$ is zero by vanishing of the tangential restriction. Since $\operatorname{curl}B=\lambda B$ with $B$ nonvanishing, $\lambda=0$ on this transverse patch. It is constant along field lines by divergence, so vanishes on an open set and hence throughout. This adds an all-closed case with arbitrary sign-changing current to the mirror conditions of X170. Neither a sign of toroidal flux nor a straight magnetic coordinate chart on the entire filling is needed for this implication.

In particular a two-resonance problem of any helicities with all lines closed is a problem of comparing the unique force-free continuations from two prescribed embedded surfaces with their marked classes, up to scale. This follows because at nonconstant pressure resonance is impossible by G §1. The conclusion does not assert an extension exists for a proposed surface. In the case of one reversing mirror it suffices to compare with the vacuum extension from that surface.
