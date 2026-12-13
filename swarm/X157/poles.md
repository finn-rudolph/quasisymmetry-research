# Pole estimates for the transverse kernel

**CLAIM.** Work on the compact normalization of a moving
$G>0$ germ of [algebraic.md](algebraic.md). At a place above
$k\ne0,\infty$, all three $X,p,T$ are regular. Over $k=0$ the
residues and bounds of [X151 D](../X151/zero_places.md) hold for
$n=1$ with at most the one small-residue exception specified below.
At $k=\infty$, all poles with $X$ or $L_0=p-X$ unbounded are
fast or linear as in [fast.md](fast.md) and [linear.md](linear.md).
The other poles are treated in [bounded.md](bounded.md).

We use the accepted polynomial calculations of
[X151](../X151/REVIEW.md) by comparing each required initial part
on **free** arclength jets before evaluation of the amplitudes.
Write $J=\pm i$, $R=p+JT$, $q=p-JT$, and $K_*=I^2-3J B_*$.
For pole estimates which use $k$ as coordinate, $D=L_0 k\,d/dk$,
so the nominal derivative on $k^z$ at $L_0\sim Y k^b$ multiplies
by $Yz$ and increases the power by $b$. At zero use the *least*
power. At infinity use the *largest*.

## What the comparison verifies

[vcompare.py](vcompare.py) forms both sets of polynomials in one
Laurent ring. The new side keeps every constant in [disk.md](disk.md).
For the old side use $n=1$, $b_{02}=c_{03}=j_2=\mathrm{pp}=0$,
so the old $d$ is our $2-4b_{20}$. For the unbounded-tilt
comparisons at infinity in `other`, also take old $I_2,b_{11},c_{12}$
zero and $c_{21}=\Pi/4$ so that the old $\Pi$ is our $\Pi$.
These choices concern **only** the reference polynomials. No corresponding
restrictions are made on the actual data.

Each cone in [the transcript](vcompare.txt) specifies a row or rows,
an end $\pm1$, vertices and recession rays. A vector gives the
weights of $X,D,p,T$, or $X,D,R,q$ for a signed test. An arclength
jet has its base weight plus its index times the derivative weight.
The $k$ weight is one at a vertex and zero on a recession ray.
A shifted signed tilt in the fast-speed tests means $X-J/K$.
For both old and new sides, at every vertex and ray the extreme
weight is identical. For the old side some monomial attains all
extrema, so their sum is the extreme for the summed weights.
Equality of the two **polynomials** at the summed weight proves
equality on the whole relative interior. In fact a surviving
monomial must attain each extremum separately. For fixed-$k$
tests set the $k$ weight to zero directly. Equality at zero
of $I,B_*$ in the special tests follows after setting both to
zero separately on the two sides.

## Finite nonzero curvature

First suppose $X$ bounded. As in [X151 C](../X151/finite_poles.md),
at $u=k-k_0$ let $D$ raise pole exponent by $\delta$.
A pole of $G$ forces $\delta>0$, and both component pole exponents
are less than $\delta$ by $L_0=p-X$ and Riccati. Then $4D^2G$
dominates (4), using $T Dp-pDT=O(G u^{-\delta})$ by the two signed
logarithmic derivatives. Thus $G$ is regular.

If $p\sim P_0 u^{-a}$, $a>0$, choose $R\sim 2P_0 u^{-a}$.
Now $\delta=a+1$. If $G(k_0)=0$ its first power has to be one,
with coefficient $-k_0/2$, by balancing $4D^2G$ and $2K Dp$
in (4). A smaller positive power would give strict dominance of
$D^2G$, a larger one of $Dp$. Write $G\sim v u^w$ with
$w=0$ or $1$. Give $X,R,q,D$ weights $0,a,-a-w,a+1$. The
upper bound for $C$ is $3a+3-w$, checked at $a=0$ and on the
recession ray. At that weight the signed amplitudes start at
$2P_0,v/(2P_0)$ and each derivative on $u^{-z}$ multiplies
by $-z k_0 P_0$. Removing $P_0^3$ (the ray weight) gives
$$
 -2J k_0^3 a v(a+1)^2\quad(w=0),\qquad
 J k_0^4 a(a+1)(2a+1)/2\quad(w=1).
$$
Both contradict $C=0$. This calculation in [vzero.py](vzero.py)
uses just the free row, avoiding regularity assumptions on the
polar velocities.

For a pole of $X$ use the first part of X151 C. Its direct
dominance arguments hold unchanged in (4) and
$DX=X^2+2T/K-1/K^2$, since all deleted terms have strictly
smaller order in those comparisons. To be explicit, if the pole
exponent $c$ of $X$ is below $\delta$ then $T$ has exponent
$c+\delta<2\delta$ and dominates $p$, so $D^2G$ dominates.
If $c>\delta$, $p\sim X$, $T\sim-K X^2/2$, and
$(-4Xp-12T/K)G\sim2X^2G$ dominates. For $c=\delta$ we have
$p\sim X$. A nonzero $\lim T/X^2$ would require the two
incompatible polynomials of X151 C in $\mu=\lim DX/X^2$,
by the fixed-$k$ weight-six and weight-eight comparison of
$Q_2,C_{32}$ in [vcompare.txt](vcompare.txt). Thus $DX\sim X^2$.

