# X146 referee report

12 December 2026, submission through `c583149`. Repository lane, no dictionary required. I read the brief and first test, notes, result, all four proofs and the three scripts. I used [Question 2](../../OPEN_QUESTIONS.md) and the [round aim](../../rounds/R21/aim.md).

## Important

**ACCEPTED.** No member of either undeformed Jacobi vacuum family has even one regular torus of nonconstant angular Boozer strength in the specified chart, for **any** smooth filling. This includes parallel resonance, zero and nonzero finite $C$, isolated rational levels, rational intervals and identity return. The entire candidate torus must lie in the chart. Its filling may have a different axis.

Update the scope of the Sengupta evidence in **796115d9** and **2e5d241d** at merge. No accepted fact is overturned. In using the paper, allow ellipsoidal identity return for reflection phases. Nonzero shear is not a uniform hypothesis available across this family.

I give a separate **CLAIM** about local weak symmetry on open sets in [review/weak.md](review/weak.md). It needs another referee. It plays no role in the grade above.

## Verdicts

Throughout, use the undeformed potential of [Sengupta et al.](../../refs/vacuum_nested_surfaces.tex) 116–129, $0<k<1$, $m=k^2$, $K=K(m)$, $K'=K(1-m)$, real $\delta$, $\kappa L=4N_fK'$, integer $N_f\ge1$. The axis point $(u_0,v_0)$ is in the open geometric chart. Require $|x|,|y|<K$ with $x=\kappa(u-u_0),y=\kappa(v-v_0)$. Use $u>|v|$, $L=2\pi$ for the paraboloid. For the ellipsoid require $0<m_g<1$, $0<R=(u+v)/4<K_g=K(m_g)$, $|S|=|(u-v)/4|<K_g$, $L=8K_t=8K(1-m_g)$. Use the lane's notation unless indicated.

| Result and scope | Grade | Evidence |
|---|---|---|
| 1. Both Cartesian maps, metric, vacuum equations, positive toroidal speed, preserved radially increasing label with elliptic minimum, full regular contours, circulation and flux ribbons | ACCEPTED | [sections.md](sections.md) 5–57, paper 250–309, 331–335 |
| 2. On any compact regular torus of a smooth local first integral, a transverse generator transports the potential-time profile. One aligned real section excludes $C\ne0$. One unaligned section excludes parallel and $C=0$. All align precisely for $N_f=1,\ \delta=K'/2\bmod K'$. Even one alignment gives identity return where the circuit exists. | ACCEPTED | [BRIEF_NOTES.md](BRIEF_NOTES.md) first test, sections 59–72 |
| 3. Every full displayed regular level fails both angular tests, even at a single radius, with its displayed label or a regular relabeling | ACCEPTED | sections 74–109, [S5](../../rounds/R21/strategy/strategy.tex) 354–407 |
| 4. Separated forms (2)–(3), flux derivatives and actual return rotation $-L_b/T$ in the stated marking, closed-line relation (4) even for incomplete displayed levels, potential and magnetic periods, moments and the criterion using density | ACCEPTED | [periods.md](periods.md) 5–81 |
| 5. Paraboloidal formula (5) for $N_f=1$ and zero rotation for $N_f>1$. No nonzero constant-transform interval for ellipsoids. A zero interval occurs precisely for $\delta=N_fK'/2\bmod K'$, when return is identity. Otherwise irrational displayed levels are dense and every candidate torus and its labeling reduce to item 3. | ACCEPTED | periods 83–127 |
| 6. Lift dimension at least $n+r$ under the stated affine span and period hypotheses. Exclusion for parallel and $C=0$ on paraboloids and fully aligned ellipsoids with $2\kappa K_g/K$ irrational, without analyticity of the filling | ACCEPTED | [lift.md](lift.md) 5–27 |
| 7. Equations (7)–(11) and exclusion of translating profiles with $C\ne0$ for all remaining paraboloids, including closed lines | ACCEPTED | lift 29–111 |
| 8. Fully aligned ellipsoids with $2\kappa K_g/K$ rational. The rank test forces algebraic lines at a continuum of levels if the displayed label varies. Residues and, for odd integers, a degenerating period exclude them. | ACCEPTED | [commensurate.md](commensurate.md) 10–62 |
| 9. Any-filling theorem and exclusion of both two-torus variants and shells within these charts | ACCEPTED | [result.md](result.md) 3–20, items 1–8 |
| 10. Map, field, label, flux, transform, jets and inverse-pole samples at 66 working digits | CLAIM, numerical, reproduced | result 32, [checks.py](checks.py), [checks.txt](checks.txt) |
| 11. Three angular minors and three exceptional endpoint samples at 66 digits | CLAIM, numerical, reproduced | result 33, [section_checks.py](section_checks.py), [section_checks.txt](section_checks.txt) |
| 12. Two orbits each in one aligned ellipsoid and one rational paraboloid, 205-bit integration | CLAIM, numerical, reproduced | result 34, [orbits.py](orbits.py), [orbits.txt](orbits.txt) |

