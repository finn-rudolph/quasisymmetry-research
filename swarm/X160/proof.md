# A nonzero degree-one pair excludes dimension three

**Theorem X160. CLAIM, internally checked.** Use the smooth disk,
normalizations and real Taylor hypotheses of [the brief](BRIEF.md).
If the forced equations through level six hold at a real germ and
$a_{11}^2+b_{11}^2>0$, then
$$
        \operatorname{trdeg}_{\mathbb C}
        \mathbb C\langle k,\sigma,\tau,u\rangle_D=2 .
$$
In particular the proposed noncircular closed embedded axis cannot
have transcendence degree three at even one real point with this
pair present. The local proof makes no use of closure beyond the
stated equations. It leaves the dimension-two existence question open.

The dimension bound and initial pole classification used here are
[X152 S](../X152/transcendental.md),
[T](../X152/vertical.md), [U](../X152/signed.md).
In the new argument after U we need only the tilt equation and
four reduced rows from $Q_2,C_{32},Q_3,C_{43}$.
They hold as Taylor series identities, so their arclength
derivatives are available at any order.
Thus the later harmonic pairs are unrestricted. All earlier
harmonics are retained where they enter. No reflection symmetry,
zero axial pressure derivative or flux condition on the
parallel-current coefficient is used.

The idea is to approach the clock pole while also letting curvature
grow. A change of relative growth rate gives algebraic functions of
a rescaled curvature. When the speed exponent is decreasing, the
first two equations have only a few free series coefficients and
the last two restrict these to three explicit families. Two limits
where a leading component cancels need a second-order calculation.
All other surviving paths reach a pole over generic clock and
tilt, where the equations would force the tilt to be constant.

## 1. Set up a path of places

Suppose dimension three. Use [scales.md](scales.md) throughout.
By the quoted results $k,x,u$ are independent, and at a place over
$u=\infty$ at generic $k,x$ the signed direction and growth data of
U apply. Thus $K=k^2,S=x/(jn)-1/K,t=1/\rho$ are independent, and
$p_s=p/(jn)$, $q_s=(p-jY)/(jn)$ are algebraic over their field.
We have $\xi=u^{|w|}=t^{-\delta}$ with $\delta>0$ rational.
Use a common root $t_0$ with $t=t_0^b$, $u=t_0^{-a}$ for positive
integers $a,b$, as at the end of [the matching lemma](continuation.md).
Pass to a finite extension of $\overline{\mathbb C(S)}(K,t_0)$
containing these elements, keeping $t_0$ fixed under the embeddings.
This is sufficient for differentiation by separability.

As $\beta$ increases through nonnegative rational values, use
$K=t^{-\beta}R$ and follow the simultaneous leading terms
$$
                p_s\sim t^{-m}P,\qquad q_s\sim t^{m-g}Q .
$$
Here $g$ denotes the sum of the two signed growth exponents.
We keep track of the two components even at $g=2m$, where
cancellation is possible in their sum or difference.
At a weight we may use any outgoing common place over $R=\infty$.
For example if $P\sim B_0 R^{-b}$ and
$Q\sim (G_0/(2 B_0)) R^{s+b}$ there, the next interval has
$$
                         m'=-b,\qquad g'=s .
$$
These are the slopes with respect to $\beta$. At its right endpoint
the two coefficients arrive with the same monomial asymptotics
now at $R=0$. This is the [matching lemma](continuation.md)
applied to the two nonzero elements $p_s,q_s$.

It suffices to examine finitely many endpoints. Use the finite
subdivision of that lemma, refined by all equalities among the
bounds $\beta\le g\le 2m$, (3), and the weaker first and second
bounds without $-\beta$. On each original interval take the
comparisons for every possible pair of affine orders. An equality
identical on an interval needs no extra point. Thus a new bound
cannot first fail in an interval without first giving equality at
the left endpoint. At an arbitrary matching wall with no new
equality the same analysis below applies.

### Starting slopes from U

At $\beta=0$, $m=1$, $g=\gamma$ with $0\le\gamma<2$. The first
bound $\delta\le1+\gamma$ holds and the other two bounds in (3)
are strict whenever their pairs are present. For the first pair
the equality alternative of U is exactly $\delta=1+\gamma$
since its growing coefficient is nonzero. At the outgoing place
over $K=\infty$ the initial slopes are as follows.

