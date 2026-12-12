# X150 · Brief writer's notes

**Closest work.** [X144](../X144/result.md) claims transverse QH with
zero shear and a sheared realization with force error flat on the leaf.
Its [bending expansion](../X144/bending-series.md) avoids crossings by
shrinking the shear as needed for each order, or expanding about zero
shear. [X145](../X145/result.md), [X146](../X146/result.md) and
[X147](../X147/result.md) exclude the indicated explicit families on
individual tori, beyond the earlier tests in graph entry
[2e5d241d](../../knowledge/graph/2e5d241d.md).

**New question.** Can the same transverse QH leaf have nonzero shear in
an exact filled equilibrium? The following test brings one of the
otherwise high-order resonance conditions down to order two.

## First test by hand · CLAIM, internally checked

Use [X144's cell variables and equations (1)–(3)](../X144/bending-series.md).
Take
$$
b(r)=\tfrac12+\sigma(r^2-a^2),\quad \sigma<0,\quad
f=(1+r^2b^2)^{-1},\quad h=bf,\quad p'=r^2bb'f^2 .
$$
Determine $a$ by $E(a)=\int_0^a (r^3 h^2-2r f^2)\,dr=0$.
At $\sigma=0$ there is a simple positive root with $a^2/4>2$
([bending.md §4](../X144/bending.md)). Dependence of the integrand
on $a$ starts at order $\sigma$, so the root persists for small $|\sigma|$.
This fits the forced $(j,n)=(1,0)$ trace. With $R_0$ cells, the desired
$(1,-1)$ wave has physical pair $(1,R_0)$, detuning $-R_0/2$ and
$d\iota/d\psi=2R_0\sigma/f(a)$ at the leading radius.

**The first wave is available.** At $\sigma=0$ scale length by the
constant pitch as in X144 §4, so $b=1$, $j=1$, $n=-2$. With $u$ the
squared scaled radius and $f=(1+u)^{-1}$, substitution in (2) gives
$$
\frac{rV}{f^2}
=\frac{1+u+4u^2}{(1+u)(1+4u)}+\frac{16u}{(1+4u)^2}>0.
$$
Here $r$ is the scaled radius. Since $F>0$, the regular homogeneous
solution $y\sim r$ has $y,y'>0$ by integrating $(Fy')'=Vy$ from zero.
Also $G<0$, so $-Fy'+(G-h^2)y<0$. This nonzero response persists
for small fixed $\sigma$ by regular continuation of the wave, whose
$q/f=b-1$ stays away from zero on the disk and collar in original units.

**The mixed harmonic has no such freedom.** Bending times the wave can
force $(2,-1)$ at second order. In original units $q/f=2\sigma(r^2-a^2)$
there. At $a$, $F=F'=G=0$ and
$V=2b^2p'/(1+a^2b^2)<0$ by [resonances.md §2](../X144/resonances.md).
Write $e_r,e_\theta,T$ for the required linear force components and
linear Lagrangian variation of $|B|^2/2$ after moving all known terms
to the right, including the first Boozer angle correction in the wave.
For $y=0$, $c_e=-e_\theta/(f^2D)$ gives
$$
P_e=i(j f/r-nr h)e_\theta/(fD),\qquad
E_{r,e}=-2i n f h c_e-P_e'.
$$
Subtract this solution of the tangential equation. For smooth $y$ the
remaining radial operator and trace at $a$ are $-Vy$ and $-h^2y$.
Thus a necessary condition using only first-order data is
$$
\boxed{V(T-P_e)=h^2(e_r-E_{r,e})\quad\text{at }a.}
$$
No singular integration is needed to test this equality. I have not
evaluated the quadratic right sides. The equality alone would still
leave matching to the regular axis and the other crossings open.

**Likely failure point.** The smooth crossing fixes the mixed trace
before one can impose QS. A profile variation may restore it at one
crossing while spoiling others. An exclusion for this choice of pitch
and first-order modes would leave other leading data open.

**Recommendation.** Launch. This is the requested strengthening of
Question 2. The test gives a specific route to an obstruction or a
profile condition at fixed shear. The brief leaves all routes open and
does not restrict the problem to this expansion.
