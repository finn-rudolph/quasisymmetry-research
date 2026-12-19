# Why the clock curve is expensive

Supporting detail for the [cost map](math_cost_map.md). Numbers are [companion numbers](../../rounds/R24/formalization/companions.md). See the [accepted verdicts](../X152/REVIEW.md) for the source arguments. All grades here for the value of replacements are my judgment.

## What to buy

[25](../../lean-pressure/statements/ClockCurveExclusion.md) asks for *every* activation through degree four at a *single* real Taylor center, arbitrary torsion and **no conditions on the other places**. At P6, algebraicity of curvature over the exponential must rule out all six pairs. The applications split earlier.

1. With first or second active, [28](../../lean-pressure/statements/IndependentClockExclusion.md) already gives the dependence. This is the main reason to do the problem on the curve. Use the first **six** P5 rows to kill degree one and leave one quadratic conic. Test P6 only there. No separate conclusion about the quartic is needed. This still requires the divergent full-speed argument below.
2. With first activation cubic, [26](../../lean-pressure/statements/CubicFirstExclusion.md) is a small **user** of 25. One may use the common machinery of [20](../../lean-pressure/statements/ParticularAlgebraicity.md) on $C_{43}^{\rm part}=(a_{31}-3a_{33})/5$. The two frequencies are distinct. If a pair is present this Laurent polynomial is nonconstant, algebraic over the lower state field. Thus on a moving analytic subarc the exponential is algebraic over $k$ after 20. This gives a curve for 25. Constant curvature needs a separate argument, as does passage from smooth to analytic on the moving arc. [X152 V](../X152/cubic.md) explains why the residual generalization of 20 works. In particular at a pole $DN/N\to\pm imn$ for $N=C_{43}^{\rm part}$, $m$ its largest index, and bounded $N$ implies bounded $DN$ by integrality of **both** tails over $\mathbb C[N]$. A replacement for 20 valid only when $N=0$ misses this consumer. An alternative costs [X158 L](../X158/places.md) at P5 plus two conic tests. See [the projection proposal](conics.md).
3. Through degree three particular, 23 handles quartic transport even without the dependence. Through degree four particular, 23 must still permit free transform jets. None of the direct uses needs a theorem on transport at all higher levels.

At a real center use $D=d/dl$, $u=\exp(il/g)$, clock frequency $w=gn$, $K=k^2$, $P=D\log k$, $x=-n\sigma$, $p=P+x$, $T=\tau-I_2$, $Y=T+n/K$, $G=p^2+Y^2$, $f=K(1+x^2/n^2)+1/K$. Thus $T$ in this note is **unshifted**. Other papers sometimes call $Y$ the spin. Profiles include $B=b_{11}$, $\Delta=b_{02}-b_{20}$, $d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$. Reality applies to the original data and exchanges the two ends of the clock. It does not make an arbitrary residue real. At a complex point $G=0$ need not force either component zero.

## Paying to get onto a curve, 24

[24](../../lean-pressure/statements/ActiveClockField.md) includes the stronger conclusion that an active pair forces $u$ algebraic over $k,\ldots,D^4k$ (third order without early activity). This is a separate finiteness problem from showing $\sigma,\tau$ algebraic over the clock **given** dependence.

* [X152 D](../X152/algebraic.md) adjoins actual forced pairs to the differential field of curvature and $u$. If $Y$ is transcendental, set $H=1/Y$, $U=Hx$, $V=H^2DY$. $H^4Q_2$ solves for $H^3D^2Y$ by the original pivot $8Y/3$. $H^5C_{32},H^7Q_3$ have degrees 3 and 4 in $V$ and nonzero resultant as a polynomial of $U$ at $H=0$. This gives a finite place calculation. At $x\sim XH^{-\alpha}$ with $\alpha>1$ the borderline $\alpha=2$ leaves $80v^4$ after $32Pv+3=0$. At bounded $U$ the zero direction requires the half-power check. The two imaginary directions require successive lifts and reality. The constant-$k$ specialization has its own resonant profile $I_2^2/K=185/228$. The first pair enters $Q_2$ and quadratically in $Q_3$, so a highest-harmonic argument at first appearance alone would miss cancellations.
* At a clock end with $k$ a unit and its derivatives bounded, divergent $T$ of weight 2 makes $\sigma$ of weight 1. The first pair would need weight 5. The second would have weight 10 against 8 in $C_{32}$. Then $Q_2,Q_3$ require the same nonzero leading monomial to equal $4a_*$ and $2a_*$ respectively. Bounded $T$ gives a unique highest power in $Q_3$ or the highest new curl. This also addresses a clock transcendental over the curvature field, where the coefficients are themselves differentiated.
* [Rates](../X152/rates.md) obtains the finite derivative index. For $G\ne0$, radial rate $A$, angular rate $W$ and $H=DW$ have weights $1,1,2$. Eliminate $DA,DH$ with pivots $8G/3,-G$. The remaining quartic has top $4A^4+H^2$. The combination $(D+6A)Q_3$ cancels a leading weight and starts another direction test. Minimal polynomial differentiation then bounds the derivative index. This method also feeds other dimension estimates. **Interface saving**, do not require the index in 24 to use its curve consequence. For a dependent early activation, retain the constant-germ test, D's algebraicity over $\mathbb C\langle k\rangle_D(u)$ and extension by separable differentiation. For the cubic-first route use 20 or the constant case. Check separately what 27 needs before dropping the rate work.