|condition|$b$|$s$|reason|
|---|---:|---:|---|
|$\delta=1+\gamma$|$1$|$2$|the norm term proportional to $(S+e)K^2$ is nonzero|
|$\delta<1+\gamma,\ \gamma>0$|$1$|$0$|speed proportional to $1/K$, norm constant|
|$\delta<1,\ \gamma=0$|$1-r/2$|$1$|$r=0,1,2$ in U and the signed norm is asymptotic to $K/(4n^2)$|

Here the signed norm is $-(p^2+Y^2)/n^2$, so in all three
rows $Q$ has the stated order with $B_0G_0\ne0$. The $s=1$
incoming norm coefficient is $G_0=1/(4n^2)$.
In the first row $m+g-\beta$ stays constant initially, so even
there all bounds hold just to the right. The first row also has
a separate direct exclusion in [critical.md](critical.md), which
is not needed in this proof.

## 2. The part with decreasing speed

Until leaving this part the interval data are those of
[Proposition 2](decreasing.md), with $b>0$. At an endpoint,
$H=R/n^2$ if $\beta=g$ and zero otherwise, and $\kappa$ indicates
$g=2m$. For $s=1$ we have $g=\beta$ and $G_0=1/(4n^2)$.
For $s=2$ we have $g>\beta$ since it has slope two and started
at or above $\beta$. The bounds hold up to the endpoint. Apply
Proposition 2 there.

Each outcome has $F=L=0$, so both later inequalities in (3)
must still be strict if the corresponding pairs are present.
Here and below $A,F,L$ are the columns **at the current weight**.
For example $F=0$ allows a nonzero second pair below threshold.
Likewise $A=0$ implies strictness of the first bound.
We record all ways to leave the endpoint using the displayed
families of Proposition 2.

* In case 2, a nonzero $A$ gives $P=B/R$ with a nonzero quadratic
  leading term of $G$ at infinity. Thus $(b,s)=(1,2)$ follows.
  The equality $\delta=m+g-\beta$ persists. With $A=0$ one has
  $b=1$, and $s=1$ for $H\ne0$, $s=0$ otherwise.
* In case 3, $H=0$ returns $(1,0)$. If $H\ne0$ the outgoing
  powers have $(b,s)=(1/2,1)$.
* In case 1 with $\kappa=0$, $P=T=B/R+D_0$. If $D_0=0$, then
  $A=0$ by the required coefficient relation and we return to
  $b=1$, $s=1$ for $H\ne0$ or $s=0$ for $H=0$. If $D_0\ne0$,
  both $P,T$ have nonzero constant limits. Pass to section 3.
* In case 1 with $\kappa=1$, if $H\ne0$ then $P^2\sim H/4$ and
  $T=o(P)$ at infinity. This gives the fast interval of section 4.
  If $H=0$, then $C\ne0$, and
  [Proposition 3](exceptional.md) gives $D_0\ne0$ and
  $D_0^2+C\ne0$. Both limits are again nonzero and we pass to
  section 3. Excluding just these two exceptional departures
  requires lifting past the leading equations.

Every new interval of decreasing speed therefore starts within
the bounds. For an incoming quadratic norm $(1,2)$ only case 2
with $\kappa=0,A\ne0$ can recur. For $(1/2,1)$ only case 3
with $\kappa=0$ can recur. In particular neither of these
can pass the boundary $g=2m$. More generally the decreasing part
cannot persist on the last unbounded interval because $m$ is
decreasing and $2m\ge\beta$. By the finite subdivision, a
surviving path must leave this part. The $b=0$ starting possibility
in the table goes directly to section 3.

## 3. The part with constant speed exponent

Here $m$ is constant on the incoming interval. There are two
types of arrival at $R=0$.

* With $g=\beta$ on the interval, $P,T$ tend to nonzero constants
  and $G\sim H/4$ at the endpoint. Indeed these intervals start
  either from the last row of the table with $r=2$ or from an
  outgoing constant $P=T$ with $G\sim H/4$ at infinity.
* With $g$ constant and $\beta<g$ on the interval, $P,T$ tend
  to nonzero constants and $G\to C\ne0$ at the endpoint. Here
  $H$ can first become nonzero at the endpoint. When $\kappa=0$
  this type arose from case 1, $H=0$, $D_0\ne0$ in section 2.
  Then $A_*B=8 C D_0^2\ne0$, so the first bound of (3) was
  already attained upon entering this part.

