# Passing angular bounds from one pressure level to the other

**CLAIM for review.** Suppose the hypotheses of [pair.md](pair.md)
hold, with
$$
         \|U-R(t)y,Z\|_{C^{20}}=O(\sigma^\gamma)                    \tag{1}
$$
for **any** fixed $\gamma>0$, along smoothly convergent fields.
Assume the oscillatory part of the actual outer $F$ in the two
true angles is uniformly bounded in a fixed positive analytic strip.
A bound growing as a fixed power of $1/\sigma$ works as well.

Then all conclusions of [wave.md](wave.md) and [reverse.md](reverse.md)
apply. Thus an asymmetric pair must have positive limiting inner
radius and lines with distinct indices among $D_1,D_2,D_3$,
**only the unordered pairs 12 and 23**. The first-mode sizes in
wave §1, called $s_i$ according to their respective indices, satisfy
$$
             \sigma\le C s_1^3 s_2^2\quad\text{or}\quad
             \sigma\le C s_2^4 s_3^3 ,
$$
respectively. In particular **all pairs force rotation** for
$\gamma>1/5$, and for $\gamma>1/7$ only 12 could remain.
The same holds at either threshold with the corresponding
little-oh bound. The conclusion preserves the selected tori.

No uniform analytic dependence on the **radius**, pressure profile,
equilibrium, or parameters is assumed. The strip on the outer
waveform is absolute, before any division by its amplitude.
Thus even extremely small oscillations with unbounded normalized
derivatives are allowed. Mere analyticity of each separate field
does not imply the strip bound.

A sufficient weaker condition for the proof is this. Write
$M=|j|+|n|$ for the two actual integer indices in the pressure
chart. For a fixed $C$ and all fixed positive integers $k$, require
that the outer signal beyond
$C k \log(1/\sigma)$ in $M$ be $O(\sigma^k)$ in each fixed smooth
norm. A polynomial bound in a fixed strip gives this by Fourier
decay. A uniform bound on the highest angular frequency divided
by $\log(1/\sigma)$ suffices for trigonometric polynomials,
with arbitrary coefficients of the allowed size.

## 1. Two estimates on different frequency ranges

Pass to a sequence of asymmetric pairs. By [inner.md](inner.md),
[tiny.md](tiny.md), [lattice.md](lattice.md) and (1), we can take
a fixed inner line $D_p$ and a different fixed outer line, with
the normalized inner radius tending to $R>0$. The case $R=1$
is allowed. Use true coordinates on the disk as in pressure §4
and tiny §1, using normalized radius so the boundary stays at
one. Changes of the angular origins by functions of radius do
not mix modes. Take the smooth choices of pressure §4. Put
$$
 \eta=\sigma^\beta,\qquad \beta=\tfrac12\min(1,\gamma),\qquad
 N=\log(1/\eta).
$$
In all fixed smooth norms the deviations, geometry and angle
changes from the seed are $O(\eta)$ by (1) and interpolation
with arbitrarily high fixed derivatives. This includes the
components after expressing $X$ in the new frame at the action
time $t_B$ as in tiny §1. Here the factor $1/\kappa$ on the
time change is harmless since $\zeta/\kappa$ is a regular
primitive. Pure $\kappa$ does not change these seed data.
By constant translation and similarity as in fourth §1 one
may first remove the $d$ of pressure (3). All changes give
comparable small parameters. The signal under the similarity
is multiplied by a bounded constant after subtraction of its
mean, and the angular indices are preserved. Below $Y,Z$ are
deviations $R(-t_B)U-y,Z$ in true coordinates.

For any fixed integer $q\ge1$ we have two estimates, at every
fixed smooth order:
$$
 \begin{array}{ll}
  M>C_0 q N:& (Y,Z)=O(\eta^q)\quad\text{on the full disk},\\
  M>C_1(q):& (Y,Z)=O(\eta^q)\quad\text{on inner positive annuli}.
 \end{array}                                                       \tag{2}
$$
These statements refer to projections to the indicated tails.
$C_0$ is independent of $q$, and $C_1(q)$ need not be.

For the first estimate work first in the original outer gauge.
At $\sigma=0$ use the actual current $\kappa$ and profile,
and the stationary seed as reference. The differential with
constant boundary waveform preserves both indices. The constant
part of the boundary equation has only zero indices. Put
$B=C_0N$, increasing $C_0$ for the waveform hypothesis. A
frequency of positive $M$ has cost $\lceil M/B\rceil$, with
truncations at arbitrarily large fixed integers. For the target
input itself one needs
$$
                \|A_{M>(k-1)B}\|_{C^l}=O_l(\eta^k)
                       \quad (k\ge1).
$$
This holds at $k=1$ by smallness, and at $k\ge2$ by the
logarithmic tail hypothesis, with $C_0$ independent of $k$.
For example use the hypothesis at integer $k$ and
$k/(k-1)\le2$. Constant angular shifts at the rim have no effect.