A turning point alone gives no shortcut. The analytic P4 control of 24 has $P=G=a_{22}=0$ at the turn, $D^2 k\ne0$, $n<0$ and quadratic squared amplitude $1/54$. Testing complex nonisotropy, $Dk\ne0$ or a nonzero cosine at an arbitrary chosen center is too strong.

## The case tree on the curve, 25

The parameter of a place matters. At $u=0,\infty$ the derivation is Euler and preserves bounds. At a finite nonzero $u$ it differentiates a local Puiseux variable with loss of a full order in $u-u_0$, regardless of ramification. The forcing and all its derivatives are bounded only in this second comparison. A pole of $k$ there forces $P$ divergent. The argument alternates between local leading equations and *global agreement of principal parts*. A local pole table is only the first step.

### 1. What grows at a clock end?

[D](../X152/algebraic.md) removes finite units. [H](../X152/vanish.md) removes zeros. At a zero use $h_0=1/K$, subtract the singular part $Jnh_0$ of $x$ with $J^2=-1$. Two high-weight factors force the shift. A differentiated row involving $h_0^2 s^3Ds$ for the remainder $s$ controls the smaller orders where the second pair can compete. A regular frame $((N-JL)/k,kL)$ then makes the highest new wave test possible. Here $N,L$ denote the Frenet normals.

For a pole $K\sim c u^m$ above infinity write $J=\lim\sigma=\pm i$, $R=im/(2Jw)$. The following is the P5 to P6 pruning in [B1](../X152/fourier.md), [C](../X152/spin.md), [I](../X152/poles.md).

| Spin at the pole | P5 candidates before refinement | Survivors of the P6 local tests |
|---|---|---|
| Bounded | $R=1,3/4,1/2$, no first pair | $R=1$, $T=O(1/K)$, possible indices $22,31,42$ in degree-index notation. Or $R=1/2$, only $31,42$, and $42$ required |
| Divergent slower than $k$ | $R=3/4$, growth $K^{1/3}$ | None |
| $T\sim tk$ | $R=1$ with $t\ne0$, or $(R,t^2)=(2/3,-1),(2/3,-1/6),(7/16,1/32),(3/4,-11/8),(-1,13/2)$ | $(2/3,-1)$ with none through degree three, or $R=1$ divergent, all pairs to be tested |

Already P4 bounds $T=O(k)$ in the growing case. The P5 refinement uses $Z=k(\sigma-J)$, $DZ=(P-2Jn)Z-2T/k-nZ^2/k$. The growing first, second, low and high cubic terms in the scaled equations occur at exponents $2-1/R,3-2/R,4-1/R,4-3/R$ for $R>0$. Reverse the polarity at negative speed. To use integer Taylor coefficients one has to rule out fractional inputs that can feed them. Check the first variation in $k,T,Z$ and the matched sources, including $9/7$, the slow quadratic term $-Jn^3v^2/10$, and the exceptional $C_{42}$ coefficients. For bounded spin leading cancellation delays a test by a power of $1/K$. Discarding the fourth harmonic gives a false obstruction. These are certificate-dependent comparisons.

**Actual saving, accepted.** For early activation [X164 review §§3–6](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests) bypasses the last bounded comparisons. The scaled second grows as $K^{1/|R|-1}$, leaving only $R=1$ among bounded cases. At $H=1/k$, an $H^2$ coefficient of $H^4(Q_3+6nC_{32})$ gives $12n^2(c_{30}-c_{12}-Jc_{21}-1/6)$. This supplies the missing profile before P6. The divergent refinements through $C_{42},C_{43}$ already leave only full speed if early activity is required.

### 2. Why a second pole table?