A pole $G\sim C_* X^\gamma$ gives
$2(2\gamma+1)(\gamma-2)=0$ by division of (4) by $X^2 G$,
so $\gamma=2$. Here $T/X\to A$, $1+A^2\ne0$.
The scaled jets tend to $i!(1,A)$, hence the weight-five and
seven parts of $C,N$ give $-9A(A^2+1)$ and
$-12(A^2+1)(3A^2+32)$, incompatible. It follows that $G$ is regular.

Finally $R\sim2X$, $q=(v/2+o(1))/X$ for $v=G(k_0)$.
With signed weights $1+i,-1+i$ for jets, the nominal jet limits
are $2i!$ and $v(-1)^{\overline i}/2$ (rising factorial).
The four initial equations after nonzero rescalings are
$$
\begin{aligned}
 -4v+4K_*+(d-4)K&=0,\\
 76v+8K_*+(7-3d)K&=0,\\
 877v+32K_*+(130-40d)K&=0,\\
 -8932v-716K_*+(1220-335d)K&=0.
\end{aligned}
$$
The first three give $d=1/19$, $v/K=-10/57$,
$K_*/K=185/228$, for which the last left side divided by 45
is $924K/19$. These direct checks are in [vzero.txt](vzero.txt).
The same contradiction holds on the $G$-constant conic at fixed
$k$, because the derivative there is $Dp\,d/dp$ with $Dp\sim p^2$.

## End estimates