No missing step for 1–9 within these hypotheses. For 10–12 a certified numerical assertion would require outward error bounds, including quadrature and ODE truncation where applicable. None is used to prove the theorem.

## Errors and overstatements

* [periods.md](periods.md) 45. Apply $\alpha<H<\beta$ to each **nonaxial orbit** on a candidate torus. An alternative torus may contain the old axis as one orbit with $H=\alpha$. For instance with identity return, sweep a small section circle passing through the center. The arguments at 63–81 and in commensurate 28 use only nonaxial values in the interior of the image and remain valid.
* [NOTES.md](NOTES.md) 16. Read the ellipsoidal “precisely” assertion about identity return as an interval assertion, as in result 16. The proof by moments in periods 113 tests identical vanishing. I give an extra individual-level argument below.
* [Paper](../../refs/vacuum_nested_surfaces.tex) 155, 166. Interpreted over every permitted phase, the statements about isolated axes and nonzero ellipsoidal shear need qualification. At identity return every sufficiently nearby point lies on a one-circuit closed line, and the transform is identically zero there. This concerns isolation as a closed line. It does not remove the distinguished minimum of the paper's label.
* I found no error affecting the stated exclusion. In particular [result.md](result.md) 10 does not require the candidate to surround the paper's axis. No claim extends to Gardner profiles, across the chart boundary or to all vacuum fields.

## Independent checks

### Physical equations and the angular split

