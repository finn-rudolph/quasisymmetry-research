# Notes for X153 on the fixed-profile problem

**Partial argument, internally checked.** I will return to the remaining
algebraic periodic cases per the 00:23 message. Here is what already
works locally, in case useful. My notation is [A](algebraicity.md)
with $x=-\nu\sigma$, $p=P_q$, $T=T_q$, $G=p^2+T^2$. For $G\ne0$
make the change
$$
 Dp=ap-bT,\qquad DT=aT+bp,\qquad Db=s.
$$
The use of $s$ in this file is a jet, not arclength.
In [polar.py](polar.py) $Q_2,C_{32}$ solve for $Da,Ds$ rationally
with only $G,k,\nu$ in the denominators. Here $s$ is the variable
\(\mathrm{b1}\). The remaining scalar $R$ is $Q_3$ after this
substitution. In particular the orbit is analytic on a real open
arc in this chart.

## Principal cone

Suppose $k,p,T$ are algebraically independent over $\mathbb C$.
Take a place $e=1/p\to0$ with $k,t=T/p$ independent transcendental
units. This can be done by adjoining further transcendence variables
as necessary to get a basis, then using Puiseux expansions over the
algebraic closure of the extra coefficient field. We only evaluate
Lie derivatives computed on the original equations.

Assign degree one to $x,p,T,a,b$, two to $s$, zero to $k$ and
all profiles. The top derivation $D_0$ raises degree by one,
$$
 D_0 x=x^2,\qquad D_0 a=xp/2+xa/2+2pa-2a^2,
$$
$$
 -2D_0s=5Tx^2+13Txa-4Tb^2+5x^2 b+9xpb+12xab+5xs+20pab+4ps+8as.
$$
The equations for $p,T,b$ are unchanged.
[principal_basis.py](principal_basis.py) computes the symbolic
highest pieces of $Q_3,C_{42},C_{43},Q_4$ on this field, including
all lower corrections before taking the leading terms. See
[transcript](principal_basis.txt). The leading **two** degrees drop.
After removing a monomial unit in $k,\nu$ and a factor $G$, all
four are polynomials over $\mathbb Q$, degrees $4,6,5,8$ respectively,
stored in [principal_rows.txt](principal_rows.txt), where $t$ in
this file stands for unscaled $T$. Reproduce from repo root using
`SW_MEM_GB=2 swarm/sw run X151 swarm/X151/principal_basis.py`.
Write $F$ for these four polynomials.

Assume $x,a,b=O(p)$ and $s=O(p^2)$. Then $F,D_0 F,D_0^2 F$
vanish at the normalized limit $p=1,T=t$, by differentiating the
unscaled equations and removing their common monomial and norm
factors successively. This limit lies on a homogeneous cone of
dimension at least two over $\mathbb C$, since its direction varies
transcendentally. To count the possible components, set $s=z^2$
*after* taking the derivatives. This gives twelve standard homogeneous
equations in six variables.

**Degree bound.** The total degree of components of dimension two
is at most 16, and no larger dimension occurs. Cut by the linear
form $2x+p+3T+5a+13b+7z$. In characteristic 65521 the quotient after
the cut has dimension one, Hilbert function eventually 16. See
[degree_cut1](degree_cut1.txt) and [degree2](degree2.txt) at 65519.
Commands are [principal_degree.py](principal_degree.py)
with arguments `2 65521 std 40 2` and `2 65519 std 40 2`.
Since all coefficients are integral away from small denominators, the
rank of multiples of the generators in each degree over characteristic
zero is at least that over the finite field. Thus after the same cut
the Hilbert function is at most 16 eventually. Before the cut it
satisfies $H(m)\le H(m-1)+16$ eventually by multiplication by the
linear form. This is an upper bound in characteristic zero, without
any assumption of good reduction or of a generic cut.

Here are already 16 degrees of distinct components. In the last two
lines $s=z^2$ cuts a generically reduced double cover of a smooth
plane conic, since the right side is not identically zero. Thus each
complete intersection of two linear and two quadratic forms has degree
four with no multiplicity. The first line gives four distinct planes.
$$
\begin{array}{ll}
 x=p=T=0,\quad s^2+4a^4=0,\\
 x=a=0,\quad s=-2pb,\quad (b+2T)^2=2(p^2+T^2),\\
 T=-Jp,\quad b=J(a+2p),\quad s=J(D_0a-4p^2),\quad
 4ap+ax+px=0,\quad J=\pm i .
\end{array}
$$
They exhaust the possible two-dimensional components. The listed
equations are tangent to $D_0$ and all four $F$ vanish on them.
[principal_check.py](principal_check.py) checks both assertions
algebraically before the double cover. For any possible isolated
projective point, *all* leading derivatives vanishing also forces
stationarity. Otherwise its local analytic orbit sweeps a curve.

