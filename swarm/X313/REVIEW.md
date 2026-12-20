# X313 referee review · 20 December 2026

**ACCEPTED for the mathematics of the local route 19′ → 29′ → 30.** I found no missing leaf of 29. Use $H,L$ at full speed and $B$ at half speed. The direct evaluator and all four integer certificates pass independent reconstruction from 19. The Lean changes are **accepted in outline**. Only the static import comparison has been verified. No accepted graph fact needs retraction.

## Important

- Keep both full-speed tests. The fourth pole can be erased **after** $H=0$. My [additional check](review/single.py) finds real nonzero-slope P5 examples passing just one test on **each** of the two branches. Treat this new sharpness claim as **CLAIM** until another referee checks it.
- Reuse the clock argument up to the P5 comparisons. Return all three bounded ratios, keep the high cubic until excluded, and preserve the original data and center when returning a conic. The current Lean `reduce` forgets that linkage in its result type.
- Keep the existing proof until the direct physical producer, all leaves and callers pass. Benchmark regular $L$ including the bridge and pivots first. The 101-module cut is gross. Correct the historical timing for `ClockProfileSteps`, which stays in the cut model.

## Verdicts and scope

I reviewed the lane through `7a034a8`. This is a route in the existing pressure notation. There is no independent-lane dictionary. I use [the common data and Π](statements/ProjectedPressureRows.md), [clock statements](statements/ClockAndCubicP5.md) and [conclusions](statements/DefiniteReduction.md) with the following conventions throughout.

Take 29's normalized smooth real data on a nonempty connected open arclength interval $J$, possibly $\mathbb R$. Keep $k>0$, real $\tau,\sigma$, one set of constant real jets with $B_{03}=0$, $g>0$, either sign of $n\ne0$, arbitrary pressure jets including zero, and both centered phases at $11,22,31,33,42,44$. Their complex amplitudes satisfy $Dz_{jm}=imnz_{jm}$. With any activity require $gn=p_*/h$ reduced, $h>0$, $h\mid m$ for each active mode, $j_2=j_4=0$. Otherwise shear is free. P5 is Riccati and vanishing of $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$ with earlier waves restored before every later solve. Taylor P5 means equality to **all orders** at the specified real center.

Put $K=k^2,I=I_2,P=D\log k,x=-n\sigma,p_d=P+x,Y=\tau-I+n/K$. On a moving conic of type $a$ set $\omega=n/a$, $b=kDk/\omega$, $Z=K-A-i b$ and require
$$
 K=A+\sqrt{A^2-1}\cos(2\omega(l-l_0)),\quad A>1,\qquad
 \sigma=P/\omega,\quad \tau=I+(1-a)A\omega-\omega/K.
$$
The only allowed lower wave is $(U+iV)Z$ at 22 for $a=1$, the same form at 31 for $a=2$, or $(U+iV)Z^2$ at 33 for $a=4/3$, with real constants including zero. Use $[j,e]=[K^j b^e]$, $e=0,1$, suppressing zero. Thus $[k^j(Dk)^e]$ in the draft uses index $((j-e)/2,e)$ and division by $\omega^e$. Π requires on every such open subinterval and representation
$$
\begin{aligned}
 a=1:\quad H&=Q_5[-2]=0,\\
 L&=Q_5[0]-2\omega C_{52}[0]+\tfrac43 A\omega C_{52}[1]
 -4A\omega C_{53}[0,1]+\tfrac83(3A^2+1)\omega C_{52}[2]=0,\\
 a=2:\quad B&=C_{52}[2]-(5A^2+1)C_{52}[4]=0 .
\end{aligned}
$$

