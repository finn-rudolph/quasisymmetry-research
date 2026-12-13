# X161 referee report · 13 December 2026

## Important

**ACCEPTED. Close the first-pair case at level six.** The curvature
projection proves the stronger [four-row theorem](theorem.md#L9).
It requires no prior information about tilt at clock infinity. The
direct pole investigation held in reserve is unnecessary for this
case. No accepted graph fact needs correction.

There is a useful intermediate conclusion. **At level five a real
germ with first transport would have transcendence degree exactly
one**, by the four-row theorem together with X160 and X152 D.
Level six excludes that last possibility by X152 R. Keep the levels
distinct in the merge. For the filling, this closes the outstanding
integer plateau on the definite, nonzero-speed disk. The separate
audit of coverage from the original angular hypotheses remains
important.

I reviewed the repository lane through `accd293`, including the
[brief](BRIEF.md), [brief notes](BRIEF_NOTES.md), [pilot](brief/pilot.md),
[notes](NOTES.md), [result](result.md), proofs, code and transcripts.
There is no independent-lane dictionary to translate.

## Verdicts

Use the [X152 disk, §1](../X152/axis.md#L46) in toroidal flux,
$B_0=\eta=1$, $I_0=0$, $k>0$ for real germs, zero transform derivatives,
mean gauge, $c_{03}=0$, fixed real strength, pressure and current
profiles with arbitrary $p_\psi(0)$. Write $l=g_{\rm ax}\varphi_B$,
$D=d/dl$, $n=w/g_{\rm ax}$, $w=\iota-N$ a nonzero constant integer,
$u=e^{il/g_{\rm ax}}$, $\xi=u^{|w|}$, $I=i\operatorname{sgn}w$.
The primitive phase is $\vartheta_B-N\varphi_B$. A pair means the
homogeneous addition to $\beta$ after subtracting the particular
solution. $D(a_{dm},b_{dm})=mn(-b_{dm},a_{dm})$. First transport
means $a_{11}^2+b_{11}^2>0$. Allow both phases of all later pairs,
including simultaneous $(2,2),(3,1),(3,3),(4,2),(4,4)$ on the same
clock. No reflection or parallel-current profile hypothesis.

Set $x=-n\sigma$, $P=D\log k$, $p=P+x$, $Y=\tau-I_2+n/k^2$.
Here $p$ is a component. Write $E=b_{02}-b_{20}$,
$d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$, $C_0=c_{30}-c_{12}$, with
$\mathrm{pp}=p_\psi(0)$. The profile $b_{11}$ in the strength is
distinct from the first transported sine. P4 uses $Q_2,C_{32},Q_3$.
P5 adds $C_{42},C_{43},Q_4$ and P6 adds $C_{52},C_{53},C_{54},Q_5$.
At each level the listed rows vanish and Riccati holds. These
are identities of axial Taylor series, so all arclength derivatives
are available.

The four-row test on its own uses a differential field over
$\mathbb C$ with $k,\xi$ algebraically independent, $n\in\mathbb R^*$,
$D\xi=In\xi$, $I^2=-1$, $x,p,Y$ algebraic over $\mathbb C(k,\xi)$,
$Dk=(p-x)k$, $Dx=x^2+n^2(1-k^{-4})+2nY/k^2$, and the real
profiles and Laurent pairs of [theorem, lines 16–25](theorem.md#L16).
Assume $Q_2=C_{32}=Q_3=C_{43}=0$ with the **longitudinal**
reconstruction. The places and auxiliary coefficients can be complex.
The following intermediate exclusions are implications under the
contradiction hypothesis of first transport. All grades include the
exact coefficient comparisons in the cited files. No further step is
missing for these statements within scope.

| Result | Grade and evidence |
|---|---|
| No first pair on this algebraic surface. In particular no real P6 germ of the brief with first transport, even without specifying any tilt pole. | **ACCEPTED** · [theorem](theorem.md), [X152 R, S](../X152/REVIEW.md#L58), [X160](../X160/REVIEW.md#L7), proof checks below. |
| The four differential consequences $Q,C,M,N$ have maximal $p,Y$ jet orders $2,3,3,5$. Both implementations agree on the six raw rows for each axial choice and on the four longitudinal combinations. | **ACCEPTED, exact** · [rows](rows.md), [multipliers](rows.txt), [comparison](compare_disk.txt), [complex disk](complex_disk.txt), [referee derivation](review/disk.py). |
| At every $k$ pole with generic clock a pole of $P$ would have exponent one, with the four possible leading squares of Lemma 1. Each is impossible. | **ACCEPTED** · [slopes](slopes.md), [faces](slopes.txt), [Lemma 1](growing.md), [lifts](growing.txt), [referee tests](review/test_poles.py). |
| If $P$ is bounded there, $x,p=O(1)$ and $Y=O(k)$. The successive limits at a suitably oriented clock end have $R=1$ or $(R,g)=(1/2,0),(2/3,-1),(7/16,1/32)$. The high-spin differential ideal through four derivatives of $f$ is the unit ideal over $\mathbb Q$. | **ACCEPTED** · [Lemma 2](slow.md), [equations and exact basis](slow.txt). The elementary fixed-point test also suffices. |
| The first harmonic removes the three lower speeds. At $R=1$ the series are regular in both variables, $g=-1$ or $1/2$, and there is a formal characteristic with free leading $1/k$ coefficient. | **ACCEPTED** · [Lemma 3](matrix.md), [linear tests](matrix.txt), [physical spin](corner.txt), [referee endpoint](review/endpoint.py). No algebraicity of the characteristic is claimed. |
| On that characteristic $g=1/2$ requires a fixed nonzero scaled second amplitude. At $g=-1$ the quadratic obstruction has leading coefficient $31/30$. Both are impossible. | **ACCEPTED** · [Lemma 4](diagonal.md), [full coefficient](diagonal.txt), [referee calculation](review/endpoint.txt). |
| Starting with the same residues and profile conditions, the raw norm test gives integral exponents for $g=1/2$. At $g=-1$ the $3/5$ term fails at $16/5$, leaving integral exponents. There is a cubic obstruction with coefficient $5/32$ using the first three rows, and the fourth row recovers the full quadratic. | **ACCEPTED** · [audit](audit.md), [indicial check](raw_rate.txt), [eliminations](raw_check.txt). |
| Separate P4 pilot at generic $k$, $x\sim\xi^\nu X(k)$, $\nu>0$ rational, $X\ne0$ algebraic, with first transport and $p=o(x)$. Then $Y=o(x)$ and $X=B/k$, $B\in\mathbb C^*$. | **ACCEPTED** · [proof](brief/pilot.md), [bounds and resultants](brief/pilot.txt). Unused in the exclusion. |
| Earlier version with the additional $Q_4$ identity. Its two alternative growing-speed eliminations also work. | **ACCEPTED** · [result, lines 46–50](result.md#L46), version `6fbead5` of `rows`, `slopes`, `growing` and their transcripts. Superseded for the main theorem. |

## Independent checks

### From the embedding

I used real Cartesian disk coordinates $s,v$, $q=s^2+v^2$,
$\mathscr R=s\partial_v-v\partial_s$, $W=(D+n\mathscr R)\mathbf X$.
With $S=\mathsf H/b^2$, $b$ the strength, the mean force equation
fixes $\mathsf H_2=-p_\psi(0)q/2$ and
$\mathsf H_4=-q(p_\psi(0)\langle S_2\rangle+\mathrm{pp2}\,q)/4$.
Here $\mathrm{pp2}$ multiplies $q$ in $p_\psi$. I expanded $b^{-2}$
directly. The centered inverses of $\mathscr R$ at degrees 1–3 are
$-\mathscr R,-\mathscr R/4,-(10\mathscr R+\mathscr R^3)/9$ on the
nonzero modes. Adding the four free transported pairs gives the
source used in each successive shape solve.

For the determinant use $W$ in the last column, since the extra
angular velocity lies in the disk tangent plane. For the longitudinal
pairing use $W^2-nW\cdot\mathscr R\mathbf X$ before any residual
vanishes. For the norm version use $W^2$ directly. Taking the exterior
derivative of the disk covector equation gives the compatibility form
$$
 \frac{1}{m+1}
 \left[\sum_i\{W_i,\mathbf X_i\}+\mathscr R(S\beta)\right]_{m-1}
       -[S I_{\rm current}/q]_{m-1},
 \qquad \{f,g\}=f_sg_v-f_vg_s .
$$
The term $f(l)s^m$ left in the binormal changes coefficients 0 and 1
by $mk(Df-(p+x)f)/(m+1)$ and $-m(m-1)knf/(m+1)$. I checked both
changes after solving, together with the determinant, radial and axial
residuals. The initial curl is precisely Riccati. The correction to
$3Q_2$ is $2(pa_{11}+nb_{11}^{\rm osc})$. A degree-four pair first
enters at the next level.

[My exporter](review/disk.py) generates the polynomials before
importing any lane engine. It applies the [lift](../X151/row_lifts.txt)
and [subtractions](../X151/drop43.txt) as definitions, differentiating
the full forced expressions. In $M$ the source is raw $C_{32}$, in
$N$ it is the reduced $C$. All 12 raw comparisons, the four
combinations (48, 269, 881, 2392 monomials) and the derivations agree
[exactly](review/disk.txt). For the norm audit, the angular residual
at degree $m$ vanishes by the radial equation and the preceding
compatibility, including the solved coefficient 1. Through $m=4$
these preceding rows are precisely available. Thus changing axial
equation is justified even in the four-row problem.

### Growing logarithmic speed

The field generated by $x,p,Y$ over the two independent coordinates
is finite and closed under $D$ by separable differentiation. Complete
over $H=1/k=0$ with coefficient field $\overline{\mathbb C(\xi)}$.
If $P$ has a pole, $-D/P$ is $H\partial_H$ plus a positive-order
coefficient times $\xi\partial_\xi$. The correction to a lifted
constant at each positive exponent $a$ has pivot $a$. Extending
the lifted clock to algebraic coefficients uses simple roots and
preserves residues. This proves the ordinary jet rule even for a
ramified pole. The lifted **initial** clock is transcendental over
the scalar data. Its actual series retains the transport derivative.

I checked the weight cones in [slopes.py](slopes.py). Bounds are
tested on the entire polynomial at each vertex. Strict interiors
use the common equalities, while the edges $a=1,c=1$ are retested.
For divergent tilt the mismatch at equal exponent has difference
$-(31a+26)t$ after normalization. At matched tilt the possible
excess spin $c=a+1$ fails by $-a(18a+13)/2$ after removing the
nonzero factors. For $a>1$ both signs of the isotropic cancellation
are covered by $q_s=p-jY$, $j^2=-1$. At $q_s=O(k^{2-a})$ homogeneity
removes the leading speed coefficient, which could still depend on the
initial clock. At divergent tilt $Q,C$ then fix the norm coefficient
and $d_0$. In [my signed calculation](review/test_poles.py) each
monomial has weight $b+wa$ with $w\le5$, $b+w\le7$ in $N$.
The simultaneous equality gives first-cosine coefficient
$-ja^2(a-2)(a+1)(a+2)/(5n)$. At the only possible $a=2$ the whole
residual is $-23328/5$.

Below or at exponent one, the weight-five condition at linear tilt
must precede lowering the weight of $M$. I checked the four
$N_*+2ayM_*/15$ evaluations, including the positive lower bounds
for $0<c<1$. At $y^2=-3711/57904$ the nonzero scalar $S$ leaves
$9Sa_{11}/(2n)$ in $M_0$. In the other three cases the indicial
determinants in [growing.py](growing.py) exclude a first fractional
order. The oscillator ODE is regular in $z=1/(yk)$.

For $y^2=-1/9,5/583$ I expanded with free coefficients through order
two, transporting the pairs by elapsed arclength $-z+V_1z^2/2$.
After the profile and Riccati pivots I obtain respectively
$735 b_{11},-5149037927 b_{11}/105375$ in the first combination.
The remaining first sine has frequency distinct from either second
phase. It fixes $E=-13/18,1949/1166$ respectively, giving
[residuals](review/test_poles.txt) $1056/25,242186048/87875$.

At $y^2=-1/4$ the order-two equations force $2A^2+n^2=0$.
The reality steps imposing $b_{11}=0,d_0=12E+7$ and then $c_{21}=0$
are valid even over the extended coefficient field, since $A/n$
is now a nonzero imaginary scalar. I checked the pivots
$-30n^2,n^2/2,32A/3$ and the two free spin coefficients through
the [X158 comparison](../X158/first_surface.md#L98). In
$N_5-8(M_6+AM_5)/5$ the free coefficients disappear. The two
first frequencies separately force $L=H_{\rm coeff}=0$ in
[growing, lines 128–141](growing.md#L128). The cubic cannot enter
before order seven. The $C_4$ test then has residual $398483/27$.
This calculation needs none of X158's bounded-tilt argument.

The old five-row alternative gives the nonvanishing steep determinant
in `6fbead5:swarm/X161/slopes.txt` for $a>1$. In the two linear cases
its $Q_4$ combination first kills $b_{11}$ and the two determinants
are $2106/7,34255157266/170246125$ times the initial cosine.

### Bounded logarithmic speed and the two limits

Here $D$ preserves $H$ orders. Divergent $x$ gives $p\sim x$,
$Y\sim-k^2x^2/(2n)$, and the joint highest part of $3Q$ is
asymptotic to $2x^2Y^2$. For spin growth $k^b$, $1<b\le2$, I checked
the affine bounds at both endpoints in [slow.py](slow.py) and the
interior specialization $z=0$. In [Lemma 2's high system](slow.md#L49)
the pivots of $h'$ and $U'$ are $8/3,-8$. The remaining condition
gives $5X'=-13Xh-4$. For a pole of $X$, Euler differentiation therefore
bounds $h$ and the logarithmic derivative of the leading spin gives
$U\sim X$. The $h'$ equation would have leading term $-X^2/4$.
A pole of $h$ with $X$ bounded would instead give $(2/b-2)h^2$.
Thus a fixed point is required. The two fixed-point calculations
exclude it, including $z\ne0$ where the two polynomial equations
force negative real $X^2$ and the first polynomial is positive.

Write $t=\xi$ or $\xi^{-1}$, $Dt=jn t$, $X=x/(jn)$, $U=p/(jn)$,
$T=HY$. After reducing at $H=0$, the derivative is $t\partial_t$ in
units $jn$. The ratio $(X_0-1)/(X_0+1)$ is a constant times $t^2$
unless $X_0=-1$ identically, when reversing $t,j$ suffices. Thus
$X_0-1=O(t^2)$. At a pole of $U_0$ the two leading coefficients
$9/4$ and $3(G+1)(16G+1)$ exclude bounded and divergent $G=T_0^2$
respectively when $T_0\ne0$ in the residue field. At $T_0=0$
identically the leading $3U_0^2$ suffices. With $U_0$ bounded,
a pole of $G$ would give the already excluded $z=0$ fixed point.

At successive limits $X\to1$, $U\to1-R$, $T\to T_*$, $g=T_*^2$,
$Q,M$ fix $E,C_0$ with pivots $2,-12$. For $g=0$ only $N$ is
needed next, giving $(R-1)^2(2R-1)=0$. For $g\ne0$ the alternatives
are $R=1$ and $2g=4-9R$, on which the remaining factors away from
$R=1$ are $3R-2,16R-7$. No division by a spin that might vanish is
needed.

### Relative scale and free leading coefficient

I checked the order of the two expansions in [matrix.md](matrix.md).
All algebraic coefficients in $H$ belong to one finite extension
of $\mathbb C(t)$. Indeed the joint orbit of the finitely many
algebraic series under coefficient automorphisms is finite, bounding
the degrees of every finite initial coefficient tuple. These degrees
stabilize. A single place above zero therefore supplies a common
ramification. After $Z=H/t^R$ the derivative is exactly
$$
 \partial=D/(jn)=t\partial_t+(X-U-R)Z\partial_Z .
$$
Initially only the $Z$ expansion has a uniform lower bound. In a
new positive $Z$ degree, variation of $X-U$ multiplying a derivative
of the degree-zero coefficient vanishes. The coefficient
$X_0-U_0-R$ and its Euler derivatives have positive $t$ order.
Thus the first exponent in that degree really sees rate $S$.

I recomputed the variations in physical $T$ from the Cartesian
polynomials. For the first growing phase the explicit $H$ column
vanishes at $X=1$ with **all** other jets free. Its $X$ derivative
must be included with multiplier $2T_*/(n(2-R))$ from Riccati.
The [referee determinants](review/endpoint.txt) reproduce the
nonzero forced values $308/9,3848229/8388608,6$ at $R=2/3,7/16,1/2$
and $2$ at $(1,0)$. At $R=1,g\ne0$ the determinant is
$3g(g+1)(2g-1)$.

For $R<1$ the ranks exclude all rates below $R$ through positive
$Z$ degree less than two. At $R=1/2,g=0$ the root $1/2$ is allowed
by this bound. In degrees below one the Riccati nonlinear terms
contain an earlier positive-degree $X$ coefficient, so the stronger
$O(t^2)$ for that column follows separately. This controls the
$t^{R-1}$ term at degrees from one up to two. At degree two the
second growing phase starts with $t^{2R-2}(X_0-1)=O(t^{2R})$.
Products of earlier corrections are also $O(t^{2R})$. Thus only
the calculated first column can force the rate $2R-1$, even at
$-1/8$.

At $R=1$ the [loss table](matrix.md#L45) makes all explicit terms
regular. The absence of negative rates gives regularity by induction
in $Z$ degree. At $t=0$, Riccati kills the first possible variation
of $\bar X$ and the polarized oscillator terms then vanish. The
zero-rate minor test works for $g\ne0$. For $g=0$ I checked the
undivided equations. If $z$ denotes the first monomial of $\bar T$
of positive $Z$ degree $a$, $Q$ forces $\bar U$ to start at its
square. Write $\bar U\sim u_2 z^2$. With
$\bar\partial z\sim-a u_2 z^3$ one obtains
$$
 [z^2]\mathcal Q=6-2u_2,\qquad
 [z^3](\mathcal C-9\bar T\mathcal Q/4)=-(a+5)u_2/4 .
$$
Higher terms of $\bar T$ cannot affect these leading comparisons
because the undifferentiated linear spin term cancels and every
$\bar\partial$ costs at least the order of $\bar U$. This would
require $a=-5$. If $\bar T$ vanishes identically $Q$ alone gives
$\bar U=0$.

Now the constant triple has no $Z$ dependence. A first rate strictly
between zero and one has zero $X$ variation. The resultant and the
zero-spin diagonal bound this rate below by $3/5$. At rate one,
products of corrections are too late, and the second and third
harmonics cannot enter degree two in $Z$. This proves the two
remaining values of $g$.

For the characteristic write $Z=w_0(1+v)$ with $v$ of positive
$t$ order and $w_0$ an indeterminate. In any fixed $t$ coefficient,
Taylor expansion of each series in $Z^{1/e}$ at $w_0$ needs only
finitely many Euler derivatives, evaluated in
$\mathbb C((w_0^{1/e}))$. The right side of
[matrix (4)](matrix.md#L270) has strictly positive explicit $t$
order. This gives the recursion without division by any function
of the profiles. The chain rule respects all jets. In particular the
oscillator constants have not acquired a dependence on $w_0$.

### Resonant comparisons

Reality at these two real $g$ values gives $b_{11}=c_{21}=0$
from $E,C_0$. For $g=-1$ the only positive rational roots needed
through order two are $3/5,2$, alongside explicit integer powers.
The first exponent outside the generated semigroup would solve
the homogeneous system. No sum using a fractional member gives
one or two. The opposite first phase can enter at two and is retained.

In [endpoint.py](review/endpoint.py) I used $r=w_0t$, $H=rW$ with
$W=1+W_1r+W_2r^2$ to the required order. Set $\mathcal E=r\partial_r$.
I generated the **shifted** jets by
$$
 U=X-1-\mathcal E W/W,\qquad
 rY=\frac{n}{2rW^2}(X^2-1-\mathcal E X+r^4W^4).
$$
I retained $X$ through order three before this division. The
$g=1/2$ residual is $-B/2-1/(8n)$ with $B$ a scalar times $w_0^2$.
At $g=-1$ the equations first give $B=0,d_0=26/3,b_{20}=-1/6,F=0$.
The order-two combination in [Lemma 4](diagonal.md#L106) cancels
all free coefficients and the opposite phase. I obtain exactly the
[printed quadratic](diagonal.txt) after $W_{\rm profile}=nI_2$,
including the $31A^2/30$ term. Since $A=A_+w_0$ with $A_+\ne0$
and the profiles are fixed, this is impossible.

For the [raw norm audit](audit.md#L116) I checked the sign of
$D^2-xD$, the extra power of $r$ in the implementation of $L$,
and the exponent bounds. The relation $(r^{3/5})^5=r^3$ cannot
identify any index in the tested $0\le i,j\le2$ rectangle with
another nonnegative index. All operations after factoring the row
powers preserve the two nonnegative orders. The pivots in
[raw_check.py](raw_check.py) therefore give the actual $16/5$
coefficient $-224n^2Y_{01}^2/625$. This kills the first fractional
rate and hence every fractional term. In the integer calculation
$K_3$ drops out of $q_3$, and the order-four pivot cannot affect
order three. The cubic has leading coefficient $5/32$ and its only
opposite amplitude term is $-2A_0/3$ of Laurent order $-1$ in $w_0$.
The entire fourth-order combination agrees with the quadratic above.

### Pilot

At the original tilt pole, $D/x$ induces $-k\partial_k$ when
$p=o(x)$. The [pilot code](brief/pilot.py) bounds each remaining
affine weight at both $r=1,2$ and keeps the $a^2/(2k^2)$ term.
For $\delta\le2r+1$ the two nonzero resultants force constant
$h$, then constant $b$ since the leading coefficients in $b$ are
units. All three fixed points have nonzero $f$ and nonzero rates.
For $\delta>2r+1$, first $C$ removes the second pair and forces
constant leading spin. The square in $M$ requires $\delta<r+3$,
so $r<2$. Substituting $aU\sim-10x^2Y^3/3$ and $V\sim2xU$ leaves
two nonzero terms whose coefficients at a tie scale as $k^{-2}$
and $k^{-4}$. This proves the pilot without a norm assumption.

## Reproduction

Run from the repository root. All computations were sequential on
cores 0–3 with one thread and at most the 3 GB allowance.

| Command | Wall time and outcome |
|---|---|
| `bash swarm/X161/review/replay.sh` | 78.365 s for the eleven checks, 0.816 s for the pilot. [Clean replay](review/replay.txt). The script runs a copy with the original X151 and X152 dependencies and compares every transcript and the summary byte for byte. |
| `bash swarm/X161/review/history.sh` | 14.695 s. Matched `rows`, `slopes`, `growing` from a copy of `6fbead5`. |
| `SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X161 -u swarm/X161/review/disk.py` | 7.720 s. All polynomial and derivative comparisons passed. |
| `SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X161 -u swarm/X161/review/test_poles.py` | 1.668 s. Both changed eliminations passed. |
| `SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X161 -u swarm/X161/review/endpoint.py` | 2.560 s. Matrices, zero-rate spin test and both characteristic obstructions passed. |

The first replay also matched in 183.352 s plus 1.003 s under
a tighter outer memory limit. The wrapper warned when trying to
raise it, so I repeated with just its standard limit. My initial
exporter stopped at the final generator comparison because I had
allocated jets only through index eight. I extended the comparison
ring through the unused terminal index nine and reran the entire
check. No lane calculation failed. No cluster work is needed.

I checked `git ls-files --error-unmatch` for the submitted proofs,
code, transcripts, tables, dependencies and cited reviews. The old
tests are in the named commit. The new review and its checks are
left uncommitted under the referee rule. Include them at merge.
No graph edits.

## Errors and overstatements

No mathematical error affecting the result. Two wording clarifications
for reuse of the proof follow.

* [theorem.md, lines 42–46](theorem.md#L42) calls the four survivors
  “slopes”. All have $P$ growth exponent one. The four entries are
  the distinct squares $y^2$ of $y=\lim P/k$, with the corresponding
  tilt and spin restrictions in [growing.md, lines 41–52](growing.md#L41).
* [theorem.md, lines 47–50](theorem.md#L47) and
  [result.md, lines 41–42](result.md#L41) use “speed” for $R$.
  With $Dt=jn t$ it is the successive limit of
  $D\log(1/k)/(jn)$. The corresponding limit of $P/(jn)$ is $-R$.
  The calculations use the correct sign.

The three-row cubic in [audit.md, lines 3–19](audit.md#L3) is
conditional on the trajectory and the two residue choices. Its scope
is correctly qualified there. The full four-row argument still uses
$C_{43}$. The leading data in [result.md, lines 74–86](result.md#L74)
are necessary comparisons only. No lift or solution is inferred.

## Relation to the graph

[5b666e97](../../knowledge/graph/5b666e97.md) and
[a6ca8763](../../knowledge/graph/a6ca8763.md) give the earlier
particular pressure hierarchy and exporter. The forced disk is
already in X152. The two-coordinate and Cartesian reconstructions
add evidence. The four-row restriction is useful new evidence for
the forced differential combinations. [c94dfb8a](../../knowledge/graph/c94dfb8a.md)
expressly excludes resonant homogeneous modes, as do its subquestions
[e8042d77](../../knowledge/graph/e8042d77.md) and
[0b7ac780](../../knowledge/graph/0b7ac780.md) by scope. The moving
particular examples in [1c5c866f](../../knowledge/graph/1c5c866f.md)
remain consistent with the first-pair obstruction.

The pilot is a new P4 implication. When $p=O(1)$ at this tilt pole
it supplies the spin bound in [X160's conditional test](../X160/REVIEW.md#L155)
and reduces its exactness requirement to $(\lim p)\,dk$. The growth list
and fast comparison adapt X151, X152 M and X158. The two generic-clock
eliminations, bounded-speed conditions, comparison in $Z,t$, free
characteristic, final quadratic and alternate cubic are new on this
surface. They supply an exclusion independent of [X158's bounded
case](../X158/REVIEW.md#L717). The historic fifth row adds alternate
evidence only. The following entries can be merged with the related
R22 proposals.

### Proposed graph text

1. **First transported pair on an algebraic surface · proved, ACCEPTED.**
   On the normalized toroidal-flux disk of X152 §1 take common real
   profiles, $B_0=\eta=1$, $I_0=0$, mean and cubic phase gauges,
   zero shear jets, $n\in\mathbb R^*$, $D\xi=In\xi$, $I^2=-1$.
   Use the transported Laurent pairs of [X161](theorem.md#L16) at
   $(1,1),(2,2),(3,1),(3,3)$, with no pressure-slope condition.
   Suppose $k,\xi$ are algebraically independent over $\mathbb C$
   and $x=-n\sigma,p=D\log k+x,Y=\tau-I_2+n/k^2$ are algebraic
   over $\mathbb C(k,\xi)$. Riccati and the forced longitudinal identities
   $Q_2=C_{32}=Q_3=C_{43}=0$ in the differential field force the
   degree-one pair to vanish. Evidence [rows](rows.md),
   [growth](slopes.md), [lifts](growing.md), [bounded speed](slow.md),
   [relative scales](matrix.md), [resonance](diagonal.md),
   [norm audit](audit.md) and this review's independent checks.
2. **Real first transport at P5 and P6 · proved, ACCEPTED.**
   On the real definite X152 disk with positive curvature, nonzero
   linear strength variation, fixed primitive $\vartheta_B-N\varphi_B$,
   nonzero constant integer $w=\iota-N$, $l=g_{\rm ax}\varphi_B$,
   $n=w/g_{\rm ax}$ and the gauges and profiles above, retain
   both phases of every allowed mode. At a real Taylor germ satisfying
   P5, a nonzero first pair forces $k$ nonconstant and the entire
   axial differential field including $u=e^{il/g_{\rm ax}}$ finite
   algebraic over $\mathbb C(u)$. At P6 no such germ exists, even
   allowing both quartic pairs. Evidence entry 1, [X160](../X160/REVIEW.md#L7)
   and [X152 D](../X152/REVIEW.md#L35), [R](../X152/REVIEW.md#L58).
   Indeed at P5 dimension is at most two by X160. Independence of
   $k,u$ would give entry 1 after the finite change $\xi=u^{|w|}$.
   Thus $k$ is algebraic over $u$. By D the curvature is nonconstant
   and $\sigma,\tau$ are algebraic over the curvature differential
   field with $u$ adjoined. Separability puts all derivatives in the
   same finite extension. At P6, R already requires $k,u$ independent.
3. **Dominant tilt at a clock pole · proved, ACCEPTED.**
   In entry 1 retain only the P4 equations and suppose the first
   pair is nonzero. At generic $k$ over $\xi=\infty$ let
   $x\sim\xi^\nu X(k)$ with $\nu>0$ rational and nonzero algebraic
   $X$. If $p=o(x)$ then $Y=o(x)$ and $X=B/k$ for some
   $B\in\mathbb C^*$. Evidence [pilot](brief/pilot.md) and
   [exact checks](brief/pilot.txt). This may be kept as a subsidiary
   observation if recording lower-level tests.
4. **Integer plateau in the angular filling · proved, ACCEPTED.**
   In the smooth Euclidean filling of Question 1 with pressure
   nonconstant somewhere, one marking, strength varying on every
   regular torus in one primitive phase $\vartheta_B-N\varphi_B$,
   a definite transverse flux Hessian for that filling and constant
   nonzero integer $\iota-N$ near the axis, the axis is a circle.
   One rotation group preserves the field and the given tori
   throughout. Evidence entry 2 and the previously accepted
   implications detailed below, particularly [X159's application](../X159/REVIEW.md#L102)
   with its first-pair hypothesis now supplied.

## What it answers

The premise is sound. [Q5 §§4a–b](../../rounds/R22/strategy/REVIEW.md#L62)
gives the disk for a definite label of the same filling with nonzero
leading speed. A first transported harmonic would require a fixed
integer resonance on an initial interval. In the formal problem a
nonzero pair remains nonzero at every real center by its linear ODE.
The change of projection is legitimate because the field hypotheses
guarantee at least one curvature pole over the generic clock. A
comparison of the specified tilt pole to that curvature pole is
unnecessary. This answers [X160's first two questions](../X160/REVIEW.md#L163)
and the [brief](BRIEF.md) in full.

For [Question 1 with pressure](../../OPEN_QUESTIONS.md#L25), use the
smooth nonvanishing Euclidean MHD filling with closed embedded axis,
nested given regular tori, one marking and fixed primitive helicity,
strength varying on each torus and pressure nonconstant somewhere.
On the definite disk with nonzero leading speed the remaining integer
plateau now has no first pair. [X159](../X159/REVIEW.md#L101)
then rules out quadratic activation. The [X152](../X152/REVIEW.md#L117)
and [X158](../X158/REVIEW.md#L730) results cover the later activations,
with [X151](../X151/REVIEW.md#L111) and [X153](../X153/REVIEW.md#L430)
giving rigidity in the
particular lower degrees even with quartic transport. For constant
curvature and torsion, projecting displacement on the constant Frenet
vector $\tau\mathbf t+k\mathbf b$ gives $\tau$ times the length, hence
$\tau=0$ and the closed axis is circular. [X154](../X154/REVIEW.md#L515)
and [X155](../X155/REVIEW.md#L181) then give actual rotation of the
field and **the given tori** throughout the connected filling.

This completes the missing case in that disk implication. Outside
the disk, the rank-zero and rank-one action primitive arguments
belong to [X156](../X156/REVIEW.md) and [X157](../X157/REVIEW.md).
Use [X162's separate audit](../X162/BRIEF.md) for the complete
passage from the original angular assumptions, including the
marking, singular labels and pressure plateaus. X161 alone makes
no assertion for zero speed, a singular core, arbitrary complex
profiles or quasisymmetry confined to a shell.

## Open questions

1. Is there a real P5 first-pair germ on an algebraic clock curve?
   The new restriction to dimension one leaves this precise case.
2. With the two-coordinate field hypotheses retained, does P4 already
   exclude first transport? The last three-row audit starts too late
   to give that result.

## Tools and techniques

The useful step is retaining $Z=H/t^R$ in the derivative, proving
regularity one $Z$ degree at a time and then constructing a formal
characteristic through an indeterminate leading coefficient. It turns
compatibility for a surface into polynomial identities in that
coefficient. The invariant coefficient-field lift in the growing-speed
case serves a different purpose, making ordinary pole tests valid with
transcendental initial clock. Both operations preserve the common
profiles and can be reused in forced differential hierarchies.

## Next steps

Prioritize the global coverage audit and merge the P5 restriction with
the P6 exclusion. If a lower-order classification is wanted, start
with [X152 B1, C, D](../X152/REVIEW.md#L33) on the algebraic clock
curve and isolate exactly which of the ordinary and logarithmic
comparisons need level six. At that stage the leading curvature
coefficient need no longer be free. Neither lower-order question
blocks the round's disk argument.
