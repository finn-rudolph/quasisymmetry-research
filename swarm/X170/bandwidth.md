# Bandwidth growth at a sheared resonant QS torus

**CLAIM, internal proof. Main nonlocal result.** This supersedes the bandwidth inequality in [triple.md](triple.md) and the fixed-degree statement in [collisions.md](collisions.md). It applies to **all central multiplicities**, arbitrary finite complementary bandwidth and arbitrary analytic coefficient dependence on the label. It needs no test on an algebraic curve. The price is a hypothesis of finite strength spectrum on a collar. There is no hypothesis on the Cartesian embedding spectrum.

## 1. Statement

Take the analytic nonrotational filling of the [brief](BRIEF.md), with nonconstant pressure, and one resonant angular QS torus with nonconstant strength. In any unimodular basis $(x,t)$ of the joint Boozer angles with $x$ the primitive resonant phase, write $Z=e^{ix}, W=e^{it}$. Suppose for some positive integer $k$
$$
                          |B|^2=P^k
$$
where the positive real $P$ is Laurent polynomial of bounded support on a collar of the torus. In particular take **strength squared or strength itself**. Let $D$ be its largest absolute $Z$ index on that collar, and $d>0$ the absolute degree of its central trace $P_0(Z)$. Count the following distinct points, each once:
$$
         r=\#\left\{\xi\in\mathbb C^*:\
                  \operatorname{Res}_{Z=\xi}\frac{dZ}{Z P_0(Z)^k}
                                                          \ne0\right\}.
$$

**Theorem 1.** Nonzero shear implies
$$
                         \boxed{\,D\ \ge\ d+r\,}.                  \tag{1}
$$
In particular **keeping the QS degree fixed forces zero shear**, since $r\ge2$. Indeed the sum of these residues inside the unit circle equals the positive angular mean of $P_0^{-k}$, the form having no pole at zero. Reciprocal reality pairs the nonzero residues. If $k=1$ and the central zeros are simple this gives $D\ge3d$. The same bound holds for any $k$ for which the $2d$ central roots are distinct and each of the displayed residues is nonzero. For $d=1$ it always holds.

There is a more specific requirement in the proof. At the first scale of growing $W$ at which the polynomial changes over generic bounded $Z$, certain factors of strictly one-sided $W$ support must already contribute. The coefficient of the highest $W$ power of their scaled product must vanish at **every one** of the $r$ points. Their full $Z$ widths are lost in the central limit. The same holds for reciprocal factors, hence the cost in (1).

**Direct test without factoring.** For each positive $W$ index $j$ with nonzero row, let $v_j$ be that row's order in any regular label at the selected torus. Take the **largest** $j$ minimizing $v_j/j$. The leading Laurent polynomial of this row in $Z$ must vanish at all $r$ points. Indeed this polynomial is the highest $y$ coefficient of $F$ in §4, hence divisible by $L$. Translation of angular origins multiplies the test polynomial by a scalar and changes its $Z$ origin together with that of $P_0$. A regular change of label does not change its roots.

## 2. The two kinds of components

Assume nonzero shear. Use the direction $q$ as an analytic label as in [poles.md, §2](poles.md), with field direction $(q,1)$ and $q=0$ at resonance. Pressure is active at nearby nonzero $q$. In particular at each such primitive rational $q=m/n$, $n>0$, the mean of $P^{-k}$ in unimodular time over each base $z=Z^n W^{-m}$ is constant. This is the only radial equilibrium condition used below. The nearby spectrum is two-dimensional by absence of an analytic angular QS shell. Use [twosides.md, §3](twosides.md) to factor on a punctured finite root cover, with fixed supports, multiplicities and windings and convergent Puiseux germs, choosing a continuation between the two real sides. Normalize each irreducible factor to have a nonzero finite coefficient limit and a limiting row of $W$ index zero. This is possible since widths add and $P_0$ has $W$ width zero. The remaining scalar has order zero and any remaining monomial is a power of $Z$. Each limiting row has no unit-circle zero, so the $W$ winding is zero. Also the $Z$ winding is the same on both sides by the common limit.

Call a root selected at rational direction when its time modulus is less than one over the base unit circle. On each irreducible component selection is either pure (all roots or none) or mixed (some but not all) for generic bases, by [trace.md, (1)](trace.md). Which alternative holds is fixed on each sufficiently small real side, by the finite support and winding formula. Separate the components into the following lists.