The [six reductions of J](../X152/global.md) must be true on the **forced** differential ideal. Even if a new term is small at an ordinary place, differentiating and eliminating a lower equation can put it in a later leading coefficient. In the no-first case compare, for example, weights $2+3a,2+4a$ against $0,2a$ for $a<-2$ at a curvature zero (lowest power wins), $Q_4$ at 10 against at most 5 at a finite unit and the two fast-spin rows at 2 and 5 against 1 and 4 (highest growth wins). This transfers much of 21. At divergent full speed a possible $3/5$ input must fail at $6/5$ by the coefficient 224 before the integer tests can be used. The forcing starts at one, with no $1/5$ term for the cross product. The four first corrections use weights $2,3,2,4$ and give in J's notation $F=2tB_2/3$. Thus the high cubic and second pair occur together there. The low cubic correction starts at scaled order three.

If **first is present** [M](../X152/firstplaces.md) must rebuild the delicate tests. All six reduced P5 equations $Q,C,M,N,A_{42},\mathcal B$ matter. A useful existing simplification is a common signed chart for a steep pole and a steep zero. Its augmented determinant, up to a unit, is
$$
 m^7(m+1)(3m+2)(5m+2)(7m+4)(11m^2+28m+8).
$$
It has no rational root for $m>1$ or $m<-2$. At a zero with opposite residue the determinant is $196608m^{11}n^{16}(m+1)^4$. When the quadrupole residue is zero, exponent one in $(0,2)$ needs $C_{43}$. A slow zero with the added $a/6$ in the derivative substitution leaves $d_0=33/16$, $I_2=B=0$, $a\to-23Jn/8$ as possible failure of regular $f$. At a finite nonzero $k$ the exceptional exponent $1/2$ needs two more rows, then the order-one determinants leave $d_0=3$, $K_0=4I_2^2$, $B=c_{21}=0$. At an ordinary curvature pole only fast and bounded-spin linear partners survive, neither compatible with these two exceptions. This is stronger than a classification of $k$ alone. The regular functions needed below are $K,Kx,G,f$.

### 3. The global comparisons

* **Bounded speed and spin alternatives.** The ordinary profile comparisons, including four explicit nonzero differences at $\Delta=-1/2$, remove ordinary curvature poles in the early bounded case. Now $f,G$ are regular everywhere on the compact normalization and hence constant. Write $f=2A$, $b=Kx/n$. The relation $b^2=2AK-K^2-1$ and Riccati give $G=(A^2-1)(KP/b+n)^2$. On the real moving germ $A>1$. The pole speed fixes the sign. This is the *cheap payoff* of all the bounds. One gets the matched conic, and half-period translation kills the cubics. The general no-first, no-second-or-no-high-cubic route in J also needs the divergent spin test from 21 and the final filters of [A](../X152/axis.md).
* **Divergent, no ordinary curvature poles.** When the leading data agree across the fiber and $f$ is regular away from the clock ends, [K](../X152/sinusoid.md) uses $F=f/2$, $V=K-F+i\,\mathrm{sgn}(w)Kx/n$, $VV^*=F^2-1$. Subtract the common principal parts at both ends. This proves $F=a+e(\xi+\xi^{-1})$ and $V$ polynomial of degree two on $\xi=u^{|w|}$, even on a cover. Nonnegativity on the whole unit circle identifies its roots up to phase. Absence of the first pair implies $t^2$ real and reduces the pullback to a quadratic in one sinusoid. Three P4 rows and two constant pivots give membership of $t^2(4m+1)$, a unit. Presence of the first pair needs P, Q and O below.
* **Ordinary curvature poles.** [L](../X152/mixed.md) allows the second and high cubic simultaneously. A correction $-d(0)/2$ to $I_4$ and a combination of $N,M,A_{42}$ at order three leave two profile quadratics in $g_*=t^2$. A specific $\mathcal H=G-a_*K-b_*f$ has no ordinary pole. Its opposite Laurent coefficients must match. [N](../X152/ordinaryfirst.md) with the first pair uses unique lifts to prove rationality, then counts one or two linear poles over $\xi=\pm1$ using residues. The fast test uses determinants and norms, including rechecking an omitted pivot. There is a genuine shorter alternative below.
* **First, no ordinary curvature pole.** [P](../X152/branch.md) needs the correction $np_1/t$ common. At $g_*=-1$ with second absent only a quadratic for it is immediate. The regular combination $G+K-2F/3+b/n$ supplies the missing lift. A quadratic cover would have two simple ordinary branch points at $K=0$. Their ratios and reality put them on the unit circle, forcing a real square equal to $-1$. [A shorter argument](sheets.md) works on the original cover. Multiply the two possible errors of one Laurent expansion. Their product is constant, and regularity of two derivatives excludes its nonsquare discriminant. This drops the higher-order uniqueness proof and (5) there. [Q](../X152/exception.md) now attacks the two $d_0$ exceptions from M. At $g_*=-1/4$ a $5/2$ coefficient leaves $(37d_0-119)/20$, nonzero at both. Two pivots fail together only at $9/5$. Laurent bounds permit counting one or two exceptional pairs. At $33/16$ a double-zero pair kills a required amplitude. At 3 a local cotangent expansion through order two contradicts divisibility for one pair or opposite constant and linear terms for two.
* **Last algebra in [O](../X152/regular.md).** Nonreal $g_*$ needs a complex phase in K. Sum and divide opposite differences by $g_*-\bar g_*$. Harmonics up through 2 and 5, two pivots and 14 rational equations in five variables give a unit ideal. [A shorter test](nonreal.md) uses just the two highest harmonics of each row. Two linear and three quadratic constraints on $g_*+\bar g_*,g_*\bar g_*$ lead to three six-row determinants and resultants of degrees **71 and 72**. For real $g_*$, reduced $Q,C,M$ have degrees $2,5,8$ in the sinusoid. At $v<0$ or $v>1$, $m\ne0$, $4m+1>0$, $Z=4vm+v-m=0$ needs its own unit test. Else two quadratics leave the four columns $1,w,u,wu$. The 12 rows give four-row minors. Resultants in $v$ have degrees **461, 474, 987, 1096** with gcd $m^{59}(4m+1)^{61}$. These last certificates explain very little about rigidity. They are a good benchmark for a principle.

