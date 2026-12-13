# M184 referee report · 13 December 2026

## Important

**ACCEPTED.** Under the angular filling hypotheses below with **definite canonical primitive**, $C^5$ suffices for P5 and $C^6$ for P6, a circular axis and actual spatial rotation near it. At $C^6$ the same rotation continues along the adjacent regular interval where $A\ne0$, including zeros of the relative phase speed. I also accept the local normalized-witness result of [§5](result.md#L220), including recovery at $r=2$.

Use these counts for the definite case in [X165's proposed entries 5–7](../X165/REVIEW.md#relation-to-the-graph). Keep the higher counts for the other cases in their original scopes. No accepted fact needs withdrawal. Correct the auxiliary kernel statement at [line 174](result.md#L174) before reusing it at a singular core. The dimension there can be two. This has no effect on the definite result.

## Scope

Reviewed M184 through `e921321`, including the [brief](BRIEF.md), [brief notes](BRIEF_NOTES.md), [notes](NOTES.md), [result](result.md), both programs and transcripts. This is a repository review lane for the [X165 referee proposal](../X165/review/definite.md), separate from the [original submission](../X165/result.md) and [accepted baseline](../X165/REVIEW.md#scope-and-evidence). No independent-lane dictionary applies.

A **filling** here has real, nonvanishing $B$ in a Euclidean solid torus, $\operatorname{div}B=0$, $J=\operatorname{curl}B$, $J\times B=\nabla p$ pointwise, one embedded closed magnetic core, and compact connected nested magnetic level tori of a regular label $s$ filling its entire complement and shrinking to the core. Pressure is constant on each torus, possibly everywhere. On **each** torus strength is a nonconstant function of one primitive phase in joint covariant and contravariant Boozer angles. Origins and phases can be supplied leaf by leaf. No shear, irrationality, prescribed current profile or radial smoothness of the supplied angles is assumed. For integer $r$ we take $B\in C^r$ in space and $s\in C^r$ only off the core. Force gives $p\in C^r$.

Write $F=|B|^2$, $\alpha=B^\flat$, $K$ for the primitive translation of least period $2\pi$, $A=B\cdot K$, $d\Psi=(B\times K)^\flat$. Definiteness refers to the transverse Hessian of this extended $\Psi$ along the core, with either sign allowed. Pressure slope means $p_\psi(0)$ in normalized toroidal flux. P5 and P6 use the **real** gauges and equations of [X162 disk §§1–3](../X162/disk.md#L5) and `b29712d1`. They include Riccati, the actual common profile coefficients, transform and transport through the tested orders, and shape rows through degrees 4 and 5 respectively. These are necessary equations.

## Verdicts

All ACCEPTED rows have complete evidence for the sufficient orders shown. Higher-order, different-rank or different-symmetry conclusions require separate evidence.

| Result with hypotheses | Grade and evidence |
|---|---|
| Definite filling, $r\ge3$. $K/A,K,A$ extend in $C^{r-1}$ and $\Psi$ in $C^r$ without an independent measurement assumption. Locally the coframe step also works for $B\in C^r$, $r\ge2$, with only a $C^1$ punctured label if the $C^1$ extended generator and definite $C^2$ primitive with the stated core values are given. | **ACCEPTED** [§1](result.md#L30), [X165 fields §§2,4](../X165/fields.md#L30), check 1 below. |
| Direct disk count $C^{r-3}$, hence P5 at 7 and P6, circle and local equality at 8 before the last two savings. | **ACCEPTED** [lines 53–60](result.md#L53) and checks 1–3. At $r=3$ read the direct $C^0$ count as continuity of the disk and its lifts with the angular identities leafwise. See the endpoint clarification below. |
| Definite filling at 5 or 6 supplies the uniform expansions for P5 or P6 respectively. Any first nonzero tested transported term forces an initial constant rational plateau. The corresponding counts without the first recovery are 6 and 7. | **ACCEPTED** [§2](result.md#L62), [X165 disk §§4,6](../X165/disk_regularity.md#L52), check 2. |
| At 5 the X161 rows hold. The four rows force algebraic dependence of curvature and clock for an active early pair by the first X165 review. Full P5 excludes a first pair, restricts an active quadratic to the matched conic and gives a circle at zero pressure slope. At 6, $k,\tau,\sigma$ are constant and the closed core is a circle at every slope. | **ACCEPTED** [lines 120–125](result.md#L120), [X165 first review](../X165/REVIEW_1.md#verdicts), [X164 review](../X164/REVIEW.md#L24), [X162 cases](../X162/disk.md#L135). No general nonzero-slope P5 closure conclusion. |
| At 6 the regularity gains for $c,Dc,\Delta G$, the reduced equations, the fifth derivative trace estimate and the fourth-order start give $K=R$ on a tube for one unit angular speed Euclidean rotation. | **ACCEPTED** [§3](result.md#L127), [X154 circle](../X154/circle.md), [X154 continuation](../X154/continuation.md#L37), [X165 rotation §2](../X165/rotation.md#L30), check 3. |
| On a connected regular angular interval with $A\ne0$ and $B,s\in C^6$, a fixed $K=R$ on any open shell persists throughout it. | **ACCEPTED** [§4](result.md#L194), [S6 lines 553–730](../../rounds/R22/strategy/strategy.tex#L553), check 4. The known side suffices without a core hypothesis. |
| A normalized solenoidal commuting $C^1$ witness as specified in check 5 gives $u\in C^{r-1}$, $\Psi_u\in C^r$ near the closed orbit at $r\ge2$ and the same local conclusions at 5 and 6. | **ACCEPTED** [§5](result.md#L220), check 5. Beyond that tube one needs the interval hypotheses. |
| Intermediate sufficient orders in [§6](result.md#L237). | **ACCEPTED**. Direct construction costs three derivatives of $\Psi$. With expansions one uses $m=r-1$ after recovery or $r-2$ without it. The reduced trace proof requires $B\in C^6,K\in C^5$ and a circle. Thus without recovery, expansions plus reduced trace give local equality at 7. With recovery but only the direct disk, circularity still costs 8. Use item 4 separately for continuation at any of these orders, otherwise retain 9. |
| Sample identities, generic ranks and five point tests. Dimension one for every $\beta=0$ specialization. | **ACCEPTED** for the actual symbolic tests. **Rejected** for the unrestricted dimension assertion. The missing condition is $G_L\ne0$ in the frozen system. See check 3 and Reproduction. |
| Suggested floors, prospects and time estimates in [§7](result.md#L252). | **CLAIM**, heuristic. The counts suffice. Optimality would require lower bounds. The speculation about regular propagation at 5 has a separate proposed proof below. |

## Independent checks

### 1. Recovery and the intermediate orders

Use the accepted extension in [fields §2](../X165/fields.md#L30). In particular $dp=0$ and $F$ is constant on the core, $A\ne0$ nearby, $K,A\in C^{r-2}$, $\Psi\in C^{r-1}$, and the longitudinal winding has absolute value one. Set $Z_F=B\times\nabla F$. The vector triple product gives
$$
 Z_F\Psi=F KF-A BF=-A BF.
$$
At a curved core point $\nabla F=2F\kappa N$ and $Z_F$ is a nonzero binormal. Differentiating there gives $A\,d(BF)(Z_F)=-D^2\Psi(Z_F,Z_F)$ since $d\Psi=BF=0$. Hence $dF$ and $d(BF)$ restrict to a basis on the normal plane. For the magnetic flow $\Phi_t$, the derivative of $d(F\circ\Phi_t)$ at $t=0$ is $d(BF)$. The coframe $\alpha,dF,d(F\circ\Phi_t)$ is invertible on a patch for one fixed small $t\ne0$.

Its evaluations on $K/A$ are $(1,0,0)$ by leafwise commutation and preservation of $F$. For the regularity count keep $t$ fixed. The coframe is $C^{r-1}$, so inversion and transport by $D\Phi$ give that class throughout a tube. On a transverse plane the return of $K/A$ near the core period is $C^{r-1}$ by transversality. Every such orbit returns in a single turn, in time $2\pi |A|$. The sign is fixed, and propagation from the section by the same flow gives $A$ in space. This recovers $K$ and then $d\Psi\in C^{r-1}$. In the weaker-label variant use [fields §4](../X165/fields.md#L87) after establishing the coframe. The recovered definite primitive supplies the new regular label locally.

For the direct count the signed Hessian integral costs two derivatives of $\Psi$, the area density one more. The plane ratio for longitude speed, two angular changes, radial integral and inversion preserve $C^{r-3}$ at $r\ge4$. At $r=3$ the first chart is $C^1$, the density is positive continuous and the angular change has strictly positive continuous angular derivative on each punctured circle. The radial map is strictly increasing in radius. The shifts and inverses are continuous through zero, and the joint identities along each leaf follow by angular differentiation. This alone does not justify differentiating that chart radially after flattening. At $7,8$ the direct inputs of [X165 disk §4](../X165/disk_regularity.md#L52) hold at $m=4,5$. At 8 the unreduced pressure equation for $u=U\cdot\nabla H$ uses at most $2+3+2=7$ derivatives of $U$ or $B$ and eight of $H$. The degree-five start uses six on $K$. All are available independently of the new trace count.

### 2. Transverse expansions and exact row scope

For $m=4,5$ write $h=|z|$. Uniform $E_j$ means errors $o(h^j),o(h^{j-1})$ in value and first disk derivative. All families here have continuous coefficients on compact parameter sets. For a centered change the argument is $O(h)$, so substitution and the chain rule preserve the two estimates. For an inverse, substitute its inverse polynomial into the map, use the local Lipschitz inverse on values, then invert the derivative matrix at the true inverse. This needs only uniform invertibility near the center. For a product $ab$ with $a\in E_{j-1}, b\in E_j, b(0)=0$, the largest new derivative errors are $o(h^{j-2})O(h)$ and $o(h^{j-1})O(1)$. Radial dilations by factors at most one and the compact weighted rotation integrals preserve both estimates.

In the first section chart $z=T(v)v$ with $T$ the positive square root of the integrated signed Hessian, $T\in C^{m-1}$. The linearization of the square equation is invertible since the eigenvalue sums are positive. In particular
$$
 Dz=T+(DT)[\,\cdot\,]v\in E_{m-1},
$$
including a derivative estimate for **this matrix** since $DT\in C^{m-2}$. Thus $v(z)\in E_m$ and $Dv(z)\in E_{m-1}$ by matrix inversion and substitution. The section density uses $(FK\cdot n_0)\det Dv$ with the first factor evaluated at the inverse point. It has $E_{m-1}$. The ratio of the normal components of $B/F$ and $K$ needs no Jacobian, and has $E_m$.

Using [X162 geometry §4](../X162/geometry.md#L124), the flattening multiplies the original vector by a rotation matrix in $E_{m-1}$, giving $E_m$ in both directions. The re-expressed longitude speed still has $E_m$. Its centered angular primitive vanishes at the origin, so multiplying by the inverse angular speed in $E_{m-1}$ gives a longitude shift in $E_m$. The flux multiplier in $E_{m-1}$ also multiplies a vanishing coordinate. The final speed has $E_{m-1}$. Taylor expansion of the $C^m$ section flow in both time increment and initial point is uniform on the longitude circle. It gives $X,B\circ X\in E_m$, the required derivative expansions and at least $E_{m-1}$ for $(\operatorname{curl}B)\circ X$. All actual changes are at least $C^{m-2}$, hence $C^2$, and polynomial flux translations can be included before the flow evaluation.

I checked the last degree against [X165 disk §§4,6](../X165/disk_regularity.md#L52). The meridian curl $C_d=J(X)\cdot(X_u\times X_v)$ equals $I_\psi-\partial_\theta\beta$ here with $\beta$ the radial covariant coefficient. Angular averaging and centered inversion give $I_\psi$ and centered $\beta$ through $m-1$. Integration supplies $I$ through $m+1$, in particular $I_6=[h^4]\langle C_d\rangle/6$ at P6. Pressure differentiated on a diameter by force and divided by its signed coordinate gives $p_\psi$ through $m-2$. The mean force equation integrates to give $G=A/g$ through $m$. The unknown next pressure coefficient is unnecessary since in the centered source $p_\psi$ multiplies $S-\langle S\rangle=O(h)$, $S$ the volume density. A nonzero leading transported term has a fixed nonzero double Fourier coefficient at every sufficiently small radius, forcing the same rational $w=\iota-N$ there. Otherwise keep variable transform jets.

With $W=SB(X)$, integration of $X_l=W-\omega\partial_\theta X$ identifies the actual longitudinal derivatives of the shape coefficients. In the terminal circulation remove $W(0,l)\cdot d_zX$ and the mean radial form, both closed. The factor $W-W(0,l)=O(h)$ buys the last degree and $(S-1)\langle\beta\rangle d\psi$ has components $o(h^m)$ in the polynomial mean gauge. Integrating on scaled loops gives the homogeneous curl equations with no differentiation of a little-oh remainder. Curvature and torsion are analytic along the core by [magnetic time](../X165/disk_regularity.md#L11). Riccati and the nonzero shape pivots of §4 then supply longitudinal derivatives to all required orders.

Thus P5 contains $Q_2,C_{32},Q_3,C_{43}$ as well as $C_{42},Q_4$. Apply [X161](../X161/theorem.md#L9) with its independent curvature and clock and algebraicity over those coordinates, or the [first X165 reduction](../X165/REVIEW_1.md#verdicts) for both early pairs. The stronger P5 conclusions use the other rows. P6 adds $C_{52},C_{53},C_{54},Q_5$, allowing the full quartic input. The [four cases](../X162/disk.md#L134) cover all real data. Once curvature and torsion are constant, the fixed vector $\tau T+kL$ pairs with total displacement to give $\tau$ times length. Hence $\tau=0$ and the center is fixed.

### 3. Fifth derivative traces and actual rotation

Use [X154's variations](../X154/continuation.md#L37). Here $D=B\cdot\nabla$, $M_{ij}=\partial_jB_i$, $H=p+F/2$, $c=DB=\nabla H$, $a=B\cdot R/A$, $U=aK-R$, $V=[R,B]$, $u=c\cdot U$, $d=Du$, and $G$ now denotes $\nabla D^2H$. At $r=6$, $U,V$ are $C^5$ by their definitions, including the definition of $V$ using the affine $R$. Commutation, $KH=0$ and skewness of $\nabla R$ give
$$
 Da=-u/A,\quad DU=MU+V-(u/A)K,\quad DV=-MV-\nabla u .
$$
For the last identity differentiate $DB=\nabla H$ under the Euclidean rotation and use $RH=-u$. Also $B\cdot U=0$, $B\cdot V=-UF/2$, $\operatorname{div}V=0$ and
$A\operatorname{div}U=K\cdot DU-(MK)\cdot U+(u/A)|K|^2$. Substituting $DU$ makes this a zeroth-order row with at least $C^4$ coefficients.

**Regularity gains.** From $\operatorname{div}B=0$, $\Delta H=\operatorname{tr}M^2$. Thus $H\in C^{6,\alpha}$ locally for $0<\alpha<1$ since the source is $C^5$. Applying $D$ to the trace and using $DM=\nabla c-M^2$ gives
$$
 \operatorname{div}Dc=D\operatorname{tr}M^2+\operatorname{tr}(M\nabla c)
 =3\operatorname{tr}(M\nabla c)-2\operatorname{tr}M^3.
$$
The curl of $Dc=\nabla DH-M^\top c$ uses only products of first derivatives of $B,c$, with the sign in [line 137](result.md#L137) since the second derivatives of $B$ cancel by symmetry. Thus the two data are $C^{4,\alpha}$ and $\Delta(Dc)$ is $C^{3,\alpha}$. A second interior estimate gives $Dc\in C^{5,\alpha}$.

Consequently $b_1=\nabla DH=Dc+M^\top c\in C^5$, $d=b_1\cdot U+c\cdot V\in C^5$, $P=2Dc\in C^5$ and $G\in C^4$ from $D^2H=|c|^2+B\cdot Dc$. The extra derivative needed on the **trace** of $G$ follows by expanding
$$
 \Delta D^2H
 =2\operatorname{tr}((DM)^2+M D^2M)
 +D(2M:\nabla c+\Delta B\cdot c)
 +2M:\nabla^2 DH+\Delta B\cdot b_1 .
$$
Indeed $D\nabla c=\nabla Dc-(\nabla c)M$ and $D^2M=D\nabla c-D(M^2)$ are $C^4$. Also $D\Delta B=\nabla\operatorname{tr}M^2-[\Delta,D]B$ is $C^4$. The display is $C^4$, so $\Delta G\in C^3$. This verifies the claimed gain without a fifth ordinary derivative of $G$.

**Order of reduction.** Write $S=M:\nabla^2$, $T_V=\operatorname{tr}(M\nabla V)$. The divergence of the $V$ equation gives $\Delta u=-2T_V$. A magnetic derivative on $\nabla V$ gives $\nabla DV-(\nabla V)M$, so $DT_V=-Su+E_1$ with exactly [line 165](result.md#L165)'s first-order $E_1$. Since $[\Delta,D]=2S+\Delta B\cdot\nabla$, this gives $\Delta d=4Su+E$ with $E=\Delta B\cdot\nabla u-2E_1$. Its coefficients are $C^4$. Commuting once more gives
$$
 \Delta Dd=6Sd+4[D,S]u+DE+\Delta B\cdot\nabla d,\qquad
 Dd=G\cdot U+P\cdot V-c\cdot\nabla u.
$$
In $\Delta Dd$ replace $-c\cdot\nabla\Delta u$ by $2c\cdot\nabla T_V$. Product terms with $G$ require just $G,\nabla G,\Delta G$. In $DE$ reduce $D\nabla u$ to $\nabla d-M^\top\nabla u$ and $D\nabla V$ as above. The only new second derivatives there are of $u$. The commutator $[D,S]$ has order at most two. Thus the reduced second-order equation (6) has $C^3$ coefficients, even though the unreduced left side immediately supplies only two continuous derivatives.

Apply $D$ to this reduced equation. Commute it into $\Delta U,\Delta V$ and use the first two variation equations and $\Delta u=-2T_V$. These terms cost at most two derivatives of the variations. The third-order parts of $2D(c\cdot\nabla T_V)$ and $-6D(Sd)$ are respectively $-2$ and $+6$ times $c\cdot\nabla(Su)$. Differentiating the Hessian of $u$ by $D$ produces the Hessian of $d$ modulo order two. This proves (7) with $C^2$ coefficients in the lower terms. All of these differentiations are classical. Now take degrees $5$ in the pairings and $u,d$, $4$ in the first-order equations, $3$ in (4)–(6) and $2$ in (7). Products involving lower jets are bounded by $C|j^4(U,V)|$ uniformly.

**Starting jets first.** Choose $R$ by the value and orientation of $K$ on the circle. The averaged defect $h=\langle J\cdot B/F\rangle_K-J\cdot B/F$ is $C^5$ by integrating the $C^5$ flow, and obeys [X154 (80)](../X154/circle.md#L44) by [X162's undivided identity](../X162/geometry.md#L35). Definiteness supplies nonzero speed near the circle. In the cylindrical induction at degree $j\le4$, (81) and divergence at $j-1$ and the azimuthal row at $j$ first leave only the vertical $f(\phi)x^j$. The time-$2\pi$ identity makes its mean zero, using the linear shear for $j=1$. Equation (82) at $j-1$ uses at most $j+1$ derivatives of $K$ and $j$ of $h$. The first step gives $f'=-2a_{\rm cyl} f$, hence zero by the mean. The resulting rotational first jet makes the linear field ratios constant. In (83) the nonzero Fourier modes at $j=2$ fail the linear eigenvector test, and for $j=3,4$ the eigenpolynomial vanishes along the transverse line $x=0$, hence everywhere by its linear flow. The nonzero transverse coefficient used here follows from $\nabla\Psi=B\times K$ **after** first-order agreement. This gives $K-R=O(r_\perp^5)$ and $h=O(r_\perp^4)$. Tangential differentiation of the vanishing transverse coefficients, and the $O(r_\perp)$ transverse part of $B$, give zero 4-jet of $V=[B,K-R]$. The same holds for $U$ directly.

**Frozen system.** At each point near the circle use degree-five Taylor polynomials with factorials. Modulo lower jets the polynomial $S u_5$ is a cubic killed by $B\cdot\nabla,c\cdot\nabla,\Delta$ by the first-order rows, (7) and (4). These three outputs control the cubic since $B,c$ are independent and a harmonic cubic in just one coordinate vanishes. Thus $S u_5$ and $\Delta d_5$ are controlled, the latter by (5). Taking polynomial traces of (2) and (6) now gives [X154 (10)–(11)](../X154/continuation.md#L154) for $W=\Delta U_5$ and $Z=\Delta V_5$. This last trace acts on an already extracted polynomial.

At the circle use the frame $(N,L,T)$ and coordinates $(x,y,t)$ with $B=bT$, $c=c_0N$, $\nabla F=2c$, $Dc$ tangent. Write $a_N=M_{NN}$ and $\beta=M_{NL}$. Now $\partial_LK=\partial_LR=0$, so $\Psi_{LL}=-(A/b)\beta\ne0$. Also $(b_1)_L=c_0\beta$. In the exact kernel, magnetic derivatives remove $t$, and the algebraic rows and divergences leave
$$
 W=(0,e x^3,0),\qquad Z=(-\beta e x^3,3\beta e x^2y+f x^3,0).
$$
Compute the remaining trace as the divergence of the frozen $MZ$. In (11) the $y,x$ coefficients on $e,f$ give the matrix
$$
 \begin{pmatrix}12c_0\beta^2&0\\6G_L-24c_0 a_N\beta&12c_0\beta\end{pmatrix}.
$$
Its determinant $144c_0^2\beta^3$ proves injectivity for **every** allowed specialization. The two left inverses persist by continuity and compactness, giving $|\nabla^3\Delta(U,V)|\le C|j^4(U,V)|$ in a tube. At $\beta=0$ only $6G_L e=0$ remains. In fact for rotational first jets $L$ is fixed, $D((b_1)_L)=0$ and $(b_1)_T=0$, so $G_L=(ML)\cdot b_1=c_0(a_N\beta-a_N\beta)=0$. Even the azimuthal vacuum $B=c_*\nabla\phi$, $K=\partial_\phi$ away from its central line has $\beta=G_L=0$ on a circular orbit. Its primitive is constant. This tests the auxiliary assertion outside definiteness.

**From jets to equality.** The $C^5$ array $(U,V)$ starts with $|\nabla^i(U,V)|\lesssim r_\perp^{5-i}$ for $0\le i\le4$. I checked [X165 rotation §2](../X165/rotation.md#L30) with this input. At exponent $d+1/2$, $d\ge4$, each third derivative has Laplacian $O(\rho^{q-3/2})$ for $\rho$ the distance to any chosen core point and $q=d-2$. The order-$q$ Newton moment costs $\int_0^R s^{-1/2}ds$, and the outer error costs $O(\rho^{q+1}\int_{2\rho}^R s^{-3/2}ds)$, with one power less for its gradient. Scaling the inner region gives the same bounds. Integration gives a degree-$d+1$ leading polynomial with error estimates through derivative four, uniformly in the center. Its third derivatives are harmonic, so the polynomial is harmonic by degree. Shifting the base point on the circle shows tangent independence by uniform convergence.

The leading $DV$, pairing and divergence equations leave only a binormal component of $U$ depending on the normal variable, zero by harmonicity. Divide $DU$ by $r_\perp^{d+1}$ at fixed scaled normal coordinates. Testing the longitudinal derivative by parts costs $O(r_\perp^{1/2})$, as does the transverse term by tangency. The continuous limit of the scaled $V$ is zero. This iterates to arbitrary decay through order four. For $Y=j^3(U,V)\in C^2$ the trace bound gives $|\Delta Y|\lesssim |Y|+|\nabla Y|$. The half-integer multiplier in [X154 (12)](../X154/continuation.md#L204) controls the weighted value and first derivatives. The inner cutoff errors tend to zero for each fixed weight by this decay, the lower terms absorb on a small ball, and increasing the weight kills $Y$ inside the outer cutoff. On a smaller saturated tube $R=aK$, divergence gives $Ka=0$ and equality of the two least periods with $a$ near one gives $a=1$.

### 4. Regular continuation

I rederived the normalized equations for $U=aK-R$ directly from check 3. With $Z_1=DU$ the second one is
$$
 D^2 U=-\nabla u+(\nabla c)U-2(u/A)MK-(K/A)((Dc)\cdot U+c\cdot Z_1).
$$
Together with the displayed divergence in check 3 this gives [S6 (normalized)](../../rounds/R22/strategy/strategy.tex#L573) without dividing by the relative phase speed or differentiating any transported defect. The divergence row is used twice along $B$, the second row once, and the weight through $\Delta^2 s$. The interpolation acts on $j^1U$, so three derivatives of $U$ suffice. At $r=6$ all these derivatives exist with room to spare. The [detailed check](review/bands.md) includes the weighted absorption and recounts the two brackets, $E',S',y''$ and closure for an open resonant interval.

Nonconstant strength and $A\ne0$ give transversality on a whole $K$ circle of the frontier. The local estimate uses equality on the open known side. Compactness and the two least periods give equality on a saturated patch. Magnetic-time analyticity extends it on each nonzero-speed leaf. On a whole zero-speed interval the two-strength test gives $dp=dA=0$, so $B/F=K/A$ has a common return. [S6](../../rounds/R22/strategy/strategy.tex#L648) then gives an azimuthal field. The patch identifies that rotation. Continuity deals with the remaining speed zeros. This excludes an endpoint in the component. Equality also holds by continuity on an included bounding torus with $A=0$, without a conclusion on its far side.

### 5. Normalized witness

Suppose near a single embedded closed magnetic orbit that $B\ne0$ is solenoidal $C^r$ MHD, $r\ge2$, and $u$ is solenoidal $C^1$, commutes with $B$, satisfies $B\cdot u=1$, is parallel to $B$ on the orbit and kills $F$ or equivalently $p$. Indeed $B(B\cdot u)=u(F+p)$. The form $(B\times u)^\flat$ is closed by the two divergences and commutation. Its period on the orbit is zero, so it has a $C^2$ primitive $\Psi_u$ on a tube. Require definite transverse Hessian at one point. Since $B\Psi_u=0$ and $d\Psi_u=0$ on the orbit, the linearized flow transports this definiteness everywhere on it.

Strict signed growth along every small normal radius, uniformly by compactness, gives nested regular tori. On them $B,u$ span the tangent plane, implying leafwise pressure and hence $dp=0$ on the orbit by opposite rays. There $u=B/F$, so $BF=0$. At a curved point $Z_F\Psi_u=-BF$ gives the same invertible coframe as in check 1, already at $r=2$. Its evaluations on $u$ are $(1,0,0)$ by commutation. Transport recovers $u\in C^{r-1}$ and $\Psi_u\in C^r$.

The nonzero normal strength gradient there gives variation on every small torus. With label $\Psi_u$ the two leaf coframe pairings of $u$ are constant, $1,1$ up to orientation. A constant irrational direction in the period angles would make strength constant by density. Thus $u$ has rational direction, fixed on this interval by continuity, and $F$ descends to a primitive phase. This proves the actual angular hypothesis. Normalizing the primitive translation gives $u=K/A$ off the core, and [fields §4](../X165/fields.md#L87) gives the extension of $K,A$. Hence $d\Psi=A\,d\Psi_u$ and the critical Hessians are nonzero multiples. This verifies the local P5 and P6 consequences without assuming a supplied punctured foliation.

## Errors and overstatements

* [Result lines 174, 280](result.md#L174), [kernel.py lines 78–87](checks/kernel.py#L78) and [notes](NOTES.md). At $\beta=0$ the reported rank 59 is generic with $G_L$ still a free nonzero symbol. The exact ranks are 59 for $G_L\ne0$ and 58 for $G_L=0$, given the other frozen assumptions. The script tests only rank loss in this specialization. Its final nonzero-kernel statement is correct. The proof at $\beta\ne0$ uses the triangular elimination, since no generic rank test alone excludes exceptional parameters.
* [Lines 86, 99–101](result.md#L86). Use the Hessian of the **signed** difference to handle a negative definite primitive. The last $J$ in the ledger is electric current, distinct from the averaged density above it. Write $C^{m-2}\subseteq C^2$ for $m\ge4$. These are notation corrections.
* [Lines 12, 180, 185, 254–263](result.md#L180). The stated orders are sufficient. Several individual estimates have slack, for example the initial exponent 5 exceeds $4+1/2$ and the weight requires only four derivatives of the regular label. No minimality or impossibility of another construction follows.
* [Line 235](result.md#L235). In the weak symmetry-field system commutation already follows by taking the curl of $B\times u=\nabla p$ with both divergences zero. Leaf-constant pairing and an appropriate nontrivial tangential witness on each torus remain substantive. The normalized witness has its own cross-form primitive, which need not be pressure.
* [Lines 46, 138, 295–296](result.md#L138). The library catalogue alone does not verify a theorem. I checked [Hartman, Ordinary Differential Equations, Ch. V §4, Thm 4.1, p. 100](https://epubs.siam.org/doi/10.1137/1.9780898719222.ch5) for initial-data derivatives. Higher joint time derivatives follow recursively from the autonomous ODE. The missing reference is [Gilbarg–Trudinger, Elliptic Partial Differential Equations of Second Order, 2001, §6.4, Thm 6.17, p. 109](https://link.springer.com/chapter/10.1007/978-3-642-61798-0_6). It applies to interior $C^2$ solutions with $C^{k,\alpha}$ source and coefficients, here $k=4,3$ and constant Laplacian coefficients. [Lemma 4.4, p. 57 and Thm 4.6, p. 60](https://link.springer.com/chapter/10.1007/978-3-642-61798-0_4) give the potential and Poisson estimates at the base Hölder order. Use Thm 6.17 directly for the higher orders.

## Reproduction

I checked the submitted evidence and local sources against Git's tracked paths. I ran exact copies of [identities.py](checks/identities.py) and [kernel.py](checks/kernel.py) sequentially from the repository root, with no changes to the originals.

~~~sh
export SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3
dir=swarm/M184/review
for test in identities kernel
do
    cp "swarm/M184/checks/$test.py" "$dir/$test.py" || exit 3
    time swarm/sw run M184 "$dir/$test.py" > "$dir/$test.txt" 2>&1 || exit 3
    printf 'exit 0\n' >> "$dir/$test.txt"
    cmp "swarm/M184/checks/$test.txt" "$dir/$test.txt" || exit 3
    rm "$dir/$test.py"
done
time swarm/sw run M184 "$dir/trace.py" > "$dir/trace.txt"
~~~

Wall times were **44.129 s**, **2.442 s** and **0.357 s**, respectively. All exited zero. After recording the successful exit as in the originals, both comparisons matched byte for byte. The first program reports 27 exact checks on fixed polynomial inputs and two equilibria, with the Solov'ev test away from the cylindrical axis. The second reports generic ranks 60 and 59 and five rational specializations of rank 60. The proofs above give the universal statements. My [independent elimination](review/trace.py) checks the two remaining columns by the transverse divergence of the frozen flux. [Output](review/trace.txt). No cluster work is needed.

## Relation to the graph

Proposed text for the merge follows. Use the full real filling hypotheses under **Scope** for items 1–3. The improvements concern finite input regularity. They preserve the earlier smooth results.

1. **Definite recovery. ACCEPTED, extension of 5a3f3149.** In a filling with $B,s\in C^r$ ($s$ only off the axis), integer $r\ge3$, if the extended canonical primitive has definite transverse Hessian, then $A\ne0$ near the axis and $K/A,K,A\in C^{r-1}$, $\Psi\in C^r$ through it. Independence of the two strength measurements follows at a curved point. Evidence in [M184 §1](result.md#L30), [X165 fields §§2,4](../X165/fields.md#L30) and check 1.
2. **Finite real disk. ACCEPTED, extension of 75fd8d98 and b29712d1.** In the same definite case $C^5$ supplies P5, $C^6$ supplies P6, including the common clock and the initial rational plateau when a tested transported degree is active. Thus at $C^5$ the first pair vanishes, an active quadratic is restricted to the matched conic and the core is circular if $p_\psi(0)=0$. At $C^6$ the Frenet curvature, torsion and tilt are constant and the closed core is circular for arbitrary pressure slope. Evidence in [M184 §2](result.md#L62), [X165 disk §§4–6](../X165/disk_regularity.md#L52) and check 2. The implications use existing dd58d814 with its hypotheses, the earlier X165 simplification, cba99382, 4211353a, 497c0ed0, e775be49, dca0c785 and b2332274.
3. **Definite local equality. ACCEPTED, finite version of the local part of 809fb40f.** In this definite filling at $C^6$ the primitive translation equals one Euclidean unit rotation on a core neighborhood. Evidence in [M184 §3](result.md#L127), [X154 circle](../X154/circle.md), [trace proof](../X154/continuation.md#L37), [X165 rotation §2](../X165/rotation.md#L30) and check 3.
4. **Regular propagation. ACCEPTED, finite nonzero-pairing part of 22ddbfcd and b018fce0.** On a connected angular interval of the same regular tori with $B,s\in C^6$ and $A\ne0$, $K=R$ on an open shell implies $K=R$ throughout for the same unit rotation. An open interval of zero relative phase speed is azimuthal about one fixed line. No core hypothesis in this step. Evidence in [M184 §4](result.md#L194), [S6](../../rounds/R22/strategy/strategy.tex#L553), [X165 magnetic time](../X165/disk_regularity.md#L11) and check 4. Use the finite time result of X165 for the extension of 6102a54e. No lower count here for 776ed0e6.
5. **Normalized witness with current allowed. ACCEPTED, extension of X165's witness recovery.** Near a closed embedded magnetic orbit of nonvanishing solenoidal $C^r$ Euclidean scalar MHD, $r\ge2$, let $u$ be a $C^1$ solenoidal commuting field with $B\cdot u=1$, $uF=0$ (equivalently $up=0$), parallel to $B$ on the orbit. If the local primitive of $(B\times u)^\flat$ has definite transverse Hessian at one orbit point, then $u\in C^{r-1}$ and the primitive is $C^r$ near the orbit. Its small levels give a definite angular filling there with $u=K/A$. The local conclusions of items 2 and 3 apply at the same orders. Evidence in [M184 §5](result.md#L220), [X165 fields §3](../X165/fields.md#L55) and check 5. The vacuum nonexistence statement 2f15dd88 has different hypotheses.

The two scripts, rank correction, direct intermediate counts and survival table are supporting evidence. I propose no separate fact for them. The two new referee extensions below should await independent review.

## What it answers

The [brief](BRIEF.md) targets a real issue for [R23](../../rounds/R23/aim.md). X161 reduces the number of longitudinal identities in its branch, yet $C_{43}$ still uses shape degree four. M184 supplies that degree from a $C^5$ filling. It does not change the algebraic hypotheses of X161 or settle general nonzero-slope closure at P5 (b99627ae).

For [Question 1](../../OPEN_QUESTIONS.md#L25), if the definite $C^6$ filling has $A\ne0$ on the whole regular interval, one rotation preserves $B$ by commutation and every specified torus by tangency. The nearby rotational longitude has linking zero with the circular core, giving helicity $\pm(1,0)$ in the linking marking. Hence condition 4 of the [project goal](../../PROBLEM_STATEMENT.md) fails in this class, a finite extension of 9bf982ee and 8ecf4f4c. If $A$ vanishes, the conclusion here reaches only the adjoining component and its included boundary. The unrestricted finite theorem of X165 retains its own higher requirements. Singular primitive ranks, missing isodynamic leaves (19da6db2), angular symmetry only in an interior shell (3899a3d5), weak QS alone and general $C^1$ rigidity remain outside this deduction.

## Tools and techniques

* A fixed magnetic-time translate of strength recovers the normalized generator while losing only one spatial derivative. The new witness application uses the same coframe.
* Controlling the derivative of the section Jacobian as a separate expansion permits averaging the area density. An alternative [whole-disk construction](review/disk.md) removes a finite Taylor polynomial before radial normalization and controls the last derivative multiplied by radius. **Referee CLAIM** for $X\in C^{r-1}$ and the speed lift in $C^{r-2}$ at $r\ge3$ after recovery.
* Commuting the Laplacian before taking more derivatives isolates the trace of the rough coefficient. On regular bands the special rotation variation also eliminates the transported coefficient from the normalized equations. [Direct calculation](review/bands.md). **Referee CLAIM** for propagation already at $C^4$ from an open shell on $A\ne0$.

## Open questions

1. In the definite $C^5$ setting, assuming the core is already circular (in particular at zero pressure slope), can one force actual local rotation with only $K,V\in C^4$?
2. At a regular zero of $A$, does $C^6$ suffice to propagate equality from an open side, even for an isolated simple zero with $dA\ne0$? This is separate from the phase-speed argument.

## Next steps

First check the two short referee extensions if a simpler finite proof is wanted. For the first open question, lowering the trace order by one leaves quadratic traces. After the first-order constraints there are still two scalar coefficients, while the analogue of (11) has only one constant output. Look for an additional relation from the periodic action before trying to repeat the harmonic improvement. For a global $C^6$ result in the definite case the most useful next test is the simple pairing zero in question 2.