* $\mathcal M$ consists of components mixed on **at least one** side.
* The others are pure on both sides. Apart from vertical components ($Z$ constant), their normalized equations have constant row one and all other terms of strictly positive or strictly negative $W$ index. Indeed after shifting the $Z$ winding to zero, the winding vector must be an extreme vertex in both directions by the finite support bound. A term of nonzero $W$ index fixes the sign on both sides, and then a second $W^0$ term is impossible by reversal of $q$. This is the support argument of twosides.md, §3. With this normalization the limit is a constant, made one by the constant row. The positive components are unselected on both sides, the negative ones selected. Horizontal components ($W$ constant) are included here.

Let $U$ be the product of the positive components, including multiplicities, or one for an empty product. On the positive side the negative product is $U^*$ by reality, with $*$ conjugating coefficients and inverting characters. Indeed the support property just established characterizes these components in the winding normalization and is preserved with sign reversed under this involution. The assignment to the two lists and to positive or negative does not change on the chosen continuation to the other side.

We need two consequences for $\mathcal M$. Use the logarithmic time residue on a component $Q_i$, defined as a rational function at generic points:
$$
 R_i(p)=\operatorname{Res}_{s=0}P(q,Z e^{q s},W e^s)^{-k}\,ds,\qquad
                  p=(Z,W)\in Q_i .
$$
For $Q\in\mathcal M$, group it with every component $gQ$ carried to by a coordinate translation $g=(c,e)$ of Puiseux germs satisfying
$$
             \log c-q\log e\equiv 2\pi i(u+v q),\qquad
                                  u,v\in\mathbb Z .               \tag{2}
$$
These are equivalence classes. Such components are non-binomial since mixed selection is impossible on binomials. Between two members there is just one such translation: the stabilizer of a non-binomial component is finite torsion and (2) forces a torsion pair to be the identity. The multipliers satisfy $c\to1,\ e\to e_0\in\mathbb C^*$. They continue through zero on the cover as units, so the same list and condition apply on both sides.

By [escape.md, Lemma 3](escape.md), with its proof equally valid on the negative side (or invert $Z$), on the side of mixing
$$
                      \sum_g R_{gQ}(g p)=C_Q(q)
                                 \quad\text{on }Q .               \tag{3}
$$
All members are mixed on that side. The identity continues to **both sides**, including the high rational directions there. In detail, the functions in (3) are rational in $p$ over the field of meromorphic germs on the finite cover by the finite derivative formula. The vanishing tangential derivative after clearing denominators is divisibility by the defining factor, checked by polynomial division after removing monomial units. A remainder vanishing on the generic transcendental parameters of that lemma vanishes identically. Denominators do not vanish identically on a component since at generic points the logarithmic direction is transverse and the other factors are nonzero. Shrink past any exceptional specializations. This is the continuation argument of [collisions.md, §4](collisions.md), applied to the **sum**, not to individual residues.

At high rational directions the total contribution of each such class to the sum of **unselected** time residues is constant over the base as well. Indeed (2) acts within a fiber and preserves selection by the annulus argument in escape.md, §2, whether or not the component is now mixed. Pair the unselected points by the translations and use (3), with the common change of time differential $ds=n\,d\log w$ for unimodular time $w$. The number of unselected points on $Q$ is locally constant at regular base points on the unit circle. The total sum of time residues is zero by the residue theorem (the extremes of the time support have opposite strict signs). Subtracting the selected sum and these class sums leaves a **constant trace over the unselected pure components**. These are the factors of $U$ and the unselected vertical components.

## 3. Residues at finite affine positions

For clarity we record the local consequence of the last trace. On the normalization of each unselected pure component use the meromorphic one-form
$$
                       R_i\,d\ell,\qquad
                 d\ell=d\log Z-q\,d\log W .                       \tag{4}
$$
At each finite affine position sum the ordinary residues of (4) over branches of those components there, obtaining a weight. The positions possibly needed are the singular points, intersections and logarithmic critical points of the reduced components. There are finitely many with Puiseux coordinates as in [monodromy.md, §2](monodromy.md). Use the distinct positions and allow zero weights.