### 4. A shortcut and its bill

[X242](../X242/shortcut.md), [accepted in scope](../../knowledge/graph/aaa773f7.md), replaces the two mixed ends of L and N by **one end with both tails** of the Laurent identity for $\mathcal H$. It still requires the ordinary comparison that supplies that identity. For fast and linear respectively the profile equations are
$$
1228g_*^2-172g_*-3=0,\qquad
8497225g_*^2+14984849g_*+5666416=0.
$$
The variation determinant $12g_*^2+(16s^2-40s+30)g_*+s^2-s$ excludes rational fractional orders. A lift modulo the seventh power of the local inverse clock uses 39 slots in three reduced rows. It leaves eight equations in six quantities over the quadratic field. With first absent, 20 minors and two $22\times22$ determinants of degrees 74,126 suffice. With first present the $22\times20$ test needs exceptional columns, fixed-degree interpolation and a degree-preserving modular lift (bound 1449 attained, the other projection misses its bound by two). [X258 review](../X258/REVIEW.md) separates extraction of the eight equations from the two final exclusions. This saves mathematical branches while keeping substantial certificate cost.

**Another trade, tested.** [Take a trace of a differential expression in the first metric](mixedends.md). This handles ramification at ordinary finite curvature, also with zero first amplitude. At a fast ordinary pole put $A=Kx/n$, $q=F-K/4$. The unknown sign cancels from $Dq+nA/2=n^2/z+O(1)$. Differentiating and adding $n^2K/4$ gives another degree-two Laurent polynomial. Its opposite coefficients and one coefficient of $K(Y-Y_0)$ suffice through logarithmic order **four**. Four determinants of size five and two resultants of degrees **79, 101** over the quadratic field suffice with or without a first amplitude. At a linear ordinary pole $-2D^2 K+6D(Kx)-12n^2 F+4n^2K$ cancels through the quadratic jet by Riccati, with the remaining simple pole zero by the first cosine test. Four determinants of size four give degrees **134, 142** after a common quadratic at infinity. This also reaches a local consumer. In the physical theorem, the linear projection costs nothing after the ordinary third-order equations and the short rationality proof of N. The pole is a zero of a nonzero real harmonic, hence on the real circle where rational curvature has no pole. This last cut uses the actual orbit. It does not by itself prove local 29.

## New test for K and O. Resolve the double root first

**X312, CLAIM with exact internal checks.** [Program](sinusoid.py), [output](sinusoid.txt). Conditional on X152's **real** sinusoidal pullback, both the exceptional split $4vm+v-m=0$ and the four-column computation in O can be removed. The same calculation includes K once the phase is real. It keeps $D_0$ free, so it requires no nonvanishing hypothesis on the first oscillator. This buys a simpler last step only. It leaves the hypotheses on ordinary poles, regularity and agreement at the ends. The [nonreal test](nonreal.md) is separate. [One product chart](nonreal.md#a-common-product-chart-with-no-root-count) and [one short expansion](nonreal.md#real-phase-from-the-same-clock) give the input for both. In particular only orders through four at one end are needed even in the real case.

