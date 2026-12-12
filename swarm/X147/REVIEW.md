# X147 referee report · 12 December 2026

Reviewed the repository lane through `010eb2e`. No statement dictionary applies. I read [the brief](BRIEF.md), [the hand test](BRIEF_NOTES.md), [notes](NOTES.md), [results](result.md), both proofs and both programs. The computations below ran sequentially on cores 8–11 under the 2 GB cap.

## Important

**ACCEPTED with the same sign correction in two places.** The real separated ellipsoidal Beltrami family has no angularly QS torus in the scope below, including at E1's unit crossing. Correct the squared derivative of $\mu$ in [proof.md line 45](proof.md#L45) and [e1.md line 45](e1.md#L45) before reusing the derivations. Both conclusions survive. I found no accepted graph fact to retract.

For the proposed follow-up on other sheets, I give a [continuation and classification argument](review/sheets.md), **CLAIM for a fresh referee**. There is also a stronger single-surface test below. Keep those additions separate from X147's proved scope.

## Verdicts

Use [proof.md](proof.md) notation. Throughout,
$0<m=m_g<1$, $K=K(m)$, $K_c=K(1-m)$, $0<R_0<K$, $-K<S_0<K$, $a,b>0$, $\lambda\in\mathbb R\setminus\{0\}$, $h_0\in\mathbb R$, $w=2\sqrt{ab}$ and $k=|\lambda|$. The physical chart is $0<R<K$, $|S|<K$, $\tau\bmod 4K_c$. Tori are smooth, compact, connected, embedded and invariant. Put $F=|B|^2$, $G=BF$. No generic parameter exception or shear bound is needed.

| Result and evidence | Grade | Scope |
|---|---|---|
| 1. Map, phases, weight and field, `proof.md` 18–113 | ACCEPTED with correction below | Injective chart, signed volume and period. In the real analytic separated ansatz of (3), curl, tangency and single-valuedness force $\mathcal F'=\ell-c,\ \mathcal G'=c-\nu,\ H=h_0-Z(\tau)$, $c=E(1-m)/K_c$. Conversely this gives a solenoidal Beltrami field with constant pressure. Only differences of phases matter. Shifting $h_0$ rescales $a,b$ inversely. |
| 2. Regular central component, 115–151 | ACCEPTED | Nonzero axis and field, definite transverse Hessian, embedded nested tori on $0<s=\psi<s_*=w^2\sin^2(\min(kd_*,\pi/2))$, with $d_*$ the least of the three finite phase distances. Both phase projections and the section (4) are on that component. |
| 3. Return and periods, 153–202 | ACCEPTED | In the positive linking meridian and zero-linking longitude directed with the toroidal flow, $q=\operatorname{sgn}(\lambda)(P_R+P_S)/P_\tau$, with the axis value interpreted by continuity. Irrational slopes give dense orbits, rational slopes give closed lines. At $q=1$ one turn of each kind suffices. |
| 4. One fixed surface, 204–264 | ACCEPTED | On **every** torus in 2, $G\not\equiv0$ and $(B\times\nabla\psi)\cdot\nabla F=C G$ fails as a surface identity for every real constant $C$, including zero. Both parallel resonance and transverse angular QS fail. |
| 5. Variation of $q$, 266–361 and `BRIEF_NOTES.md` 13–78 | ACCEPTED | The real analytic period ratio has no constant interval, rational or irrational, even as a scalar formula on $0<s<w^2$ in each formal cell. This allows isolated zeros of its derivative. |
| 6. Fillings and maximality, 363–385 | ACCEPTED | Every invariant torus meeting the central tube is displayed. Any smooth regular nested label is locally a regular reparametrization there, also at rationals. No continued regular nesting from this core past $s_*$ for this field, including a constant-$\lambda$ continuation of its germ. Intervening singular leaves are outside the assertion. |
| 7. Asymmetry, 387–389 | ACCEPTED | No nonzero infinitesimal Euclidean symmetry of the field on any open part of the tube, even for integer axis transform. Analyticity also gives this on the connected chart. |
| 8. Entire chart, 391–414 | ACCEPTED | Every invariant torus wholly in the chart is a full contour torus in one translated cell $x-j\pi,y-l\pi$ with center in the chart and $0<s<s_*$ computed for that center. Conversely those tori are invariant. Items 4 and 6 on labels apply. |
| 9. E1, [e1.md](e1.md), [program](e1.py), [output](e1.txt) | ACCEPTED, exact intervals with correction below | For $m=1/2$, $(R_0,S_0)=(9/10,1/2)$, $a=b=1$, $\lambda=9/4$, $h_0=0$, $2.93618<s_*<2.93619$, $0.995<q(0)<0.996$, $1.008<q(1/2)<1.011$. At least one unit crossing in $(0.1715,0.1725)$. The inequalities do not fix $h_0$ uniquely, by continuity. |
| 10. [Cartesian check](cartesian.py) and [output](cartesian.txt) | CLAIM, numerical, reproduced | Six specified points, three parameter sets, 55 decimal digits. Positive orientation and maximum reported absolute discrepancy below $3\cdot10^{-54}$ for volume, curl, divergence, tangency, strength and restricted flux form. A certified numerical bound would need validated derivatives and error propagation. Items 1–4 have direct proofs. |