For clarity, these incoming statements follow by matching $P,Q$,
not by matching a possibly cancelling norm alone. If $\kappa=0$
on an interval with constant $P$, the outgoing $Q$ is asymptotic
to $G/(2P)$. When $g=2m$ first occurs at the endpoint from
$\kappa=0$, we must be in the first type with $g=\beta$ on the
interval, and $Q=O(R)$ there. Thus $T=P-Q$ still has the same
nonzero limit as $P$ at $R=0$. If $\kappa=1$ and $H=0$ on the
interval of the second type, $P^2-T^2=C\ne0$ ensures that
$Q=P-T$ also has nonzero constant limit.

When (3) holds, we may apply
[Proposition 4](plateau.md), case 1 or 2. For the second type
with $\kappa=0$ the first threshold has already been crossed
strictly by the next endpoint, since $g$ was constant. Thus the
extra $\kappa=1$ hypothesis of case 2 always holds when needed.
For either type a present second pair cannot first attain its
threshold here while the first bound holds. For $H\ne0$ the second
bound is then strict, and in case 2 Proposition 4 gives $F=0$.
The cubic bound stays strict since $5m+g$ does not decrease.

If the first threshold is crossed, at its equality the second
bound was strict for a present second pair, by section 2 or the
preceding paragraph. This includes the case of equality already
at entry. Throughout the succeeding intervals $m$ is constant
and $g$ is nondecreasing, so section 4 of
[plateau.md](plateau.md) gives the unforced first two equations,
and at strict excess $\ddot T-2P\dot T=0$. Thus case 1 or 3 of
Proposition 4 applies. In particular even if the second inequality
in (3) subsequently fails, its column remains smaller than the
first, and cubics do not enter the rows used here.

In every case the exact solution at the endpoint has
$$
           G=C+H/4,\qquad T=T_0\ne0,\qquad
           P^2=T_0^2+\kappa G .
$$
For $H=0$ this returns the constant limits of the second type.
For $H\ne0$ and $\kappa=0$ this returns the first type.
For $H\ne0$ and $\kappa=1$ it gives $P^2\sim H/4$, $T=o(P)$ at
infinity. This proves inductively the two types, with $m$ constant
and $g$ constant until $\beta=g$ and then equal to $\beta$.
Since $\beta\le 2m$ along this part, it must end. Any surviving
path reaches the fast interval.

## 4. End of the path

Both entries to the fast interval occur at $\beta=g=2m$. The
bounds $\delta<3m$ and, for a present second pair, $2\delta<5m$
hold there by (3) or the strict unenhanced bounds of section 3.
The outgoing monomials of $P,Q$ coincide, with square $H/4$.
They give $m'=1/2$, $g'=1$, hence $m=\beta/2$, $g=\beta$ on
the right interval. [Proposition 5](fast.md) excludes precisely
this input. It follows the two monomials through any remaining
walls to a generic pole over $k=\infty$, where the coefficient
conditions require the limiting tilt to satisfy $2x^2+n^2=0$.
This contradicts its transcendence.

Thus dimension three is impossible. The other dimension exclusions
for the stated level-six hypotheses are the quoted results of X152.
This proves the theorem conditional on those inputs.

## Verification map

* [Matching](continuation.md) is a Newton polygon argument with
  joint initial coefficients, independent of the disk equations.
* [Leading equations](scales.md), [decreasing speed](decreasing.md)
  and [constant speed](plateau.md) use
  [structure.py](structure.py) and [classify.py](classify.py).
  The latter verifies ideal memberships by explicit multiplication.
* [Exceptional cases](exceptional.md) use
  [certificate.py](certificate.py). In particular the derivatives
  used there are derivatives of the necessary rows themselves.
* [Fast pole](fast.md) uses [fast.py](fast.py) with unsigned jets.
* [Internal audit](audit.md) uses [audit.py](audit.py) to
  reconstruct the Cartesian disk, check the reduced rows by
  differential elimination and verify the physical derivatives
  before the normalized truncation.

Each page links to its transcripts. The supplementary
[critical calculation](critical.md) uses [critical.py](critical.py).
These are rational computations and internal checks. An independent
review from the disk equations is still required for referee status.