Induct over $k$ with the same estimate for the geometry.
Projections depending on $B$ are bounded from $C^{l+4}$ to
$C^l$ uniformly by summing absolutely, since each Fourier
projection is a shift average and one can integrate by parts
in the two rotation actions. For tensors these are their
tensor actions, so the assertion holds at the centre too.
For $k\ge2$ the desired tail has zero anchors. In the Taylor
expansion of the residual about this seed, the target is also
an input, as in wave §2. Bending has cost one with indices
of bounded $M$. Products whose summed costs are less than $k$
cannot reach $M>(k-1)B$. A factor in the previous tail
times any other small factor costs at least $k$. All remaining
products have the required order by induction in arbitrarily
high fixed norms, and the remainder after degree $k-1$ has
that order by initial smallness. Thus the linear estimate of
pair §1 proves the induction. The same expansion applies to
the true-angle coordinate maps, including frame changes, by
their shift rules. This gives the first assertion of (2).

For the second estimate apply the projection argument of
pair §§1,3 separately on the two disks with cost one for each
anchor and bending, projecting relative to the corresponding
line on each disk. Equivalently use lattice §1 with cutoff $q$.
All inputs have size $O(\eta)$ on either disk by positive limiting
inner radius. One gets $O(\eta^q)$ outside finitely many translates
of each line on its disk. This assertion uses just the estimates,
without requiring any generator to survive in the limit. Constant
rescalings and translation gauges preserve this assertion in
true coordinates on the common inner disk. In detail, the normalized
radii on the two disks are constant multiples of one another.
The true angles on each level differ only by radial origins,
with bounded derivatives on positive annuli since both changes
are smooth near the identity. The time origin divided by $\kappa$
is bounded there as well by the formula for the primitives.
Changing frames amounts to a time shift and a cylindrical rotation
through a radial angle, giving linear combinations of $U_1,Z$
and radial constants with bounded coefficients in scaled variables.
In rotating polar components the resulting linear operations
shift indices by at most two copies of $(1,1)$ in either direction,
including the constant translation and any dilation.
Thus at least on every compact positive annulus in the inner
disk up to its rim the two conclusions hold in the same coordinates.
This annular version of the second line of (2) is all that is used.
The intersection of the two finite unions of translates is finite,
since the lines are fixed and different. This proves the assertion
there.


## 2. A radial inequality in true coordinates

Fix $c\in(0,R/2)$ and work on $c\le r\le1$. The pressure
gauge here satisfies
$$
        S=S(r),\qquad \mu=\mu(r),\qquad b_\theta=b_\theta(r).
$$
Indeed this is tiny (2) together with the oscillatory covector
equation. Use the bulk equations pressure (2), the nonradial
stationary parts of these three identities, and no other boundary
equations in this section. They are regular local equations with
time projections and a time primitive. Set $H=1+\kappa r^2$,
write $Y_r,Y_s$ for radial and unit tangential components,
$v=Z+rY_s$, $f=rY_r+Tv$. At zero bending, current $\kappa$
and current profile their linearization is as follows:
$$
 \begin{split}
  \dot F&=f,\\
  \dot\mu&=(\partial_r+1/r)Y_r+\partial_\theta Y_s/r
           +\kappa(T-\partial_\theta) Z-2\kappa f/H,\\
  H\dot b&=\nabla v+(T+2J)Y-2\kappa f Jy/H .
 \end{split}                                                       \tag{3}
$$
Here $J$ is the planar quarter-turn, and the gradient and
one-form components are in the same orthonormal polar frame.
These formulas follow by differentiating the determinant and
quotient in pressure §1 at $D=R(t)Jy,L=1$. In particular the
derivative of the Schur complement in the determinant contributes
$-\kappa\partial_\theta Z$.

For $n\ne0$ the linear equations in a single mode, with residuals
denoted by $d,p_s,p_r$, are
$$
 \begin{split}
   \dot\mu&=d,\\
   in Y_s+2Y_r+ijv/r-2\kappa r f/H&=p_s,\\
   \partial_r v+in Y_r-2Y_s+\Lambda_r f/(in)&=p_r ,
 \end{split}                                                       \tag{4}
$$
where $\Lambda_r=r(\log a^2)'(r^2/2)$. In fact at the seed
$P=0$ and $Hc=(\log a^2)'$. The terms moved into the residuals
are the nonlinear error and the explicit bending contribution,
with stationary radial multipliers allowed. The first two equations
of (3) also fix all nonradial time means, together with the
angular covector equation. Explicitly at $n=0,j\ne0$, $rY_r$ is
given by a residual, then $ijv/r+2Y_r-2\kappa r^2 Y_r/H$
is given. The divergence row fixes
$ij (H Y_s/r-\kappa v)$ after subtracting the radial derivative
term. Thus at such indices the components cost at most a constant
times the residuals and one radial derivative of the first,
uniformly in the indices. No stationary radial mode is needed
in the high tail.

For (4) set
$$
                  E=|Y_r|+(M/|n|)|v| .
$$
The angular equation bounds $|Y_s|+|Z|$ by $C(E+|p_s|)$.
Substitute this in the other equations to get, with upper
derivatives if needed,
$$
        E'\le C_2 M(E+|d|+|p_s|+|p_r|).                            \tag{5}