At a high rational parameter the weighted sums at every projected value are zero. In fact the trace times $d\log z$ is the pushforward of these forms, since $d\log z=n\,d\ell$ and the time residue in $w$ is $R_i/n$. Integration around a value shows that the residue of a pushforward is the sum of the residues over it, also at ramification. No puncture maps to a nonzero finite value by the unique extreme time coefficients. The weights vary analytically on a smaller punctured real interval. For one direct justification use the relative coordinates $\ell=\log(Z/Z_i)-q\log(W/W_i)$ and $\log(W/W_i)$ near the position. The weight is the coefficient of $\ell^{-1}$ in the local sum of the indicated time residues, by the same pushforward argument. On a small fixed circle in $\ell$ at an ordinary parameter, the appropriate groups of roots can be enclosed by disjoint contours locally. This persists after shrinking the interval by continuity and separation of the position list, as in [scale.md, §3](scale.md). The local weights so defined agree on overlaps. No assumption on node type is needed.

Consequently by the [alignment lemma, trace.md, §5](trace.md) these weights sum to zero **in each class of positions whose coordinate ratios satisfy (2)**. In particular they cancel separately for each specified nonzero finite limiting $Z$ and specified order of $W$: aligned positions have $Z_i/Z_j\to1$ and $W_i/W_j$ of order zero, by the Puiseux logarithm argument of escape.md. This argument applies on either real side, using its unselected vertical list.

## 4. The first $W$ scale

Write $\nu_{aj}$ for the order of the nonzero coefficient of $Z^a W^j$ in $P$. Set
$$
    \tau=\min_{(a,j):\,j>0}\nu_{aj}/j>0,\qquad
    y=q^\tau W,\qquad F(Z,y)=\lim_{q\to0}P(q,Z,q^{-\tau}y).
$$
Extend the cover to take the power. $F$ is polynomial of positive degree in $y$, with constant coefficient $P_0(Z)$. Each normalized actual factor has a finite nonzero limit in this scaling: its minimum coefficient order after scaling is at most zero by the original limiting row, and these minima add to zero for the product. Denote the scaled limit of $U$ by $\bar U$ (a label for the limit, **not** conjugation). It is a polynomial in $y$ with constant term one. Write $L(Z)$ for its leading $y$ coefficient, including $L=1$ if $\bar U=1$.

We claim that
$$
   \operatorname{Res}_{Z=\xi}\frac{d\log Z}{P_0(Z)^k}\ne0
                         \quad\Longrightarrow\quad L(\xi)=0 .     \tag{5}
$$
Suppose instead that $L(\xi)\ne0$. Take the real side on which vertical factors approaching $\xi$ are **selected**. For $|\xi|<1$ take $q>0$, for $|\xi|>1$ take $q<0$, by $|Z|=|W|^q$ on the base circle. Using the continued power $q^\tau$ changes at most a constant phase compared with $|q|^\tau$ on that side. The limiting polynomials in our convention are the same.

Let $\gamma$ be a small positive circle about $\xi$ avoiding zero. Use generic radii throughout. Over its closed disk the roots of $\bar U$ stay in a compact subannulus of the $y$ plane, since $L$ is nonzero there and the constant term is one. Over the **circle** all the distinct roots of $F$ stay finite and nonzero as well. Choose a fixed annulus with boundary circles containing these sets of roots in its interior. For small $q$, the roots on the scale are precisely those inside this annulus on the circles being considered. We can enlarge the annulus by any fixed amount as needed. The other roots tend to zero or infinity uniformly over the paths in the next paragraphs.

We will integrate (4) on the lifts of $\gamma$ to the roots on this scale, counting each distinct point once, since the multiplicity is already in $R_i$. The unselected pure contribution from $U$ is **zero**. Indeed over the disk the portion of $U$ with $y$ in our annulus does not meet the annulus boundary by uniform convergence to $\bar U$. Apply the residue theorem to the normalization of this compact portion with boundary over $\gamma$. All the relevant positions have $Z\to\xi$ and $W$ order $-\tau$, by shrinking the disk to avoid all other limiting $Z$ values from the finite list and enlarging the annulus to include all nonzero finite limiting $y$ values there. Conversely all such positions on $U$ are included. No unselected vertical component can pass through them. Section 3 therefore gives zero sum of residues, proving the assertion. There are no negative pure roots on the scale since their limit is one, and no vertical roots above the circle.