No further proof step is missing for 1–9 as qualified. The search advice in `result.md` 16 is heuristic. The unit crossing supplies a rigorous example of closed lines failing angular QS. It gives no general bound on what other closed-line families can achieve.

## Errors and overstatements

* `proof.md` 45. For $P_3(t)=t(t-1)(t-m)$ the rule $(t')^2=4P_3(t)$ works for $\ell,\nu$. For $\mu=\operatorname{dn}^2(\tau\mid1-m)$ it is **$(\mu')^2=-4P_3(\mu)=4\mu(1-\mu)(\mu-m)$**, by [DLMF 22.13.3](https://dlmf.nist.gov/22.13#E3). The derivative of the confocal rational identity gives $g_{tt}=\prod_{r\ne t}(t-r)/(4P_3(t))$ in a root coordinate. Multiplication by the corrected square gives $g_{\tau\tau}=(\ell-\mu)(\mu-\nu)$ as actually used. The printed common rule would give a negative squared length.
* `e1.md` 45 repeats the error at $m=1/2$. Replace $\mu-1$ by $1-\mu$. Its modulus is unchanged, so $|\mu'|<8$ in the indicated bootstrap and every certificate radius stand.
* `result.md` 3, 7, 11 and `proof.md` 3–16 require the chart, real analytic ansatz and normalization qualifications above. The Letter defers the primitives. The E1 bracket was verified at $H(0)=0$ in $\tau$. The all-parameter exclusion covers any additive normalization, while the quoted numerical bracket is specific to this one. No uniqueness of the crossing or equality at $0.172$ follows.

## Source and reproduction checks

I checked [Sengupta et al. v1, pp. 2–3](https://arxiv.org/pdf/2611.31603#page=2) for (2)–(5), Fig. 1, the period arguments, the focal distances and the qualification in (iii). Reference 38 is listed as in preparation. The sign choice is fixed using the [vacuum map, lines 272–283](../../refs/vacuum_nested_surfaces.tex#L272). The Letter's spectral and energy claims are unused. I checked the Jacobi translations, imaginary arguments, addition law and zeta normalization against [DLMF 22.4](https://dlmf.nist.gov/22.4), [22.6](https://dlmf.nist.gov/22.6), [22.8](https://dlmf.nist.gov/22.8), [22.13](https://dlmf.nist.gov/22.13) and [22.16](https://dlmf.nist.gov/22.16), with modulus squared equal to the parameter here. I checked [S5 lines 58–80 and 409–460](../../rounds/R21/strategy/strategy.tex#L58), [X72 §§1,8](../X72/lane/result.md) and [X141 §8](../X141/proof.md#L391) against their stated uses.

`git ls-files` listed all ten submitted X147 files, the cited repository sources, the round aim and the graph records used here. The following are root commands. For the first two I used unchanged temporary copies made with `cp swarm/X147/{e1,cartesian}.py swarm/X147/review/`, redirected each stdout to the matching `review/*.txt` and compared with `cmp`. Both were byte-identical to the tracked outputs. I removed the duplicate copies after comparison. No cluster work.

```bash
export SW_CORES=8-11 SW_MEM_GB=2 SW_THREADS=1
swarm/sw run X147 swarm/X147/review/e1.py          # 3.805 s
swarm/sw run X147 swarm/X147/review/cartesian.py   # 2.259 s
swarm/sw run X147 swarm/X147/review/amplitude.py   # 2.844 s
```

## Independent derivations and proof audit

### Field and signed periods

I started in the orthogonal $(R,S,\tau)$ chart. The ordered roots determine the absolute Jacobi factors. $X_3$ selects $S$ and $X_1,X_2$ fix the sine and cosine quadrant for $\tau$, with unique limits at zeros. The three columns at $S=\tau=0$ have directions $-e_y,e_z,e_x$. With $a_1=\ell-\mu$, $a_2=\mu-\nu$, $a_3=\ell-\nu=a_1+a_2$, the signed volume coefficient is $-a_1a_2a_3$. The transformation to $(u,v,\zeta)$ has determinant $-16$, giving $PD>0$ there. A $2K_c$ shift negates just the first two Cartesian components.

Start with the Letter's covector $B^\flat/2=-N\,dR+T\,dS-L\,d\tau$ and allow general analytic $H$. Write $f=\mathcal F'$, $g=\mathcal G'$, $n=n_1-n_2$, $D=a_1a_2/4$. The flux form divided by two has cyclic entries $(a_2 N,-a_1 T,a_3 L)$. Using $L_H=-\lambda n$, $T_H=\lambda N$, $N_H=\lambda T$, put

$$
 r_1=f-a_1+H_\tau,\qquad r_2=g-a_2-H_\tau .
$$

The three curl equations in this chart are
$$
 nH_R=-r_1T,\qquad nH_S=-r_2N,\qquad
 (r_1+r_2)L+NH_R+TH_S=0.
$$
Multiplying the last equation by $n$ gives $(r_1+r_2)(A_1^2-A_2^2)=0$ since $nL-NT=A_1^2-A_2^2$. If the amplitudes agree identically, $H$ is constant and $L>0$ near the axis still forces $r_1+r_2=0$. Thus $f=\ell-c$, $g=c-\nu$ by separation. Neither primitive is locally constant. Taking $U=\pm V\ne0$ sufficiently small makes exactly one sine zero, so $NT$ is nonzero on a dense open set. Identically equal amplitudes would now give $r_1=r_2=0$ with constant $H$, impossible as $\mu$ varies.

Directly differentiating $M^2-L^2$ gives $d\psi/(2\lambda)=L(Tf\,dR+Ng\,dS)+NT\,dH$. Contract with the field and multiply by $n$ to get
$$
 NT(A_1^2-A_2^2)(-a_2r_1+a_1r_2)=0.
$$
Hence $r_1=r_2=0$ analytically. Now $H_\tau=c-\mu$ precludes $n\equiv0$ by the cosine ratio near the axis. This forces $H_R=H_S=0$. Periodicity of $M$ on repeated turns forces zero mean for $H_\tau$, thus $c=E(1-m)/K_c$. These steps verify necessity even before assuming $H$ depends only on $\tau$. Substitution gives sufficiency, including tangency, and $d^2B^\flat=0$ gives divergence zero.

For the real contours use
$$
 L+iT=e^{ix}(M\cos y-i\Delta\sin y)
$$
and its $x,y$ interchange for $L+iN$. This yields (3), a positive definite quadratic part with eigenvalues $M(M\pm\Delta)$, and the two sharp projection bounds. For $s<w^2$ in the central cell, $L>|\Delta|$ and fixing one coordinate gives the two branches of the other, joined where the derivative of $L$ in that other coordinate vanishes. There the other derivative is nonzero by $0<\rho<\pi/2$. The phase distances give exactly the first edge and the disk filling in §2. In particular $y=0$, $T=\sqrt{s}$ selects (4) for either sign of $\lambda$.

I computed the meridional period by differentiating **toroidal flux** at fixed $\tau$. The positive disk integrand is $2L(f+g)\,dR\,dS$. In the derivative of the sublevel integral, integrate the $g$ piece over the two $S$ endpoints using $|\psi_S|=2kLg|N|$, the $f$ piece over the two $R$ endpoints using $|\psi_R|=2kLf|T|$. This gives
$$
 \frac2k\left(\int_{R_-}^{R_+}\frac{dR}{\sqrt{s-w^2\sin^2 x}}+
 \int_{S_-}^{S_+}\frac{dS}{\sqrt{s-w^2\sin^2 y}}\right)
 =\frac{P_R+P_S}{k}.
$$
The square-root endpoints are integrable. Substituting $\sin x=\sqrt{s}\sin\sigma/w$ or $\sin y=\sqrt{s}\sin\sigma/w$ over the corresponding half period produces the last equality. On the $S=S_0$ ribbon divide the $dR\wedge d\tau$ coefficient $2a_1T$ by $\psi_R=2\lambda LT f$. Since $a_1=f+H_\tau$, the second piece is an exact differential in $H$ along the selected edge of the ribbon. Decreasing $\tau$ gives $-P_\tau/\lambda$. The meridian has positive linking by the volume sign. The ribbon longitude deforms without contact to a coplanar ellipse paired with the core ellipse, hence has zero linking. Thus no integer twist is lost. Integrating the closed flux form on the covered return section, where it is nonzero, gives the rotation number as minus longitude period divided by meridian period. This also verifies (5)–(7), including the lift and the sign.

### Single leaf and an independent rank test

In the lane's conventions $\beta=-\iota_B dA/|\nabla\psi|$ for outward normal. This is the negative of S5's second form. Thus $\beta(B)=0$, $\beta(B\times\nabla\psi)=F$. Evaluating (8) on that pair gives precisely the stated finite condition. Solenoidality and curl make the two forms closed on the leaf, and the nonzero wedge integral and period normalization give the degree-one chart. In these angles $B/F$ has constant components since it is dual to the first form. In particular any one-angle profile forces $d_TF\wedge d_TG=0$, even for a parallel angle. This is also necessary for a nowhere-vanishing tangent generator commuting with $B$ and killing $F$, since it kills $G$.

I checked the continuation in `proof.md` 214–224. For positive $\lambda$ the addition formula inside the indicated rectangle gives positive real and imaginary parts of $\operatorname{sn}\tau$ and hence $\Im\mu<0$. Along the vertical sides $\Re\mu-c$ has opposite, strict signs. Horizontal monotonicity of $\Im Z$ gives a unique zero at each height. Its bottom limit is the zero of $\mu-c$ and the top edge has constant negative imaginary part away from $iK$. The Cauchy–Riemann derivative in line 220 consequently takes the path to the positive infinite end of $Z$. Oddness and conjugation give the other sign. $M\ge w$ keeps the inverse $R$ regular all along (4). The interior nonreal $\mu$ even prevents a metric zero on this path. The coefficient calculations use holomorphic continuation of the bilinear squared norm.

For the lane's own proof, differentiating the restricted chart before evaluating on the section gives $D_S=J+O_{\rm pol}(A^{-1})$. The formal evaluation at $\mu=\ell_0$ verifies $J\not\equiv0$, including cancellations of its linear term. The derivative of the numerator $DF-M^2$ has at most polynomial size there. The two contributions to $G$ have different exponential orders, and in (8) the only order-three term is $-2A^3 J/D_0^2$. This checks (9) and the contradiction independently of $q$.

**Second derivation.** Here is my cross-check using $G/F^2$ directly from the orthogonal field, without the flux form. The stronger claim about the rank on each leaf is a referee addition. Write $A=A_1\to+\infty$, $a_Z=A_\tau/A=\lambda(\mu-c)$ and $O_p$ for the lane's polynomially weighted orders. On an entire fixed small $S$ neighborhood of $S_0$ near the pole take
$$
 T=\sqrt{s-w^2\sin^2 y},\quad L=\sqrt{M^2-s},\qquad
 e^{ix}=\frac{L+iT}{M\cos y-i\Delta\sin y}.
$$
These branches agree with the section at $S_0$. The quotient is analytic in $S,1/A$ near $(S_0,0)$ and tends to $e^{iy}$. Thus $R=R_\infty(S)+O(A^{-1})$ with $U(R_\infty)=V(S)$, $R_\infty'=g/f(R_\infty)$. Also $N$ is bounded by the same expansion since the leading sine of $x-y$ vanishes. Define
$$
 D_*=(\ell(R_\infty)-\mu)(\mu-\nu(S))/4,\quad
 b_*=\partial_\tau\log D_*,\quad h_*=\partial_S\log D_*.
$$
The diagonal metric and contravariant field give exactly
$$
 F=\frac{L^2}{D}+\frac{4N^2}{a_1a_3}+\frac{4T^2}{a_2a_3},\qquad
 B|_{T_s}=\frac{2T}{a_2a_3}\partial_S-\frac{L}{2D}\partial_\tau .
$$
Consequently
$$
 F=A^2/D_*+O_p(A),\qquad
 Q:=G/F^2=-A^{-1}(a_Z-b_*/2)+O_p(A^{-2}).
$$
Differentiation of the errors preserves their indicated exponential orders. Indeed the undifferentiated metric and field have converging expansions in $1/A$ and $1/\mu$ after factoring the leading powers. Use $\partial_\tau(1/A)=-a_Z/A$, $\mu'=O(|\mu|^{3/2})$ and $\mu''=-2P_3'(\mu)$ for the two derivatives. $F$ has no zero sufficiently near this end. At $S_0$, $h_*=J/D_0$ is nonzero rational in $\mu$, so $(h_*)_\tau=O(|\mu|^{1/2}|h_*|)$ even when the highest coefficient of $J$ cancels. Also $b_*=O(|\mu|^{1/2})$, $(b_*)_\tau=O(|\mu|)$, $a_Z'=O(|\mu|^{3/2})$. Using $(b_*)_S=(h_*)_\tau$ now gives
$$
 F_S Q_\tau-F_\tau Q_S
 \sim -A h_* a_Z^2/D_* .
$$
In fact $Q_\tau\sim a_Z^2/A$ while $Q_S=(h_*)_\tau/(2A)+O_p(A^{-2})$, so the crossed term is lower by at least a factor $|\mu|^{-1/2}$. The leading term cannot vanish. Since $d_TF\wedge d_TG=F^2d_TF\wedge d_TQ$, the original real surface cannot satisfy the rank-one identity. This uses only two tangential derivatives and is independent of the choice of transverse flux spacing. The overall field sign in another cell changes only the sign of this determinant.

### Nonconstant periods

I rederived the necessary transform by Abel integration. The following checks also justify the strip and boundary steps in the brief writer's test.

1. Center the primitives at $K$. $f,g$ are elliptic with periods $2K,2iK_c$, one double pole each, zero residue, hence two zeros each counted with multiplicity. The quarter-period and imaginary transformations give $\operatorname{sn}(K+iv\mid m)=1/\operatorname{dn}(v\mid1-m)$. Integrating gives exactly (11), including the sign for $\mathcal G$ since $\mu(K_c-v)=m/\mu(v)$. On a vertical period the primitive increments vanish. The horizontal increments are real by conjugation, also for $\mathcal F$ since its real poles are meromorphic with no monodromy. The two simple critical points of each primitive exhibited on this vertical line account for all zeros modulo periods. The critical heights are $\pm Z_*$.
2. For any closed substrip strictly inside $|\Im z|<Z_*$ the lifted inverse avoids fixed disks about those critical points by continuity of the imaginary part on the punctured elliptic torus. Away from the disks, the **reciprocal** derivative is bounded, also at a primitive pole. Thus along any finite polygonal path the lifted argument stays finite and has a limit at any putative stopping point. That point cannot be a pole since the primitive value stays finite. Continuation and monodromy give holomorphic inverse derivatives $r,p$ on the whole strip. Real reflection and translation persist. Inverting the simple pole at $2K$ gives $r(z)=z^{-2}+O(z^{-3})$ uniformly toward the positive end of each closed substrip, and evenness handles the negative end. The branch matches by continuation from the real ray. No such assertion is required past a critical height.
3. With $t=s/w^2$, $C(\tau)=\cosh(k(Z-h))$, take $W$ from lines 302–305 and $A(v)=W(k^{-1}\arcsin\sqrt v)/\sqrt{1-v}$. The periods just derived give, under constant $|q|=q_0$,
   $$
   \frac1\pi\int_0^t \frac{A(v)}{\sqrt{v(t-v)}}\,dv
    = C_0\int_0^{4K_c}\frac{d\tau}{\sqrt{C(\tau)^2-t}},
    \qquad C_0=\frac{kq_0}{2\pi}.
   $$
   Real analyticity extends the equality to $0<t<1$ using the scalar inverses. Integrate against $dt/\sqrt{T-t}$ from $0$ to $T<1$. Interchange the positive integrals. The inside left integral is $\pi$, and the right one is $2\operatorname{artanh}(\sqrt T/C)$. Differentiation gives $A(T)=C_0\int C/(C^2-T)\,d\tau$. This independently checks the coefficient cancellation and normalization in 313–319. Taking $T=\sin^2(kz)$ gives (13) in its pole-free rectangle by the identity theorem.
4. At $z=x_0-\epsilon/k+iy$, $x_0=\pi/(2k)$, each real-part kernel becomes $\sin\epsilon/(u^2+\sin^2\epsilon)$ against $du$ after $u=\sinh(k(Z-h\mp y))$, with the density of $Z$ and factor $1/k$ accounted for. Its mass in the $Z$ variable is $\pi/k$. At $y=0$ an outside $h$ would give zero, and an endpoint $h$ would give at least a constant times $\epsilon^{-1/2}$ by nondegeneracy. Neither agrees with finite positive $W(x_0)$. For interior values, one rising and one falling inverse per period contribute $r(iv)$ and $p(iv)$ at $Z=v$, by (11). The integration spans two periods, so the density is $2(r(iv)+p(iv))$, including zero by continuity. Taking the conjugate sum gives (15) with coefficient $q_0$, extending in $|\Im z|<Z_*-|h|$. The whole periodic difference vanishes by taking $z+nP_g\to+\infty$ at each fixed real $z$.
5. For an independent last check, Fourier transform the remaining $r$ identity. $r$ is integrable, $\widehat r(0)=2K$ and the preceding strip bound permits the two contour shifts. In a neighborhood of frequency zero, cancel $\widehat r$ to obtain $\cos(x_0\xi)\cos(d\xi)=q_0\cosh(h\xi)$. Zero frequency forces $q_0=1$, and the second derivatives give $-(x_0^2+d^2)=h^2$. This is impossible. The lane's Laurent comparison gives exactly the same second moments, including when $h=0$, $d=0$ or the shifts have either sign.

### Fillings, boundary, asymmetry and cells

* A continuous first integral is constant on every irrational torus, hence on every whole torus by continuity. A competing compact invariant torus with locally varying $\psi$ in the punctured tube contains an irrational orbit closure and therefore that entire torus. Embeddedness, equal dimension and connectedness force equality. With local constancy, the intersection with the corresponding compact level is both open and closed. A torus through the axis would have nearby points off it and is excluded the same way. Taking a transversal then gives the smooth one-variable reparametrization with nonzero derivative. In particular a closed-line orbit label on a single rational torus cannot independently set the normal scale of a regular filling.
* A compact regular leaf has a uniform collar by the normalized gradient flow. Compact collar slices are open and closed in their connected leaves. This gives continuity as compact sets, so a first regular exit really would contain **all** limiting points as $s\uparrow s_*$. For $s_*<w^2$ choose the sharp projection endpoint at $\tau=0$ for the radial edge or $K_c$ for a vertical edge. Then $L^2/D\to+\infty$. At $s_*=w^2$ choose $m<\mu<1$, $\Delta\ne0$ as in line 375. The chart map is locally nonsingular there even at $|S|=K$. In the corner variables the half-angle equation is
  $|\Delta|(u^2+v^2)=2Muv$ for $u=\tan(u'/2),v=\tan(v'/2)$. The two distinct positive slopes enclose points of the central component, and the corner persists with $\tau$. This supplies three independent limiting tangent directions, impossible on a smooth leaf. A change of field outside a smaller tube is not covered. For a constant-$\lambda$ continuation, unique continuation follows from analyticity of each Helmholtz component.
* The small flow of a Euclidean symmetry maps the compact axis to closed lines. The values of $\psi$ on their images form a connected set containing zero, which cannot contain an irrational level. Thus the axis is preserved. A translation or a screw with nonzero pitch cannot preserve a compact curve. A rotation preserving this embedded closed curve would make it a circle by the orbit of any off-axis point. The planar semiaxes differ in square by $1-m$ and the nonplanar case follows by the half-turn and the varying third coordinate. This verifies field-only asymmetry without a noninteger-transform restriction.
* For §7, multiplying the contravariant field by $a_1a_2a_3$ gives exactly $(-2Na_2,2Ta_1,-2La_3)$. The scalar continuation through $D=0$ has the same flux form with volume $-dR\wedge dS\wedge d\tau$. It has nonzero $\tau$ velocity on the whole formal torus. A compact physical orbit stays in the chart under this rescaled flow and is complete. Its closure in the larger scalar space must therefore stay on the physical compact torus. This settles the possible clipping issue for irrational levels. $\psi\ge0$ by $|L|\le M$. Above $w^2$, monotone $R$ precludes compactness. At constant $w^2$ some slice has $\Delta\ne0$ since a compact torus cannot be contained in a single open coordinate plane. On this slice $B^\tau\ne0$. An extremum of $x$ along the compact intersection gives $N=0$, then $\cos x=\cos y=0$, $L_x=L_y=0$ and $L_{yy}=-L\ne0$, contradicting the second derivative along the vertical tangent. Zero gives only centers. At intermediate values the full formal torus is forced by dimension once variation is excluded. Both projected intervals lie inside the chart, forcing the center and the strict edge bound as claimed.

### E1 certificate and different interval calculation

In [e1.py](e1.py) I checked the theta ratios against [DLMF 22.2.2–6](https://dlmf.nist.gov/22.2#E4) and [22.16.30–32](https://dlmf.nist.gov/22.16#E30). The [python-flint 0.9.0 implementation](https://github.com/flintlib/python-flint/blob/0.9.0/src/flint/types/acb.pyx#L1072-L1120) uses the scaled argument and extracts the requested derivative. The factor $1/(2K)$ is correct. Newton supplies midpoints only. A residual times five bounds the distance to the true inverse since both real slopes exceed $1/5$. For the numerator, differentiating the two inverse derivatives in the primitive variable gives $(w')^2=4w^3\prod_{j=0,1/2,1}((c-j)w\pm1)$ with plus for $r$. On $|w|\le6$ this bounds $|w'|$ by 180. Starting below 5, the stated displacement cannot hit 6. Analyticity follows also from the differentiated polynomial ODE. For the denominator the corrected cubic gives the same bound on $|\mu'|$, then $|\Im kZ|<0.17$ and $\Re(\cosh^2(kZ)-t)>1/4$. The Fourier tail radius in each mean is correct. The submitted intervals imply opposite strict signs of $q-1$ and hence a crossing by continuity.

[My program](review/amplitude.py) and [output](review/amplitude.txt) use real amplitudes instead of Jacobi theta calls. For amplitude $v$ put $J=(1-\sin^2 v/2)^{-1/2}$, $U=\int_0^v J$, $V=\int_0^v 1/J$. The program integrates the binomial expansions through $n=112$ using $I_n=\int_0^v\sin^{2n}z\,dz$ by parts. The two coefficients for $n\ge1$ are $\binom{2n}n/8^n$ and its negative divided by $2n-1$. Both tails are bounded by $2^{1-112}$ since $|v|<2$ and the coefficients have modulus at most $2^{-n}$. The two centered primitives are $(c-1)(U-K)+V-E$ for $\mathcal G$ and $-\mathcal G-\cot v/J$ for $\mathcal F$. Strict sign brackets on the monotone amplitude interval validate every inverse.

Changing $\tau$ to its amplitude gives the ratio of the numerator average in `e1.md` 20–30 to $k$ times the full-circle average of $J/\sqrt{\cosh^2(k(V-cU))-t}$. I used 1536 midpoints, folded by quadrant symmetry with both signs in the numerator. For half-width $1/40$, the numerator still has $|u|<0.355$, $|dx/d\sigma|<0.18$ and $180(0.18/40)<1$, so 14 bounds it. In the amplitude strip $|\sin v|\le\cosh(1/40)<1.001$, so $|J|,|1/J|<2$ and $|\Im k(V-cU)|\le k(2+2c)/40<0.20$. The denominator integrand is bounded by 4 and holomorphic. $V-cU$ is periodic since its increment on $\pi$ is $2(E-cK)=0$. Midpoint averaging only changes the phases of the aliased Fourier coefficients, giving the radius $2B/(\exp(1536/40)-1)$ for either bound $B$. This reproduces all strict enclosures of item 9 with independent special-function evaluations, inverse certification and changed toroidal quadrature.

In [cartesian.py](cartesian.py) the two Jacobian inversions compute the covector dual and the Cartesian derivatives. The final determinants contract the raw volume with a transverse vector normalized by $d\psi$ and a projected tangent. All six arguments use the correct real branch of the incomplete integral. This is a useful implementation check with no role in the analytic exclusion.

## Relation to the graph

* Items 1–3, 7 and 9 verify and sharpen statements in the Letter. The separated reconstruction with general analytic $H$, framing, integer-transform asymmetry and strict crossing bracket supply new evidence for this repository. Item 10 is a numerical check only. I found no graph record for this nonzero-$\lambda$ family.
* Items 4–6 and 8 are new relative to [796115d9](../../knowledge/graph/796115d9.md) and [2e5d241d](../../knowledge/graph/2e5d241d.md). Their Sengupta evidence concerns the earlier **vacuum** fields. [950a3d5f](../../knowledge/graph/950a3d5f.md) assumes the finite identity throughout a punctured tube. It cannot decide one selected torus. [bde114cd](../../knowledge/graph/bde114cd.md) assumes nonzero pressure gradient, absent here. [3d5d4760](../../knowledge/graph/3d5d4760.md) concerns an ambient three-form. The two-form in my cross-check is restricted to a specified torus.
* A direct implication for [2e5d241d](../../knowledge/graph/2e5d241d.md) is worth recording. On any open shell of the regular nested tori in scope a weak generator with $B\times u=\nabla s$, $\operatorname{div}u=0$, $uF=0$ would satisfy $[B,u]=0$ by curl. Since $dB^\flat(B,u)=0$, one has $B(B\cdot u)=0$. On any irrational torus in that shell $B\cdot u$ would be constant, contradicting item 4 after regular relabeling. This shell implication uses only the accepted results. It says nothing about arbitrary local patches without a full invariant torus.

### Proposed text for merge

> **Ellipsoidal constant-$\lambda$ fields of Sengupta et al., arXiv:2611.31603v1 (3). Proved, ACCEPTED with corrected $\mu$ identity.** Use the real analytic separated ansatz in the oriented ellipsoidal map of `refs/vacuum_nested_surfaces.tex` 272–283, $0<m<1$, $K=K(m)$, $K_c=K(1-m)$, $0<R_0<K$, $|S_0|<K$, $a,b>0$, real $\lambda\ne0$. Curl, flux tangency and periodicity give $\mathcal F'=\ell-c$, $\mathcal G'=c-\nu$, $H=h_0-Z(\tau\mid1-m)$, $c=E(1-m)/K_c$, any real $h_0$. This nonvanishing constant-pressure equilibrium on the central tube has no continuous Euclidean field symmetry, even at integer axis transform. In the zero-linking framing its safety factor is (4) of the Letter, real analytic with no constant interval. Every compact connected smooth embedded invariant torus in $0<R<K,\ |S|<K,\ \tau\bmod4K_c$ is a complete contour about a center shifted by integers times $\pi$ in the two phases $(\lambda U,\lambda V)$. The center is interior and $0<\psi<4ab\sin^2(\min(|\lambda|d_*,\pi/2))$ with $d_*$ the least finite phase-primitive distance to the three chart edges from that center. Regular nested labels there differ locally by regular reparametrization even on rational tori. From the stated axis regular nesting cannot pass the first edge, by focal blowup or a limiting corner. Evidence in `swarm/X147/proof.md` §§1–3, 5–7 and `swarm/X147/REVIEW.md` items 1–3, 5–8. Use $(\mu')^2=4\mu(1-\mu)(\mu-m)$ at proof line 45.

> **No angular QS leaf in this family in the preceding scope. Proved, ACCEPTED.** On each such torus $G=B(|B|^2)\not\equiv0$, and $(B\times\nabla\psi)\cdot\nabla |B|^2=C G$ fails as an identity for every real constant $C$, including zero. The exclusion holds in every smooth regular nested filling in that chart and throughout regular nesting from the stated axis, independently of shear. No angular §2 example, pair or shell occurs there. A weak commuting strength symmetry transverse to $B$ with the stated flux normalization throughout a regular shell is also impossible by dense irrational levels. Evidence in `swarm/X147/proof.md` §§4–7 and `swarm/X147/REVIEW.md` items 4–8 and shell implication. Link to 796115d9 and 2e5d241d with the nonzero curl eigenvalue explicit.

> **E1 control. Exact, ACCEPTED.** At $m=1/2$, $(R_0,S_0)=(9/10,1/2)$, $a=b=1$, $\lambda=9/4$, $H(0)=0$ in $\tau$, $2.93618<\psi_*<2.93619$, $0.995<q(0)<0.996$, $1.008<q(1/2)<1.011$ and $q(0.1715)<1<q(0.1725)$. A regular unit torus exists in that bracket. All lines there close after one poloidal and one toroidal turn and angular QS fails. No uniqueness asserted. Evidence in `swarm/X147/e1.md` (correct line 45 as above), `e1.py`, `e1.txt` and `swarm/X147/REVIEW.md` item 9.

## What it answers

The [brief](BRIEF.md) targets a genuine pressureless candidate for [Round 21](../../rounds/R21/aim.md). It correctly asks about a **single** regular leaf and the field itself, allows $G=0$ independently of finite $C$, and requires a check of alternative fillings. The result settles that family test, including the closed-line control. The prohibition on even one level immediately handles 2.a and both helicity choices in 2.b within scope. [X141](../X141/REVIEW.md) already gives a positive resonant vacuum answer to [§2](../../OPEN_QUESTIONS.md). X147 does not decide 2.a or 2.b in general, or restrict arbitrary Beltrami solutions, variable current parameter fields or pressure equilibria. No positive candidate requires the project acceptance tests here.

## Tools and techniques

* The two period integrals have an Abel inversion. Taking the boundary density in the inverse strip separates the periodic inverse derivative from the decaying one. The second moment of the **shifts** then gives a contradiction without differentiating $q$ or assuming its monotonicity.
* Multiplying the field by its coordinate volume density extends the flow on formal contour tori through scalar chart degeneracies. Compactness transfers irrational orbit closures back to the physical problem. This may be useful for other separable metrics with cut coordinate domains.

## Open questions and next steps

1. Does the exclusion hold for every single-valued constant-$\lambda$ continuation of this germ on a connected Cartesian domain, including tori crossing coordinate cuts? Check [review/sheets.md](review/sheets.md) first, especially the deck transformations, local removability at focal points and the compact lifted slice at $\psi=4ab$. This is my proposed answer to the follow-up in `result.md` 22, graded **CLAIM** pending independent review.
2. Does every individual torus in item 8 fail even the surface identity $d_TF\wedge d_TG=0$? Check the $G/F^2$ computation above, in particular the derivative estimates when $J$ is constant. This additional **CLAIM** would exclude a commuting strength-preserving tangent generator on an isolated rational torus as well. The angular verdict already follows from the lane's proof.
3. For a different field with a whole interval of closed orbits, does the rank obstruction hold on every candidate torus, and if it vanishes, can a smooth choice of transverse flux spacing give a constant angular kernel on two nested leaves? This is where the freedom lost by item 5 could matter. No further parameter scan of E1 is needed for the present question.
