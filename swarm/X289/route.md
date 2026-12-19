# Ordinary zeros in statement 25

The common conclusion in `ClockZeroPlaceConclusion` is either `ZeroOrd`
or regularity of $Kp,A,G$ and the exceptional profile in `IrregularAt`.
Thus activity of the first pair is needed only for resolving the
alternative in the finite calculation, by excluding it when the pair is
absent. In fact the bounds requested for the active calculation follow
without the activity hypothesis.

## Order conventions

In the notation of `ClockUnitPlaceOrder` let $t$ be the local parameter
with $Dt$ tending to $-1$ and let $\theta=\operatorname{ord}t$. For
$k$ of positive order $h$, $tP$ tends to $-h/\theta$ where $P=Dk/k$.
The name $j$ denotes either square root of $-1$. Write
$q=p-jY$ and $S=x-jn/K$, where $K=k^2$. The exact shift equation is
$DS=S^2+n^2+2jnq/K$. If $St$ vanishes and $tq/K$ is regular, $S$ is
regular by taking the limit of $tDS/S$ at a hypothetical pole.

A slot of weight $(a,b,c)$ is multiplied by $k^a s^b r^c$ for two
additional scales $s,r$ that vary by chart. The degree of each
monomial is checked against the given degree on the boundary rays.
Every nonzero gap is strictly positive in the interior. Scaled jets
use the rising products from the ordinary order rule, including for
ramified places. A formula is checked by substitution on the resulting
face and reduction by $j^2=-1$ and the two inverse relations. Isolated
zero coefficients from the rising products are dropped after the merge.

## Before the residue split

`ClockZeroPlaceHigh` uses the full $Q_2,C$ to bound tilt on the faster
of the scales $1/t,1/K$. In `ClockZeroPlaceSteep`, for
$m=h/\theta<1/2$, the initial tilt $tx$ tends to zero or one and one
can choose a sign with $tq$ vanishing. In `ClockZeroPlaceBand` the
$Q_2,C$ terms first give $q=O(t)$. For tilt zero shift the regular
part out of $x$. For tilt one remove $I_2,b_{11}$ by reality. Continue
to $q=O(Kt)$. At this boundary the tilt-zero equations are inconsistent.
For tilt one eliminate the profile, spin correction and first cosine
from $Q_2,C,M,N$. The remaining quadratic $8m^2-28m+11$ has no rational
root, by applying the monic integer-root test to $8m$.

With $\theta\le 2h$, `ClockZeroPlaceRoots` gives the two residue roots
using $Q_2,C,M$. Denote the limits of $Kx/n,Kp/n,KY/n$ by $x_0,jb,b$.
Then $x_0=j$ or $2jb-j$.

## Nonzero speed and spin

For $b\notin\{0,1\}$ set $m=b-1$. The residue of $KP$ is $emjn$
with $e=1$ or $-1$, so $K/t$ tends to $-2emjn$. The open-interval
indicial equations and the loss-four equations agree with those of the
particular problem. The agreements are direct polynomial checks with
the oscillators retained. The first root gives $q=O(K)$ and a regular
shift. For the other, loss four gives $I_2=b_{11}=0$. At loss six
a combination of the four reduced equations is
$8640 j n^5 m^4(m+1)$, a contradiction. See `ClockZeroPlaceResidue`.

## Vanishing spin

At $b=0$ choose $j$ with $x_0=j$. Simultaneously analyze
$R=(p+jY)/2$ and $S_1=(p-jY)/2$ using $G=4RS_1$. With pole exponents
$m,z$ in units of $h$ and $s=m+z$, the two indicial polynomials are

$$s^2+s+m-2,\qquad
6m^2-(137+57s+6s^2)m+250+193s+40s^2+3s^3.$$

Eliminating $m$ leaves $6s(s+2)(2s^2+9s+16)$. Neither signed factor
can have exponent two. This excludes a pole of $G/K$ if neither is
$O(K)$. The proof in `ClockZeroPlaceQuiet` keeps the weak bound when
both are regular. When $S_1=O(K)$ the strong bound suffices.

For a pole of $p$ with the other factor $O(K)$, reverse the sign so
that $q=O(K)$ and $x_0=-j$. For $m=-\operatorname{ord}p/h$ the ratio
$(x+jn/K)/p$ tends to $4/m$. The order-two test removes $I_2,b_{11}$,
then the same two polynomials with the arguments reversed give
$q=O(K^2)$. The reduced determinant permits only $m=1$. At this exponent
use $Q_2,C,N$ and the unrestricted $120C_{42}$ from statement 21.
For the latter $k$ need only have the same order as the earlier
normalizer, so the ratio enters as an arbitrary nonzero amplitude.
Both seventh derivatives are included. See `ClockZeroPlaceExceptional`.

## Vanishing speed

For $b=1$ let $Z=q/K$. The shift equation bounds $Za^2$ for the
scale $a$ of the faster of $S$ and $1/t$. When $Z$ has a pole the
only possible $tS$ residues are one and six. The corrected $C_{32}$
equation excludes both. With $Z$ regular a pole of $S$ forces $tS$
to tend to one. The regular comparison removes $I_2,b_{11}$ and
gives vanishing $Z$. The open interval gives $Z=O(t)$. After these
restrictions a single combination suffices for the third equation

$$Q_3+K^{-1}(20D^2Q_2-56S DQ_2-(40n^2+48jnZ+12S^2)Q_2).$$

Write $A_1$ for the limiting first cosine divided by $jn$,
$D_*=d_0-2$ and $q_1$ for the limit of $Z/t$. The three final tests
after subtracting multiples of the first give

$$A_1+2D_*+16q_1+3=0,\quad 12D_*-144q_1-3=0,\quad
21A_1+48D_*+168q_1+60=0.$$

Hence $A_1=-23/8$, $D_*=1/16$, $q_1=-1/64$. The nonzero cosine
forces the first pair to be active. See `ClockZeroPlaceSlowLast`.
