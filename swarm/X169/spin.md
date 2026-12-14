# Two leaves in a force-free rapid-spin branch

**CLAIM for review.** I use the notation and bulk equations of
[X144 §§1–4](../X144/transverse.md). They are restated only where
needed. For a large integer $m$, $t=m\tau$, a line has one turn
$0\le\tau\le2\pi$, and the section disk has labels $y$, $z=y_1+i y_2$,
$s=\arg z$. Denote the planar positive rotation by $R$, the orthonormal
columns $(e_R,-e_z)$ at $\tau$ by $E$, and put
$$
 \epsilon=\sigma\kappa,\quad m^2\epsilon^2=\kappa,\qquad
 X=e_R+\epsilon E U(y,t)+m\epsilon^2 e_\phi Z(y,t),\quad
 V=X_\tau,\quad h=V^2,\quad B\circ X=V/h.
$$
All fast functions are $2\pi$-periodic in $t$. We assume an embedded
product solving the oscillatory bulk equations
$$
 Q\mu=Q b_i=0,\quad
 \mu=\log\frac{\det(V,X_1,X_2)}{\epsilon^2 h},\quad
 b_i=\frac{V\cdot X_i}{m\epsilon^2 h},\qquad F=\frac{\log h}{2\kappa}.
$$
Here $Q$ subtracts the fast time mean $\Pi$; $X_i$ are Cartesian label
derivatives. In particular $B^\flat=d\tau+m\epsilon^2 b$, the force-free
equations hold and the transform in the linking marking is $m$.

Let $u\downarrow0$ through such data with $\sigma/u\to b_*>0$,
$\kappa=O(u)$, $U=R(t)(y+O(u))$, $Z=O(u)$ with converging first variations
in $C^3$ on a disk. For simplicity assume the two invariant QS tori
cut out section curves converging in $C^1$ to nested smooth Jordan
curves in the chart, with a fixed interior margin and strictly separated
limits. Pressure is constant and the filling can vary. No convergence
of the neighboring flux spacing is assumed.

## 1. Necessary conditions

Both tori are transverse for small $u$ and their limits are circles
of distinct positive radii. The winding $w$ of the first fast time
coefficient on either section circle is the same fixed nonzero integer.
The primitive helicities agree and are, up to sign,
$$
        (M,N)=(w,m(w-1))/\gcd(w,m).
$$
If $|w|=1$, if the leading first time coefficient has rational disk
data, or if any further time harmonic occurs at first order, then
$w=1$ and all first-order oscillatory strengths are invariant under
$(s,t)\mapsto(s-a,t+a)$.

Here and below "first time coefficient" means the coefficient of
$e^{it}$, not the first nonzero frequency in an arbitrary expansion.
For the calculation let $F_n=\Pi(F e^{-int})$ and write
$F_n=u f_n+o(u)$ for $n\ne0$. The limiting system is
[549111d3](../../knowledge/graph/549111d3.md). To check it directly set
$\eta=\lim (R(-t)U-y)/u$, $v=\lim Z/u+Jy\cdot\eta$, where $J$ is a
positive quarter-turn. Then
$$
 Q\operatorname{div}_y\eta=0,\qquad
 Q(\nabla v+\partial_t\eta+2J\eta)=0,\qquad
 \lim QF/u= Q(y\cdot\eta+\partial_t v)+b_*\Re(ze^{it}).
                                                               \tag{1}
$$
This follows by expanding X144 (1); pure $\kappa$ errors are stationary.
Taking planar curl gives $Q\operatorname{curl}\eta=0$, so each
$\eta_n=\nabla\phi_n$ for a harmonic $\phi_n$. In a mode $j\ne0$ in
$s$, $v_{j,n}=-i(n-2\operatorname{sign}j)\phi_{j,n}$. Thus the
multiplier to the oscillatory strength is
$$
 |j|+n(n-2\operatorname{sign}j)=|j|-1+(n-\operatorname{sign}j)^2,       \tag{2}
$$
and at $j=0$ the only contribution is $in v_{0,n}$ with $v_{0,n}$
constant in space. Each $f_n$ is harmonic in the labels, and the
holomorphic derivative of $f_1$ at zero is $b_*/2$.

A resonant section curve would annihilate $F_1$ there, impossible in
the limit by Dirichlet uniqueness and continuation of $f_1$.
On a transverse section $F$ has translates of a common profile, so
$\Pi F$ is constant. Its limit is $|y|^2/2$, giving the asserted
circles. The leading coefficient $f_1$ must have constant nonzero
modulus on each, as above. Hence $F_1$ is nonvanishing there for small
$u$, and the signal in $\tau$ has fundamental frequency $m$.
The two windings agree by [disk §1](disk.md), after scaling the outer
circle to radius one, and winding persists on each actual curve by
uniform convergence. By [93bf8dad](../../knowledge/graph/93bf8dad.md)
this gives exactly the displayed helicity.

The spacing condition is important. On either section parameterized
positively by $s$ write $K=\arg F_1$, a lift of degree $w$. In the
notation of [M183 (1.1)](../M183/result.md) multiply the phase relation
by $m$. With $b_s$ the pulled back scaled covector, $\alpha$ the
positive degree-one spacing angle and bars ordinary angular averages,
it reads
$$
       K'=\kappa b_s+(w-\kappa\bar b_s)\alpha'.                    \tag{3}
$$
Here $m I=\kappa\bar b_s$ and $m M/(M\iota-N)=w$. In the limit $K$
is weakly monotone of the sign of $w$, or constant if $w=0$: the
integrals of the error terms on any interval are $O(\kappa)$ since
$\alpha'>0$ and its integral is $2\pi$. Lifts can be made convergent
by uniform convergence to a nonvanishing signal. The constant case
would make $f_1$ constant throughout, impossible.