## 5. A period comparison for mixed components

The individual residues of $\mathcal M$ could be unbounded, even along an entire moving group of nearly coincident roots. We show their combined integral on the circle tends to zero. We give details of the paths, the change of fibers and the estimate.

Use also a second loop $\gamma_0$ winding once about $Z=0$, for example a generic circle there. Join the loops by a fixed path, using a common base point and paths out and back as needed. Work off a finite set in $\mathbb C^*$ so that:

* The distinct nonzero finite roots of $F$ give analytic sheets, with their multiplicities fixed and no lost degrees.
* Along the paths for small nonzero $q$ the distinct actual roots on the scale are analytic sheets as well, avoiding all poles of (4), and no two distinct sheets meet.

For this one removes the zeros of the extreme coefficients and the discriminant of the square-free part in $y$ of the limit over $\mathbb C(Z)$, with any denominator zeros. For the actual equations one removes the finite nonzero limits of their corresponding exceptional coordinates and of the positions of §3, also any vertical components. These are finite lists by elimination on the finite root cover. The loops and connecting path have fixed small neighbourhoods avoiding these lists. There is no restriction on ramification **inside** the loops. Repeat both based loops the same finite number $M$ of times to close every limiting sheet. For actual sheets one may also use the sums over all lifts of a closed set of sheets, which close as a cycle even when permuted. The estimates on compact sets here follow by small-circle root continuity in disjoint disks about each limiting root. This works for repeated limiting roots. Actual scaled roots in one such disk have uniformly bounded logarithmic derivatives along the paths by the Cauchy estimate on slightly smaller, simply connected neighbourhoods.

**Change of fibers.** For a closed group of lifts above a loop, integration of (4) equals the integral of the residues taken instead at **fixed $Z$**, with the differential $d\log Z$ outside. Indeed integrate
$$
              P^{-k}\,d\log Z\wedge d\log y
$$
on a thin tube about the closed lifts, with the loop parameter first and the small normal circle second. Use the two transverse fiber directions $(0,1)$ and $(q,1)$ in logarithms. They are homotopic through transverse directions $(u q,1)$ for $0\le u\le1$ by the uniform derivative bound just shown. For each fixed small $q$ the tube can be taken sufficiently thin to avoid all other roots during the homotopy. The closed two-form has equal integrals on the two tubes. Dividing by $2\pi i$ gives the assertion since in the latter coordinates $d\log Z\wedge d\log y=d\ell\wedge d\log y$. In particular the integral over **all** roots tending to a specified limiting sheet, summed over closed paths, is bounded: in the fixed-$Z$ calculation take a circle about the entire cluster in $y$, on which the scaled polynomial is bounded away from zero. No bound on the separate residues is being used.

**Grouping.** At the common base point partition the germs of the limiting roots $Y(Z)$ of $F$ into classes up to multiplication by nonzero constants as analytic germs. This property continues along the chosen paths. For either repeated loop, every member of a given class has the same winding $b$ in $y$; write $a$ for the winding of $Z$. Use $(a,b)=(0,b_1)$ on the loop about $\xi$ and $(M,b_0)$ on the other. Whenever some limiting sheet in the class comes from $\bar U$, $b_1=0$. Indeed over the disk at $\xi$ all $\bar U$ roots remain finite and nonzero, and by taking the circle sufficiently small their paths lie in small disks about nonzero roots at its center. The connecting paths cancel after repetition.

For this class, the integral over only the $\mathcal M$ lifts, divided by $2\pi i$, is **exactly**
$$
                  (a-q b)\,K(q),\qquad
          K(q)=\sum_{Q} n_Q C_Q(q),                               \tag{6}
$$
with the **same** $K(q)$ on both repeated loops. Here $Q$ runs over one representative of each translation class (2) in $\mathcal M$, and $n_Q$ is the number of its distinct sheets at the base point tending to this class of limiting germs. For a proof, translation $g=(c,e)$ takes those sheets over the loop to sheets over the loop scaled in $Z$ by $c$, remaining in this limiting class since $c\to1$ and $e\to e_0\ne0$. The inverse gives a bijection. The shifted paths can be used instead of the originals on $gQ$ without changing the integrals of (4): deform the base loops by this small scaling in their fixed neighbourhoods free of exceptional coordinates, and lift. On the translated paths $d\ell$ is unchanged. Thus (3) sums the integrands to $C_Q(q)\,d\ell$ on the representative. The winding total in $y$ on its lifts is $n_Q b$, by uniform closeness to the limiting paths and closure as a cycle. The count at the base point is the same for both loops. This proves (6).