Apply the proof of [X151's endpoint bounds](../X151/endpoints.md)
except for its section on bounded tilt **and** bounded relative
speed at infinity. The key facts allowing this are as follows.

* At zero when $X$ exceeds $k^{-2}$ in size, or infinity when
  $X$ grows, replacing $DX$ by $X^2+2T/K-1/K^2$ leaves every
  leading Riccati comparison unchanged. The $Q$ dominance tests
  in [dominance.py](../X151/dominance.py) are used as a list of
  cones in `endpoints`. In particular if $X\sim X_* k^a$ then
  $L_0\sim Y k^a$, and the two ratio tests at $T$ power $2a+2$
  force $X_*=aY$. For excess spin the only possible further
  root $c=a+1$ at infinity is excluded by the corresponding
  $C$ coefficient. All canceled-norm tests use the same signed
  initial polynomials, including the exceptional $q$ powers
  $a+2,-a,-3a/2$ at zero. At the signed determinant outside
  $[-2,2]$ the three rows are identical, so its nonvanishing
  excludes this whole range. In particular at infinity
  $q=O(k^{2-a})$ for $1<a\le2$ after choosing sign.
* When $L_0$ exceeds the tilt scale ($1$ at infinity, $k^{-2}$
  at zero) and $X$ is within it, Riccati still gives
  $T=o(k^{b+2})$ at infinity for $L_0\sim Y k^b$, and the
  same weak bound and leading coefficient at zero as in X151.
  For $b>1$ or $b<-2$ the signed cancellation argument uses
  $s=X-J/K$ with $Ds=s^2+2Jq/K$. The lost constant in $Ds$
  is negligible in testing a pole of $s$ at zero. The fast-speed
  and signed comparisons at both ends are verified in the same
  file. Thus at infinity with $X$ bounded and $L_0$ divergent
  only $L_0\sim Yk$, $Y^2=-1/4$, $T$ bounded survives.
* At zero, $X,L_0,T=O(k^{-2})$. At weight $-2$ the amplitude
  of $T$ is $(1-X_*^2-2X_*Y)/2$. The `weak zero` comparison
  gives the same resultant with factor
  $(X_*^2+1)((X_*+2Y)^2+1)$ as X151. Thus one of these two
  factors vanishes.

For $X$ divergent at infinity, continue with
[X151 E](../X151/pole_edges.md#unbounded-tilt-at-infinity)
and [X151 H](../X151/infinity.md). The tests in `other`
cover the regions $0<a<1$, $a=1$ at bounded, intermediate and
linear spin, using $Q,M$ for bounded spin and $Q,C,M$ for
positive spin, and the signed segment $1<a\le2$.
They give
$$
 d=4+4g+4(1+4g)/a,\qquad g=\lim G/K ,
$$
and $\Pi=0$ when $a<2$. For $1<a<2$ the remaining $M$
with $\Pi=0$ gives the same nonzero signed determinant. At
$a=2$ the `double` comparison includes $N$ and gives the
contradiction $-23328Y^5/5$. For $0<a<1$ the intermediate-spin
test from $C$ is nonzero and the two other spin cases are excluded
by the two combinations $n_0+2m_0/15$ of X151 H with $1/a>1$.
Here the comparison with $\Pi=0$ is made **after** substituting
$c_{21}=2b_{20}B_*$ on the new side, i.e. on the full required
hyperplane. At $a=1$ those same leading polynomials give exactly
the three alternatives at the start of [linear.md](linear.md).
Thus no lower nonzero-frequency terms are used in the conclusion.

## At zero

Here is the transfer of [X151 D](../X151/zero_places.md) in more
detail. Take $n=1$, $A=-4b_{20}$ in that proof. For $s=X-J/K$
the equation is now $Ds=s^2+2Jq/K$. Use the free
$Q_2,C_{32},Q_3$ of [disk.md](disk.md) before their differential
subtractions, with signed jets $R,q$ of weights $2+2i$ and
$k^{-1}$ of weight one, $X$ of weight two.
In [vzero.py](vzero.py) the following equalities are checked.

* At $w=8,10,14$ respectively the leading polynomials coincide
  with X151's at the indicated specialization. Only even weights
  occur. Both signed factors occur in every term of weights
  $w,w-2$, in the sense of at least one jet of each. At $w-4$
  the part independent of $q$ coincides and requires an $R$ jet.
  It vanishes for $I=B_*=0$. After this last substitution the
  $q$-independent part at $w-6$ coincides as well. This comparison
  before shifting $X$ is equivalent to one after shifting because
  the shift is homogeneous.
* Thus, with $b=\lim KT$ at the place, D §1 applies for
  $b\notin\{0,1\}$. The two resultant gcds for each nonzero
  leading speed, then the two-by-two and three-by-three
  determinants for the second residue, use exactly these parts.
  They give $X=J/K+O(1)$, $q=O(K)$, $G=O(1)$. A pole of
  $s=o(1/K)$ on the first residue is impossible since $Ds$
  would dominate $s^2+O(1)$.
* At $b=1$ put $V=Ds-s^2=2Jq/K$. Both the formula for $G$
  and $T=1/K-J(s+L_0)+KV/2$ agree with D §2. The check in
  `slow` performs the two reductions separately, using
  $Ds=s^2+1+V$ on the reference side and $Ds=s^2+V$ on the
  new side. It first eliminates derivatives of $V$ in $C_{32}$
  through power zero of $k^{-1}$ by the triangular recurrence
  in [slow_red.py](../X151/slow_red.py), using $DV-JKQ_2/4$
  and its derivatives. At $(e,\gamma)=(0,0),(2,0),(2,4)$,
  where $s,L_0,D$ have weight $e$ and $V$ weight $\gamma$,
  the bounds on $Q_2,C$ are $2+e+\gamma,3e+\gamma$.
  Equality of the initial polynomials in the interior and on
  $\gamma=2e,0$ gives the exclusion $-522e^3$ and, for a
  pole of $s$ alone in this test, $I=B_*=V(0)=0$. After killing
  $I,B_*$ reduce $Q_3$ through power two. On $\gamma=-e$
  the bounds $2,2e,2+3e$ and the initial parts at $0<e<2$
  agree. The bound needed between $\gamma=-e$ and zero follows
  by interpolation from these and the preceding bounds. Thus
  the same final determinant $4968$ excludes a pole of $s$.
  No step uses the constant in $Ds$ since the comparisons
  involving $s^2$ are only made for positive pole exponent.
* At $b=0$, D §3's bilinear test follows from the first bullet.
  In particular $G$ is regular. For $R\sim J R_0 k^{-a}$ the
  two signs $u=\lim KX/J=\pm1$ give $s=O(1)$ for $u=1$
  and $X+J/K\sim 2R/a$ for $u=-1$, by the same drift comparison.
  For $u=-1$ first take weights $2,a,-2,2$ on $X,R,q,D$.
  At $w-6+a$ the first two polynomials coincide. Their
  determinant forces $I=B_*=0$. For the next test use tilt
  shifted by $uJ/K$, of weight zero at $u=1$ and weight $a$
  at $u=-1$. At $q$ weight $-4$ all three have the bounds
  $w-8+a$ and identical initial parts. Each assertion on
  $0<a<2$ checks bounds at both endpoints and equality at the
  midpoint. This includes the needed independent bounds for
  the bilinear test up to the next comparison. Therefore the
  same determinants exclude all smaller poles except possibly
  $a=1,u=-1$, which requires $A=0$ and $q=O(k^4)$.
  For bounded $p,T$ one gets $X=J/K+O(1)$ and $p-JT=o(1)$
  with the sign of the tilt, again by the drift equation.

The exceptional case just left open requires $d=2$ and $G\to0$.
It has $Kp,KT\to0$ and $KX=\pm i$ in residue, sufficient for
[linear.md](linear.md). It is excluded globally where necessary
in [bounded.md](bounded.md), without any transfer of the old
$C_{42}$ calculation.

Reproduce with

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vcompare.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vzero.py
~~~

[Cone checks](vcompare.txt) · [zero and finite places](vzero.txt).