If $|w|=1$, [disk §3](disk.md) now forces a monomial. For rational
data use §1 instead. Whenever some $f_n$, $n\ge2$, is not identically
zero, the translated-profile condition fixes $F_n/F_1^n$ to a
constant on each section. Equivalently $F_n$ is a constant times
$(F_1/|F_1|)^n$ there. Passing to the scaled limit gives the powers
required in disk §4 since $f_n$ cannot vanish identically on either
circle. In every such monomial case the derivative at zero forces
$f_1=b_*z/2$, $w=1$, and Dirichlet uniqueness and continuation give
$f_n=c_n z^n$ for all positive $n$.

## 2. All orders once the leading signal is a monomial

Suppose further that $\sigma,\kappa,U,Z$ have full smooth expansions
in powers of $u$ at zero, with smooth remainders at every fixed order.
Then in the monomial case of §1 the entire expansion in a label and
action origin gauge is rotationally invariant. For jointly analytic
branches in $u,y,t$ through the limiting chart this implies actual
rotation symmetry for every sufficiently small member of the branch
in question. For the last conclusion require analyticity of the
physical field throughout the connected filling (to extend the
infinitesimal rotation from the chart). Analyticity of a single field
in space alone does **not** supply these branch hypotheses.

We may impose
$$
       \Pi R(-t)U=y,\qquad \Pi Z=0.                                 \tag{4}
$$
For clarity take the time substitution $\tau_{old}=\tau+m\epsilon^2 d(y)$
on each old label. In the new frame the new $Z$ is
$$
 \frac{\sin(m\epsilon^2 d)}{m\epsilon^2}(1+\epsilon U_1)
       +\cos(m\epsilon^2 d) Z
$$
with old functions evaluated at $t+\kappa d$. This has mean zero
for a unique small $d$ by the scalar implicit function theorem
(the derivative at the seed is 1). The new $U_1$ is
$$
 \cos(m\epsilon^2 d)U_1+
 \frac{\cos(m\epsilon^2 d)-1}{\epsilon}
       -\frac{m\epsilon^2\sin(m\epsilon^2 d)}{\epsilon}Z .
$$
The apparent quotients are regular by $(m\epsilon^2)^2=\kappa\epsilon^2$.
Now relabel by $\Pi R(-t)U$, a near-identity map. Both changes preserve
the bulk equations, since the action origin shifts by a basic function
and only the section labels change. They preserve the hypotheses on
the two tori on a slightly smaller disk. They preserve full expansions
and, under the joint assumption, analyticity by the implicit function
theorem. They do not change the leading oscillatory strength in (1).

Call a coefficient equivariant if $U,Z$ as functions in the physical
cylindrical frame are invariant under $(s,t)\mapsto(s-a,t+a)$, that is,
if $R(-t)U$ is covariant as a planar label vector and $Z$ is invariant.
In polar components the condition is $j=n$. The bulk equations
respect this action, which just rotates the physical frame by $a/m$
and changes labels. The seed is equivariant. By (1)–(2) and (4) the
first variations are equivariant too: all invisible translation modes
$(j,n)=\pm(1,1)$ are themselves equivariant.

Suppose $l\ge2$ is the first order with a nonequivariant coefficient.
Project to the nonequivariant part by subtracting the action average.
All nonlinear terms from lower orders then vanish. The resulting
variations satisfy the homogeneous version of (1) (without bending),
and (4) kills their means. Thus the nonequivariant strength at this
order has zero time mean, with only harmonic disk functions $d_n$ at
$n>0$ and their conjugates. The angular index $j=n$ is absent in
$d_n$. It follows that through order $l$, $\Pi F$ is radial, and
its radial derivative near each chosen limiting circle is bounded
away from zero. Therefore each actual section curve is a radial
graph about a radius $R_i(u)$, with oscillatory part $o(u^l)$, by
constancy of $\Pi F$. No rate for the mean drift is needed.

On either curve the expansion of the signal $F_1$ is thus
$$
     u a_i(u)e^{is}+u^l d_1(R_i(0)e^{is})+o(u^l),
     \qquad a_i(u)\to b_* R_i(0)/2>0 ,
$$
where $R_i(0)$ denotes the positive limiting radius.
Constancy of modulus implies
$\Re(e^{-is}d_1(R_i(0)e^{is}))$ constant on both circles. Write
$d_1=\sum a_j r^{|j|}e^{ijs}$, $a_1=0$. For each $k>0$ the two equations
are
$$
     a_{1+k}R_i(0)^{1+k}+\bar a_{1-k}R_i(0)^{|1-k|}=0.
$$
The powers differ and the radii are distinct, so $d_1=0$.
Consequently $F_1/|F_1|$ equals a constant times $e^{is}$ up to
$o(u^{l-1})$ uniformly on either curve. Each $F_n=O(u)$ for fixed
$n>0$, and is a constant times the $n$-th power of this phase on the
curve. Hence $d_n$ has no modes except $j=n$ on even one circle and
must vanish by harmonicity on the full disk. Formula (2) and the
$j=0$ equation leave no nonequivariant variation, a contradiction.

This proves the Taylor assertion. Under joint analyticity, the
equivariance identities hold identically for small parameters on a
common open subdisk. In physical space the transformations
$(y,\tau)\mapsto(R(-a)y,\tau+a/m)$ there rotate $X,V$ and hence $B$
about the vertical axis. Analytic continuation gives the commuting
rotation field on the connected filling. The two given tori are also
rotation invariant if inside the equivariant chart, since $\Pi F$ is
then radial and regular near them. Other supplied flux tori need not
be invariant in a closed-line force-free filling.