If $b_1=0$, (6) gives zero on the loop about $\xi$, without any bound on $K$. If $b_1\ne0$, there is **no** sheet of $\bar U$ in this class. All actual roots tending to the class are from $\mathcal M$, on both loops. The change-of-fibers bound applied on the second loop then gives $(M-q b_0)K(q)=O(1)$, so $K(q)=O(1)$. On the first loop the integral is therefore $O(q)$. This proves the desired vanishing limit after summing the finitely many classes. Using all sheets returns $M$ times the integral on the original circle, since the connecting paths cancel.

## 6. Contradiction and count

For the integral of (4) over **all** roots on the scale above $\gamma$, §§4–5 gave a zero limit. Compute it again by the change of fibers at fixed $Z$. The sum of residues tends uniformly along the circle to that over all nonzero roots of $F(Z,y)$ of
$$
                              \frac{d\log y}{F(Z,y)^k}.
$$
This follows by contour integration on the two annulus boundaries. The sum is $-P_0(Z)^{-k}$, since the residue at zero is $P_0^{-k}$ and the differential is regular at infinity by positive degree in $y$. Thus the integral tends to
$$
                      -2\pi i\operatorname{Res}_{Z=\xi}
                                         \frac{d\log Z}{P_0(Z)^k},
$$
nonzero by hypothesis. This proves (5).

The leading coefficient $L$ therefore has $Z$ width at least $r$. The full positive product $U$ has at least this width, as does its reciprocal. Both have constant unscaled limit. The other factors together have width at least $2d$ by their central limit. Adding widths gives $2D\ge 2d+2r$, as claimed. $\square$

**Remaining scope.** The argument does not exclude factors which spend this bandwidth. They can bring roots in from $y=\infty$ over the central zeros, invalidating the bounded-disk step of §4. The reciprocal-factor and further escaping-scale tests in [scale.md](scale.md), [equality.md](equality.md) and [escape.md](escape.md) address other cases. In an infinite spectrum there need be no finite global list of components or exceptional positions to which the translation and alignment arguments apply.

## 7. A bound involving the range of the transform

**Further CLAIM.** The argument also controls the *other* frequency using the direction range on a connected interval of regular tori. Keep the hypotheses of Theorem 1, with $q$ finite on this interval and the selected torus interior. Suppose its image contains $(-b,a)$ with $a,b>0$. Let $J$ be the largest positive $W$ index attaining the minimum defining $\tau$ in §4, so $J=\deg_y F$. Then
$$
                       r\ \le\ J(1/a+1/b).                       \tag{7}
$$
In particular the complementary cutoff cannot be arbitrarily small at fixed direction range. One can take limits in the endpoints. Neither monotonicity of $q$ on the interval nor algebraicity of the profiles is required. The proof is given separately so Theorem 1 remains local to the sheared collar.

First, $P$ has the **same finite support bound throughout the regular interval**. In fact the signed pressure-root and closed coframe construction of [poles.md, §2](poles.md) gives local analytic labels and marked angles at every regular level, with the labels having invertible analytic transition maps. The angular origin can change by a leafwise translation on overlaps, preserving vanishing of coefficients. The identity theorem therefore continues all coefficient zeros and also shows the projective direction is locally nonconstant everywhere. In particular the finite-support assumption of Theorem 1 can itself be weakened to finite spectrum without a common bound on an **uncountable set** of regular levels in a common marking. There is then a common finite box on an uncountable subset by countability and an interior accumulation point, giving the same analytic continuation. A single fixed box on any sequence accumulating at a regular leaf also suffices.