I started from the maps, log potential and label in the paper. I checked the period lattice and shifts against [DLMF §22.4, Tables 1 and 3](https://dlmf.nist.gov/22.4), the [imaginary transformation](https://dlmf.nist.gov/22.6.iv), [addition formula](https://dlmf.nist.gov/22.8.E1) and [derivatives](https://dlmf.nist.gov/22.13). DLMF uses modulus $k$ where the lane writes parameter $m=k^2$.

For the rotated paraboloid put $a_+=\cosh(u+v)$, $a_-=-\cosh(u-v)$, $t=\sin 2\zeta$. The monic cubic with these roots has quadratic coefficient $-2Z$ and values $2X^2,-2Y^2$ at $-1,1$ from the rotated map. This recovers the ordered roots. Signs of $X,Y$ give the angle. For the ellipsoid the squared components determine the monic cubic with roots $\lambda,\mu,\nu$ by its values at $0,m_g,1$. The sign of the last component fixes $S$ and the first two signs fix the quadrant of $T_g$. The ordering and monotonicities in the charts remove ambiguities at turns by continuity. Differentiating the paraboloid and using partial fractions for the ellipsoid gives
$$
 g=P^2(du^2+dv^2)+2PE\,du\,dv+D\,d\zeta^2,\quad
 D=(\lambda-\mu)(\mu-\nu)/4,\quad \det D\mathbf X=\sigma PD.
$$
I get $\sigma=-1,+1$ respectively by evaluating at $v=\zeta=0$ and $S=T_g=0$. The reciprocal Jacobi shift turns the second log derivative into $q$ at the real section. Continuing either real profile $j$ gives $(j\Lambda+i j'rc)/d_j$. Inverting $g$ on $(b,e,A)$ gives the field in sections 45. The mixed derivatives in $\operatorname{div} B$ cancel by analyticity, leaving just the stated first derivatives of the metric, which vanish in the required combinations.

For a direct label check put $t=r^2$ and $H=m\Lambda^2(q-p)^2/(d_p d_q)$. Writing $f(j)=(1-j^2)(1-mj^2)$ I obtain
$$
 H_p/d_q+H_q/d_p=0,\quad
 f(p)H_p/d_p+f(q)H_q/d_q+2\Lambda^2(p/d_p+q/d_q)H_t=0.
$$
These kill separately the $h$ and constant terms in $DBH$. The signs of the section derivatives follow from $c^2+mpqr^2>0$. On axis the two contributions to $A$ are $\Lambda^{-1},\Lambda/k$. Changing to amplitude gives the same integral $\pi/(2k)$ for each over a quarter. Contracting the signed volume with $B$ yields $PA$ on the transverse disk up to orientation and $-\sigma E b$ on the $(\zeta,u)$ ribbon.

On the proposed torus use its own label $s'$. Closedness of $B^\flat$ and of $\iota_B dA_{\rm surf}/|\nabla s'|$ follows from vacuum and the volume decomposition by $ds'$. The period determinant is the integral of the positive wedge. Normalization gives a degree-one covering, with commuting duals $Y,Z$ as in [S5](../../rounds/R21/strategy/strategy.tex) 65–85. A constant angular direction killing $F$ therefore gives either $YF=0$ or $(CY+Z)F=0$. No derivative of a QS equation off the torus is available or used.

Every section is met since the positive $\zeta$ speed makes the projection of the compact torus an open and closed subset of the circle. On a real section the potential is constant, so a section component is a closed $Z$ orbit. For $C\ne0$ the helicity angle has nonzero constant derivative on this orbit and covers the circle. Thus $G=BF$ cannot vanish throughout it. For $C=0$ all $Y$ derivatives are constant there. Directly $G=2A^3 E E_\zeta/D^3$. If $E_\zeta\ne0$, $E=0$ cannot contain a circle by the indicated monotone coordinate. Constant $F,G$ would give constant $E/D^{3/2}$ since $E_\zeta$ is constant along the section. The two partials in $l,n$ have signs $3n-l,n-3l$. At the ellipsoidal fold $S=0$, the only critical point type is a maximum in $l$ and minimum in $S$. A level circle in the convex chart would enclose an extremum. This proves both exclusions. The spacing of real sections and of metric reflections yields item 2. At any common reflection the transverse ODE is odd about it. Uniqueness and periodicity undo the first half-turn on the second.

### A displayed contour

At $\tau=0$ take the section tangent $(1/\dot p,1/\dot q,0)$. Its derivative of $F$ is $A(4D-A D_t)/D^2$ with $t=p$. Combining with $F_\zeta=-A^2D_\zeta/D^2$ and the signed volume gives exactly sections (1). Strict radial monotonicity supplies the point on the negative $y$ ray. On the continuation of $x$, $q=t+s>1/k$ has a unique regular inverse there, including at the two turns of $p$. The real contour supplies a germ in $x$, so no inversion of $p$ at a turn is needed. At the end both simple-pole residues are $1/(k\kappa)$.

The imaginary parts of $u_*\pm v_*$ in the first web are $\pi/(2N_f)$, and $\Re(u_*-v_*)>0$. In the second web $\Im R_*=\Im S_*=K_t/(2N_f)$. The addition formula in that strip has a positive denominator. The real and imaginary parts vanish respectively at multiples of $2K_g$ and at odd multiples of $K_g$ in the real argument. The squared values there are negative and $1/\mathrm{dn}^2(\Im R_*|1-m_g)$ respectively. They miss all finite branch values $0,1,1/m_g$. This verifies the strip test, including $N_f=1$. In both charts $D$ is finite with order $j=0$ or 1 in $1/t$, whereas (1) needs $4+2j=0$ or order at least three. At alignment $D_*\ne0$. For parallel resonance I get, after clearing $PD$ in sections 104–106,
$$
 4P(\dot p^2+\dot q^2)-8E\dot p\dot q-2PA(\ddot p+\ddot q)
 -\frac A D\big[(P\dot p-E\dot q)D_u+(P\dot q-E\dot p)D_v+PA D_{\zeta\zeta}\big]=0.
$$
The last term has order at most $t^3$. The fourth-order coefficient is $-8(k\kappa)^2(P_*+E_*)$, nonzero even at $P_*=0$.

### Separation, return and the transform

I matched the coefficients of $\lambda,\nu,\mu$ in $\iota_B\mathrm{vol}$ using $dx\wedge dy=-da\wedge dd/2$. After extracting $\sigma/(4\kappa^2)$ they give $ds\wedge\omega_j$ as in periods 23–29. All equal weights give zero. Each coefficient two-form is closed separately by the two metric derivative identities, valid with arbitrary weights. This argument is algebraic in the weights and does not require a nonsingular metric when two coincide. Where $(s,a,\tau)$ are coordinates the coefficient of $da$ on the level is thus independent of $\tau$, and likewise for $d$.

Here is an independent derivation of the separated square without complex addition in the transverse variables. At $\tau=0$ put $L_0=(p'+q')/(p+q)=-2s_d/A$. At fixed $a=x+y$ the quartic gives
$$
 2\partial_d L_0=\frac{(p''-q'')(p+q)-(p'^2-q'^2)}{(p+q)^2}=m(p-q)(p+q).
$$
Consequently $\partial_d(H-L_0^2)=0$. Evaluate at $d=0$, $p=\mathrm{cd}(a/2)$, $q=1/(kp)$, to get
$$
 Q(a)=\beta\left(\frac{1-kp^2}{1+kp^2}\right)^2 .
$$
Changing $y$ to $-y$ gives the other square. Closedness extends the squares off the section, then analytic continuation handles vanishing coordinate Jacobians. The quartic gives $Q'^2=Q(Q-\alpha)(\beta-Q)$. This even nonconstant solution starts at $\alpha$ and turns at $\beta$ at $2K$. It coincides with the logarithmic-derivative representation in periods 14–17 by the differentiated cubic and initial values. The shifts give periods $4K,2iK'$ and one double zero and pole at $iK',2K+iK'$ respectively. For instance $p^2$ has degree two on the cell doubled in the imaginary direction, and $1+kp^2$ has two simple zeros there. The function $\Lambda^2/(r^2 c^2)$ obeys the same cubic in $z$ and has data $\beta,0$ at $z=2K$, since $r^2(K'/2)=1/(1+k)$ unambiguously for modulus squared $1-m$. This independently checks the last square. The positive discriminant in periods 45 at that midpoint gives $H<\beta$ on every orbit completing a circuit.

Simple turns present no singularity on the covered curves. On a section the weighted form is $(\lambda-\nu)\omega_a$, nowhere zero on its tangent. Counting the two intersections $a=0$ on opposite rays gives one traversal. On the positive $x$ ribbon the transverse square roots have fixed positive sign and no winding. I obtain $2\pi I'=T/(4\kappa^2)$, $2\pi J_{\rm pol}'=-\sigma L_b/(4\kappa^2)$, so the paper's signed $J_{\rm pol}'/I'$ is $-\sigma L_b/T$. The angular increment in the lane's section orientation is $-L_b/T$ modulo 1 by closing the trajectory with a section arc and integrating the closed form. Thus the denominator of a rational rotation gives the least circuit count. Independently, $dt_{\rm mag}=D\,d\tau/(\kappa A)$ and $d\Phi=F\,dt_{\rm mag}$ give both moments and the quoted period, and the commuting transverse generator transports entire line profiles.

For a closed line even in a partial displayed level, the unweighted toroidal integral is zero by opposite adjacent quarters. The other two periods have equal unsigned fundamental value, hence opposite winding numbers. Nonzero winding visits both whole ovals, making the weights regular on them. Zero winding integrates a regular differential to zero even on an open arc. This proves (4), including the case where $T$ is unavailable. If $s$ varies on a compact invariant torus, regular values of its restriction give circles tangent to the nonzero field. Uncountably many such values force a fixed analytic relation by countability of the integers and an interior accumulation point on a regular interval. If $s$ is constant, strict radial monotonicity makes the compact section a full graph over directions. Nearby full displayed tori fit in any given neighborhood by compactness. Dense irrational levels there force any smooth first integral to be a function of $s$ by continuity, with nonzero derivative for a regular replacement. This last step is needed even at a single rational leaf.

For the paraboloid the alternating geometric sum against $\exp(i\pi\tau/(N_fK'))$ has ratio $-\exp(i\pi/N_f)$, giving zero unless $N_f=1$. I checked the slit integral with $+i\sqrt{Q-H}$ on the right edge. The continuation above the slit is positive, the lower lip negative. Across the horizontal pair the numerator and denominator both change sign, and the orientations cancel. The two vertical contributions sum to
$$
 4\cosh(2K/\kappa)\int_0^{K'}\frac{\sin(\pi\tau/K')}{\sqrt{Q(z)-H}}\,d\tau .
$$
This is twice the upper lip integral. Taking the even part of $\lambda-\nu$ then gives (5) with the stated normalization. There is no hidden contour pole at a corner.

On the ellipsoid the alternating sum $w$ has real period group $2K'\mathbb Z$ by the pole positions and opposite principal parts at neighboring poles. It is even about $c_0=\delta-N_fK'/2$. Reflection at zero is equivalent to $2c_0$ being a period. Folding the integral and taking moments in $1/t$ as in periods 101–113 is valid since the weight at $H=0$ is integrable at both ends. This proves the zero-interval assertion.

For the nonzero ratio, first approach the real pole $a_p=4\kappa R_0$ if $a_p\le2K$. For $a_p<2K$ the integral diverges at least as $(Q(a_p)-H)^{-3/2}$ from the double pole. At equality the model numerator is $(\beta-t)^{-1}$ and gives a term of order $(\beta-H)^{-1}$. Neither fits the toroidal integral. If $a_p>2K$, I checked the endpoint comparison by writing the two analytic numerators as Taylor series in **the same** variable $t-\beta$. In the first integral the odd part in $2K-a$ contributes an analytic function by $x=\epsilon+u^2$. For the remaining monomial $(t-\beta)^j$, both integrals have log multiplier
$$
 (-1)^j\binom{2j}{j}4^{-j}\epsilon^j,\qquad \epsilon=\beta-H.
$$
Indeed the large-$x/\epsilon$ expansions of the two local kernels have coefficients $(\pm1)^j\binom{2j}{j}/4^j$ at $x^{-1-j}\epsilon^j$. Equivalently the boundary recurrence in periods 119 gives this coefficient and bounds the analytic remainders by a convergent geometric majorant. Thus every Taylor coefficient must match up to the same factor. Continuing after canceling the common weight gives the reflected $P_e$ identity in periods 121–125. Its $\lambda$ pole at vertical distance $2\kappa R_0-K$ from $K'/2$ has no opposite coefficient. The $\nu$ terms are regular there, and $W$ is regular up to distance $2\kappa K_g$. This proves nonconstancy on every regular interval, with no assertion of pointwise nonzero shear.

#### Individual identity returns, an extra check of NOTES 16

**CLAIM (referee supplement).** Even on one full displayed ellipsoidal level, identity return requires alignment. To see the extra step, set $N=N_f$ and $f(s)=\sum_{j=0}^{N-1}\mu(c_0+s+2jK')$. This even elliptic function has one double pole per cell of periods $2K',4i\kappa K_g$, at $2i\kappa K_g$. Its odd derivative has one triple pole and zeros at the other three half-period points, so no zero inside $(0,K')$. Thus $w(c_0+s)=2[f(s)-f(s+K')]$ is strictly monotone there. For $0<\tau<K'$ equality $w(\tau)=w(-\tau)$ requires $\tau-c_0\equiv\pm(-\tau-c_0)\pmod{2K'}$, forcing alignment. Otherwise $W$ has fixed strict sign and $L_b$ never vanishes.

Also $|w|\le 2(1-m_g)$ by pairing adjacent samples and bounding the sum of positive drops and of positive rises over two periods of $\mu$. With $J(I)=\int_I dt/\sqrt{|t(t-\alpha)(t-H)(t-\beta)|}$, one has
$$
 |L_b|\le4(1-m_g)J((\beta,\infty)),\qquad
 T\ge4(1-m_g)J((\alpha,H)).
$$
The second $J$ is the first plus $J((-\infty,0))$ by integrating the reciprocal square root on an upper semicircle and taking real parts on the line. The three real pieces have signs $+,-,+$ and the endpoint arcs vanish. Hence $|L_b/T|<1$. This rules out integer rotations other than zero. Item 5 only needs the interval argument.

### Lifted smooth patches and profile transport

The affine-span condition in lift 9–15 is essential. I checked the dimension argument as follows. Restrict to an open patch of minimal closure dimension and then an irreducible component containing a relatively open piece. Every further open piece is dense in that component. Denote the closed invariant forms vanishing on the simultaneous translation space by $\theta_i$. A dependence $\theta_j=\sum f_i\theta_i$ on the component with independent right-hand forms gives $\sum df_i\wedge\theta_i=0$. Inserting a patch tangent forces every $df_i$ to kill it. On a connected regular open piece the coefficients are constant, so the rational dependence is constant everywhere. Its nonzero ambient form vanishes on the group generated by differences, using additivity and dominance in characteristic zero. The Lie algebra of that group contains all patch tangents after translation, hence the full physical space.

In the paraboloid a profile period has infinitely many exponential images. For the ellipsoid the sum/difference isogeny yields ratio $K/(2\kappa K_g)$ for a transverse real period and $K/(\kappa K_g)$ in the complexified toroidal direction. Both are irrational in item 6. Thus each paired line generates the full two-factor group by projecting and inspecting the kernel, ruling out the constant dependence. The common kernel on the component must contain $r$ complex-independent tangents in addition to accommodating $n$ independent forms. This proves the bound for smooth patches, without assuming an analytic continuation of their parameterization.

A section arc with nonzero curvature gives the span for $n=2$, and sweeping it for a short time gives it for $n=3$. In the parallel case we can also arrange $E\ne0$. Otherwise a maximal straight piece meeting $E\ne0$ ends at a limit of curved points where $E=0$. Smoothness makes the restriction of $E$ to the supporting line flat there, impossible for that analytic restriction. At alignment $G=0$ on the lifted arc is a smooth hypersurface condition since the independent metric phase derivative is $2A^3EE_{\zeta\zeta}/D^3\ne0$. If $BG$ vanished on the entire local hypersurface, it would vanish with both phases fixed for an open set of free profile and metric pairs, hence identically in those pairs. At the profile center the relative second derivative is $-2(\ddot p+\ddot q)/A-D_{\zeta\zeta}/D$, with varying second term. Thus dimension is at most four, against five.

For $C=0$ the section must have $A^2=F_0D$ and constant $Y^2F$. Its three-dimensional closure dominates the metric pair since each regular profile fiber of the first equation has dimension one. On a generic fiber $A$ is a nonzero constant, and the two meromorphic projections $p,q$ obey $q=A-p$. A pole of $p$ then gives leading $8(k\kappa)^2(1\mp h)p^4/(D A^2)$ in $Y^2F$ by the cleared second derivative above. This excludes either sign.

For the more delicate translating case I recomputed the jets with the ambient derivation $N_0=DB$ and $W_0=DF$. The physical coordinates $u+i\zeta,v+i\zeta$ have velocities $b-he+iA$ and $e-hb+iA$ under $N_0$, with $\kappa$ absorbed in the dotted derivatives. At the real section, in lift's notation $a,b_*,c_*,R_*,h_1$, differentiation gives
$$
 N_0 A=N_0 W_0=0,\quad N_0^2 A=A(R_*-Ac_*),\quad
 N_0^2 W_0=2A^2(2R_*-Ac_*),\quad
 N_0^3 W_0=-20 A^3 h_1 a b_* .
$$
Here the real parts of the second profile derivatives have zero first toroidal derivative by reflection. This is imposed in my exact check. Since $Y=N_0/W_0$, one gets $Y^3\zeta=-(3R_*-Ac_*)/A^5$. Differentiating $W_0/D$ in this time recovers all three lines of (8), including the time conversion in $U$. For a regular metric pair the second and third coefficients of $D(0)/D(w)$ grow at most linearly in $(|a|+|b_*|)/|A|$ because the first transverse velocity vanishes.

The last column in (7) consists of the $Y$ derivatives of $\log F,\ell,T$. On independent profile factors take $q/p=r$ generic and large $p$. I get (9) from $2R_*-Ac_*$ by cancellation of $p^4$ and $q^4$. In the physical directions the $d\log F,dT$ minor has leading term proportional to $\dot p\dot q\,T_0'(r)/p^2$. All other determinant contributions are lower order. This works at every fixed regular metric pair, so a three-dimensional component cannot project to a metric curve with full two-dimensional profile fibers. The dimension bound and determinant together give precisely three dimensions. Including tangency to that component in (7) is legitimate. On a dense patch the linear system is consistent, so the minors at the generic maximal coefficient rank give a rational solution.

I checked the extension to a pole on the generic profile curve. Its normalization admits a local uniformizer after finite base change, with $t=1/p$ a power of the uniformizer up to a unit. The coefficient functions are algebraic over the metric field, and differentiating them at fixed $t$ preserves lower bounds on order. In (10), if the constant term on the left vanished, specializing $z$ generically would identify the pullback of a holomorphic differential with $dw_m/w_m$ on a finite cover of the line. The latter has a nonzero residue over zero. This rules out the only cancellation that could make the metric motion as large as the $t$ derivative. More explicitly $X_u=O(Xt)$, $X_v=O(t^{\eta-1}Xt)$ with $\eta>0$, and $Xt$ cannot vanish identically since then $X=0$ but $\ell\ne0$ generically. For order $j\ne0$ of a function $g$, this gives $Xg/g=(j+o(1))Xt/t$. In particular (11) holds for either sign of the order of $A$.

Here are my comparisons of the orders in (7), after exchanging profiles if needed.

* Finite $q$ gives $T=O(t)$ and $Xt=O(t^2)$. Thus $XT=O(t^2)$ while $U-\ell T\sim-C_1(k\kappa)^2t$.
* A smaller pole $q\sim c t^{-b}$, $0<b<1$, gives $T\sim-4(k\kappa)^2 q/p$ and $X\ell=O(t^2)$. The second equation fails.
* Comparable poles with $r\ne-1$ force $T=O(t^2)$ and $1+r^2+2\epsilon hr=0$, where $\epsilon$ is the derivative sign product. Then $XT=O(t^3)$. The order-$t$ coefficient of $U$ contains, up to a nonzero factor, $20+2h[\epsilon(4h^2-2)-2h]/(1-h^2)$. It is nonzero generically since it gives 20 at $h=0$ and $h$ varies over the free metric pair. This test uses the odd correction from $h_1$.
* At $r=-1$, $T\sim4R_*/A^4$ with $R_*$ of order $-4$. If $A$ has nonzero order, $X\ell=O(A^{-2})$ cannot balance $T$ since $A=o(1/t)$. For a unit $A$, $XT/T=O(1)$ forces $Xt=O(t)$, and $X\ell$ is bounded while $T$ has a fourth-order pole.

This proves item 7 without prescribing the speed or the normal derivative of the alternative label.

### Commensurate ellipsoids

For $N_f=1$ the metric periods in $a,d,z$ are $8\kappa K_g,4iK'$. With the rational ratio one can choose rectangular common sublattices, doubling again for the profile half-arguments. $H$ and the rank determinant are meromorphic on this projective product. At reflection $YF=0$ on the whole section, so the transverse row on $Y$ is $Y^2F$. At $R=R_*$ in commensurate 20–26, $l$ vanishes quadratically and $A_*$ is nontrivial because the sum of the two profile arguments is real modulo the imaginary period, allowing a $q$ pole with regular $p$. Dividing the cleared second derivative by $F^2$ in potential time leaves just $-l_{\zeta\zeta}n/A_*^4$ in the limit. The double zero of $n$ forbids a constant fourth-power quotient. This checks the nonzero ambient determinant without any independence of metric and profile periods.

On a QS torus the annihilating direction also kills $YF,Y^2F$, forcing that determinant to vanish. A constant displayed label here needs only the parallel or zero-$C$ part of item 3, both independent of the normal derivative. If the label varies, excluding components of the determinant divisor on which $H$ is constant costs only finitely many values. On the regular locus each remaining magnetic germ lies in a curve. The line is analytic by the field ODE even for a smooth torus. On its compact normalization the signed square roots can be adjoined by a finite cover. The two differential identities give, on the germ,
$$
 \omega_a=-\frac{\mu-\nu}{\lambda-\nu}\omega_z,\qquad
 \omega_d=-\frac{\lambda-\mu}{\lambda-\nu}\omega_z .
$$
They extend by the identity theorem. All three maps are nonconstant, with turn points interpreted on the smooth covers. In particular the map to the connected $z$ cover is finite and onto.

The $\lambda,\nu$ poles have $Q$ in $[\alpha,\beta]$ since the imaginary shifts are multiples of $2iK'$. At a $\mu$ pole the row is instead $iK'$ modulo $2iK'$, and $Q\le0$ or $Q=\infty$. At finite noncritical $q_0$ I get residue $c_{-2}Q'(z_0)/(2y_z^3)$, and at a double pole of $Q$ the simple zero of $1/y_z$ gives a nonzero constant residue. Ramification only multiplies these by positive integers. For a continuum of $H$ a single choice of pole types, signs and integer indices must repeat with an interior accumulation point. Continuing that identity to $q_0$ or to infinity gives the contradiction in commensurate 44. Having $Q=0$ at every $\mu$ pole requires $2K+4\kappa(2j+1)K_g=0\bmod 4K$ for every $j$, exactly the odd-integer case.

I checked the period argument in this last case including the punctures. A loop on the $z$ cover can be perturbed away from the finite branch images and the images of all poles on the common source. Finite monodromy of this loop closes a positive multiple upstairs. The other projections then give punctured integral homology classes. Only the **target** curves and marked points need transport in $H$. Away from the finitely many collision and critical values the branch points move in disjoint disks, and one can integrate on representatives with locally fixed projections avoiding them. On a real subinterval the target classes and integer multiples form a countable set of choices. One period relation must therefore persist analytically and can be taken back along the chosen path to small positive $H$.

Near a zero with $Q=\xi^2$, a fixed crossing of the two sheets costs at most $O(1+|\log H|)$ for regular numerators by $\xi=\sqrt H\cosh v$ on the radius. Winding about the annulus can be kept on a fixed boundary. This bounds every transported transverse class, including loops kept outside those disks around fixed metric poles. For the $z$ cycle the zero $z_0$ is a double pole of $\mu$ while $z_0+2iK'$ is regular and distinct even on the chosen cover. The singular endpoint integral of $c_{-2}\xi^{-2}d\xi/\sqrt{H-\xi^2}$ on that radius equals
$$
 \frac{\pm c_{-2}}{iH}\sqrt{1-H/\xi_{\rm end}^2}.
$$
Returning on the other sheet doubles it. The residue is zero and all other terms are at worst logarithmic. This rules out the continued relation. No regular family of source curves or bound on their degrees was assumed.

## Reproduction and evidence

From the repository root I ran the following on copies, consecutively, with BLAS and OpenMP at one thread. The copies and byte-identical duplicate logs were removed after comparison.

```bash
set -eu
export SW_MEM_GB=1 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p swarm/X146/review
cp swarm/X146/{checks,section_checks,orbits}.py swarm/X146/review/
for n in checks section_checks orbits; do
    time swarm/sw run X146 -u swarm/X146/review/"$n".py > swarm/X146/review/"$n".txt
    cmp swarm/X146/{,review/}"$n".txt
done
time swarm/sw run X146 -u swarm/X146/review/independent.py > swarm/X146/review/independent.txt
```

| Script | Wall seconds | Result |
|---|---:|---|
| checks.py | 46.132 | PASS, identical. Largest normalized flux derivative discrepancy $6.271\cdot10^{-61}$ or less, quadrature change below $4.4\cdot10^{-37}$, jet discrepancy below $2.5\cdot10^{-65}$. |
| section_checks.py | 0.358 | PASS, identical. Minors $0.005150945,-0.8422979,-331.0428$. The simple $D$ zeros in both charts and the aligned $P$ zero give scaled errors below $6\cdot10^{-18}$. |
| orbits.py | 134.853 | PASS, identical. Largest reported change or defect $7.825\cdot10^{-25}$ or less. Ellipsoid times $0.31052908,0.33783092$. Paraboloid time difference $-4.91865\cdot10^{-14}$ and second-moment difference $-2.11819\cdot10^{-8}$. |
| [independent.py](review/independent.py) | 2.115 | [PASS](review/independent.txt), exact SymPy rational identities for the label, separation, two cubic equations, ambient derivatives and time change. |

The last script imports no lane code. Its first draft left the real second profile derivatives arbitrary under $N_0$ on the real section. The residual was $-2A^3(N_0 c+N_0 d)$ in the script's symbols. Those terms vanish by reality of the third profile derivatives and $N_0=A\partial_\zeta$ there. I included that condition and reran successfully. The written derivations stand independently of this script.

I checked the three specified members against paper lines 269–270, 280–281 and 321–323. The $N_f=3$ figure supplies no full parameter set there. The quadrature order comparison is at $s_0+0.0005$. The axis comparison is at the higher order. The orbit script samples label conservation each quarter, checks final state and circulation, and compares the two integration orders for times and moments. It discards radii, as stated. These are finite tests. No cluster result is needed.

I verified by `git ls-files --error-unmatch` that all submission proofs, scripts, logs, brief and notes, paper, S5 strategy and cited repository context are tracked. I found no submission change since `c583149`. The review and supplemental files are left uncommitted for the orchestrator.

## Relation to the graph

* **1–3.** Reconstruction and coframe agree with the paper, S5 and [X72 §8](../X72/lane/result.md) / [verdict 16](../X72/REVIEW.md). Item 2 checks the brief writer's first test. Item 3 verifies the proposed S5 single-contour argument. Both give new scope beyond **950a3d5f**, the axis theorem used by **796115d9** and **2e5d241d**. That theorem requires the finite two-term condition through a punctured tube.
* **4–5.** Profile transport is consistent with **91e264cc** for weak symmetry on closed lines. The separation and full parameter classification supply new analytic control of when a replacement first integral is forced. The paper's stated constant-transform example agrees with (5).
* **6–9.** New field-level exclusions also on rational intervals. The ambient necessary determinant in item 8 agrees with **3d5d4760** by the triangular change from $B$ to $Y$. Its use here is restricted to a candidate torus. The separately proposed open-set result needs independent review before use for (W).
* **10–12.** Additional numerical cross-checks only. They do not determine the grade of any graph claim. The numerical and exact evidence for other families in the two partial records is unchanged.

### Proposed graph text

**No angular QS torus in the two undeformed Jacobi vacuum charts (X146). Proved, ACCEPTED.** Take the potential in `refs/vacuum_nested_surfaces.tex` 116–129, $0<k<1$, $K=K(k^2)$, $K'=K(1-k^2)$, $\kappa L=4N_fK'$ with any integer $N_f\ge1$, any real phase, and axis point in the open geometric chart. Require $|\kappa(u-u_0)|,|\kappa(v-v_0)|<K$ and either $u>|v|,\ L=2\pi$ or $0<m_g<1,\ 0<(u+v)/4<K(m_g),\ |(u-v)/4|<K(m_g),\ L=8K(1-m_g)$. No compact invariant torus wholly in this chart, regular for a smooth first integral in a neighborhood, has nonconstant strength of one Boozer angle combination. This holds for arbitrary fillings, including at closed-line resonance $BF=0$ and for all finite $C$ including zero, with $F=|B|^2$. Thus neither a shell nor two qualifying surfaces in the chart are possible. Evidence in `swarm/X146/sections.md` §§1–3, `periods.md` §§1–4, `lift.md` §§1–3 and `commensurate.md` §§1–3, referee verdicts 1–9. Link to 796115d9 and the Sengupta clause of 2e5d241d as stronger Boozer evidence.

**Return for the same fields (X146). Proved, ACCEPTED.** On full displayed regular tori orient the section by positive $\omega_a$ in `swarm/X146/periods.md`. The return is conjugate to rotation by $-L_b/T$ turns. For paraboloids this is zero for $N_f>1$ and
$$
 -\cos(\pi\delta/K')/[\cosh u_0\cosh v_0\cosh(2K/\kappa)]
$$
for $N_f=1$. For ellipsoids no interval has constant nonzero transform. A zero interval occurs exactly for $\delta=N_fK'/2\bmod K'$, when reflection gives identity return. Otherwise every smooth compact invariant torus in the chart is a displayed torus and each smooth regular first integral near it is a regular relabeling. Evidence in `sections.md` §2 and `periods.md` (2)–(6) and §4, verdicts 2, 4–5.

## What it answers

The brief asks the right question for S5 lane 7. The old axis test did not decide one positive radius. A test tied to the displayed flux gradient would still leave choices of tori or of the gradient at rational return. X146 addresses both issues. For nonconstant $F$ the parallel angular branch must be tested separately from finite $C$, as the [X141 example](../X141/REVIEW.md) illustrates. There is no candidate from either undeformed chart for Question 2, including a nonresonant quasi-helical target with shear. The conclusion for 2.a and either reading of 2.b is confined to these charts. This lane does not settle those questions for other equilibria or the full solid-torus problem.

## Tools and techniques

The useful new pieces are separation of the flux by independent metric weights, transport of the first three potential-time derivatives on the algebraic closure of a smooth section, and comparison of periods on fixed target curves without constructing a family of source curves. The last technique can detect an obstruction even when every relevant residue vanishes. Matching a finite set of magnetic-time moments alone cannot establish QS.

## Open questions and next steps

1. Does the stronger ambient rank statement hold for every phase and commensurability? Check [review/weak.md](review/weak.md) independently, especially the $P_*=0$ order. If accepted, it would add a local (W) exclusion to 2e5d241d, separately from the single-surface angular conclusion.
2. For the reference ellipsoid with the Gardner profiles of paper lines 326–329, $0<|\epsilon|\le1/10$ on its common regular tube, can even one interior regular torus satisfy angular QS for any filling? First reconstruct the conserved label and the two real-section pole sets after the opposite fractional linear changes. Test whether the separated squares still share the same cubic and whether a common pole can be reached along one level. Failure of the undeformed continuation alone would leave this question open.
3. For a sheared nonresonant QH search, move beyond these undeformed fields. A single exact transverse leaf and a nonzero derivative of the return rotation there would be needed together. The present interval argument cannot certify such a derivative at an individual level.