Only the second family can meet $p=1$ with transcendental $t$.
It fails already at the next degree. In $R,DR,\ldots,D^4R$ divide
by $p^{6+j}$ in the $j$-th equation and multiply by $k^2$.
At $e=0$, normalized columns $x,a,b,s$ together with the $e$-column
give an invertible $5\times5$ Jacobian on the generic conic. To verify
nonvanishing, [angular_test.py](angular_test.py) with argument 6
uses $t=1/7$ and both $b=8/7,-12/7$, leaving all profiles and $k$
free. The first four rows pivot in the first four columns. The fifth
remainders are respectively $-720000000000$ and $1080000000000$
times $\nu/(1977326743 k^2)$, see [output](angular_test.txt).
The transcendence assumption makes this test sufficient for every
fixed profile with $\nu\ne0$. The linear term in the smallest-order
change among the five coordinates is then impossible. This proves
that on **any** such place at least one velocity outruns $p$.

## Divergent velocities

[vel.py](vel.py) makes the three remaining charts. Choose a largest
pole $\rho$ among $x,a,b,\sqrt s$, set $l=p/\rho\to0$, and now
write $x,a,b,s$ for the normalized variables (divide $s$ by
$\rho^2$). Before renormalizing the derivation, $k^2 R/(\rho^4 G)$
and the normalized flow $\delta=D/\rho$ are polynomials in
$e,l,x,a,b,s,t,(1+t^2)^{-1}$ and units and profiles. The same
holds when normalizing one of $x,a,b$ to 1 and including the
derivative of $\rho$. The limit equation at $l=e=0$ is the quartic
above at $p=T=0$.

* If $x=0$ in the limit and $a\ne0$, take $a=1$. Then $s=2J$
  in the limit. Put $b=Jv$. At $x=l=0,s=2J$ the normalized residual
  and its derivatives vanish identically for every $b,t,e$.
  The Jacobian of the principal quartic Lie derivatives of orders
  0 to 6 with respect to $s,x,p,T$ at this point has rank four
  unless $v=-1$. The gcd of the indicated minors in
  [normal_R.txt](normal_R.txt) is $24576(v+1)^8$. Renormalization
  only changes rows triangularly. The same smallest-order argument
  in $s-2J,x,l$ rules this out, as the $l$-column is the nonzero
  combination of $p,T$ columns with coefficients $1,t$.
* For $v=-1$, write $b=J(z-1)$, $P=l(1+Jt)$. Give $x,z,s-2J$
  weight one and $l$ weight two, treating $e$ as coefficient.
  The field preserves this filtration. Solve the normalized residual
  for $s-2J$ (derivative $16J$) after forming its Lie derivatives.
  With $f$ its first derivative, the initial weights of
  $f,(\delta-6)f,(\delta-8)(\delta-6)f-8xf$ are 3,4,5.
  [vertical.py](vertical.py) arguments `1 5 3` yields
  [the three polynomials](vertical.txt) with $p=P$ in the output.
  The first two are independent of $e$, the last is printed at
  $e=0$. The quartic implies $P=O(\max(x,z)^2)$ in valuation size.
  When $x$ is of maximal size the three initial forms with $x=1$
  give the unit ideal over $\mathbb Q(i,t)$ by exact elimination.
  Otherwise $x=o(z)$, the cubic forces $P=o(z^2)$ and then
  $96xz^2\sim-256Pz$. Every remainder has a factor $x$ or $P$
  since the equations vanish identically at $x=l=0$. The quartic
  now has a unique dominant term $-272Pz^2$, impossible.
* If $x=a=0$ in the limit then $s=0$, so take $b=1$. At $l=0$
  the normalized residual belongs to $(x,a,s)^2$, its coefficients
  depend on $e,t$ only through $E=e^2/(1+t^2)$, and the same
  coefficient property holds for the flow in $x,a,s$. The latter
  is quadratic in this ideal, while $\delta E=-2aE$ and
  $\delta k=-xk$ at $l=0$. See [units.py](units.py) and
  [its checks](units.txt). Consequently $\delta^j R_{\rm norm}$
  at $l=0$ belongs to $(x,a,s)^{2+j}$. At $x=a=s=e=0$ the term
  linear in $l$ starts at $4lt$ and cycles through $4l,-4lt,-4l$
  by $\delta l=-tl,\delta t=1+t^2$ to first order. There is no
  contribution from the pure part because it vanishes to order two.
  For large $j$ the linear term dominates every other term, impossible.
* The remaining case is $x=1$. The limit ideal in $a,b,s$ from the
  quartic and its Lie derivatives up to six is exactly
  $(a,b^2,bs,s^2)$ in characteristic zero, see
  [principal_x.txt](principal_x.txt) via [principal.py](principal.py)
  arguments `4 6 0 1`. [x_odes.py](x_odes.py) solves the
  normalized residual for $a$ with pivot $-45/2$. It shifts $b,s$
  to modes of exponents 2 and $7/2$. [x_euler.py](x_euler.py)
  further diagonalizes the linear terms. The weight-three defect
  of the $a$ equation is $41Klt/15$ with $K$ the shifted second
  mode. Acting by $\delta+9/2$ exposes the [weight-four equations](x_euler.txt).
  I have not yet established a contradiction at this last limit.
  An independent concern is the case $k,p,T$ already algebraically
  dependent. The normalized argument does not settle it, especially
  where $G=o(p^2)$ and the chart changes.

