# A finite leading power with cylindrical jets is impossible

**CLAIM. Written proof, internally checked.** Assume the hypotheses
of [the brief](BRIEF.md), including formal rotation. Here the primitive
has its first nonconstant Taylor term in even degree $d\ge4$ and
all jets are independent of the physical height. We prove that this
case is impossible. Together with [angular_jet.md](angular_jet.md),
[rank_one.md](rank_one.md), and [continuation.md](continuation.md),
this leaves only the primitive flat to all orders. In fact this file
needs only the leading power $c x^d$ in the radial variable and the
absence of height dependence in degree four.

As in §7 of angular_jet.md, write $h=\sigma(\Psi-\Psi_0)>0$ off the
core, $\sigma=\pm1$, $x=\rho-1$, $y$ the height, $R=\partial_\phi$
and the core radius one. We have $h=c x^d+$ higher terms, $c>0$.

## 1. A bound on one angular circle

Let $p_i$ tend to the core and $a_i>0$ tend to zero. Suppose
$$
             |\nabla^j\Psi(p_i)|\le C a_i^{d-j},\quad
                                  1\le j\le3.                \tag{30}
$$
Here derivatives are ambient. We prove the pointwise estimate
$$
             (K\cdot\operatorname{curl}K)(p_i)=o(a_i^{d-2}).  \tag{31}
$$
This involves a changing reference rotation fitted to each orbit.
It avoids propagating jets through points of small shear or torsion.
All estimates in this section are uniform over the period, and we
omit $i$ from $a_i$ when there is no ambiguity. The derivatives of
the fixed smooth flow $\Phi_t$ of $K$ are bounded for these times.
Invariance extends (30) around the orbit by differentiating
$\Psi\circ\Phi_t=\Psi$.

### The defect and the reference rotation

