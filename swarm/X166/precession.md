# When the drift angle is controlled by just one pitch

**X166 CLAIM**, a follow-up to the [radial drift test](bounce.md). An isotropic RMS radial drift can weight pitches very differently from a bounded measure of the drift angle. If the projected tangential drift has a simple zero in the band, the leading contribution to the existing **squared** drift-angle proxy comes from the **mean absolute** radial response at this pitch. It is linear in the size of the perturbation. If precession is bounded away from zero, it is quadratic. This suggests a different objective, a warning about quadrature, and a way to challenge a proposed redesign.

The starting proxy is due to others. I use [Velasco et al., NF **61**, 116059 (2021), (14) and (20)–(21)](https://arxiv.org/pdf/2106.05697#page=9), with a restricted pitch interval, a specified lift of the field-line label and $s=\psi/\psi_c$ normalized to a fixed **core** flux. These conventions matter. [Equation (6) with the split (7) here](https://arxiv.org/pdf/2306.17506#page=9) gives the drift/action relations. There is no radial electric field in this calculation. It models local bounce motion. In particular it omits transitions between wells and resonances between finite bounce and precession frequencies. See [Labbate, Paul & Chambliss, arXiv:2609.01890v1, §§2–3](https://arxiv.org/html/2609.01890v1) for a different objective addressing the latter. No loss fraction is computed here.

## 1. A bounded angle and its near-symmetry limit

Use [the same simple well and notation](response.md#2-exact-integral-in-this-model), with a smooth radial neighborhood. Use the physical turning field $y$ when differentiating the half action $\mathcal J=|G+\iota I|J/|w|$. The common constant speed factor can be suppressed. Take
$$
 A=\frac{|w|}{|G+\iota I|}\partial_\alpha\mathcal J=C_b/w,\qquad
 Z=\frac{|w|}{|G+\iota I|}\partial_s\mathcal J\big|_{\alpha,y},\qquad
 M=\frac{\Delta b_s\, T}{4\pi\,\overline{b^{-2}}\,y^2}.
$$
Here $b_s$ is the projected strength and $\Delta b_s$ its range, not a derivative. Set $y=\min b_s+q\Delta b_s$ **after** taking the derivatives. Define
$$
 \gamma=\frac{2}{\pi}\arctan |A/Z|,\qquad
 \mathcal G_p=\int_{q_-}^{q_+}\langle M\gamma^p\rangle_u\,dq,\quad p=1,2 .
 \tag{1}
$$
Use $1$ at $Z=0,\ A\ne0$. Isolated coincidences have zero measure. This is the unconditioned band's contribution. $M$ is the actual density in [response (5)](response.md#2-exact-integral-in-this-model) for an isotropic shell. $u$ is the toroidal phase at the center, averaged over a bounded lifted cell. In stellarator symmetry with $P$ field periods I use $-\pi/P\le u<\pi/P$.

At fixed surface perturb smoothly from QS, using a scalar $\epsilon>0$. Assume uniformly in that bounded cell and on a compact interior band
$$
 A=\epsilon A_1(u,q)+O(\epsilon^2),\quad
 Z=Z_0(q)+O(\epsilon),\quad M=M_0(q)+O(\epsilon)
$$
in $C^1$, with smooth coefficient functions, $Z_0\in C^2$. These estimates follow, for example, for a smooth family with uniform simple roots by the endpoint substitutions in [response](response.md#4-a-quadratic-score-for-finite-radius-candidates). Assume finitely many simple interior zeros $q_i$ of $Z_0$ and no endpoint zeros. Put
$$
 \mathcal R=\sum_i\frac{M_0(q_i)}{|Z_0'(q_i)|}\langle |A_1(u,q_i)|\rangle_u .
$$
Then
$$
 \boxed{\quad
 \mathcal G_2=\frac{8\log2}{\pi}\,\epsilon\,\mathcal R
                 +O(\epsilon^2\log(1/\epsilon)),\qquad
 \mathcal G_1=\frac{4}{\pi}\,\epsilon\log(1/\epsilon)\,\mathcal R
                 +O(\epsilon).\quad}
 \tag{2}
$$
The sum uses no estimate of the **shift** of the precession zero. Terms of order $\epsilon$ in $Z$ can dominate $Z_0$ pointwise there. Dropping them in the leading *integral* is justified for a transverse interior zero. If no zeros occur, ordinary Taylor expansion instead gives
$$
 \mathcal G_p=(2\epsilon/\pi)^p\int M_0\langle |A_1/Z_0|^p\rangle_u\,dq
       +O(\epsilon^{p+1}).
$$
These are statements about the metric. No equilibrium is inferred from independently varying the Fourier amplitudes. If the linear perturbation in strength is $f=\sum f_{mk}e^{i(mt+k\phi)}$, [the same kernel as for radial drift](response.md#4-a-quadratic-score-for-finite-radius-candidates) gives
$$
 A_1(u,q)=\frac1w\sum_{k\ne0}ik e^{iku}\sum_m f_{mk} W_{mk}(q).
$$
For a finite design use the actual off-line spectrum for $\epsilon f$ and freeze the projection, its radial derivative and transform data. The resulting estimate of $\mathcal G_2$ will be called the **reversal estimate**. With this freeze it is convex in the complex off-line amplitudes viewed as real pairs. It can be evaluated by an angular absolute mean after a single inverse Fourier transform per crossing. Exact cancellation at one pitch is easier than simultaneous cancellation on a band.

### Proof of (2)

Away from small fixed disjoint neighborhoods of the zeros, contributions are $O(\epsilon^p)$. In each neighborhood use $z=Z(u,q)$ as coordinate. The inverse has bounded derivative, the density with Jacobian differs from $M_0(q_i)/|Z_0'(q_i)|$ by $O(|z|+\epsilon)$, and
$$
 |A-\epsilon A_1(u,q_i)|\le C\epsilon (|z|+\epsilon).
$$
The squared-angle density error integrates to $O(\epsilon^2\log(1/\epsilon))$ since $\gamma\le C\min(1,\epsilon/|z|)$. The first-power density error is $O(\epsilon)$. To replace the numerator, on $|z|\le\epsilon^2$ use boundedness, on $\epsilon^2<|z|<\epsilon$ use the Lipschitz constant $C/|z|$ in $A$, and on $|z|\ge\epsilon$ use $C\epsilon^{p-1}/|z|^p$. This gives the remainders in (2), uniformly even if $A_1$ vanishes. The endpoints can be cut back to any fixed smaller symmetric interval at a cost $O(\epsilon^p)$.

Write $a=\epsilon |A_1(u,q_i)|$. The squared kernel can now be integrated on the real line up to $O(\epsilon^2)$. Substitution $x=|z|/a$ gives
$$
 \frac{8a}{\pi^2}\int_0^\infty \arctan^2(1/x)\,dx
 =\frac{8a}{\pi^2}\int_0^{\pi/2}v^2\csc^2 v\,dv=\frac{8\log 2}{\pi}a .
$$
Integration by parts twice reduces this to the log-sine integral, evaluated by reflection and the double-angle formula. For the first power the integral on a fixed symmetric interval is $(4a/\pi)\log(1/a)+O(a)$, directly from the tail $1/x+O(x^{-3})$. Since $x\log x$ is bounded on any bounded positive interval, replacing the logarithm by $\log(1/\epsilon)$ costs $O(\epsilon)$. The case $a=0$ follows by continuity. Integrate over $u$ and add the zeros. This proves (2).


**A finite-difference consequence.** For the absolute angle the remainder after division by $\epsilon$ in (2) has a finite limit. To see this, work on a fixed symmetric interval in $z$ about each crossing. In the integrand of $\mathcal G_1/\epsilon$ first replace the density with Jacobian and the numerator $A/\epsilon$ at this $z$ by their limiting functions. They change by $O(\epsilon)$. For the density the integrated error is $O(\epsilon\log(1/\epsilon))$. For the numerator use boundedness on $|z|\le\epsilon^2$ and an $O(\epsilon/|z|)$ error elsewhere. Next subtract the integrand formed with those two limiting functions frozen at $z=0$. After division by $\epsilon$ the difference is uniformly bounded, since each function varies by $O(|z|)$ and the arctangent is Lipschitz. It converges at each $z\ne0$. The frozen integral divided by $\epsilon$ minus the logarithmic term converges by direct integration, also after averaging in $u$ since $x\log x$ is bounded on bounded positive sets. The complementary intervals away from the zeros converge by ordinary dominated convergence. Therefore when $\mathcal R>0$,
$$
  \frac{\mathcal G_1(\epsilon)-\mathcal G_1(4\epsilon)/4}
       {(8\log 2/\pi)\,\epsilon\,\mathcal R}\longrightarrow 1 .
$$
The same reasoning works on a fixed discrete set of phases with that set's own absolute mean. This tests the logarithmic slope without needing the unknown constant term.

### Radial derivative and label convention

For vacuum $I=0$, $G$ is constant. Write $\alpha=\theta-\iota\phi=\chi_0-wu$ and $\phi=u+t/w$, both on a lift. Compute $\partial_s$ at fixed physical turning field, $\alpha$ and integration variable $\phi$ in the arclength integral. Endpoint terms vanish. With $p(B,y)=(1-B/(2y))/(B^2\sqrt{1-B/y})$ one gets
$$
 Z=-\int_{t_-}^{t_+}p(B,y)
  \left[(\partial_s b)_{\theta,\phi}
                   +\partial_s\iota\,\phi\,\partial_\theta b\right]dt .
 \tag{3}
$$
All derivatives here include changes in the coordinate map. No derivative of $|w|^{-1}$ is to be added when differentiating in $\phi$. On the symmetric projection, integration by parts using $\partial_t(z/B)=-p(B,y) b_s'$ and $\int p\, b_s'\,dt=0$ gives
$$
 Z_0=-\int p(b_s,y)\,(\partial_s b_s)_{\theta,\phi}\,dt
        -\frac{\partial_s\iota}{w}\,J_s .
 \tag{4}
$$
For current, a further $(\partial_s\log|G+\iota I|)J$ enters (3) and the analogous term enters (4). An electric field would also require modifying the action derivative.

The angle depends on the radial scale and on the lift. Changing $u$ to $u+2\pi/P$ adds $(2\pi/P)(\partial_s\iota) A$ to $Z$, since the integral of $p(w\partial_\theta+K)b$ vanishes. Likewise replacing $\alpha$ by $\alpha+f(s)$ subtracts $f'(s)A$. Bounded changes of this kind leave (2) unchanged to leading order. They can affect the metric at finite error. Long, unwrapped field lines with secular shear need particular care. Rescaling $s$ changes even the leading coefficient. This is one reason to keep the physical reference flux fixed when comparing designs.


## 2. Near-axis consequence of the finite-order obstruction

Under [response (1)–(2)](response.md#1-statements), consider a **fixed** smooth disk, $w_0\ne0$, $h>0$, with first off-line coefficient $\beta$ at degree $j$. Keep the same normalized flux derivative convention and put $\delta=r^{j+1}/\psi_c$. For now $\psi_c$ is fixed. The conclusions also hold for design studies shrinking the reference flux proportionally to $r^2$, with $\delta$ then proportional to $r^{j-1}$. Use the conditional mean $\mathcal G_2/P_b$. There is a unique number $q_*\in(0,1)$ at which
$$
 F(q)=2\,\mathsf E(q)/\mathsf K(q)-1=0 ,
$$
with elliptic integrals using the **parameter** $q$ (squared modulus). This sign change is standard, compare [Rodríguez & Mackenbach (2023), (3.2), (3.4a), §3.1](https://arxiv.org/pdf/2308.00960#page=8).

* On any closed interior band of positive length, $\mathcal G_2/P_b\ge c\,\delta^2$ for small $r$, with $c>0$ depending on the field and band. If $q_*$ is outside the closed band the ratio is asymptotic to a strictly positive constant times $\delta^2$.
* If $q_*$ is in the open band, let $a(u,q)=\lim_{r\to0} A/(Tr^j)$ and $\mu(q)=\lim_{r\to0}M/P_b$. Then
$$
 \lim_{r\to0}\frac{\mathcal G_2}{P_b\,\delta}
  =\frac{8\log 2}{\pi}\frac{\mu(q_*)\,\langle |a(u,q_*)|\rangle_u}
               {|(h/(2b_c))F'(q_*)|}.
 \tag{5}
$$
The right side **may vanish**. The lower bound in the first bullet is deliberately weaker. Neither formula asserts nonzero radial response at any specific pitch.
* In vacuum under the same first-order assumption and the three nonresonances of [response §1](response.md#1-statements), the [R22 transfer](core.md) gives $j\le4$. In particular $\mathcal G_2/P_b$ cannot be $o(r^{10})$ at fixed $\psi_c$, or $o(r^6)$ for the shrinking reference. These powers are for a conditional mean of a **squared angle**, with no claim of sharpness. In dimensional comparisons the constants and the normalizing flux are essential.

### Proof

The change to a fixed integration interval in [response §3](response.md#3-proof-of-3) gives smooth limiting densities and $A/T=r^j(a+O(r))$ with convergence in $C^1(q,u)$. The nonresonance argument there shows $a$ is not identically zero on any open sub-band. In (3), the dominant term is $\partial_s b=-(\psi_c/r)h\cos t+O(\psi_c)$, while $\partial_s\iota=O(\psi_c)$ and any current term from the prefactor is $O(\psi_c J)$. Hence
$$
 \frac{r Z}{\psi_c T}=\frac h{2b_c}
 \frac{\int_{-t_q}^{t_q}\cos t\,(q-\sin^2(t/2))^{-1/2}\,dt}
      {\int_{-t_q}^{t_q}(q-\sin^2(t/2))^{-1/2}\,dt}
 +O(r)
 =\frac h{2b_c}F(q)+O(r)
$$
in $C^1$, where $t_q=2\arcsin\sqrt q$. Substitution $\sin(t/2)=\sqrt q\sin v$ proves the last equality. $\mathsf E$ strictly decreases with negative derivative from $\pi/2$ to $1$ and $\mathsf K$ strictly increases with positive derivative from $\pi/2$ to infinity, directly from their integrals. Thus the zero is unique and simple.

The numerator in the angle, on the same scale, is $\delta (a+O(r))$. A sub-band away from the zero gives the strictly positive quadratic lower bound. Uniform expansion gives the asymptotic without a crossing. With a crossing use $z=rZ/(\psi_c T)$ near the simple zero and then $x=z/\delta$ in the conditional integral. The inverse Jacobians and conditional densities converge at each fixed $x$ and stay bounded. The squared angle is dominated by $C/(1+x^2)$, so dominated convergence and the same integral as in (2) give (5). This proof allows an $O(r)$ displacement in $q$ much larger than $\delta$. A zero coinciding with a band edge requires further information for an asymptotic. A repeated zero at finite radius need not have the scaling of (2).


## 3. Internal scaling check

**Numerical CLAIM**, [code](angle_scale.py), [small grid](angle_scaled.txt), [fine grid](angle_scaled_fine.txt). Use the QA0 and QH0 starting spectra and their physical radial derivatives at $s=.41$ on the fine tori. Multiply all off-target components of both tables by $\epsilon=4^{-j}$ for $0\le j\le5$, with the same $w$ and shear. Recompute the normalization $\overline{B^{-2}}$ and the asymmetric line integrals for each artificial spectrum. These are angular tests, without solving force balance at the scaled amplitudes. Use the grids and zero-resolving quadrature of [second](second.md#computation).

Let $R_\epsilon=(8\log2/\pi)\epsilon\mathcal R$. The fine-grid $\mathcal G_2/R_\epsilon$ went from .98134 to 1.00004 in QA0 and .94170 to .99995 in QH0. With the same phase grid in numerator and denominator the last ratios were .999981 and .999944. The absolute-angle slope tests above with that same angular mesh gave 1.000072 and 1.000020 at the last step. The small-grid ratios at that step were within .00034 of unity for the squared angle and .00009 for the slope. The 192-node global unsplit Gauss rule gave only 0.57% of the resolved QH0 squared-angle integral at the smallest amplitude.

The first implementation of **this scaling test only** failed to replace the strength in the packed input to the direct quadrature, while the linear estimate used the scaled spectrum. [Original output](angle_scale.txt) and [original fine output](angle_scale_fine.txt) are marked superseded. The corrected script resets that input and checks the concomitant scaling of the direct radial response. The [design comparisons](second.md) build a new spectrum object for each actual torus and do not copy and rescale one.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/angle_scale.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/angle_scale.py --grid fine
~~~
