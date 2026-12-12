# Quantitative conditions at a fully flat core

X140, R21. CLAIM pending review. This sharpens the core-accumulation
statement without assuming a smooth nonflat defining function.

In the filling of [continuation.md](continuation.md), let $s$ on the
section be the enclosed magnetic area divided by $2\pi$, extended by
zero at the centre. This normalization depends only on the foliation.
Then accumulation of QS tori at the axis forces the azimuthal field
under **either** of these hypotheses.

1. The area function $s$ extends to the section centre as a $C^5$
   function. In fact $C^5$ on the relevant analytic arcs suffices.
2. For every two real analytic arcs $a(t),b(t)$ on the section starting
   at the centre, their respective leaves have a fixed weak order
   for all sufficiently small $t>0$. Equality is allowed. It suffices
   that the set of positive $t$ for which the two points are on the
   same leaf have finitely many connected components near zero.

For instance the second test applies if the relation of being on the
same leaf is definable in an o-minimal structure containing the
restricted analytic functions. This uses only the defining property
that a definable subset of the real line is a finite union of points
and intervals. It allows some foliations specified by flat functions.

## 1. The actual derivative on the selected circles

The only case left by [the main proofs](result.md) is finite return
with transverse selected circles as in (54) of [flat.md](flat.md).
Let $I=|z|^2$, $\phi=\pm\arg z$ with positive orientation, and
$$
 J=|J_z|,\qquad D=1/(2J),\qquad
 \omega=D\,dI\wedge d\phi .
$$
The sequence consists of whole circles $I=I_n\to0$, nested in order.
On each, the physical area angle $\theta$ and $\phi$ agree up to origin
since $z$ winds once with constant speed in $\theta$, by flat.md §1.
Consequently on these circles
$$
           s=A(I_n),\qquad ds=D\,dI,\qquad
           A(t)=\frac1{2\pi}\int_{I\le t}\omega.                 \tag{64}
$$
The derivative follows by $ds\wedge d\theta=\omega$ and tangency.
Crucially $s$ need not equal $A(I)$ between the circles.

## 2. Rank one

Use $I=\xi^2+\eta^{2d}$ of flat.md, $d\ge3$ odd. The function $J$
extends analytically by choosing the fixed sign, and has a zero of
order at least two at the centre by nonnegativity. On the positive
$\xi$-axis, (64) therefore gives
$$
       s_\xi(\sqrt{I_n},0)=\sqrt{I_n}/J(\sqrt{I_n},0)
                                  \ \ge c_*/\sqrt{I_n}
$$
for a fixed $c_*>0$. Thus even local Lipschitz continuity on a
neighbourhood of the centre, or on that single arc, is impossible.

For the order condition take $a(t)=(t^d,0)$ and $b(t)=(0,t)$.
They have the same $I=t^{2d}$. The first Jacobian is $O(t^{2d})$,
the second asymptotic to a positive constant times $t^{d-1}$. For
the latter estimate recall the coordinates $z=x+iV_1(x,y)$
after rotating the mode. The arc $\xi=0$ has $x=x_*(y)=O(y^{d+1})$
and $\eta$ is a regular reparametrization of $y$. Hence
$V_{1,y}(x_*(y),y)$ has the same leading term as $V_{1,y}(0,y)$
of order $d-1$. The area density in $x,y$ is a smooth unit.
Thus $D(a(t))>D(b(t))$ for small positive $t$. At every
$t=I_n^{1/(2d)}$ the difference $s(a(t))-s(b(t))$ has a simple
zero with **positive** derivative by (64). These infinitely many
crossings violate the order condition.

## 3. Rank two

Here $z$ is a regular Cartesian coordinate and $D$ is analytic
there. Put $t=|z|$ and $\bar D(t)$ equal to the angular mean. Then
$A(t^2)$ is analytic in $t^2$ with
$\partial_t A(t^2)=2t\bar D(t)$. Write
$$
               D(t,\phi)-\bar D(t)= t^m d_m(\phi)+O(t^{m+1}).