$$
Indeed multiplication of the last row by $M/|n|$ costs at most
$C M$ on the state and sources. The divergence row has only
angular and time derivatives in addition to $\partial_r Y_r$.
Here $C_2$ can be fixed on the whole annulus independently
of $M$ and the accuracy to be propagated. This is the reason
to retain all terms of the unbent linearization, including
the $\kappa$ terms. No rate of convergence of those coefficients
is needed.

## 3. Radial propagation in finitely many steps

We show that for each desired integer $k$ there is a fixed
$K(k)$ such that on the **whole annulus** the part of $Y,Z$
at $M>K(k)$ is $O(\eta^k)$ at every fixed smooth order.
All thresholds below may depend on this integer and the
limiting geometry. No uniformity in $k$ apart from (5) and
$C_0$ in (2) is needed.

Take an integer $q\ge3$. Suppose at the left end of an interval
of length at most $c_*/q$ the tail at $M>K$ is $O(\eta^q)$
in values. Here $c_*>0$ is so small that $C_2 C_0 c_*<1/8$.
On this interval the first line of (2) already bounds $M>C_0 qN$
in smooth norms. For $M\le C_0 q N$ the amplification in (5)
is at most $e^{N/8}=\eta^{-1/8}$. Any fixed powers of $N$ incurred
by summation over these modes, initial state normalization or
(5) cost together at most another $\eta^{-1/8}$, for small
enough $\eta$.

On the entire interval, suppose inductively we have a smooth
tail estimate of size $O(\eta^a)$ at $M>K'$ with $K'\ge K$
and $1\le a\le q-1$. We start with $a=1$ by smallness.
At $M>q\max(K',4)$ the residuals in (3)–(4) are
$O(\eta^{a+1})$ in the needed fixed norms. To see this, expand
the exact equations about the seed through degree $q-1$ in
the deviations and bending. Their linear parts in the
deviations have already been removed. The direct linear bending
term has only bounded frequencies. Every remaining product
has at least two factors and needs one factor beyond $K'$,
since explicit bending costs at most two in $M$. The remainder
is $O(\eta^q)$ by smooth smallness. Radial differentiation
of a residual is allowed at this step since the tail estimate
is assumed in every fixed norm. The pressure coefficient
compositions use only fixed-order derivatives of the smoothly
converging profiles.

Integrate (5) and include the stationary bounds from (3).
At the new threshold we obtain $O(\eta^{a+3/4})$ in values,
using the left-end estimate, $a+1\le q$, the first line of
(2), and the two losses of $1/8$ just described. By interpolation
with arbitrary fixed smooth bounds we get $O(\eta^{a+1/2})$
in each fixed smooth norm. The intervals can all have fixed
positive lengths, so these interpolation constants are harmless.
In fewer than $2q$ such inductions we reach $q-1$, with a
finite enlarged threshold. At the right end the next propagation
step may therefore start at order $q-1$.

Start at a fixed point $r_0\in(c,R)$ inside the inner torus,
using the second line of (2) at as high an integer $q_0$ as
needed. Apply the interval procedure for $q_0,q_0-1,\ldots$
down to at least $\max(3,k+1)$. The available lengths have
divergent sum as $q_0$ increases, so finitely many suffice
to cover $[r_0,1]$, independently of the sequence. The last
interval can be shortened to a fixed positive length as needed.
The region $[c,r_0]$ was already covered by (2). This proves
the asserted fixed-threshold estimate for the whole annulus.

Finally the same Taylor argument in the expression for $F$
gives a finite threshold for its oscillatory part to this
order too, in particular for the outer true waveform. Choose
$k$ so large that $\beta k\ge4/(p+1)$. Each of the four
projections of wave (1) thus splits into a fixed finite set
and a smooth remainder $O(\sigma^{4/(p+1)})$. The norm of
each Fourier coefficient of the finite set is bounded by
the sup norm of that projection. This is exactly wave (1),
so wave §§2–5 and reverse §1 give the theorem. The proof of
the stated size consequences uses $s_i=O(\sigma^\gamma)$
for $\gamma\le1$ by their definitions from first coefficients
and the original geometry. If $\gamma>1$ simply weaken it
to one.


## 4. A second sufficient condition for the same result

If $1-\xi_{\rm inner}=O(\sigma^\delta)$ for **some** $\delta>0$
there is no need for any strip or logarithmic tail assumption.
Retain (1). Indeed the second line of (2) is independent of
the strip hypothesis. At the actual inner rim it bounds all
fixed radial derivatives of the true signal outside a fixed
finite set by $O(\eta^q)$, by the same argument for the
signal itself. Choose $q$ with $\beta q\ge 4/(p+1)$ and
an integer $J$ with $J\delta\ge4/(p+1)$. Taylor in normalized
radius from the inner to the outer rim through degree $J-1$.
The remainder in every fixed angular norm is
$O(\sigma^{J\delta})$ since the original signal is smoothly
bounded. This again gives wave (1). More generally this argument
needs just the bound on the radial Taylor remainder of that
finite-frequency complement.

