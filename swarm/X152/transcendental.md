# Restrictions in dimensions two and three

**Theorem S. CLAIM with internal checks.** Keep all the hypotheses of
[Theorem R](theorem.md), including a tested nonzero defect jet. At each
real Taylor germ the three elements $k,x,u$ are **pairwise algebraically
independent**, where $x=-n\sigma$. Also $D^2k$ is transcendental over
$\mathbb C(k)$. We make no periodicity or analyticity assumption about
the germ. The exclusions are formal.

The field of all axial data has transcendence degree two or three by
R and [F](components.md), and $k,u$ are independent. In dimension
three [G](directions.md) already gives independence of all three
together. In dimension two the following more precise conditions
hold.

1. Over generic $k$ at a place above $u=\infty$, either $x$ has a
   pole or its residue is $\lambda-j n/k^2$, where $j^2=-1$ and
   $\lambda\in\mathbb C$. In the latter case $p$ has a pole and
   $Y/p\to j$.
2. Over generic $u$, the tilt $x$ has a pole at **every** zero of
   curvature.

## Proof of 1

Take a place above $u=\infty$ over the algebraic closure of
$\mathbb C(k)$. Use Puiseux series and the derivation
$$
           D=k(p-x)\partial_k+(i/g)u\partial_u
$$
where $g$ here is length over $2\pi$. Suppose $x$ is bounded.
If $p$ is bounded too, the derivation preserves orders, so $Y$
is bounded by Riccati, and all axial jets are bounded. This
contradicts the growing oscillator exactly as in Section 1 of G.
Thus $p$ diverges. The ratio $Y/p$ has a finite limit $t_0$ by
Riccati, namely $k^3 x_*'(k)/(2n)$ with $x_*$ the residue of $x$.
Consequently $D$ increases growth in powers of $p$ by at most one.

If $1+t_0^2\ne0$, apply Sections 2 and 3 of G. We explain the
change of coefficient field in this use. The operator $\partial=D/p$
still preserves orders. On the residue field it gives
$\partial k=k$, $\partial x_*=2(n/k^2)t_0$ and
$\partial X=2(X+t_0)$ for $X=k^2(x_*/n+J)$ with the growing
oscillator sign $J=i\operatorname{sgn}w$. Thus all equations at
the scale $p$, including their differentiated leading equations,
are exactly those of G. That proof treats constant and varying
$t_0$ and does not use independence of $X$ and $t_0$. In particular
the two critical oscillator columns and the second variation at
$t_0=\pm1$ are included. This excludes the entire finite
non-isotropic case.

We conclude $t_0=j$ with $j^2=-1$. Integrating the residue derivative
gives $x_*=\lambda-jn/k^2$. If $x$ were algebraic over $k$, it
would coincide with its residue and the derivative $dx/dk$ would
be real by uniqueness on a separable field, contradicting $t_0=j$.
This proves independence of $x,k$.

## Proof of 2

Now take a place above $k=0$ over the algebraic closure of
$\mathbb C(u)$. Suppose $x$ is bounded there. The two terms of $D$
are as above, with the second now acting on the coefficient field.
All oscillators and all of their arclength derivatives have growth
at most zero. Put $P=p-x$ and let $b\ge0$ be its pole exponent
in $k^{-1}$, zero also for a bounded function. The derivation
increases that exponent by at most $b$. For $b>0$, on every
leading jet the coefficient-field term drops out. In particular
if $P\sim y k^{-b}$ and $f=F k^c+o(k^c)$, then
$Df=c y F k^{c-b}+o(k^{c-b})$, also valid with vanishing nominal
coefficient.

For $b>2$ the $Q_2$ test of [X87's zero table](../X87/zeros.md)
for bounded tilt gives the nonzero factor $b(3b+2)$. Indeed
$P^{-1}D$ acts to leading order by $k\partial_k$, even when
the coefficient now depends on $u$. All Euler jets of bounded
$x$ are bounded, and the change $2(ap+bn)/3$ in the oscillator
notation of M has weight at most the speed exponent, against
four times that exponent. Thus $b\le2$.

Now $Y=n/(2k^2)+O(1)$ by Riccati. Use X87's weak weights with
$k^2x/n\to0$. They apply also if $b=0$: differentiation then
preserves orders, so all derivatives of positive order have zero
normalized coefficient at derivative weight two. As in the
[zero argument of M](firstplaces.md), the changes from oscillators
start at weight loss six. Thus $(2k^2P/n)^2\to-1$. We are in
the second residue case with $\beta_*=1/2$, $m=-1/2$ in that
argument. Here $b=2$ and the leading jet rule above applies at
each successive power. The signed weight arguments through
$q_*=O(k^4)$ use only identities, this leading jet rule and reality
of the constant profiles. At weight loss six the nonzero augmented
determinant from [residues.py](residues.py) even allows an
arbitrary first cosine over the coefficient field. This is a
contradiction.

It follows in particular that $x$ cannot be algebraic over $u$,
as it would belong to the coefficient field at such a place.

## Autonomous acceleration

Suppose $D^2k$ algebraic over $k$, and write $y=Dk$. By R the
variable $y$ is transcendental over $E=\overline{\mathbb C(k)}$.
Extend the derivation to this field of coefficients and then
$E(y)$ by $D=y\partial_k+F(k)\partial_y$, $F=D^2k$. By
[D](algebraic.md) the exponential $u$ is algebraic over $E(y)$.
Its norm $R_0$ from a finite extension satisfies
$D R_0/R_0=N i/g$ with $N>0$ the extension degree.

Factor $R_0$ over $E$ as a rational function of $y$. At a finite
root or pole $y=\lambda(k)$ of nonzero multiplicity the logarithmic
derivative has no pole, forcing $F=\lambda\lambda'$. But then
$D(y^2-\lambda^2)=0$, making $y$ algebraic over $k$. Here the
constant field stays $\mathbb C$ under adjoining elements algebraic
over the field of formal series, by separability and the algebraic
closure of the constants. Therefore $R_0$ has no such factor.
It lies in $E$, so its logarithmic derivative is $y$ times an
element of $E$ and cannot equal a nonzero constant. This proves
the last assertion.