$$
The first nonzero term exists with $1\le m\le3$ by flat.md §2,
since reciprocation preserves the first nonradial order of an analytic
unit. The trigonometric polynomial $d_m$ has zero mean and takes
both signs. Choose two fixed rays with different values. For
$t_n=\sqrt{I_n}$, the difference of the two $s$ values at distance
$t_n$ vanishes with derivative $2t_n$ times the difference of the
$D$ values. Thus there are infinitely many simple crossings as
in §2, proving the second test.

On any ray with $d_m(\phi)\ne0$ write
$f_*(t)=s(t,\phi)-A(t^2)$. Equation (64) gives
$$
 f_*(t_n)=0,\qquad
 f_*'(t_n)= 2 t_n^{m+1}\big[d_m(\phi)+O(t_n)\big].                  \tag{65}
$$
A $C^{m+2}$ extension along this ray would have zero Taylor series
through degree $m+2$ for $f_*$ by the accumulating zeros. Its derivative
could not have the nonzero coefficient in (65). This proves the first
test. More precisely $t^{-m-1}f_*'(t)$ does not even have a limit,
by Rolle's theorem between the $t_n$.

There is a spacing condition one degree below this cutoff. If $s$ is
$C^{m+1,1}$ along this ray, meaning its $(m+1)$st derivative is
Lipschitz, then $f_*''(t)=O(t^m)$ since the Taylor coefficients
through degree $m+1$ vanish. Between any consecutive selected radii
$t_{n+1}<t_n$ in a decreasing sequence, the first derivative vanishes
somewhere. By (65) and the second derivative bound there is a uniform
$c>0$ such that $t_n-t_{n+1}\ge c t_n$ for all large $n$.

## 4. Sharpness of the radial estimate, conditional on the field

Conversely suppose a vacuum field realizes (54) in rank two. For any
sequence with $t_{n+1}\le(1-c)t_n$ for fixed $c>0$ in a sufficiently
small disk, the construction in flat.md §1 can give a smooth defining
label flat at zero with these QS circles and $s$ of class $C^{m+1,1}$.
This is sharp at the level of the section data, without claiming that
the required vacuum field exists.

Take bands of half-width $\delta I_n$ for a fixed small $\delta>0$
so that they are disjoint. In the formula for $S$ use
$$
                  d_n(\phi)=D(I_n,\phi)/\max_\phi D(I_n,\phi),
$$
writing $D$ as a function of $I,\phi$ again. The same derivative argument
gives positivity and the correct angle since $0<d_n\le1$. The function
$d_n-1$ is $O(t_n^m)$ in every fixed angular $C^k$ norm. In rescaled
Cartesian coordinates $z=t_n Z$ on each band, $S/t_n^2$ differs from
$|Z|^2$ by $O(t_n^m)$ in every fixed $C^k$ norm. The $S$-level through
$Z$ is thus a polar graph with rescaled radius $|Z|+O(t_n^m)$,
with the same bounds including derivatives in $Z$. This follows by
implicit differentiation on the fixed rescaled annulus with radial
derivative bounded below. Near both edges $S=I$, so levels in a band
stay in that band.

Compare the areas inside this graph and the round circle through $Z$.
The difference is the integral over angle of the radial area integral
between the two graphs. In rescaled coordinates the density divided
by $t_n^2$ and its derivatives are uniformly bounded. It follows that
$s-A(I)$ is $O(t_n^{m+2})$ in each fixed rescaled $C^k$ norm.
Off the bands this difference vanishes. Returning to $z$ gives bounds
$O(|z|^{m+2-k})$ on derivatives of order $k\le m+2$. Thus the
difference extends with zero derivatives through order $m+1$,
and derivatives of that order are Lipschitz by the bounded next
derivatives and continuity across zero. Finally the smooth flat
composition of flat.md changes neither the levels nor the area
function. This proves the conditional sharpness.
