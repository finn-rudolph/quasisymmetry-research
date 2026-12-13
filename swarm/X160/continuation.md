# Following an algebraic branch through a change of weights

**Matching lemma. CLAIM, internal proof.** Let $L$ be an algebraically
closed field of characteristic zero, $t,K$ independent, $F/L(t,K)$
finite, and fix a finite tuple $f=(f_i)$ of nonzero elements of $F$.
At a rational weight $\beta\ge0$, set $K=t^{-\beta} R$ and take
any simultaneous Puiseux expansion in $t$ over
$\overline{L(R)}$. Write the leading terms of the tuple as
$$
                  t^{-m_i} V_i(R),\qquad V_i\ne0 .
$$
Thicken $F$ by algebraic elements if necessary before applying the
lemma. There are finitely many rational walls in $0<\beta<\infty$
with the following properties.

* On each open interval one can use a finite list of leading tuples
  of the form $t^{-m_i(\beta)}c_i R^{b_i}$ with $m_i$ affine,
  $m_i'=b_i$ and $c_i\in L^*$. At rational powers of $R$ choose roots
  compatibly, once for all entries. Here and below the list is exactly
  the list of leading tuples of the field embeddings with repetitions.
* At a wall, with an incoming interval on the left, every incoming
  tuple can be continued to an embedding there with
  $m_i=m_i(\beta)$ and $V_i\sim c_i R^{b_i}$ at a common place over
  $R=0$. At **any** common place over $R=\infty$ the new leading
  monomials of that embedding are then leading data of an outgoing
  interval on its right, with the same $m_i$ at the wall.
  At $\beta=0$ one can start with any embedding and use the same
  outgoing rule.
* On the last interval $m_i(\beta)=d_i+\beta b_i$, there is also
  an embedding in Puiseux series in $1/K$ over $\overline{L(t)}$
  with leading terms $K^{b_i} h_i(t)$ where
  $h_i(t)\sim c_i t^{-d_i}$ at a common place over $t=0$.

These statements use ordinary rational powers. The coefficients
$c_i$ at a specified place depend on the compatible roots of the
local variable, a harmless choice in the matching.

## Proof

For one element use the characteristic polynomial of multiplication
on $F$, clearing denominators to take its coefficients Laurent in
$t,K$ over $L$. It factors with the desired list of roots in each
Puiseux field. First subdivide the $\beta$-axis so the exponents
of the leading Laurent monomials of the nonzero coefficients are
fixed on each open interval. Subdivide again so the lower Newton
polygon has constant combinatorics, including all incidences with
its edges. This needs finitely many rational comparisons of affine
functions.

A root order $-m$ is the negative slope of an edge, and on the
edge the initial polynomial gives all the nonzero leading
coefficients with multiplicities. This follows simply by taking
the least order in the product of the linear factors after scaling
the root variable to that order. It works equally for a pair of
orders compared lexicographically, using iterated Puiseux expansions.
In the interior of an interval the orders of the participating
coefficients have the form $d_j-\beta a_j$ at index $j$, with
initial monomial $C_j R^{a_j}$. Since
$d_j-\beta a_j-j m(\beta)$ is common along an edge for the
whole interval, $a_j+j m'(\beta)$ is common too. Thus the root
coefficient is $c R^{m'(\beta)}$ with $c\in L^*$ independent
of $\beta$.

At a wall $\beta_0$, first expand in $t$ over the algebraic
closure of $L(R)$, then expand the initial coefficients at $R=0$.
The two orders of a Laurent monomial $t^d K^a$ are
$(d-\beta_0 a,a)$. Every finite comparison in the two subdivisions
and edge computations with this lexicographic order is the
comparison just to the left of $\beta_0$. All leading numerical
coefficients are the same. Thus the same list occurs, with the
limits of the orders and the stated powers of $R$. The pair
$(d-\beta_0 a,-a)$ at $R=\infty$ matches the right interval,
and $(-a,d)$ at $K=\infty$ followed by $t=0$ matches the last
interval. These comparisons also apply when an initial edge
polynomial has a multiple root. We use only initial coefficients.

For tuples the lists have length $N=[F:L(t,K)]$. Perform the
single-element construction on each entry and all monomials in
the entries of total degree $\le 2N$, taking the common refinement.
One can also include all comparisons of sums of the affine orders
of the possible single-entry roots for those monomials. Thus the
formal monomials determined by the affine orders, their slopes
and their leading constants can be compared on an interval without
specialization. On a wall use the two orders and the leading
constant. In either case regard such monomials as elements of a
field in two independent formal variables with rational powers.
Multiplication of initial monomials is exact. Hence the list for
every product gives the power sum of that product on the tuple
list, in this field. These moments determine the joint multiset:
on the union of two competing lists, at most $2N$ distinct points,
one can separate any chosen point by a product of affine linear
polynomials, one for each other point. This proves compatibility of
the joint data and all the assertions. For an arbitrarily specified
place of an initial tuple we can extend its coefficient embedding
to the algebraic closure of $L(R)$ before listing all the embeddings.

## Use with differential identities

Here $L=\overline{\mathbb C(S)}$. After a rational change of
weights the exact derivation on $t,R,S$ extends uniquely to the
finite algebraic field. One may use the chain rule and termwise
partials on the Puiseux expansions since partial derivatives in
$R,S$ preserve the $t$-order bound and $t\partial_t$ does too.
This works also if the scaling power is fractional by adjoining
a root of $t$ first. The matching lemma is needed for values of
the original variables only. At a wall we recompute the leading
derivation on the coefficient functions there.

For the application, $\xi=u^{|w|}=t^{-\delta}$ with $\delta$
rational. To keep **all** clock values fixed, apply the lemma with
base parameter $t_0$ such that $t=t_0^b$, $u=t_0^{-a}$, where
$a,b$ are positive integers with $b\delta=a|w|$. Compatible roots
can be chosen at the initial place. All weights and growth
exponents in the statement of the lemma then get multiplied by
$b$, leaving the slopes unchanged. We continue to display the
exponents in units of $t$. Embeddings are over $t_0$ so they
cannot change an oscillator coefficient by a root of unity.
