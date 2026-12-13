# Cubic transport on the regular disk

**Theorem V (CLAIM, written proof with exact internal checks).**
In [X153's analytic algebraicity theorem](../X153/theorem.md)
keep the real fixed profiles, the moving-curvature germ, the base
equations and the particular rows $Q_2=C_{32}=Q_3=0$.
Allow the remaining **particular residual** $C_{43}$ to equal any
real finite Laurent sum in $\zeta=\exp(inl)$ with fixed coefficients,
including a possible constant. Then the same conclusion holds.
All lower states are algebraic over $\mathbb C(k)$.

In particular this applies to both cubic pairs at once when
degrees one and two have no transport. Write $a_m,b_m$ for the
degree-three cosine and sine at index $m$, with
$Da_m=-mn b_m,\ Db_m=mn a_m$. Then
$$
  N=C_{43}^{\rm part}=(a_1-3a_3)/5 .
  \tag{1}
$$
The remaining equations $C_{42},Q_4$ at level five are unnecessary
for this algebraicity conclusion. See the
[changed rows](transfer.txt), [disk comparison](check.txt) and
[X158's pilot](../X158/BRIEF_NOTES.md). The reduced $N$ of
[X151](../X151/pole7.py) used below has the same value because its
subtractions involve only the differential ideal of the first three
rows. This includes the [last multipliers](../X151/drop43.txt).

**Consequence for X152.** In [the disk of R](theorem.md) through
level $L\ge6$ with degrees one and two particular, *every* tested
homogeneous coefficient through degree $L-2$ is zero, regardless of
the denominator. In particular this covers $q=3$ with no extra
curvature hypothesis. The angular problem in that disk reduces to
a circle and then to actual rotation under the hypotheses in the
last section below. The same cubic transfer applies when $q=1$.
The proof of this consequence needs only the indicated subset of
X152's other claims, without the long first-pair analysis of R.

## 1. What changes in the proof of X153

We give the proof by changes to the
[accepted argument](../X153/REVIEW.md). We retain X153's symbols
locally, including
$$
 D=d/dl,\quad X=-n\sigma,\quad p=D\log k+X,\qquad
 T=\tau-I_2+n/k^2,\quad G=p^2+T^2 .
$$
For $G=0$ identically, $p=T=0$ by reality and
$(Dk)^2+n^2(k^2+1/k^2)$ is constant by Riccati. Otherwise shrink
to $G Dk\ne0$. With $\alpha=DG/(2G)$ and
$\beta=(pDT-TDp)/G$ (here a rate), the rational polar flow in
$k,X,p,T,\alpha,\beta,D\beta$ is unchanged. Only $Q_2,C_{32}$
were used to obtain it. Hence the irreducible orbit closure, its
invariance, the quartic residual $R$ from $Q_3$ and all compactified
vector fields are available without adding a phase dimension.
Both $N$ and $DN$ are rational functions on the closure.

Here are two facts used repeatedly. Write $N=P(\zeta)$ and
$DN=in\zeta P'(\zeta)$ on the germ. If $P$ is nonconstant its
opposite extreme powers are nonzero, of degrees $\pm m$ for an
integer $m>0$, by reality. The image of this parametrization of
$(N,DN)$ is a closed affine curve. Indeed $\zeta,\zeta^{-1}$ are
integral over $\mathbb C[N]$ by multiplying the Laurent equation
by $\zeta^m$ or $\zeta^{-m}$. The image remains the same over
algebraically closed extensions. Thus on the orbit, at any place
where $N$ is bounded, $DN$ is bounded. At any pole,
$$
                 DN/N\longrightarrow \pm i m n .
                 \tag{2}
$$
This follows by lifting to the parameter and keeping the unique
growing extreme term. The same conclusions hold for any pair
satisfying the polynomial identities of the image. For constant
$P$ use $DN=0$ directly.

In particular suppose $c,S,SN$ are regular on a chart of the
closure and $c S DN$ has a regular expression there. Then $c S DN$
vanishes on $c=0$. For example, over the complex numbers
$|DN|\le C(1+|N|)$ on the entire parametrized curve, by its
behavior at both ends and compactness in between. Apply the bound
on the dense open chart and take the limit at any point, using
$|c S DN|\le C|c|(|S|+|SN|)$. A dense Zariski open in an
irreducible complex variety is dense also in the usual topology.
The valuation version holds at any place where $S,SN$ are bounded
and $c$ has strictly positive order. This argument imposes no
rule about differentiating at a transverse place.

### Directions with $1/G=0$ at unit curvature

[X153 Lemma H](../X153/horizon.md) and
[Lemma L](../X153/lifts.md) use only the unchanged field and the
quartic. In [Proposition P](../X153/directions.md) the only use of
$N$ is for two isolated stationary directions. In the $p$ chart put
$c=1/p,\ x=X/p,\ v=T/p,\ a=\alpha/p,\ b=\beta/p,\ s=D\beta/p^2$,
$\delta=D/p$, $\lambda=Dp/p^2=a-bv$. The function $F=c^7N$
is regular by the weight-seven bound and the regular field.
On $c=1/G=0$ its value is the principal polynomial independent of
$k$ (the weight-seven expression of
[raw_fixed.py](../X153/raw_fixed.py)). The ideal of the face is
invariant, and at either stationary direction $\delta F=0$ there,
even when $\delta k$ is nonzero. But
$$
              \delta F+7\lambda F=c^8 DN=0
              \qquad\text{on that face}.
$$
The two directions have $(x,\lambda)=(0,2/3),(1,1)$ and respectively
$v^2=-145/117,0$. Their values $-4096(1+v^2)/243$ and
$-36v^4-420v^2-384$ are nonzero. This excludes them as before.
All remaining direction, rank and dimension arguments of P use the
quartic and its derivatives. In particular the classification still
applies at fixed finite unit curvature in the proof of G.

## 2. Algebraic norm

Use [X153 Proposition G](../X153/G_algebraic.md), its four
[signed top parts](../X153/Gscaled.txt) and the notation there.
The finite-pole step was addressed above. The solve for the angular
rate, the two weight bounds and the valuation arguments for the size
of $Dp$ use only $Q,C$ or properties of the polynomials. The case
$X\gg p$ uses $Q,C,M$. For $X=O(p)$ at a pole of $p$ over generic
$k$, put $E=k\,d/dk$ on the algebraic residue functions,
$x=\operatorname{res}(X/p)$, $w=\operatorname{res}(Dp/p^2)$,
$g=G/k^2$, $h=E\log G$. The additional constant when $X$ is free
is treated as in G. The operator $\delta$ preserves the valuation
by the Puiseux argument there and induces $(1-x)E$.
Write $f=\operatorname{res}(N/(k^2p^5))$, finite by the signed
bound. The new necessary relation is
$$
 (1-x)Ef + (2(1-x)+5w)f=0,\qquad (1-x)Ex=x(x-w).
 \tag{3}
$$
Indeed the source for the first relation is $DN/(k^2p^6)$ with
zero residue by Section 1. The second is Riccati.

At the endpoints of G's table at $k=\infty$ only **type I with
$g$ finite nonzero** needs the fourth equation among the eight
ordinary substitutions. There $x$ has finite nonzero limit,
$w\to x$ in the sense of equal limits, and $f$ has finite limit.
Euler differentiation of an algebraic function with finite limit
has limit zero. Thus use $(3x+2)f=0$ in the table. In all seven
other substitutions the old fourth polynomial is in the rational
ideal of the first three. This includes the type II divergent
test used again at zero when $x=0$ identically.

For type III with $g\to0$, $Q$ first forces $d=0$. The case
$gx\to\infty$ uses the divergent test. When $gx$ is bounded,
write $f=x^4 f_*$ in (3), divide by $x^5$ and use the second
equation. The result is
$$
 (1/x-1)E f_*+(2+2/x+w/x)f_*=0 .
$$
Here $f_*$ has the finite limit calculated in G by keeping weights
five and four. At $d=0$ all weight-five terms contain one small
jet and have no $Z=(I_2^2-3j b_{11})/k^2$. Replace $g$ in these
terms by the limit of $gx$ and use $g=Z=0$ in weight four.
The new multiplier is $2+\lim w/x$. The four resulting equations
still generate the unit ideal.

[The rational checks](normcubic.py) and [transcript](normcubic.txt)
follow the [X158 endpoint test](../X158/brief/transport.py).
They verify the asserted ideal memberships, including the modified
fourth generator where needed. Thus G's endpoint conclusions
hold. Its remaining recurrence at $k=0$ uses the quartic alone.
The forced-norm, tilt-pole and algebraic-component arguments use
only the unchanged rows and H. This proves the algebraic-norm
case of V.

## 3. The remaining surface and its section

Suppose $G$ is transcendental over $\mathbb C(k)$. The transferred
P gives a surface and the signed pole direction at generic $k$.
Use [X153 Proposition S](../X153/boundary.md), including its
change of signs
$$
 t=jT/p,\quad b=-j\beta/p,\quad s=-jD\beta/p^2,
 \quad Y=k^2/G,\quad\ell=1/k^2,\quad
 \lambda=a-bt,\qquad j^2=-1 .
$$
Its variable $W$ is recovered regularly by the unchanged quartic
$\mathcal R$. The same axis and invariant curve section through
$P_*$ at $\ell=c=0$ exist. The signed lift of
$\mathcal N=N/(Gp^5)$ is regular near $1+t\ne0$ by the monomial
bounds in S, which are independent of the value prescribed for
$N$. All new tests of the lifted equation are at such points.
Using $S_0=c^5\ell Y$ and Section 1 gives on this section
$$
  \mathcal H=(\delta+2a+5\lambda)\mathcal N
            =(\delta+7a-5bt)\mathcal N=0 .
  \tag{4}
$$
Indeed the source before restriction is $c S_0 DN$.
Restriction commutes with the regular field since $(c,\ell)$
is invariant. One cannot set $\mathcal N=0$ here.

### Series at $P_*$

As in S, take $\delta z=2z$. In the order
$x,t,a,b,s,Y,W$ the point is $(0,1,0,2,-4,0,0)$.
The field and the resonances $1,2,6$ are unchanged. Use S's slots
$$
 [z]\,(x,Y,s)=(\mathsf X,\mathsf Y,B),\quad
 [z^2]\,(t,a,b)=(V,A,C),\quad [z^6]W=\mathsf W.
$$
Use $\mathcal R_2$ to solve for $C$ and $\mathcal R_6$ for
$\mathsf W=W_0$, pivots $-48,-3/4$. Compute the two equations
$\mathcal R,\mathcal H$ through **order eleven**. With
$L=7a-5bt$, the new row is
$$
        \mathcal H_i=2i\mathcal N_i+
                     \sum_{r=0}^i L_r\mathcal N_{i-r}.
$$
Here $L_0=-10$, so the leading factor on $\mathcal N_5$ vanishes.

[clockP.py](clockP.py) ([output](clockP.txt)) gives the following
rational identities in the residual ideal after these substitutions.
They implement the same weighted division as in S with higher target
weights. Both large identities are also multiplied back out after
undoing the profile substitutions in
[recheck.py](recheck.py) ([output](recheck.txt)).

* If $V=0$, replace $d\mathsf X^2\mathsf Y$ by a weight-three
  variable. The target is $\mathsf X^8\mathsf Y^7$ at weight 15.
* When $\mathsf X\mathsf Y V\ne0$, the relation
  $n^2\ell W^2=\Pi^2 x^6 Y^3(1-t^2)$ forces $\Pi=0$, hence $W=0$
  by its definition on the open surface and $W_0=0$. Remove the
  profile $h$ using $W_0$, whose $h$ coefficient is
  $-8\mathsf X^2\mathsf Y^2 V/3$. Replace $d\mathsf X\mathsf Y$
  by a weight-two variable. The target is
  $\mathsf X^{14}\mathsf Y^2$ at weight 16.

In each case reduce by the quadratic $\mathcal R_4$ in $A$ with
constant leading coefficient. The two matrices have sizes
$546\times770$ and $2445\times2443$, with square solves of sizes
503 and 2165. Primes 65521 and 65519 only select columns and rows.
The products are verified over $\mathbb Q$. The replay also applies
the unshifted polynomial field to $\mathcal N$ before substituting
the series, verifying all coefficients through eleven. In both
cases the target is a necessary zero, excluding
$\mathsf X\mathsf Y\ne0$.

For clarity, the remaining normalized possibilities read as follows.
The small rational bases and the $W_0$ substitutions are checked in
clockP.py.

|slots fixed by scaling and earlier zeros|necessary conditions|
|---|---|
|$\mathsf X=1,\mathsf Y=0$|$A=-1/16,\ V=B=\mathsf W=0$|
|$\mathsf X=0,\mathsf Y=1$|$(16A+1)^5=0$ and then $V(16V-B^2-B)=(2B+1)(16V-B^2-B)=0,\ \mathsf W=0$|
|$\mathsf X=\mathsf Y=0,\ B=1$|$A=\mathsf W=0,\ V=1/16$|
|$\mathsf X=\mathsf Y=B=0,\ V=1$|$A=1,\ \mathsf W=-416/3$|
|$\mathsf X=\mathsf Y=B=V=0$|$240A^2=0$, all slots zero|

This is the same support as in S. Uniqueness of the series given
the slots uses the field and the two quartic pivots alone.
Thus the first row is the excluded curve (H1) by Lemma L,
the fourth is excluded by the normal determinant using the quartic
alone at $t=2$, and the last is constant. The middle two possibilities
give exactly the candidates (I) and (A) of S. The angular graph (A)
is invariant and already satisfies $\mathcal N=0$, so it satisfies
(4). The argument for varying $t,Y$ on that graph and for its two
lines (A0) leads to the fast equilibrium treated in Section 4.

### Other equilibria

The positive-branch lemma of S is about the invariant surface and
uses no residual equation beyond the field. Apply it at the same
points, with the same functions $Y$ and $t-1$. Intersect the
eigenspaces with the kernels of the two linearized rows
$\mathcal R,\mathcal H$. [resonance.py](resonance.py) and its
[transcript](resonance.txt) give the following table of positive
eigenvalues with dimensions in parentheses.

|$(Y,t,b)$|positive eigenvalues|
|---|---|
|$(0,i,0)$|$2$ (1)|
|$(-4,1,1)$|$2$ (1)|
|$(-4,1,2)$|$1$ (1)|
|$(-4,1,3)$|$2$ (2), $6$ (1)|

The first two positive vectors agree with those in S, so by the
same uniqueness argument they lead to the varying angular graph
and to the first line (A0), respectively. In the third row the
leading coefficient $X_1$ of $x$ is nonzero. The unused equations
of the field and two rows at orders three and four give
$$
 6784d+5809=0,\qquad
 25346048d^2+67412224d+44820351=0,
$$
which have no common root. In the last row the slots are
$X_1,Y_1,V_3$ as in S. The unused equations through order nine
generate the rational unit ideal both at $X_1=1$ and at
$X_1=0,Y_1=1$. These bases use Singular in characteristic zero
through qslib. If $X_1=Y_1=0$, only $V_3$ remains and uniqueness
gives the second line (A0). This exhausts the positive branches,
subject only to the fast exclusion.

## 4. Fast equilibrium with a nonzero seventh coefficient

There is a further use of $N$ in
[X153 Lemma F](../X153/fast.md) after the leading tests.
We replace it here. Work in that lemma's completed surface domain
and positive grading at $Y=-4,\ a=1,\ x=v=b=s=c=\ell=0$.
Use its notation
$$
 z^2=-4\ell,\quad \Delta z=z,\quad
 \mathsf X=zX,\quad V=z(p-X),\quad U=zT,\quad
 D=-V\Delta/z,\qquad V_0=1 .
$$
The degree-zero field $F$ has transcendence degree one. Write
$\Delta$ on coefficients of order $r$ as $r+\mathcal L$, where
$\mathcal L$ is the nilpotent part on each homogeneous space after
division by $z^r$. This is the derivation denoted by $\mathcal N$
in F, unrelated to the signed section row. We may still use
polynomials in the formal log variable, with $\mathcal L$ acting
by log differentiation. Write $N_r=[z^r]\,(z^7N)$ and
$M_r=[z^r]\,(z^5M)$, evaluating at formal log zero when giving
polynomials in the free coefficients.

First **$N_r=0$ for $r<7$ and $\mathcal L N_7=0$**.
The scaled expression is regular by the same weight check as in F.
The finite Laurent sum satisfies a monic constant-coefficient ODE
of some order $b\ge1$ (for (1) use
$(D^2+n^2)(D^2+9n^2)$). If its first term has $r<7$, the lowest
coefficient of $D^bN$ is
$$
 (-1)^b\prod_{h=0}^{b-1}(r-7-h+\mathcal L)\,N_r .
$$
All factors are invertible on its finite generalized space, while
lower derivatives cannot contribute. For $r=7$ the same argument
has exactly one factor $\mathcal L$, giving the second assertion.

Consequently steps 1 to 3 of Lemma F apply without change.
For the log slope $P\ne0$ its contradiction is already complete.
For $P=0$ use $A=nS$, $S^2=-1/2$, and constants
$t=U_1,\ Z=V_2(0)$ as there. The profiles have
$b_{11}=0$, $b_{02}-b_{20}=(d-7)/12$,
$c_{03}=c_{21}$ and the same $c_{30}$ relation.
Write $R=U_3(0)$ and $H=U_4(0)$. The remaining task is to prove
$R$ constant. One cannot use $N_7=0$.

Carry the triangular Riccati, $Q,C$ recurrence through order nine.
For $N_7,N_8,M_8,M_9$ all polynomials have degree at most two in
$R,H$ over the constants. With superscript $(2)$ for the quadratic
part the required identities are
$$
\begin{aligned}
 M_8^{(2)}&=36SnR^2-12RH,\\
 N_7^{(2)}\big|_{H=3SnR}&=-32SnR^2/5,\\
 (N_8^{(2)}-88 M_9^{(2)}/25)\big|_{H=3SnR}
                         &=4303n^2R^2/175 .
\end{aligned} \tag{5}
$$
[fastcubic.py](fastcubic.py) ([output](fastcubic.txt)) extends
the solved jets of Lemma F and substitutes them back.
[fastreplay.py](fastreplay.py) ([output](fastreplay.txt)) uses
the separate [referee series engine](../X153/review/fast_check.py)
with no log-degree cutoff and even leaves $Z$ free. Both checks
are internal to this claim.

If $R$ is nonconstant, $M_8=0$ makes $H$ rational in $R$ and
$H=3SnR+O(1)$ at a place over $R=\infty$. Thus $N_7$ has a pole
of order two in $R$ by (5). As $\mathcal L N_7=0$ and $F$ has
transcendence degree one in characteristic zero, $\mathcal L$
vanishes on $F$. Now $N$ and $DN$ have series with no negative
orders, with constant coefficients in $z$ equal to $N_7$ and
$-N_8$ respectively. They obey the same polynomial identities
as the Laurent pair, by evaluating those identities at $z=0$.
At the chosen place of $F$, equation (2) therefore requires
$$
 \pm i m n
 =\lim\frac{-N_8}{N_7}
 =\frac{4303}{1120S}n ,
$$
where we used $M_9=0$ in (5). The right side divided by $in$ is
irrational because $S^2=-1/2$. This contradicts integrality of
$m$. A constant Laurent sum already contradicts the pole of $N_7$.

We have proved $R$ constant. The projections $zt$ and $z^3R$ now
vanish along the proposed curve as in the last paragraph of F,
contradicting its leading eigenvalue 1 or 3. This completes the
fast exclusion, hence Section 3 and the proof of V.

## 5. From the cubic equation to the actual angular problem

Use [the smooth disk and profile hypotheses](axis.md), constant
nonzero rational $w=p_*/q$, zero shear to all tested orders and
$n=w/g$. Assume the first two degrees are particular. If $k$ is
constant, [X152 D](algebraic.md) excludes any tested oscillator.
Otherwise restrict to an interval with $Dk\ne0$. If $G>0$ somewhere,
the unchanged rational polar ODE is regular on a smaller arc and
makes the lower solution real analytic there. If $G=0$ throughout,
the analytic second-order scalar equation in Section 1 suffices.

Suppose a cubic pair occurs. Then (1) is nonconstant, by distinct
frequencies and reality, and all its coefficients are fixed along
the arc. V makes $N$ algebraic over $k$, hence $\zeta$ is algebraic
over $k$ by the Laurent equation. As $\zeta^q=u^{p_*}$ for
$u=\exp(il/g)$, this puts $k$ algebraic over $u$ too. The
no-degree-one-or-two case of [X152 J](global.md) now excludes the
cubic at level six. One may equivalently use V to get $Dk$
algebraic over $k$ and use D and J. Fixed-frequency transport
makes vanishing on the subarc sufficient on the entire interval.
This step uses the **forced** algebraic comparison in J,
including its ordinary and logarithmic place checks.

Now [X151's accepted P6 result](../X151/REVIEW.md) applies, including
its allowance of arbitrary transported degree four. It gives constant
curvature, torsion and tilt and excludes the fourth-degree modes.
The higher-degree induction there excludes all later tested modes
as well. For a closed embedded axis these constant data imply a
circle. In an actual smooth tube satisfying the angular hypotheses
of [X154](../X154/REVIEW.md) and [X155](../X155/REVIEW.md),
their accepted results then give the same rotation for the field
and foliation throughout the tube, hence zero actual defect.
This last conclusion uses the circle theorems to handle possible
flat departures. The finite test by itself concerns jets.

## Reproduction and dependencies

Use the input files and proofs identified in
[X153's theorem](../X153/theorem.md). The revisions here are
internally checked. X158 developed a [parallel treatment](../X158/algebraicity.md) of the
cubic problem, with a different fast-point argument. The tests of
the algebraic norm here specifically use its earlier brief pilot.

Run sequentially from the repository root. Each corresponding text
transcript is included.

~~~sh
for script in normcubic clockP recheck resonance fastcubic fastreplay
do
    PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X152 -u "swarm/X152/$script.py" || exit 3
done
~~~

For the physical rows see [transfer.py](transfer.py), [check.py](check.py)
and [X158's free-jet comparison](../X158/brief/transport.txt).
The smooth consequence additionally uses D and J and the three
accepted results cited in Section 5.