**Inputs.** Use [X152 O](../X152/regular.md#real-g) through the reduced $Q,C,M$ numerators of degrees $2,5,8$ in $t$, from [pull.py](../X152/pull.py) with the first oscillator allowed. In K, $(2g_*+1)L-2D_0-9g_*-1=0$ simply sets this oscillator to zero. The equations used to obtain this real chart already incorporate the leading profile relations, including the equation for pressure slope. We use $v<0$ or $v>1$, $m\ne0$, $4m+1>0$, $g_*=t_0^2\ne0$. All variables in the pullback are real.

Eliminate $c_{12},nI_4$ by $C[t^5],C[t^4]$ with pivots $16g_*,-16g_*$. Keep the coefficients of each entire numerator at one scale. Expand uniquely in $L_0^i t^h$, $L_0=t(t-v)-vm$, $h=0,1$. Use the coordinates
$$
 u=1/g_*,\qquad W=nI_2/g_*,\qquad d=(1-2D_0)/g_* .
$$
Here $u$ is a scalar. For each coefficient multiply by $u$ to the maximum joint degree in $g_*,nI_2,D_0$. Divide out powers of $u,m,4m+1,v,v-1$. Normalize each nonzero polynomial by the coefficient of its largest monomial in lexicographic order $v,m,W,u,d$. The $(0,0)$ coefficient of $Q$ eliminates $d$ with pivot $m(1-v)/32$. Pseudo-reduce and normalize again. In the $(0,1)$ coefficient the specialization at $m=0$ is
$$
                         \frac{v}{512}(W+4v)^2 .
$$
This *excluded* boundary suggests using the slope of a line through the double root.

**One chart.** Put $W=m(y-8v)-4v$. This is invertible since $m\ne0$. Removing powers of the same units and normalizing again, the $(0,1)$ equation multiplied by 256 is
$$
 v A+m B=0,\qquad q=4v^2-5v+2,\qquad
 A=(y-4)^2+16(q-1),\qquad B=4vA-y^2 .
$$
Indeed $q-1=(v-1)(4v-1)>0$ on both real intervals. Thus $A>0$, $B\ne0$, and $(4m+1)B=-y^2$ gives $y\ne0$. In particular the entire $Z=0$ case of O has a valid chart. No choice of a square root or a saturation test remains.

**Linear remainders.** Pseudo-reduce in $m$ by this equation, allowing $A,B,y,24v-7,q$ as further units. The $(1,0)$ coefficient of $Q$ gives a quadratic $H=h_2u^2+h_1u+h_0$ with
$$
                    1572864h_2=(v-1)(24v-7)B^2.
$$
After pseudo-reduction in $u$ only the three coefficients $(3,1),(3,0),(4,0)$ of $M$ remain. Write their remainders $r_i+s_iu$ in that order. Here and above, pseudo-reduction cancels the top power by cross multiplication until the degree drops below the pivot degree. Strip units and normalize after each complete reduction. The three polynomials
$$
 F=r_1s_2-s_1r_2,\qquad D=r_1s_3-s_1r_3,\qquad
 E=h_2r_2^2-h_1r_2s_2+h_0s_2^2
$$
must vanish, even if some $s_i$ vanish. After stripping units their respective degrees in $(v,y)$ are $(15,12),(21,17),(22,16)$, with total degrees $16,21,22$ and $127,219,223$ terms.

**Certificate.** The two resultants $\operatorname{Res}_y(F,E),\operatorname{Res}_y(F,D)$ use sizes **28,29** and have degrees **304,290** in $v$. Their gcd up to a nonzero constant is
$$
 v^{27}(v-1)^{34}q^{24}(2v-1)(4v-1)^2(27v^2-33v+14)^2 .
$$
Neither interval meets this zero set. The last quadratic has negative discriminant. The code checks the Bézout identity by multiplication and verifies each resultant by univariate specialization at full-degree points. For total degrees $T,U$ and $y$ degrees $a,b$ the Sylvester bound $Tb+Ua-ab$ follows because every product uses $y$ indices summing to $ab$. The script uses 329 and 321 points, one above each bound. The fixed-degree resultant vanishes at a common finite root even at a degree drop. This proof therefore also covers exceptional values. Run from the repository root with

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/sinusoid.py
~~~

**Interpretation.** The discriminant of the old quadratic in $W$ contains $m^2(4m+1)$ times a polynomial linear in $m$ times a unit. The common double root at $m=0$ gives a rational parametrization without the extra pivot. Look for an analogous boundary *before* projecting the mixed-pole system. This extension is heuristic. The present check still uses X152's row generator, and is no independent rederivation of that generator or a statement about formal build time.