We show that the proof of (5) works with a larger list $\mathcal M$, namely all components mixed on **any open subinterval** after continuation. Work on a compact connected subinterval containing the selected torus, allowing the endpoints in (7) to be approached from inside. Choose analytic angle origins on successive overlapping charts and continue the coefficient and factor germs along the interval, passing an exceptional point by a chosen Puiseux continuation. On overlaps translations of the angle origins commute with coordinatewise multiplication, so the translation ratios are independent of this choice. Factorization and matching exponent supports use the same finite polynomial equations as in twosides.md, §3. Locally there are finitely many exceptional labels, by discreteness of the exceptional sets in those equations for nonidentical specializations. On a compact interval use finitely many charts and continuations. At an isolated exceptional label normalize each factor by a scalar to have nonzero limit. The limiting product is the actual polynomial there up to a unit, since the product of the limits is nonzero. The factors may become reducible at the exceptional label. In particular no limiting factor has any real-torus zero. The two winding indices are constant throughout this continuation by continuity, with monomial normalizations carried along consistently. This argument also works if a factor limits to a single monomial.

The point requiring care is to preserve selection for the translations in **the rational version** of (2), now far from the selected torus. For a generically non-binomial component the finite list of translations carrying it to another is given by matching coefficients, with two independent character ratios specified. Thus it continues meromorphically on a finite root cover along this path. Relations
$$
                 \log c-q\log e\equiv 2\pi i(u+v q),\qquad
                                u,v\in\mathbb Q
$$
continue as well, changing $u,v$ at most by integers with the logarithm choices. At any intermediate exceptional label neither multiplier can vanish or diverge. Indeed in a local root parameter $h$ their logarithms are integral orders times $\log h$ plus regular functions. An uncancellable coefficient $(l_1-q(h)l_2)$ of $\log h$ must vanish identically, by continuing once around zero. Nonconstancy of $q$ implies both orders zero. Thus $c,e$ are units throughout and $|c|=|e|^q$ on the real path.

For one such translation on a component $Q$, consider the property that some point on the complex component satisfies
$$
         \log|Z|-q\log|W|=0,\qquad
               \log|W|\ \text{and}\ \log|e W|\ \text{have opposite signs}.
                                                                    \tag{8}
$$
At exceptional labels use the full limiting zero set of the continued normalized factor. This property is closed along the chosen path. The sign condition keeps $|W|$ between $1$ and $1/|e|$, hence both coordinates in compact subannuli, and equality at an endpoint would give a real-torus zero before or after translation. The translated zero set relation persists at the limiting label by coefficient comparison, with the same monomial shift and a nonzero scalar after normalization.

The property is open as well. Through a realizing point take any local branch of the reduced curve. On it $\log|Z|-q\log|W|$ is harmonic on normalization and cannot be identically zero. Otherwise a local holomorphic logarithmic primitive is constant, so the component lies on a logarithmic time line. Irrational direction is impossible there by independence of the exponents on such a line, and at rational direction the entire corresponding subtorus translate would occur. Its log moduli in (8) force it to meet the real torus. Thus on this branch the harmonic function takes both signs arbitrarily close, while the second condition stays strict. To see persistence even at a multiple or singular branch, choose local logarithmic coordinates with first coordinate $\log Z-q\log W$ minus its value at the point, allowing the coefficient $q$ to move. The zero set at the original label on the fiber of first coordinate zero is isolated locally, since no time line occurs. Keep the unshifted first coordinate at the same purely imaginary value for nearby labels. A small transverse disk in that fiber still contains a root by the argument principle, with the strict signs retained. This proves openness.

Near the selected torus (8) is impossible by the compact-annulus argument of escape.md, §2. Therefore it never occurs. In particular on any ordinary subinterval where $q$ is a regular label and a component is mixed, the proof of [escape.md, Lemma 3](escape.md) applies. One shrinks away from the finitely many exceptional directions of the fixed supports, and away from pressure-critical levels. The only steps there using proximity to resonance for translations were bounded multipliers and preservation of selection, both now established. The logarithmic alignment, local monodromy and coset arguments are unchanged. Its integer-class residue identity (3) continues back to the selected collar by the same rational-function argument as in §2. Conversely every persistent integer-aligned translation there continues to the ordinary interval, since the coefficient comparisons and the analytic alignment persist. Thus (3) and the constant-trace subtraction work for the enlarged list $\mathcal M$. Components in each translation class are included together. The remaining components are a subset of the original pure list, so §§3–6 still prove (5) for the resulting smaller positive product.