The grades below cover [result items 1–6](result.md) and the [box register](route.md#L42). The sections that follow give the checks and qualifications.

| Result | Scope and verdict | Evidence and relation to graph |
|---|---|---|
| 19′, 19π | **ACCEPTED**. Every gauged 17–18 disk gives the same pairs, rates, shapes through four, P5 on the line and Π. Retain the $j=1,2,3$ increment rule on any open set of regular abstract data without vanishing. Identification on conic arcs works before imposing any rows. | Restrict `b29712d1`, `75fd8d98` and [19](../../lean-pressure/statements/PressureRows.md). New evaluation and direct necessity in [evaluation.md](evaluation.md), checked below. |
| 20–22, 23K | **ACCEPTED**, reused. With degrees one and two particular, moving P4 and finite Fourier particular $C_{43}$ give the analytic algebraic arc. With three particular degrees, moving P5 gives type 1 or 2 throughout. Constant $k$ gives constant $\tau,\sigma$. | `158f9204`, `40380b5f`, `8760daf8`, `3a5e47e5`, `121e6f10`. [P5 audit](route.md#L92), [X151](../X151/level5.md#L222), [X85](../X85/constant_curvature.md). |
| 24′, 27, 28, 25E, E | **ACCEPTED**. With early activity P4 plus $C_{43}$ forces clock dependence at every center. Taylor P5 leaves only 22 through degree three, $p_d=Y=0$. Π then excludes that case on $J$. | `2831fc81`, `c85d154f`, `f7336e11`, `dd58d814`, `cba99382`. [X164 items 3–6](../X164/REVIEW.md#L73) and 23F. E is a new way to pass this conclusion. |
| 25C, 26C, 26′ | **ACCEPTED**, including the proposed dependent Taylor version by the argument below. Cubic first at P5 gives a moving type 2 subarc, active 31, absent 33 throughout. 26C needs only $j_2=0$ on the high-only type $4/3$ arc. | [X158 L](../X158/places.md#L3), [C](../X158/conics.md#L50), [T](../X158/theorem.md#L106), necessity portion of `ad58b373`. Taylor packaging adds to the interval argument. |
| 23F, 23H, four certificates including 26C | **ACCEPTED**. On a type 1 or type 2 open arc with P5 it suffices to assume lower activity implies $j_2=0$. Both quartic phases in both slots and $j_4$ are free. Respectively $(H,L)\ne(0,0)$ and $B\ne0$. | [X312 review](../X312/REVIEW.md#L49) and new [integer proofs](certificates.md). New evidence for the conic steps of `b2332274`, `e775be49`, `dca0c785` and `ad58b373`. |
| 29′, 30 | **ACCEPTED**. Common interval data with P5 and Π force $k,\tau,\sigma$ constant. On the smooth oriented filling of 30 with definite rank-two primitive of either sign the axis is a circle with constant positive curvature and zero torsion in physical units. | [X312](../X312/REVIEW.md#L39), [08](../../lean-pressure/statements/ClosedFrenetCircle.md), [30](../../lean-pressure/statements/DefiniteCircle.md). New assembly for `9bf982ee`, also usable on the inner varying interval of `fc0f10e6`. |
| P and the ending comparison | **ACCEPTED**. Common P5 on $\mathbb R$ plus a periodic unit-speed Euclidean $C^3$ Frenet curve and vanishing full-speed negative $Q_5$ parts suffice for a circle, allowing covers. No type 2 extra test. | [Endings](endings.md), [X312](../X312/REVIEW.md#L43). Previously accepted. `4211353a` goes further at zero slope. `b99627ae` stays open. |
| Reuse of 25, cut and runtime | **ACCEPTED** mathematical reduction and static counts. **Accepted in outline** for Lean reuse. **CLAIM** for any net gain. | [Proposed edits](route.md#L215), [prices](price.txt), [M273](../M273/REVIEW.md). Needs compiled adapters, direct producer, proof dependency checks and comparable measurements. No change to a mathematical fact. |
| Signature and controls | **ACCEPTED** in the stated frame, for the two brief computations as arithmetic, and for the restricted witness statements below. | [Frame](brief/lorentz_frame.txt), [proxy](brief/level_split.txt), [M126 Theorem 2](../M126/lane/result.md#L232). Consistent with `9bf982ee`. |

## Check of the P5 boundary

The [coverage table](route.md#L68) works for both pressure columns. Each squared amplitude is constant. Vanishing of one phase at a turn never discards the pair. For degrees one to four the possible denominators are respectively $1$, $1,2$, $1,3$, $1,2,4$, intersected across all activity. With none, no rationality is needed.

**Early pair.** I checked [24](../../lean-pressure/statements/ActiveClockField.md#L67) at $r=2,3$ with P4, P5 respectively. Activity through $r$ forces a nonconstant curvature series. The clock $u=e^{il/g}$ is algebraic over the curvature jets through four, through three without early activity. Tilt and torsion are algebraic over the differential curvature field with clock. Under dependence the resulting finite field over $\mathbb C(u)$ is differential and contains the tested pairs. One can take $r=3$ throughout the dependent P5 calculation. The oscillator formulas themselves still cover quartics. [27](../../lean-pressure/statements/IndependentClockDimension.md#L61) and [28](../../lean-pressure/statements/IndependentClockExclusion.md#L20) handle both independent dimensions including $G_c=p_d^2+Y^2=0$ with both cubic indices.

I checked the substitutions for the old P6 steps against [X164](../X164/REVIEW.md#L73), [X152](../X152/REVIEW.md#L32) and [the end calculations](../X152/global.md#L125). At an ordinary curvature pole with $u-u_0$ of order $d>0$, $u_0\ne0,\infty$, the derivative of the uniformizer has order $1-d$. Thus $P$ has order $-d$. This removes the need for the all-bounded P6 comparison there. The zero and fast tests keep $C_{42}$ at loss six and $M,N$ at weights two and five respectively. The divergent $2/3$ case has no pair through three. At divergent full speed the $3/5$ input fails at $6/5$, and the high cubic is tied to the quadratic by $F=2tB_2/3$. The mixed and exceptional tests of X152 K–Q are still required, including $t^2=-1$ and $d_0=33/16,3$. High place orders there use lower disk rows. At a bounded end the first pair is absent and an active scaled quadratic grows as $K^{1/\rho-1}$, leaving $\rho=\omega/n=1$. The bounded comparison excludes ordinary partners. The sinusoid fixes the quadratic after a half turn and reverses the cubics. Their distinct frequencies in $C_{43}$ then force both to vanish.

Consequently 25E gives $p_d=Y=0$ as series. Apply this at **every** center to obtain smooth identities. Riccati gives $D^2k=n^2(k^{-3}-k)$ and constant $(Dk)^2/n^2+K+1/K=2A>2$. Thus type 1 holds and 23F excludes it. This proves E even with simultaneous later activity. No continuation of a smooth germ is assumed.

**Cubic first.** Constant curvature contradicts 24′ or X158 T. In the moving case the particular residual $(a_{31}-3a_{33})/5$ is a nonconstant Laurent polynomial in $\zeta=e^{inl}$ by independence of the signed frequencies. [20](../../lean-pressure/statements/ParticularAlgebraicity.md#L59) gives an analytic moving subarc with lower state algebraic over $\mathbb C(k)$. This field contains $Dk=k(p_d-x)$ and is closed under differentiation by separability. The residual belongs to it. Clearing powers makes $\zeta$ algebraic over it. Since $\zeta^h=u^{p_*}$ with $p_*\ne0$, transcendence degree one gives dependence over $\mathbb C(u)$. This suffices for L on the subarc even if independence elsewhere has never been tested.

I checked [the proposed use of 25](route.md#L106) against [X152 I](../X152/poles.md#L192), [J](../X152/global.md#L242) and [X158 L](../X158/places.md#L276). Stop **before** I §4 and the old filters. At divergent full speed $B_2=0$ forces $F=0$. The low cubic first changes $N/k^4$ at order three, beyond the required fractional comparisons through $5/2$. The comparison at order two uses $Q,C$. The $2/3$ alternative cannot carry a cubic. In the bounded calculation the signatures $(\Delta,C_*)=(1/2-\rho,\rho^2-4\rho/3+1/2)$ at $1,1/2,3/4$ are distinct. [My table](review/reproduce.txt) gives ordinary minus bounded for the additional profile
$$
 -13/48,\quad 245/1296,\quad 24202965/5438224,\quad 14533625/115808.
$$
The corresponding full divergent value at $g_*=-1/12$ misses by $13/216$. The other two would require forbidden $g_*=0$ or miss by $7/54$. This is precisely where a literal truncation of the old classification would lose a case.

With only common bounded ends, $f=K(1+x^2/n^2)+1/K$ and $G_c$ are regular on the compact curve, including at zeros by the finite-place estimates. Hence $f=2A$ and $G_c$ are constant. On the real nonconstant germ $A>1$. With $b_0=Kx/n$ and $v=KP/b_0$ in the field,
$$
 b_0^2=2AK-K^2-1,\qquad Db_0=2v(A-K),\qquad G_c=(A^2-1)(v+n)^2 .
$$
Thus $v$ is constant with value $-n\rho$ at the end. Division uses $b_0\ne0$ in the field and works through real turns. The period of the particular residual and growth at the end require $m/(2\rho)\in\mathbb Z$ and $m/\rho\le4$. Respectively no cubic, only 1, only 3 survive. The high case fails by 26C below. This gives the asserted type 2 subarc, and constant amplitude makes 33 absent throughout. The direct L option independently supplies the same alternatives.

**Stronger 25C at a single Taylor center.** Here is an independent way to close the optional claim in [the draft](statements/ClockAndCubicP5.md). From 24′, dependence gives algebraic series $y=k,\sigma,\tau$ over $\mathbb C(u)$. For each one choose a separable equation $F(u,y)=0$ cleared of denominators. Write $z=l-s$, substitute the analytic clock $u(s+z)$ and let $d$ be the finite order of $F_y(u,y)$. Choose $N>d$ and truncate $y$ to $y_0$ through degree $N-1$. Then
$$
 z^{-N-d} F(u,y_0+z^N T)
$$
has analytic coefficients. Indeed $F(u,y_0)$ vanishes to order at least $N+d$ by formal expansion at $y$, $F_y(u,y_0)$ has order $d$, and the higher terms start at $2N>N+d$. At zero the polynomial is affine with nonzero slope and has the prescribed constant of $(y-y_0)/z^N$ as root. The analytic implicit function theorem and formal uniqueness prove convergence. Reality follows from the real coefficients of the original series.

These analytic models inherit the oscillators and P5 by Taylor equality. Their lower field is algebraic over $\mathbb C(k)$ by nonconstancy, dependence and separability. Apply L on a moving subarc of the model and extend its differential identities analytically to the center. This proves exactly the asserted series identities even at a turn. It says nothing about a flat difference between an original smooth function and its model. The same models admit 26C. The shorter interval proof above already works without this argument.

**Particular through three.** Quartics first enter the next level. [X85](../X85/constant_curvature.md#L74) uses pole weights six and ten in $Q_3,Q_4$. The moving proof keeps the bounded poles and stops at [X151 line 235](../X151/level5.md#L235), including continuation through turns. Thus 22 supplies either conic with zero lower wave. Together these cases prove 29′ once the tests below are imposed. Constant controls tolerate additional quartics only when shear and denominator allow them. In particular [29's helix](../../lean-pressure/statements/PressureP6Rigidity.md#L65) has $j_2j_4\ne0$. Its second witness defeats unconditional interval P5 rigidity. I checked the intended turn, quadratic and cubic controls against 24–26. No conclusion that quartics vanish on constant data is needed.

## Independent check of 19π and the integer inputs

I derived the recursion from [19](../../lean-pressure/statements/PressureRows.md#L91) in the basis $(N_f/k,kL_f,T_f)$, in [review/disk.py](review/disk.py). This uses neither lane's reconstruction. The determinant is one, the metric is $\operatorname{diag}(1/K,K,1)$, $V_1=(u,v+\sigma u,0)$ in disk variables $u,v$, and the degree-positive arclength derivative of $(x,y,t)$ has entries
$$
 Dx-Px+K(t-\tau y),\qquad Dy+Py+\tau x/K,\qquad Dt-x .
$$
I used the binomial inverse strength, the circular means (fourth weights $(3,0,1,0,3)/8$), the centered angular inverse checked by differentiation, and the actual waves before multiplication by $S_*$. I rebuilt Euler, longitudinal, Jacobian and both covectors at each order. For the curl divided by $m+1$, add $(m+1)c_1u^m/(m(m-1)nK)$ to the vertical shape. I checked the resulting $c_1$ and the three matching residuals. The vertical component in the first metric frame is $y-\sigma x$.

**Physical necessity.** On changing to that frame, the three equations give $t=T/5$, $x=X/2+Dt+nRt/2$ and $y_v=d-x_u$ in the lane notation. The sixth tangent contributes an exact differential. The freedom $g u^5/(5K)$ in $y$ changes the **undivided** curl only in slots 0 and 1, by
$$
 ((D+2(n-\omega)b/K)g,-4ng).
$$
Hence $4nc_0+(D+2(n-\omega)b/K)c_1$ and $c_i$ for $i\ge2$ are invariant. Dividing by six recovers the normalization of 19. For a physical solution these expressions vanish. Setting the free scalar curl entry to zero now leaves expressions in $K^{\pm1},b$ from the lower shapes. Laurent separation is valid since $K$ moves and $2AK-K^2-1$ has two simple roots, precluding a rational square. This order of operations avoids any assumption on Laurent expansions of the unknown physical function.

**Forward comparison.** I verified the displayed $s_v$, curl and coefficient rules in [evaluation.md](evaluation.md), then used [review/adjoint.py](review/adjoint.py) to push independent inputs forward through the fifth solve. There are 22 disk monomials across $T,X,d,f$. For each parity I tested all exponents $-7$ through $9$. This covers all possible inputs to output exponents $-2$ through $4$. The successive shifts in $x,s,c$ and the invariant are bounded by $1,2,1,1$ using the reduced formulas. Only after constructing these maps did I compare with the lane. All **42, 79, 74** weights and the full raw polynomials of **388, 496, 90** terms agree, including both phases and free upper inputs.

There is no weight on the constant even $X$ slots. The fifth strength, $I_6,j_4$ and both quartic oscillators cancel. At half speed the two Euler triples dotted with $(1,2,1)V$ sum to $-4\omega^2 V/5$. Retain this term. The rerun confirms 41 and 44 nonzero slots for regular $L$ and $B$, including 82 and 6 final terms respectively. These are counts in this representation. They show that products through four and first derivatives suffice. They provide no bound on the smallest possible support.

**Poles and guards.** I checked 16 linear pivots per family including the real-wave pivot. Each slope is a nonzero rational times a Laurent unit in $A,\omega$. At full speed let $r_j$ be the residue of $b u^j/K$ in the first-frame vertical component. For $j=3,4$ I checked that this is the only pole and computed the actual next row **before** each deletion. Its negative part is
$$
 (Q_{j+1})_-=\frac{j\omega^2 r_j}{j+2}
 \left(-\frac{4I^2}{K^2}+\frac{j+2-2(j-2)AI^2}{K}\right).
$$
At $I=0$, $r_3=(A-1/A)\omega^2/3+1/2>0$ contradicts the simple pole equation. Thus $I\ne0$, P5 forces $r_3=0$, and $H=-8\omega^2 I^2 r_4/3$. This proves both the legitimacy and the order of the deletions. The vanishing computed for regular $H$ has already spent the test.

**Four identities.** I compared all 14 necessary polynomials from the independent disk solve to the serialized inputs up to nonzero rational factors, then multiplied the actual multipliers against them. The steps were as follows.

- Full speed gives $U=0$, $j_2+V=\omega(1-2AI^2)/4$ and $j_2V=0$. Take both substitutions including coincidence. Convert $r_3,C_{42}[0],r_4,L_{\rm reg}$ by exponent differences in $R=A^2,v=\omega/(AI),u=AI^2$, doing graded reverse lexicographic division term by term. Besides numerical factors only $R,R-1,v,u$ need stripping after conversion.
- Half speed gives $U=0$. With $r=I/\omega-A$, $S=A(r^2+13)-10r$, $B=-2\omega^3(S\omega^2-2)/3$. The $V$ slopes in $q=Q_4[-1]$, $c=C_{42}[0]$ are $-8\omega/5,-16A/15$. Use $Q_3[0],3\omega c-2Aq,j_2 q|_{V=0}$, keeping both choices without division by $V$.
- High cubic uses $j_2=0$ and the $Z^2$ wave in the degree-three radial source. The pivots give $U=0,V=4\omega^3/243$. For $r=I/\omega-A/3$, $S=9Ar^2+A-18r$, $Q_2[-1]$ forces $S\omega^2=27/4$. Use $Q_3[-1],Q_4[-1],Q_4[0]$. In both bivariate reductions $S\ne0$ follows before clearing it. The other removed factors are units since $A>1,\omega\ne0$.

The targets are positive integer multiples of $1,1,A^2(A^2-1)^2(36A^2+25),A^7(A^2-1)^2$. This gives exact characteristic-zero contradictions with no genericity or modular rank assumption. [Replay](replay.py) also checks the export independently of the generator's polynomial arithmetic. Base 32 is carry-free for each pair of exponents below 16. The sum $4787+4787+981+1060=11615$ counts **only** the last convolutions. The largest multiplier or scale has 470 bits.

## Ending, costs and errors

**Local versus spatial.** I checked [the comparison](endings.md) against [X312's elimination](../X312/conics.md#L94), [return proof](../X312/jacobi.md), [X31 Theorem C](../X31/fourth_complete_theorem.md#L34), [X158 S](../X158/sharpness.md#L13) and the [accepted coverage](../X312/REVIEW.md#L43). The local fallback uses fixed Sylvester sizes $3,5,5,15,18$ twice, then $12,13$ and $12,12$, with final degrees $72,85$, $40,44$ and $38,41$. Fixed sizes preserve necessity when leading coefficients vanish.

P saves regular $L,B$ but needs global geometry. Use 25E pointwise, 22 through turns and [X158 S](../X158/sharpness.md#L90) with $G_c=(A^2-1)\omega^2>0$ on type 2 for the cubic passage. The full-speed polar hypothesis is equivalent here to absence of the fourth pole by the previous calculation. Periodic curvature alone would be insufficient. The full eliminants of degrees 20 and 21 give five and four positive roots. At 512 bits six lifts have $R<1$. The remaining cutoffs are $6,14,2$. The half cases require the degree-58 representation and the separate degree-28 isolation, both with cutoff 10. Thus five return boxes, 21 diagonal evaluations and leading minors of size at most six suffice. The four older zero-slope full controls are optional.

A cell rotation has a fixed unit direction even in the identity case. Closure forces zero mean in that direction over one cell. The odd denominators are nonzero on these boxes. The recurrence and Fourier uniqueness force $z_2\ne0$. The minor inequality gives a strict increase at the cutoff, and strict diagonal dominance propagates it to infinity, contradicting decay. There is no truncation of the sequence or bound on repeat count. The local proof avoids both this analysis and certification that the boxes exhaust all candidates.

For 30 use 08 once $k,\tau$ are constant. The fixed vector $\tau T+kL_f$ paired with the displacement over a period yields $\tau$ times the positive length. Hence $\tau=0$ and $\gamma+N_f/k$ is fixed. Embeddedness gives a single traversal. The positive scaling $\eta(l)=\gamma(dl)/d$ preserves the orientation and restores curvature $dk$ and period $2\pi g/d$. This keeps the original witness and both Hessian signs.

**Static cut.** [My independent audit](review/audit.py) parsed Lean import headers and iterated removal of modules with no surviving user after the [eleven deletions](price.txt#L147) in three files. Both closures lose exactly the listed 50 modules of 23 and 51 of 25. The counts including roots go from 2,776 to 2,675 at 30 and 3,991 to 3,890 at 44. The elapsed total with the M273 historical fallback is 60,564.515 s, own with fallback 59,050.8 s, elapsed to termination 34,467.719 s. The 98 completed measurements sum to 18,792.515 s elapsed. Restoring Q4 and all of 23 still cuts 48 modules with 49,712.295 s mixed elapsed. Two further spin imports would expose 32 modules at 907.814 elapsed and 136.4 own seconds before replacement. I give no credit for them. The chain through 13 remains.

### Errors and overstatements

1. [route.md line 177](route.md#L177) says `ClockProfileSteps` has no earlier record. It has no record in that parser. I verified successful stages at [3,675.67 s](../../rounds/R24/cluster_out/X273_symbolic/symbolic_33403879.txt#L21) and [4,438.71 s](../../rounds/R24/cluster_out/X273_parameter/parameter_33424951.txt#L23), as in [M273 review](../M273/REVIEW.md#L64). The 7,203.51 s timeout describes one attempt. The module stays, so this correction leaves the cut unchanged.
2. [route.md line 172](route.md#L172) rounds two literal lower bounds upward. Use 7,204.290 and 1,260.167 s from [modules.tsv](../M273/modules.tsv) or mark the rounded values approximate. [BRIEF.md line 84](BRIEF.md#L84) counts four timeouts. They were three timeouts and a `FiveCompare` error. [BRIEF_NOTES.md lines 19–27](BRIEF_NOTES.md#L19) gives a text proxy. Its 39,859 s including 31,036 s in 25 measure source matches. A fifth in net savings does not follow. `ClockProfileSteps` uses high place orders of lower equations, whereas Q4Compare loses its users.
3. [route.md line 117](route.md#L117) needs the bounded comparison to conclude $B_{11}=c_{21}=0$ in this gauge. The gauge itself fixes $B_{03}=0$. In the local solves the two extra zeros are pivots.
4. [route.md lines 227–231](route.md#L227) omit a Lean interface change. [Curve.reduce](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean#L36) returns `Nonempty Curve`. [The present caller](../../lean-pressure/QS/Proofs/ClockCurveExclusion.lean#L10) only needs a contradiction. Lowering the bound to three still loses the link to the input `d,J,s`. Build the structure locally, index it by those parameters, or return equalities. Also change [the recovery lemma](../../lean-pressure/QS/Lib/ActiveClockFieldRecovery.lean#L89) together with [its use](../../lean-pressure/QS/Lib/ClockCurveExclusionUnit.lean#L106). [NoEarly](../../lean-pressure/QS/Lib/ClockCurveExclusionCases.lean#L23) includes absence of 33. The lane correctly warns against using it prematurely. The [stationary](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L127) and [bounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean#L55) lemmas give the pre-P6 signatures. [Mode membership](../../lean-pressure/QS/Lib/ClockCurveExclusionDomain.lean#L44) through four can still use the phase laws.
5. [BRIEF.md lines 96–104](BRIEF.md#L96) should restrict transfer to ring identities on inputs satisfying the same algebraic hypotheses. [route.md lines 209–213](route.md#L209) makes this restriction. For spacelike tangent and principal normal, timelike binormal, $h=b_{\rm rate}=n$ in the brief script, direct substitution gives $\det M=-1$, $G_L=(\tau+I-n/K)^2-p_d^2$ and $2\tau+K D\sigma+n(-1/K+K(1+\sigma^2))=-2I$. The positive trace and zero-norm implications fail. At $\tau=\sigma=I=0,n\ne0$ this admits $k=1$. The frame calculation checks compatibility with M126 at unit radius. The example is invariant under a Lorentz rotation and supplies no counterexample to symmetry.

## Referee supplement · deleting one full-speed test

**CLAIM, exact internally checked.** This goes beyond the lane. [review/single.py](review/single.py) constructs four real P5 examples with $\mathrm{pp}\ne0$. In each branch there is one with $H=0,L\ne0$ and another with $L=0,H\ne0$. No assertion of spatial return or physical realizability follows.

Use the full-speed pivots above and write $F=r_3,d=C_{42}[0],J_*=r_4$. In the solve using the regular third shape (valid at $F=0$), all rows through $Q_3$ vanish and the **whole** remaining P5 rows are
$$
 Q_4=39\omega^4 F K^2/5,\quad C_{42}=d+3\omega^3 F K^2/5,\quad
 C_{43}=-4\omega^3 F bK/5 .
$$
Restore $J_* b u^4/K$ in the fourth shape before solving the fifth. This gives $H=-8\omega^2 I^2J_*/3$ and the original **83-term** $L$. Using the regular 82-term $L$ when dropping $H$ would test the wrong equation. The program compares P5, slope, both residues and the two projections to X312's scalar reconstruction and X313's contraction with the same pole restored.

For $V=0$ or $V=\omega(1-2AI^2)/4$ use the triple $f=(F,d,H)$ or $(F,d,L)$ cleared by positive $A$ powers and even $\omega$ powers. The following rounded values only identify the rational centers in [the log](review/reproduce.txt). The last column gives the signs of the omitted test, $\mathrm{pp}$ and $1-2AI^2$, respectively.

| Branch | Kept | $A$ | $\omega$ | $I$ | Signs |
|---|---|---:|---:|---:|---|
| Particular | $H$ | 2.450690 | .488291 | .291280 | $-,+,+$ |
| Particular | $L$ | 2.418860 | .492716 | .292783 | $-,+,+$ |
| Active 22 | $H$ | 3.410399 | .205167 | .189758 | $+,+,+$ |
| Active 22 | $L$ | 1.046693 | −.656799 | 2.016741 | $+,-,-$ |

For each exact center $c$ and radius $h=10^{-10}$ the rational polynomial map
$$
 T(t)=t-Df(c)^{-1}f(c+ht)/h
$$
maps the closed unit sup cube into itself and contracts. In each component the sum of absolute coefficients and the sum weighted by total degree are both below $1/1000$. These bound the sup norm and the derivative row sum. Constant-term domination proves the three signs throughout the cube. The fixed point therefore gives the required zero with $A>1,\omega I\ne0$.

Lift with the indicated real conic on $\mathbb R$, $k=\sqrt K$, $n=\omega$, $g=1/|n|$, $U=0$, $j_2$ as solved, $j_4=0$, absent quartics and remaining unused free jets zero. The selection rule holds. On any arc $D^3K=-4\omega^2 DK$ fixes the speed magnitude, so there is no competing type 2 test. This checks deletion of either member of this particular pair only. A single different projection remains possible.

## Relation to the graph and proposed text

The verdict table maps each result to existing facts. Keep `aaa773f7`, `b2332274`, `e775be49` and `dca0c785` with their original P6 hypotheses and conclusions, including any stronger transport conclusions. The interval and spatial endings were already accepted in X312. The following additions are suitable for the merge. The static counts belong with R25 planning.

**Projected disk rows and certificates · ACCEPTED, exact.** In the normalized real interval test of 29 with the selection rule and conic definitions of `swarm/X313/statements/ProjectedPressureRows.md`, the full-speed $H,L$ and half-speed $B$ of Π can be computed on each represented moving arc from the shapes through four, first derivatives and lower sources. Identification holds before row vanishing. Fifth strength, $I_6,j_4$ and both quartic oscillators cancel. Physical disk equations force Π without any Laurent assumption on the free fifth coefficient. P5 plus Π implies constant $k,\tau,\sigma$ on the interval, for arbitrary pressure slope and either sign of $n$. Four integer identities certify both full-speed branches, half speed and the high cubic at P5. Evidence in `swarm/X313/evaluation.md`, `certificates.md`, `replay.txt`, `REVIEW.md` and `review/{disk.py,adjoint.py,reproduce.txt}`. This adds a direct producer and independent input check to the X312 ending for `b29712d1` and `9bf982ee`.

**Dependent cubic Taylor reduction · ACCEPTED.** At any real Taylor center of 24 with common real profiles, transport selection, Taylor P5, absent degrees one and two, active cubic and curvature algebraic over the clock field, the series satisfy the conic identities of X313 25C, including at a turn. Only $(n/\omega,m)=(4/3,3),(2,1)$ pass the place and frequency tests. The first is impossible by P5. This is a series assertion. Evidence in `swarm/X313/statements/ClockAndCubicP5.md`, this review's convergence proof, `2831fc81` and X158 L,C as reviewed for `ad58b373`.

**Single-test controls · CLAIM pending separate review.** Under the same common interval rule on $\mathbb R$, each full-speed branch (particular and active 22) admits real P5 data with nonzero pressure slope satisfying $H=0,L\ne0$, and other such data satisfying $L=0,H\ne0$. No spatial closure is imposed. Evidence in `swarm/X313/REVIEW.md` and `review/{single.py,disk.py,reproduce.txt}`. This is new and does not settle `b99627ae`.

## What it answers, tools and next steps

The brief addresses R25's proof simplification goal. Every current case of 29 reaches a reviewed leaf using P5 until the indicated moving conics. No new equilibrium, new global classification outside the hypotheses, or change in the frozen theorem follows. The useful new tools are the support calculation by pulling linear tests back through a triangular solve, and the small integer multiplier proofs with the input derivation checked separately. Both can serve other selected rows.

1. Prove 19π beside 19, with a temporary adapter. Measure the complete regular $L$ path including pivots, guards, lower sources and evaluation correctness against the old moving 23 budget of about 8,225 own seconds. Then measure $B$ and 26C. Keep the determinant proofs available.
2. While E is needed abstractly, share the early and cubic clock analyses. Keep E a separate argument for 30. [18](../../lean-pressure/statements/RadialTransport.md) confines physical finite activation to an initial rational plateau. If M276 supplies E there, use it only on that physical domain and consider X158 T,L for the cubic. If it supplies a circle directly, split before E.
3. Finally replace the producer directly. Verify both callers through 41, 44 and the extension, transitive proof constants, imports, statement fingerprints, controls and axioms before retiring the old path. An adapter using 19 still imports general P6.

**Open questions.** Can a single fixed real linear combination of $H,L$, independent of the profiles and conic parameters, exclude both full branches? Can the direct producer and all replacement proofs beat the measured old costs with lower peak memory? At nonzero slope, does spatial closure plus P5 alone exclude the full-speed loci without the polar condition (`b99627ae`)?

## Reproduction

From the repository root run

~~~sh
PYTHONDONTWRITEBYTECODE=1 bash swarm/X313/review/reproduce.sh
~~~

[Harness](review/reproduce.sh) and [full log](review/reproduce.txt). The run used `swarm/sw run X313` sequentially on cores 8–11 with a 2 GB limit. It completed in 20 s, largest reported RSS 86,828 KiB. I ran copies against the tracked inputs. The document audit uses the original report root excluding the referee file. All original transcripts matched byte for byte.

| Check | Seconds |
|---|---:|
| Projection, certificates, JSON export, integer replay | 5.12, 2.13, 1.92, 0.03 |
| Price, level split, Lorentz frame, document audit | 1.17, 0.95, 0.85, 0.09 |
| Independent disk derivation, forward weights, single-test controls, source and price audit | 0.80, 5.52, 0.84, 0.43 |

The regenerated stream is 97,336 bytes with SHA256 `736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d`. The original audit verified 307 links to 127 files. I checked the 150 original source and evidence paths plus the Lean sources in the module table against `git ls-files`. New referee files are left uncommitted per the referee rule. During independent implementation I corrected the fourth circular mean divisor to eight, the comparison's metric variable name, and the encoding of the rational centers. The final rerun includes all corrections. No Lean build or cluster job was run. No graph changes.