On the punctured tube $d\Psi\ne0$, as in
[angular_jet.md §1](angular_jet.md). Write $J=\operatorname{curl} B$,
$F=|B|^2$, $A=B\cdot K$ and $\lambda_p=J\cdot B/F$. Put
$n=\langle\lambda_p\rangle_K-\lambda_p$. This is smooth even
on the core. By the angular equations
([S6, lines 70–81](../../rounds/R22/strategy/strategy.tex#L70)),
$$
 \mathcal L_K B^\flat=-n\,d\Psi,\qquad B n=0,\qquad
                          \langle n\rangle_K=0.
$$
Indeed $\lambda_p=-A p'/F-A'-n$, with primes in $\Psi$.
Thus $Kn=(K-(A/F)B)n$, where the coefficient vector is
$\nabla\Psi\times B/F$. Recover $n$ from $Kn$ by integration with
zero mean around the orbit. Spatial differentiation of that integral
and (30) give
$$
 |\nabla^j n|\le C a^{d-1-j}\quad(0\le j\le2).
$$
The third derivative is bounded by smoothness. In particular
$\nabla^j(n\,d\Psi)$ is $O(a^{2d-2-j})$ for $j\le2$ and
$O(a^{d-1})$ for $j=3$. No quotient by the small gradient is used
in these bounds.

Choose a unit-speed rotation generator $R_*$ about a nearby line
so that the radial and axial components of $v=K-R_*$ on
$\Phi_t(p_i)$ both have zero first Fourier harmonics in $t$, in the
cylindrical frame of $R_*$. Here unit speed means angular speed one.
This is possible by the implicit function theorem. At a core point
and the original line, varying the line transversely produces two
arbitrary horizontal translations in the variation of the generator,
hence the sine and cosine of the radial component. Tilting the line
about the center produces the two axial first harmonics. Variations of
the frame multiply $v=0$ there. The four real rows are independent.
One may work on each subsequence approaching one core point. Then
$R_*\to R$, so $v$ with any fixed number of derivatives is $o(1)$
on the orbit. When taking ambient derivatives at that orbit we hold
$R_*$ fixed.

Use $\rho,y,\phi$ now in this fitted frame, with $R_*=\partial_\phi$.
Write $v=(u,b,Z)$ in orthonormal cylindrical components. Set
$$
 M=\max\{a^{d-2},\ \|j^1v\|,\ \|j^2 v\|^{5/4},
                                  \ \|j^3 v\|^{5/3}\} ,
$$
with supremum norms around the orbit. We will show
$$
           \|j^1 v\|=o(M),\qquad \|j^2 v\|=o(M^{4/5}),\qquad
                          \|j^3 v\|=o(M^{3/5}).               \tag{32}
$$
As $M\to0$ this gives (31) since $R_*\cdot\operatorname{curl}R_*=0$.
We distinguish a **small error** of size $O(M^{1+\epsilon})$ with
some $\epsilon>0$, from $o(M)$ or $O(M)$. Any fixed finite number of
$t$ derivatives of a small error is again a small error if all fixed
higher derivatives are bounded, as they are for the smooth expressions
used below. Indeed the elementary interpolation estimate for derivatives
of orders $k<N$ uses the supremum to the power $1-k/N$ and a uniform
bound on the $N$th derivative. It follows by Taylor extrapolation at
$N$ increments of size $\|f\|_\infty^{1/N}$, or by finite differences
with the Taylor remainder. Take $N$ large depending on $k,\epsilon$.
The same argument sends $O(M)$ with bounded higher derivatives to
$o(M^b)$ for every fixed $b<1$ after finitely many $t$ derivatives.

### Controlling the angular equations at different orders

The strain of $v$ satisfies (19) of angular_jet.md with right side
$-n\,d\Psi$ in its second equation, since $[K,B]=0$ and the subtracted
field is Killing. Put $q=-B_y/B_\phi$, $s=B_\rho/B_\phi$ for physical
components. The formula $B=(AK+K\times\nabla\Psi)/|K|^2$ gives
$$
     |q,s|+|\nabla(q,s)|=O(M),\qquad
            |\nabla^2(q,s)|=O(M^{1/2}).                       \tag{33}
$$
Indeed in the fitted frame $K$ has transverse components those of $v$,
and $a^{d-3}\le M^{1/2}$. Third derivatives of the ratios are bounded,
and third meridional derivatives with at least one $y$ slot are $o(1)$
by convergence of the frame and the core jets. The last statement
uses the absence of height dependence at degree four, since through
degree three the direction ratios at the core are determined by
$R\times\nabla\Psi$ divided by the nonzero toroidal coefficient.

Define
$$
\begin{split}
 T_1&=q(u_y+Z_\rho)-2s u_\rho,\qquad
 T_2=-s(u_y+Z_\rho)+2q Z_y,\\
 E&=s^2 u_\rho-s q(u_y+Z_\rho)+q^2 Z_y .
\end{split}
$$
As in [angular_jet.md §5](angular_jet.md) the equations become
$$
 u+\partial_\phi b=\rho E,\quad u_\rho+Z_y=-E,\quad
 b_\rho-b/\rho+\partial_\phi u/\rho=T_1,\quad
 b_y+\partial_\phi Z/\rho=T_2,                                \tag{34}
$$
up to defect errors, smooth bounded coefficients times $n\,d\Psi$.
All defect errors through three derivatives are small errors in the
above sense by $a^{d-1}\le M^{1+1/(d-2)}$. The same holds for $E$
through three derivatives, by (33). The terms $T_i$ through two
derivatives are small errors, since in particular $1/2+1>1$.
Their third derivatives are $O(M)$ and are $o(M)$ when at least one
derivative is in $y$. Here the four product types have bounds
$O(M)o(1)$, $O(M)O(M^{3/5})$, $O(M^{1/2})O(M^{4/5})$ and
$O(1)O(M)$ respectively. The last factor type improves to $o(M)$
for the indicated slots.

We describe the resulting equations for the arrays of meridional
derivatives evaluated at $\Phi_t(p_i)$. Subscripts $\rho,y$ on these
arrays mean further meridional slots, *before* evaluation. Let
$D=d/dt$ on the evaluated arrays and freeze $\rho$ in coefficients
at $\rho_0=\rho(p_i)$ after taking the slots (so derivatives of
$1/\rho$ are retained). The distance $|\rho-\rho_0|$ is $O(M)$
by the angular motion of $K-R_*$. Replacing $\partial_\phi$ by $D$
in a differentiated component introduces $v$ times the next derivative.
It costs a small error through slots of order two, and $o(M)$ at order
three since fourth derivatives of $v$ tend to zero. Freezing $\rho$
has the same bounds. Equivalently use formal slot products with the
series $\rho_0+X$ in the radial slot variable $X$. This makes $D$
and the slot derivatives commute.

The means of the component arrays through degree three are small
errors. To see this, let $P_t$ be the fitted rigid rotation. The
period identity gives
$$
           \int_0^{2\pi} dP_{-t}\,v(\Phi_t(p))\,dt=0
$$
at all nearby $p$, by differentiating $P_{-t}\Phi_t(p)$ in time.
The first derivative of $\Phi_t$ along the selected orbit differs
from $dP_t$ by $O(M)$ by the variational equation. Its second and
third derivatives are $O(M^{4/5})$ and $O(M^{3/5})$ by differentiating
the same equation. Differentiate the period identity through degree
three in the initial point. All terms besides the rotated derivative
arrays are small errors. For instance two second-order factors cost
$O(M^{8/5})$. The actual cylindrical frame differs from the rigidly
rotated starting frame by $O(M)$ around the orbit. This proves the mean
assertion also for the component arrays.

After removing means, let $D^{-1}$ denote periodic integration with
zero mean, bounded in supremum norm. Differentiate the first row of
(34) in each meridional direction and eliminate $b$ by (34).
For the fourth relation below first use the exact equality of crossed
derivatives of $b/\rho$ before evaluation, then replace angular derivatives
and integrate once in $t$. The result is
$$
\begin{split}
 u_\rho&=(1+D^2)u/\rho+e_1, & u_y&=D^2 Z/\rho+e_2,\\
 Z_y&=-u_\rho+e_3, & Z_\rho&=u_y+2Z/\rho+e_4.               \tag{35}
\end{split}
$$
All $e_i$ through meridional degree one are small errors, including
any fixed number of $t$ derivatives. At degree two $e_1,e_2,e_3$
are $o(M)$. The fourth error is $O(M)$ there and $o(M)$ for slots
including $y$. To spell out the derivative accounting, (34)'s first
equation is used through degree three, with the loss $o(M)$ at the
top and no subsequent $t$ derivative on that top error. Its last two
equations are used through degree two with one further $t$ derivative
on small errors. For the fourth equation in (35), the term from the
right sides is the periodic primitive of the mean-free part of
$\rho^2\{\partial_\rho(T_2/\rho)-\partial_y(T_1/\rho)\}$.
This is where the third derivative with a $y$ slot matters. The
angular replacement on $\partial_\phi(Z_\rho-u_y-2Z/\rho)$ through
degree two costs only $o(M)$ at the top. No $t$ differentiation of
this error is required either.

Compare the two crossed derivatives of $Z$ from (35), as in (27)
of angular_jet.md. At degree zero the result is
$$
                    2(1+D^2)u/\rho_0^2
                        =\text{a small error}.
$$
With one more $y$ slot the analogous expression
$2(1+D^2)u_y/\rho_0^2$ is $o(M)$. In the latter calculation the
errors with $D^2$ applied have at most one meridional slot, and
the exceptional $e_4$ enters with two $y$ slots. The operator
$1+D^2$ is boundedly invertible in supremum norm off the first
harmonics (its inverse multiplier is summable). Those harmonics of
$u$ vanish by the fit and those of $u_y$ are small by (35) and the
fit of $Z$. Thus $u,Du,D^2u,u_y,Du_y,D^2u_y=o(M)$ at degree zero,
using periodicity for the first derivatives. Equation (35) now gives
$Z,D Z,D^2 Z,u_\rho,Z_y,Z_\rho=o(M)$. Equation (34) and the mean
bound give the same for $b$ and its first derivatives. This proves
the first part of (32).

To see the other two bounds, take one and two further meridional
slots in (35) successively. The values just controlled have all
fixed angular derivatives $o(M^b)$ for every $b<1$ by interpolation.
The errors at degree two are $O(M)$, which suffices. Recover the
$b$ slots from the first equation of (34) and the mean bounds.
Converting mixed angular slots back to physical derivatives costs
at most $O(M)$ through degree three, by $K-R_*=v$ and the same
product rule (or replace one angular derivative at a time).
This proves (32), hence (31).

## 2. Blowup at transverse minima

The profiles from [angular_jet.md §7](angular_jet.md) satisfy, in
$t_0=h^{1/d}$,
$$
 C(t_0)=-\sigma(AA'+p')
        =d(d-1)c^{2/d}t_0^{d-2}+O(t_0^{d-1}),\qquad
                  p'=O(t_0^{d-2}).                            \tag{36}
$$
That derivation used only the two horizontal rays and applies here
regardless of the first vertical derivative. We now need an exact
equation valid off those rays. Since $J=-p' K-(A'+n)B$,
$$
 \Delta h
 =\sigma\operatorname{div}(B\times K)
 =C(t_0)-\sigma p'(|K|^2-1)-\sigma n A
                                -\sigma B\cdot\operatorname{curl}K.
                                                                  \tag{37}
$$
At a sequence satisfying (30) with $h=O(a_i^d)$,
the last two terms are $o(a_i^{d-2})$, using (31),
$B=(AK+K\times\nabla\Psi)/|K|^2$ and $n=O(a_i^{d-1})$.
The same is true for the term with $|K|^2-1$ by (36). Notice this
argument needs no estimate of a flat remainder relative to $h$ at a
point far from the horizontal rays.

On a fixed original meridian take $y_i\ne0$ tending to zero and
minimize $h$ in $x$ on a fixed small interval about zero. The minimum
is interior for large $i$, at $x_i\to0$, since $h$ has an isolated
minimum at the center of this disk. Let $p_i$ be that point and set
$$
       a_i=\max_{0\le j<d}|\nabla^j h(p_i)|^{1/(d-j)}>0 .
$$
Then $a_i\to0$. By Taylor expansion, after a subsequence,
$P_i(X)=a_i^{-d}h(p_i+a_i X)$ in Cartesian increments converges on
every fixed ball in $C^d$ to a nonnegative polynomial $P$ of degree
$d$ with leading term $c X_1^d$ in the original radial direction.
At least one lower coefficient is nonzero by normalization.
Also $\partial_1P(0)=0$. For each fixed $X$, (30) with a constant
depending on the ball holds at $p_i+a_i X$ by the same Taylor bounds.
Thus (36)–(37) yield
$$
                    \Delta P=d(d-1)c^{2/d}P^{1-2/d}.          \tag{38}
$$
All estimates used in (37) extend by continuity to the core.

In the real polynomial ring (38) implies $P=c Q^{d/2}$ with $Q$
a quadratic having leading part $X_1^2$. Indeed raise to the power
$d/2$, then compare multiplicities of irreducible factors using
coprimality of $d/2$ and $d/2-1$. The polynomial $Q$ is nonnegative.
For even $d/2$, a negative region would have $\Delta P$ of the
wrong sign there by the polynomial identity
$\Delta P=d(d-1)c Q^{d/2-1}$, fixed first where $Q>0$.
For odd $d/2$ use $P\ge0$. Thus $Q=(X_1+b)^2+e$, $e\ge0$.
Equation (38) forces $e=0$ by differentiation, and
$\partial_1P(0)=0$ forces $b=0$. This contradicts the nonzero
lower coefficient. The claimed cylindrical leading power cannot occur.