To see (7), take one remaining positive component contributing a scaled highest coefficient of positive $Z$ width. Let $j_i$ be the $y$ degree of its scaled limit and let $l_i,h_i$ be the least and greatest $Z$ indices at that degree. Necessarily $j_i>0$ and the full component is non-binomial. Its support has winding zero and contains the origin. It remains pure at all ordinary directions of the interval. Therefore every nonconstant exponent $(v,j)$ of this component has
$$
                         q v+j\ge0\quad(-b<q<a).
$$
Indeed the pairings start positive near zero. If some become negative, they cannot all pass through zero together by rank two, and an open interval of both signs would make the selection mixed by the winding formula. All ordinary direction values needed for this argument are dense in the image by analytic nonconstancy. Hence $l_i\ge-j_i/a$ and $h_i\le j_i/b$. The other positive components with zero scaled leading width add nothing to the width count. Using multiplicities, add these inequalities and use (5). The sum of the $j_i$ with multiplicities is at most $J$ by multiplication of the scaled limits. This proves (7). $\square$

### In the original transform and winding

Take $M>0$, $\iota_0=N/M$ and $t=A\theta_B+B\phi_B$ with $MB+NA=1$. If on a connected regular interval containing the selected surface the **finite** transform ranges over $(\iota_0-\Delta_-,\iota_0+\Delta_+)$, then
$$
                \boxed{\quad r M^2\le J(1/\Delta_-+1/\Delta_+).\quad} \tag{9}
$$
Here $J$ is unchanged by replacing $t$ by $t+l x$ because the $W$ indices and row orders do not change. In particular this is an obstruction involving the transform away from the selected torus and the leading departure from the resonant profile.

For completeness, it is not necessary to assume $A\iota+B$ stays nonzero. In §7 use the continuous direction $\omega=(M\iota-N,A\iota+B)$, nonzero, with positive second component at the central label. The rational alignment condition in homogeneous form is
$$
           \omega_2\log c-\omega_1\log e
                        =2\pi i(u\omega_2+v\omega_1).
$$
The unit argument at an exceptional label still works since the direction varies projectively. Condition (8) says that the real logarithmic moduli vector is a multiple of $\omega$ and that this multiple and the corresponding multiple after translation have opposite signs. This description extends through $\omega_2=0$: both vectors are bounded by the bounded translation in log moduli and the opposite signs, and a multiple zero again forces a real-torus zero. The local disk argument uses the nonzero covector $(\omega_2,-\omega_1)$. Thus selection preservation, which is unchanged on reversing both time signs, holds on the full interval. One only applies Lemma 3 on ordinary subintervals avoiding $\omega_2=0$, and its constant-sum identity continues meromorphically across such a zero. Mixing at an isolated direction is not needed. The remaining non-binomial components consequently have $(v,j)\cdot\omega\ge0$ throughout, by the same both-signs argument. Multiplying by $M$ gives
$$
                   j+(M^2 v+M A j)(\iota-\iota_0)\ge0 .
$$
Evaluate at both endpoints and subtract the allowed bounds on $v$ at fixed $j=j_i$. This gives $M^2(h_i-l_i)\le j_i(1/\Delta_-+1/\Delta_+)$. Summing proves (9).

One may keep integer rounding: for **some** $1\le j\le J$ the interval
$$
     \left[-j/(M^2\Delta_+)-A j/M,\quad j/(M^2\Delta_-)-A j/M\right]
$$
must contain two integers at least $r$ apart. Take $j$ to be the sum of the contributing $j_i$ with multiplicities, and the integers to be the corresponding sums of $l_i,h_i$.

There is also a qualitative consequence for a general projective direction range. Choose a continuous lift of the direction to unit vectors in the $(x,t)$ basis, starting with $(0,1)$ at the selected torus. The homogeneous argument just given uses only the projective direction and so applies in each local finite chart. At least one surviving positive factor has a scaled coefficient of positive width by (5). Thus the lifted range lies in the intersection of two closed half-circles with independent normals $(l_i,j_i),(h_i,j_i)$. This is an arc of length **strictly less than $\pi$**. Even if one works by compact exhaustion of the regular interval, only finitely many such pairs from the fixed central factors are possible, so a single pair works along a cofinal subsequence. In particular the projective directions must omit an open interval.
